"""Physics Campus: the start screen, or one laboratory directly.

    python launch_campus.py                         start screen (one card per laboratory)
    python launch_campus.py --lab particle|optics [--page <tab>]
    python launch_campus.py --version | --selftest | --guitest

--selftest runs the physics checks of every laboratory, --guitest opens the start screen and every laboratory window
for a moment; both run each laboratory in its own process, as the start screen does."""
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
if getattr(sys, "frozen", False):                    # the installed program: the optional ase is a folder of its own
    sys.path.insert(0, str(Path(getattr(sys, "_MEIPASS", ROOT)) / "extras"))


def _each_lab(flag: str) -> int:
    from campus import labs
    bad = 0
    for lab in labs.LABS:
        cmd = [sys.executable, str(ROOT / lab.launcher), flag] if not labs.is_frozen() else [labs.command(lab.key)[0], flag]
        r = subprocess.run(cmd, cwd=str(ROOT))
        print(f"{lab.key}: {'OK' if r.returncode == 0 else 'FAILED'}", flush=True)
        bad += r.returncode != 0
    return 1 if bad else 0


def _start_screen_check() -> int:
    import time
    import tkinter as tk

    from campus.start import StartWindow
    root = tk.Tk()
    errors = []
    root.report_callback_exception = lambda *e: errors.append(e[1])
    w = StartWindow(root, popen=lambda *a, **k: None)
    end = time.time() + 1.0
    while time.time() < end:
        root.update()
        time.sleep(0.01)
    ok = not errors and len(w.cards) > 0
    root.destroy()
    print(f"start screen: {'OK' if ok else 'FAILED ' + repr(errors)}", flush=True)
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
    if "--guitest" in argv:
        sys.exit(_start_screen_check() or _each_lab("--guitest"))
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
