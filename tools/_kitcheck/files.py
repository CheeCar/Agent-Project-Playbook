"""Files the tools read and write: the sources are only read; a rules sheet and a new output folder are written safely.

Every function here that finds a problem before anything is written calls stop(message), which the tool gives (it
says why and ends with exit code 2); nothing here prints or exits by itself.

Two paths are compared by what they are, not by how they are written: on a volume that ignores the case of letters
SRC/EN and src/en are one folder, a second name made by the system (a bind mount) is the same folder, and a link leads
to where it points. So "is it in that folder" follows the links of the path first, as the system does, then climbs
from it to the top and compares each folder on the way, by device and inode, with the protected folder and every
folder under it (a second name of a folder under it, such as src/zh mounted elsewhere, is caught too); and a file is
compared with the files it must not be (a hard link has the same inode). The disk can change while a tool runs, so the
place a sheet or an output folder goes is looked at again just before it is put there.
"""
import errno, os, re, stat, tempfile


def _why(e):   # what the system calls the error (os.strerror: a fixed text, never a path), or "I/O error"
    n = getattr(e, "errno", None)
    if n in errno.errorcode:
        try: return os.strerror(n)
        except (ValueError, OverflowError): pass
    return "I/O error"


def _said(fmt, *args): return fmt % tuple(a[0] if isinstance(a, tuple) else a for a in args)   # an argument given as (path,) is a path


_SEPS = os.sep + (os.altsep or "")
def entry(path):
    """The path as written, without "/" or "/." at the end: looked at with lstat, "folder/" shows where a link leads,
    not the link itself."""
    p = path
    while len(p) > 1 and (p[-1] in _SEPS or (p[-1] == "." and p[-2] in _SEPS)): p = p[:-1]
    return p


def not_a_link(path, stop, what="the sources hold plain files only"):
    """A path that is a link stops the run. Returns whether it is there."""
    try: mode = os.lstat(entry(path)).st_mode
    except FileNotFoundError: return False
    except OSError as e: stop(_said("can't look at %s (%s) [%s]", (path,), _why(e), type(e).__name__))
    if stat.S_ISLNK(mode): stop(_said("%s is a link; %s", (path,), what))
    return True


def tree(base, stop, empty_ok=False):
    """Every file under base, by its path relative to base (with "/"), in the order the old walk gave them.

    base itself may not be a link, and nothing under it may be a link, a pipe, a device, or anything else that isn't
    a plain file or a folder. A folder that can't be listed or looked at stops the run: a file left out unnoticed
    would make a check pass that never saw it. No file at all stops the run too, unless empty_ok."""
    try: mode = os.lstat(entry(base)).st_mode
    except FileNotFoundError as e: stop(_said("no such folder: %s (%s) [%s]", (base,), _why(e), type(e).__name__))
    except OSError as e: stop(_said("can't look at %s (%s) [%s]", (base,), _why(e), type(e).__name__))
    if stat.S_ISLNK(mode): stop(_said("%s is a link; the sources hold plain files only", (base,)))
    if not stat.S_ISDIR(mode): stop(_said("no such folder: %s", (base,)))
    out = {}
    def walk(d):
        try:
            with os.scandir(d) as it: names = [x.name for x in it]
        except OSError as e: stop(_said("can't list %s (%s) [%s]", (d,), _why(e), type(e).__name__))
        subs = set()
        for x in sorted(names):
            p = os.path.join(d, x)
            try: m = os.lstat(p).st_mode
            except OSError as e: stop(_said("can't look at %s (%s) [%s]", (p,), _why(e), type(e).__name__))
            if stat.S_ISLNK(m): stop(_said("%s is a link; the sources hold plain files only", (p,)))
            if stat.S_ISDIR(m): subs.add(x); continue
            if not stat.S_ISREG(m): stop(_said("%s is not a plain file", (p,)))
            out[os.path.relpath(p, base).replace(os.sep, "/")] = p
        for x in names:   # into the folders in the order the system lists them, as the old walk did
            if x in subs: walk(os.path.join(d, x))
    walk(base)
    if not out and not empty_ok: stop(_said("no files in %s", (base,)))
    return out


def _ident(path):
    try: s = os.stat(path)
    except OSError: return None
    return (s.st_dev, s.st_ino)


