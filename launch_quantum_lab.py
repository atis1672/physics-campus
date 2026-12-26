"""Quantum Physics Lab: bound states in one dimension, tunnelling.

    python launch_quantum_lab.py [--page bound] [--selftest | --guitest | --version]
    python launch_quantum_lab.py --research input.json [--out folder] [--lang tr|en]   (research mode without the window)"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def _check(fn, name) -> int:
    import traceback
    try:
        fn(log=print)
        print(f"{name} OK")
        return 0
    except Exception:
        traceback.print_exc()
        print(f"{name} FAILED")
        return 1


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(errors="replace")      # a cp1254 console cannot show every letter
    argv = sys.argv[1:]
    if "--version" in argv:
        from lab_common.version import __version__
        print(__version__)
        sys.exit(0)
    if "--selftest" in argv:
        from quantum_lab.selfcheck import run_physics_check
        sys.exit(_check(run_physics_check, "selftest"))
    if "--research" in argv:
        from lab_common.research import cli
        from quantum_lab.studies import DEFAULT_FIELDS, STUDIES
        from quantum_lab.texts import text

        def names(lang, page, experiment):
            return "Quantum Physics Lab", text(lang, page), text(lang, f"k_{experiment}")
        sys.exit(cli("quantum", STUDIES, DEFAULT_FIELDS, names, argv))
    if "--guitest" in argv:
        from quantum_lab.selfcheck import run_window_check
        sys.exit(_check(run_window_check, "guitest"))
    from quantum_lab.gui import main
    main(argv[argv.index("--page") + 1] if "--page" in argv and argv.index("--page") + 1 < len(argv) else "bound")
