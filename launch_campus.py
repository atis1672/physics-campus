"""Physics Campus: the start screen, or one laboratory directly.

    python launch_campus.py                         start screen (one card per laboratory)
    python launch_campus.py --lab particle|optics|stat|quantum|solid|plasma [--page <tab>]
    python launch_campus.py --version | --selftest | --guitest | --startcheck

--selftest runs the physics checks of every laboratory, --guitest opens the start screen and every laboratory window
for a moment; both run each laboratory in its own process, as the start screen does, each with a time limit. --startcheck is
the start-screen part of --guitest (it runs in its own process)."""
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


LAB_SECONDS = {"--selftest": 1200, "--guitest": 300}   # a laboratory that takes longer than this is stopped and counts as failed
START_SECONDS = 90                                     # the start-screen check, in its own process


def _each_lab(flag: str) -> int:
    from campus import labs
    bad = 0
    for lab in labs.LABS:
        cmd = [sys.executable, str(ROOT / lab.launcher), flag] if not labs.is_frozen() else [labs.command(lab.key)[0], flag]
        try:
            r = subprocess.run(cmd, cwd=str(ROOT), timeout=LAB_SECONDS.get(flag, 1200))
            ok = r.returncode == 0
            print(f"{lab.key}: {'OK' if ok else 'FAILED'}", flush=True)
        except subprocess.TimeoutExpired:
            ok = False
            print(f"{lab.key}: FAILED (no answer after {LAB_SECONDS.get(flag, 1200)} s)", flush=True)
        bad += not ok
    return 1 if bad else 0


def _start_screen_in_process() -> int:
    """The start-screen check in its own process with a time limit, so that a window that never settles cannot hang the test."""
    from campus import labs
    cmd = [sys.executable, "--startcheck"] if labs.is_frozen() else [sys.executable, str(ROOT / "launch_campus.py"), "--startcheck"]
    try:
        return subprocess.run(cmd, cwd=str(ROOT), timeout=START_SECONDS).returncode
    except subprocess.TimeoutExpired:
        print(f"start screen: FAILED (no answer after {START_SECONDS} s)", flush=True)
        return 1


def _start_screen_check() -> int:
    import time
    import tkinter as tk

    from campus.start import StartWindow
    root = tk.Tk()
    errors = []
    root.report_callback_exception = lambda *e: errors.append(e[1])
    events = [0]
    root.bind("<Configure>", lambda e: events.__setitem__(0, events[0] + (e.widget is root)), add="+")
    w = StartWindow(root, popen=lambda *a, **k: None)
    end = time.time() + 2.0
    while time.time() < end:
        root.update()
        time.sleep(0.01)
    settled = events[0]
    end = time.time() + 0.5                            # a window that has settled does not change its size by itself any more
    while time.time() < end:
        root.update()
        time.sleep(0.01)
    still = events[0] - settled
    ok = not errors and len(w.cards) > 0 and still == 0 and settled <= 30
    root.destroy()
    print(f"start screen: {'OK' if ok else 'FAILED ' + repr(errors)} ({settled} size changes, then {still})", flush=True)
    return 0 if ok else 1


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(errors="replace")
    argv = sys.argv[1:]
    if "--version" in argv:
        from lab_common.version import __version__
        print(__version__)
        sys.exit(0)
    if "--selftest" in argv:
        sys.exit(_each_lab("--selftest"))
    if "--startcheck" in argv:
        sys.exit(_start_screen_check())
    if "--guitest" in argv:
        sys.exit(_start_screen_in_process() or _each_lab("--guitest"))
    if "--lab" in argv:
        from campus import labs
        i = argv.index("--lab")
        key = argv[i + 1] if i + 1 < len(argv) else ""
        page = argv[argv.index("--page") + 1] if "--page" in argv and argv.index("--page") + 1 < len(argv) else None
        lab = labs.by_key(key)
        __import__(lab.package + ".gui", fromlist=["main"]).main(*( [page] if page else []))
        sys.exit(0)
    from campus.start import main
    main()