def source_roots(zh, en, label):
    """Keep the shared root of a standard zh/en pair, without treating the
    common ancestor of arbitrary unrelated inputs as the source tree."""
    z, e = os.path.realpath(zh), os.path.realpath(en)
    parent = os.path.dirname(z)
    out = [(zh, label), (en, label)]
    if (os.path.basename(z).casefold() == "zh" and os.path.basename(e).casefold() == "en"
            and _ident(parent) is not None and _ident(parent) == _ident(os.path.dirname(e))):
        out.append((parent, label))
    return out


def folder_ids(folder):
    """What folder and every folder under it are (device and inode), to tell a second name of any of them. Links under
    it are not followed; a folder under it that can't be listed is not looked into (the sources are listed whole
    before this is used, so only a folder outside them, such as the old release, can have one)."""
    root = _ident(folder)
    if root is None: return frozenset()
    ids, todo = {root}, [folder]
    while todo:
        d = todo.pop()
        try:
            with os.scandir(d) as it: subs = [x for x in it if x.is_dir(follow_symlinks=False)]
        except OSError: continue
        for x in subs:
            try: s = x.stat(follow_symlinks=False)
            except OSError: continue
            ids.add((s.st_dev, s.st_ino)); todo.append(x.path)
    return frozenset(ids)


def inside(path, where):
    """Is path one of the folders of where, or somewhere under one? where is a folder (then only that folder itself
    counts) or what folder_ids gave (then every folder under it too). path need not be there yet."""
    ids = where if isinstance(where, frozenset) else frozenset(x for x in [_ident(where)] if x)
    if not ids: return False
    p = os.path.realpath(path)   # links followed, and ".." taken after them, as the system does when it opens path
    while not os.path.lexists(p):   # the deepest part that is there
        up = os.path.dirname(p)
        if up == p: return False
        p = up
    while True:
        if _ident(p) in ids: return True
        up = os.path.dirname(p)
        if up == p: return False
        p = up


def same_file_as(path, files):
    """The first of files that is the same file as path (a hard link, another name of it), or None."""
    me = _ident(path)
    if me is None: return None
    for f in files:
        if _ident(f) == me: return f
    return None


def _unescape(s): return re.sub(r"\\([0-7]{3})", lambda m: chr(int(m.group(1), 8)), s)
def _mount_point(real):
    """Is something mounted on real itself (a container mounts single files so)? Such a file can be written to but not
    replaced. Linux lists the mounts in /proc/self/mountinfo; elsewhere os.path.ismount, which sees only a mount from
    another disk."""
    try:
        with open("/proc/self/mountinfo", encoding="utf-8", errors="surrogateescape") as f:
            return real in {_unescape(l.split()[4]) for l in f if len(l.split()) > 4}
    except OSError: return os.path.ismount(real)


# ---------- the rules sheet: written over a plain file outside the sources, or new; the old one stays until the new is whole ----------
_BOM = b"\xef\xbb\xbf"
def _not_sheet(real, title):
    """True where the file real has text in it and its first line doesn't start with title (one UTF-8 byte order mark
    before it is allowed): something else, which writing the sheet would lose. Raises OSError where it can't be read."""
    want = title.encode("utf-8")
    with open(real, "rb") as f: head = f.read(len(_BOM) + len(want))
    if head.startswith(_BOM): head = head[len(_BOM):]
    return bool(head) and not head.startswith(want)


