"""How each tool in the tools folder starts. The script there holds its usage text and a few lines: it reads this file
from its own folder's _kitcheck (by its path, so no other copy is taken), runs it, and calls run() (compare() for
compare_md_docx.py). This file loads the rest of this folder's own _kitcheck, whole, and of no other copy: also under
python3 -I or -P (which leave the tools folder out of the search) and with another _kitcheck on PYTHONPATH. What it
says when something is wrong names a file of this folder, never a path. Ctrl-C before the tool has started is told
as an interruption, without a traceback.
"""
import contextlib, errno, os, signal, sys, threading


def _if_shown(): return contextlib.suppress(OSError, ValueError, AttributeError)   # around what is said on a screen that may be closed or gone: the exit code says it all the same


def _whole(p):   # a file there ends with the line WHOLE = True (a note may follow it on that line)
    last = __import__("pathlib").Path(p).read_bytes().rstrip().replace(b"\r", b"\n").rsplit(b"\n", 1)[-1]
    return last.split(b"#", 1)[0].strip() == b"WHOLE = True"


def _own(tools, body, needed):
    """Every module of tools/_kitcheck named in MODULES and the body of this tool, loaded; the other bodies there and
    whole. A dict of the modules, or why not (a str naming a file there, never a path)."""
    kc = os.path.join(tools, "_kitcheck")
    if (reason := _preflight(kc)): return reason
    if sys.path[:1] != [tools]: sys.path.insert(0, tools)
    import importlib
    class Other(Exception): pass
    class Cut(Exception): pass
    def load(name):
        m = importlib.import_module(name)
        if os.path.dirname(os.path.realpath(m.__file__ or "")) != os.path.realpath(kc): raise Other
        if getattr(m, "WHOLE", None) is not True: raise Cut   # the last line of every file there; see __init__.py
        return m
    at = "__init__.py"
    try:
        init = load("_kitcheck"); names = init.MODULES; bodies = tuple(getattr(init, "BODIES", ()))
        unnamed = [n + ".py" for n in needed if n not in names]   # an __init__.py of another version
        if unnamed: return "%s not named in __init__.py" % ", ".join(unnamed)
        if body not in bodies: return "%s.py not named in __init__.py" % body
        gone = [n + ".py" for n in tuple(names) + bodies if not os.path.isfile(os.path.join(kc, n + ".py"))]
        if gone: return _absent(gone)
        for n in bodies:   # the bodies of the other tools: there and whole, so that a folder copied only in part is told by every tool
            at = n + ".py"
            if n != body and not _whole(os.path.join(kc, at)): raise Cut
        mods = {}
        for n in tuple(names) + (body,): at = n + ".py"; mods[n] = load("_kitcheck." + n)   # the shared modules, and this tool's own body
    except Other: return "another copy of _kitcheck was found first"
    except Cut: return "%s cut off" % at
    except Exception as e: return "%s in %s" % (_reason(e), at)   # a file broken, or one that can't be read
    return mods


class _Kept:
    """sys.path, the bytecode switch, and the _kitcheck modules as they were before a run, put back after it: a tool
    called twice in one process (main() from another script) is the same as two runs."""
    def __init__(self, tools):
        self.tools, self.path, self.bytecode = tools, list(sys.path), sys.dont_write_bytecode
        self.saved = {k: v for k, v in tuple(sys.modules.items()) if k == "_kitcheck" or k.startswith("_kitcheck.")}
        self.package = self.saved.get("_kitcheck")
        self.package_attrs = dict(vars(self.package)) if self.package is not None else {}
        sys.dont_write_bytecode = True
        # A toolkit imported before may be another copy; an existing local copy is kept (e.g. for instrumented test runs).
        if any(os.path.dirname(os.path.realpath(getattr(m, "__file__", "") or "")) != os.path.join(tools, "_kitcheck")
               for m in self.saved.values()):
            for key in self.saved: sys.modules.pop(key, None)
    def back(self):
        sys.path[:] = self.path
        sys.dont_write_bytecode = self.bytecode
        for key in tuple(sys.modules):
            if (key == "_kitcheck" or key.startswith("_kitcheck.")) and key not in self.saved: sys.modules.pop(key, None)
        sys.modules.update(self.saved)
        # If a library caller had imported only part of this package, do not leave references to newly loaded
        # submodules on its object.
        if self.package is not None:
            for attr, child in tuple(vars(self.package).items()):
                if isinstance(child, type(sys)) and child.__name__ == "_kitcheck." + attr:
                    if attr not in self.package_attrs: delattr(self.package, attr)
                    elif child is not self.package_attrs[attr]: setattr(self.package, attr, self.package_attrs[attr])


