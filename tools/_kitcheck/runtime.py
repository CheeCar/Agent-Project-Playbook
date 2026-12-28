"""State of one invocation. The entry loader owns the signal table until
after the caller's interpreter state is restored, including during cleanup.
"""
import contextlib
import re
import sys
import signal


class Invocation:
    def __init__(self, cli):
        self.cli = cli
        self.on_error = None
        self.on_end = None
        self.cleanup = None
        self.closed = False
        self.deferred = False
        self.pending = None
        self.swallowed = []   # e.g. a stop Python dropped in a destructor
        self.passed = {}   # the checks of the run itself: see trust()
        self.stopped = False   # set as soon as a tool says that it stops
        self.lines = 0   # what went to the screen: how much, whether a line says that something is to be fixed, whether one says that something was not checked
        self.to_fix = self.not_all = False

    CHECKS = ("samples", "texts", "registered")   # the made-up samples (privacy.py), the made-up texts (madeup.py), the look for what was registered (scan.py)

    def trust(self, check, wrong):
        """What came out wrong in a check of the run itself (0: nothing), noted and given back. Only a run in which all of
        CHECKS ran and gave 0 can end with "checked": a call that was taken out, an answer that got lost on the way,
        or a stop that didn't stop ends it as not checked, whatever else it says."""
        self.passed[check] = type(wrong) is int and wrong == 0
        return wrong

    def sound(self): return not self.stopped and all(self.passed.get(check) for check in self.CHECKS)

    def shown(self, text):
        """Told of everything that goes to the screen, right before it does, so that the exit code can be held against it."""
        self.lines += 1
        self.to_fix = self.to_fix or re.search("(?m)^ *(?:FIX|FAIL|JUDGE): ", text) is not None
        self.not_all = self.not_all or re.search("(?m)^stopped", text) is not None

    def agrees(self, code):
        """Whether the exit code says what the screen says: 1 when there is something to fix, 0 only when nothing is and all was
        checked."""
        return self.lines > 0 and self.to_fix == (code == 1) and not (code == 0 and self.not_all)

    def seal(self):
        """Finish publishing or cleaning up without a second interruption."""
        self.closed = True

    def interrupt(self, number, frame):
        if self.closed:
            return
        if self.deferred:
            if self.pending is None:
                self.pending = number
            return
        self.seal()
        if number != signal.SIGINT and self.on_end is not None:
            self.on_end(number, frame)
        raise KeyboardInterrupt

    @contextlib.contextmanager
    def registering(self):
        """Do not lose a stop between creating a stage and owning its cleanup."""
        self.deferred = True
        try:
            yield
        finally:
            self.deferred = False
            if self.pending is not None:
                self.interrupt(self.pending, None)

    def _unraisable(self, u):
        # Never print exception data or paths from a destructor.
        if isinstance(u.exc_value, (SystemExit, KeyboardInterrupt)):
            self.swallowed.append(type(u.exc_value))

    def _ended_with(self, code):
        """The exit code of the run: 2 where the tool gives none, or says "checked" (0 or 1) of a run that isn't sound, or something
        else than its lines do."""
        if type(code) is not int: return 2
        if code == 2 or self.sound() and self.agrees(code): return code
        why = "its exit code would not say what its lines above say" if self.sound() else "this run didn't look whether its own search works, or went on after it was to stop"
        sys.stderr.write("stopped, not checked: %s; what it said can't be trusted\n" % why); sys.stderr.flush()   # on a screen that is closed or gone this fails, which ends the run with 2 as well
        return 2

    def run(self, function, arguments, modules):
        hook = sys.unraisablehook
        stream = sys.stdout
        line = getattr(stream, 'line_buffering', None)
        try:
            sys.unraisablehook = self._unraisable
            if self.cli and line is False:
                try: stream.reconfigure(line_buffering=True)
                except (AttributeError, OSError, ValueError): pass
            try:
                return self._ended_with(function(list(arguments), modules, self))
            except (Exception, KeyboardInterrupt) as e:
                self.seal()
                if isinstance(e, KeyboardInterrupt) and not self.cli: raise
                if self.on_error is None: raise
                self.on_error(*sys.exc_info())
                return 2
        except SystemExit as stop:
            return self._ended_with(stop.code)
        finally:
            self.seal()
            try:
                if self.cleanup is not None: self.cleanup()
            finally:
                sys.unraisablehook = hook
                if self.cli and line is False:
                    try: stream.reconfigure(line_buffering=False)
                    except (AttributeError, OSError, ValueError): pass


WHOLE = True