def sheet_where(target, folders, stop):
    """Step one, at the start: what target is, from its path. It must be a plain file that may be written over, or a
    new file in a folder that may be written to, and not in any of folders ((path, how to call it) pairs; only the
    folders themselves are known here, see sheet_apart). Returns where the sheet goes, links followed."""
    if not target.strip(): stop("--rules-sheet was given an empty file name (a variable left empty?)")
    for f, name in folders:
        if inside(target, f): stop(_said("the rules sheet would be written inside %s; give a file outside them", name))
    real = os.path.realpath(target)   # a link is followed, also one to a file that isn't there yet
    try: st = os.stat(real)
    except FileNotFoundError: st = None
    except OSError as e: stop(_said("the rules sheet can't be written: can't look at %s (%s) [%s]", (target,), _why(e), type(e).__name__))
    if st is not None:
        m = st.st_mode
        if stat.S_ISDIR(m): stop(_said("the rules sheet can't be written: %s is a folder; give a file", (target,)))
        if stat.S_ISFIFO(m): stop(_said("the rules sheet can't be written: %s is a pipe, not a file; give a file", (target,)))
        if stat.S_ISSOCK(m): stop(_said("the rules sheet can't be written: %s is a socket, not a file; give a file", (target,)))
        if stat.S_ISCHR(m) or stat.S_ISBLK(m): stop(_said("the rules sheet can't be written: %s is a device, not a file; give a file", (target,)))
        if not stat.S_ISREG(m): stop(_said("the rules sheet can't be written: %s is not a plain file; give a file", (target,)))
        if _mount_point(real): stop(_said("the rules sheet can't be written: %s has something mounted on it, so it can't be replaced; give another file", (target,)))
        if not os.access(real, os.W_OK): stop(_said("the rules sheet can't be written: %s may not be written to", (target,)))
    d = os.path.dirname(real)
    # Check both the resolved parent and the original path, e.g. absent/..
    for folder in dict.fromkeys((d, os.path.dirname(target) or os.curdir)):
        try: mode = os.stat(folder).st_mode
        except OSError as e:
            stop(_said("the folder the rules sheet would be written in isn't there or can't be read: %s (%s) [%s]",
                       (folder,), _why(e), type(e).__name__))
        if not stat.S_ISDIR(mode):
            stop(_said("the folder the rules sheet would be written in isn't there: %s is not a folder", (folder,)))
    if not os.access(d, os.W_OK | os.X_OK): stop(_said("the rules sheet can't be written: the folder %s may not be written to", (d,)))
    if st is not None and hasattr(os, "geteuid"):   # in a folder like /tmp only the owner may put a new file in place of one
        sd = os.stat(d)
        if sd.st_mode & stat.S_ISVTX and os.geteuid() not in (0, st.st_uid, sd.st_uid):
            stop(_said("the rules sheet can't be written: %s belongs to someone else, and the folder %s lets only its owner replace it", (target,), (d,)))
    return real


def sheet_apart(target, real, folders, files, stop, title=None):
    """Step two, once everything the run reads was found and before the first item: the sheet is in none of folders
    ((what folder_ids gave, how to call it) pairs: also under a second name of a folder under one) and is none of
    files (also under another name, such as a hard link). With title, last of all: a file that is there must be empty
    or start with it (an earlier sheet); any other file is left as it is. Last, so that a file refused for one of the
    other reasons is told that reason.

    Returns again(): the same looks once more, for write_replace to call just before the new file is made and just
    before it is put in place (something else can change the disk while the items run). It raises OSError where the
    path given no longer leads to the same place, where that place is now in one of folders or one of files, or (with
    title, as above) where a file there now is not a rules sheet."""
    for ids, name in folders:
        if inside(real, ids): stop(_said("the rules sheet would be written inside %s; give a file outside them", name))
    hit = same_file_as(real, files)
    if hit and os.path.abspath(hit) == os.path.abspath(target): stop(_said("the rules sheet can't be written: %s is read here; give another file", (target,)))
    if hit: stop(_said("the rules sheet can't be written: %s is the same file as %s, which is read here; give another file", (target,), (hit,)))
    if title:
        try: other = _not_sheet(real, title)
        except FileNotFoundError: other = False   # not there: the sheet is a new file
        except OSError as e: stop(_said("the rules sheet can't be written: can't read %s to see that it is an earlier rules sheet (%s) [%s]; give another file", (target,), _why(e), type(e).__name__))
        if other: stop(_said("the rules sheet can't be written: %s is not a rules sheet (its first line doesn't start \"%s\"), so it is not written over; give another file, or move that one away first", (target,), title))
    where = _ident(os.path.dirname(real))
    def again():
        now = _ident(os.path.dirname(real))
        if now is None: raise OSError(errno.ENOENT, "the folder it goes in is not there any more", target)
        if now != where or os.path.realpath(target) != real: raise OSError(errno.EBUSY, "the way to it changed while the items ran", target)
        for ids, name in folders:
            if inside(real, ids): raise OSError(errno.EPERM, "it would now be written inside %s" % name, target)
        hit = same_file_as(real, files)
        if hit: raise OSError(errno.EPERM, "it is now the same file as %s, which is read here" % hit, target)
        if title:
            try: other = _not_sheet(real, title)
            except FileNotFoundError: other = False   # not there (any more): the sheet is a new file
            if other: raise OSError(errno.EEXIST, "a file that is not a rules sheet is there now", target)
    return again