def run(entry, body, argv, cli, needed, missing, interrupted):
    """Run the tool whose script is entry, with its body in _kitcheck (body), on argv (None: the command line after the
    script name). needed: the modules the tool can't do without. missing: what it says when _kitcheck is not whole (one
    %s: which file, and how); interrupted: what it says for Ctrl-C before it has started. Return 0, 1, or 2."""
    class Stopped(BaseException): pass
    kept = invocation = None
    previous = {}
    done = False
    def ended(n, frame):
        nonlocal done
        if done: return
        if invocation is not None and (n == signal.SIGINT or invocation.on_end is not None):
            return invocation.interrupt(n, frame)
        done = True
        if n == signal.SIGINT: raise KeyboardInterrupt
        with _if_shown(): sys.stderr.write("stopped: the run was ended from outside (signal %d)\n" % n)
        raise Stopped

    try:
        if threading.current_thread() is threading.main_thread():
            for name in ("SIGINT", "SIGTERM", "SIGHUP"):
                sig = getattr(signal, name, None)
                if sig is None: continue
                old = signal.getsignal(sig)
                if old is None or old is signal.SIG_IGN: continue
                if name == "SIGINT" and not cli and old is not signal.default_int_handler: continue
                previous[sig] = old
                signal.signal(sig, ended)
        tools = os.path.dirname(os.path.realpath(entry))
        kept = _Kept(tools)
        kc = _own(tools, body, needed)
        if isinstance(kc, str):
            with _if_shown(): sys.stderr.write(missing % kc + "\n")
            return 2
        invocation = kc["runtime"].Invocation(cli)
        code = invocation.run(kc[body].run, sys.argv[1:] if argv is None else argv, kc)
        return code if type(code) is int else 2
    except KeyboardInterrupt:
        if not cli and invocation is not None: raise
        with _if_shown(): sys.stderr.write(interrupted + "\n")
        return 2
    except Stopped:
        return 2
    except Exception as exc:
        kc = _reason(exc)
        with _if_shown(): sys.stderr.write(missing % kc + "\n")
        return 2
    finally:
        done = True
        try:
            if kept is not None: kept.back()
        finally:
            for sig, old in previous.items(): signal.signal(sig, old)
    return 2   # reached only when an exit code got lost above: not checked


def compare(entry, body, argv, missing, interrupted):
    """compare_md_docx.py: its body (main) with __init__.py, the other files there and whole. missing and interrupted:
    as for run. Return 0, 1, or 2."""
    tools = os.path.dirname(os.path.realpath(entry))
    kept = _Kept(tools)
    try:
        try:
            m = _own_compare(tools, body)
        except KeyboardInterrupt:
            with _if_shown(): sys.stderr.write(interrupted + "\n")
            return 2
        if isinstance(m, str):
            with _if_shown(): sys.stderr.write(missing % m + "\n")
            return 2
        code = m.main(argv)
        return code if type(code) is int else 2
    except KeyboardInterrupt:
        with _if_shown(): sys.stderr.write(interrupted + "\n")
        return 2
    finally:
        kept.back()
    return 2   # as in run()


def _own_compare(tools, body):   # its body, whole, of no other copy; every other file there, there and whole
    kc = os.path.join(tools, "_kitcheck")
    if (reason := _preflight(kc)): return reason
    if sys.path[:1] != [tools]: sys.path.insert(0, tools)
    import importlib
    m = None
    for name, at in (("_kitcheck", "__init__.py"), ("_kitcheck." + body, body + ".py")):
        if not os.path.isfile(os.path.join(kc, at)): return _absent([at])
        try: m = importlib.import_module(name)
        except Exception as e: return "%s in %s" % (_reason(e), at)   # a file broken
        if os.path.dirname(os.path.realpath(m.__file__ or "")) != os.path.realpath(kc): return "another copy of _kitcheck was found first"
        if getattr(m, "WHOLE", None) is not True: return "%s cut off" % at   # the last line of every file there; see __init__.py
        if name == "_kitcheck":   # every other file there: there and whole, so that a folder copied only in part is told here too
            others = [n + ".py" for n in tuple(getattr(m, "MODULES", ())) + tuple(getattr(m, "BODIES", ())) if n != body]
            if body not in tuple(getattr(m, "BODIES", ())): return "%s.py not named in __init__.py" % body
            gone = [n for n in others if not os.path.isfile(os.path.join(kc, n))]
            if gone: return _absent(gone)
            for n in others:
                try: ok = _whole(os.path.join(kc, n))
                except OSError as e: return "%s in %s" % (_reason(e), n)   # a file that can't be read
                if not ok: return "%s cut off" % n
    return m


def dispatch(entry, body, argv, cli):
    """The four shims provide a fixed body name, never a path from argv."""
    if body == 'build_kit_body':
        return run(entry, 'build_kit_body', argv, cli, ('files', 'result', 'privacy', 'wordscan', 'manifest', 'runtime', 'scan', 'packed', 'second', 'madeup'),
                   'stopped: tools/_kitcheck is missing or incomplete (%s); copy the whole tools folder. Nothing was built',
                   'stopped: interrupted (Ctrl-C); nothing written to the output folder')
    if body == 'check_en_body':
        return run(entry, 'check_en_body', argv, cli, ('files', 'result', 'privacy', 'sheet', 'manifest', 'runtime', 'scan', 'second', 'madeup', 'tables'),
                   'stopped, not checked: tools/_kitcheck is missing or incomplete (%s); copy the whole tools folder',
                   'stopped, not checked: interrupted (Ctrl-C)')
    if body == 'self_check_body':
        return run(entry, 'self_check_body', argv, cli, ('files', 'result', 'privacy', 'manifest', 'runtime', 'scan', 'second', 'madeup', 'tables'),
                   'stopped, not checked: tools/_kitcheck is missing or incomplete (%s); copy the whole tools folder',
                   'stopped, not checked: interrupted (Ctrl-C)')
    if body == 'compare_md_docx_body':
        return compare(entry, 'compare_md_docx_body', argv,
                       'not compared: tools/_kitcheck is missing or incomplete (%s); copy the whole tools folder',
                       'not compared: interrupted (Ctrl-C)')
    raise ValueError("unknown tool")


def _reason(exc):
    # A loader can fail before privacy.py is available. Never use str(exc).
    kind = type(exc).__name__
    if isinstance(exc, OSError) and exc.errno in errno.errorcode:
        kind += ": " + os.strerror(exc.errno)
    return kind


def _absent(names):
    return "%s not there (FileNotFoundError: %s)" % (", ".join(names), os.strerror(errno.ENOENT))


def _preflight(kc):
    try:
        os.listdir(kc)   # avoid importlib reporting a permissions failure as a missing module
        os.stat(os.path.join(kc, "__init__.py"))
    except OSError as exc:
        return _reason(exc) + " in _kitcheck or __init__.py"


WHOLE = True