_ACL = "system.posix_acl_access"
def _carry(old, new):
    """The extended attributes of the file old copied to new, where the system has them (Linux; the access list first).
    Returns False when the access list could not be copied; the others are copied as far as the system lets."""
    if not hasattr(os, "listxattr"): return True   # not kept elsewhere (see write_replace)
    try: names = os.listxattr(old)
    except OSError: return True   # this disk keeps none
    ok = True
    for n in sorted(names, key=lambda x: x != _ACL):
        try: os.setxattr(new, n, os.getxattr(old, n))
        except OSError:
            if n == _ACL: ok = False
    return ok


def _keep(old_path, new):
    """What the old file had, given to the new one as far as the system lets; see write_replace."""
    old = os.stat(old_path)
    try: os.chmod(new, stat.S_IMODE(old.st_mode))
    except OSError: pass   # a disk that keeps no modes (FAT): the new file stays as the disk made it
    acl = _carry(old_path, new)
    if hasattr(os, "chown"):
        try: os.chown(new, old.st_uid, old.st_gid)   # as before: written in place, the file kept its owner and group
        except OSError:
            try: os.chown(new, -1, old.st_gid)   # the group alone, where the owner can't be given
            except OSError: pass
    now = os.stat(new)
    if now.st_gid != old.st_gid or not acl:   # others than before could read or write it: the owner only
        try: os.chmod(new, stat.S_IMODE(now.st_mode) & 0o700)
        except OSError: pass


def write_replace(real, text, again=None):
    """Writes text to the file real (where sheet_where said) whole or not at all: into a new file beside it, flushed
    and closed, then put in its place. A link that led there stays a link. again (what sheet_apart gave) is called
    before the new file is made and once more just before it is put in place. Raises OSError when any step fails; the
    old file is then as it was and the new one is gone.

    The new file gets the old one's mode, owner and group as far as the system lets (someone who isn't the owner
    becomes the owner of the new file, in the old group where they belong to it), and on Linux its access list and
    other extended attributes. Where the group or the access list can't be kept, only the owner may read and write
    the new file, so it is never open to more people than the old one was. Another name of the old file (a hard link)
    keeps the old text."""
    d = os.path.dirname(real); before = _ident(real)
    if again: again()
    fd, tmp = tempfile.mkstemp(prefix=".rules-sheet-", suffix=".tmp", dir=d)   # a short name: a long file name leaves room
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as f:   # line endings as a plain open() writes them, as before
            f.write(text); f.flush()
            try: os.fsync(f.fileno())
            except OSError as e:
                if e.errno not in (errno.EINVAL, getattr(errno, "ENOTSUP", -1), getattr(errno, "EOPNOTSUPP", -1)): raise   # some file systems can't fsync; the close below still has to work
        if before is not None: _keep(real, tmp)
        else:
            mask = os.umask(0); os.umask(mask)
            try: os.chmod(tmp, 0o666 & ~mask)   # as a new file is made
            except OSError: pass   # a disk that keeps no modes (FAT)
        if _ident(real) != before: raise OSError(errno.EBUSY, "the file was changed by something else while the sheet was being written")
        if again: again()
        os.replace(tmp, real)
    except BaseException:
        try: os.unlink(tmp)
        except OSError: pass
        raise


# ---------- a new output folder: made beside where it goes, moved there only when everything passed ----------
def outdir_preflight(final, folders, stop):
    """final must not be there yet (a link to nowhere is there too) and must be outside the protected folders
    ((path or what folder_ids gave, how to call it) pairs). Returns the folder to stage in: the deepest folder on the
    way to final that is there (so that nothing new is made until the end), which must be a folder that may be
    written to. The path is taken as the system takes it when the folder is made: no ".." is cut off before the links
    before it are followed; below the deepest folder that is there, "." and ".." can't be followed, so they stop the
    run, and so do a name too long for that disk and a path longer than the system takes."""
    if not final.strip(): stop("the output folder was given an empty name (a variable left empty?)")
    tgt = entry(final)
    if os.path.lexists(tgt): stop(_said("the output folder already exists; move it away first: %s", (final,)))
    for f, name in folders:
        if inside(tgt, f): stop(_said("the output folder is inside %s; give a folder outside them", name))
    new, p = [os.path.basename(tgt)], os.path.dirname(tgt) or os.curdir
    while not os.path.lexists(p): new.append(os.path.basename(p)); p = os.path.dirname(p) or os.curdir
    if not os.path.isdir(p): stop(_said("the output folder can't be made: %s is not a folder (or a link to nothing)", (p,)))
    if not os.access(p, os.W_OK | os.X_OK): stop(_said("the output folder can't be made: %s may not be written to", (p,)))
    if any(x in (os.curdir, os.pardir) for x in new):
        stop(_said("the output folder can't be made: %s has \".\" or \"..\" below a folder that isn't there yet; write the path without them", (final,)))
    try: most = os.pathconf(p, "PC_NAME_MAX")
    except (OSError, ValueError, AttributeError): most = 255
    if any(len(os.fsencode(x)) > most for x in new): stop(_said("the output folder can't be made: a name in %s is longer than this disk allows (%d bytes)", (final,), most))
    try: longest = os.pathconf(p, "PC_PATH_MAX")
    except (OSError, ValueError, AttributeError): longest = None   # not told: the last step says so if it is too long
    if longest and len(os.fsencode(tgt)) >= longest:
        stop("the output folder can't be made: its path is longer than this system takes (%d bytes; at most %d)" % (len(os.fsencode(tgt)), longest - 1))
    return p


def stage(where, stop):
    """A private folder to build in, in where (the same disk as the output folder, so that the end is one rename)."""
    try: return tempfile.mkdtemp(prefix=".kit-building-", dir=where)
    except OSError as e: stop(_said("the output folder can't be made: can't make a folder in %s (%s) [%s]", (where,), _why(e), type(e).__name__))


def verify_delivery(root, expected):
    """Compare the actual output tree to an independently assembled path/digest map.
    No symlinks, extra directories, special files, or hard links are deliverable.
    """
    import hashlib
    dirs = {""}
    for name in expected:
        parent = os.path.dirname(name)
        while parent:
            if parent in dirs: break
            dirs.add(parent)
            parent = os.path.dirname(parent)
    def reject():
        raise OSError(errno.EIO, "staged files differ from the delivery plan")
    seen = set()
    def walk(rel):
        directory = os.path.join(root, rel)
        if not stat.S_ISDIR(os.lstat(directory).st_mode): reject()
        dirs.remove(rel)
        with os.scandir(directory) as entries:
            for item in entries:
                child = os.path.join(rel,item.name)
                if child in dirs:
                    walk(child)
                    continue
                st = item.stat(follow_symlinks=False)
                if child not in expected or not stat.S_ISREG(st.st_mode) or st.st_nlink != 1:
                    reject()
                with open(item.path, 'rb') as f:
                    if not os.path.samestat(st,os.fstat(f.fileno())): reject()
                    h = hashlib.sha256()
                    for part in iter(lambda: f.read(1024*1024), b""): h.update(part)
                if h.hexdigest() != expected[child]: reject()
                seen.add(child)
    walk("")
    if dirs or seen != expected.keys(): reject()


def commit_dir(built, final, folders, verify=None):
    """Moves the finished folder built to final, making the folders above it that aren't there yet; when it is not
    put there after all, the folders made here are taken away again (empty ones only: what something else put into
    one meanwhile stays). Looks again first (and once more after making those folders) that final is in none of
    folders ((path or what folder_ids gave, how to call it) pairs): a folder on the way could have become a link
    meanwhile. Raises OSError (the output is not there then) when final is inside one of them, appeared in the
    meantime, or the move fails; what is at final then is left as it is. Not proof against every race: something done
    in the very moment between the last look and the move can't be told apart."""
    tgt = entry(final); up = os.path.dirname(tgt)
    def apart():
        for f, name in folders:
            if inside(tgt, f): raise OSError(errno.EPERM, "the way to it now leads inside %s" % name, final)
    apart()
    todo, p = [], up
    while p and not os.path.lexists(p): todo.append(p); p = os.path.dirname(p)
    made = []
    try:
        for q in reversed(todo):   # the top one first
            try: os.mkdir(q); made.append(q)
            except FileExistsError:
                if not os.path.isdir(q): raise
        apart()
        if os.path.lexists(tgt): raise OSError(errno.EEXIST, "the output folder appeared while the kit was being built", final)
        if verify is not None:
            verify()
            apart()
            if os.path.lexists(tgt): raise OSError(errno.EEXIST, "the output folder appeared while the kit was being built", final)
        os.rename(built, tgt)
    except BaseException:
        for q in reversed(made):   # the deepest first
            try: os.rmdir(q)
            except OSError: pass
        raise


WHOLE = True   # the last line: see __init__.py
