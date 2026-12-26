"""Particle Lab: nuclei, particles through matter, collisions and decays, an accelerator ring, a hit on a crystal atom.

    python launch_particle_lab.py [--page nuclear|matter|events|ring|crystal] [--selftest | --guitest | --version]
    python launch_particle_lab.py --research input.json [--out folder] [--lang tr|en]   (research mode without the window)
    python launch_particle_lab.py --fluka-read results_tab.lis [--csv out.csv] [--lang tr|en]   (FLUKA results, without the window)"""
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
        from particle_lab.selfcheck import run_physics_check
        sys.exit(_check(run_physics_check, "selftest"))
    if "--research" in argv:
        from lab_common.research import cli
        from particle_lab.studies import DEFAULT_FIELDS, STUDIES
        from particle_lab.texts import text

        def names(lang, page, experiment):
            return ("Nükleer ve Parçacık Fiziği Laboratuvarı" if lang == "tr" else "Nuclear and Particle Physics Laboratory"), text(lang, page), text(lang, f"k_{experiment}") if experiment else ""
        sys.exit(cli("particle", STUDIES, DEFAULT_FIELDS, names, argv))
    if "--fluka-read" in argv:
        from lab_common import fluka as F
        i = argv.index("--fluka-read")
        if i + 1 >= len(argv) or not Path(argv[i + 1]).is_file():
            print("--fluka-read needs a _tab.lis or _sum.lis file")
            sys.exit(2)
        lang = argv[argv.index("--lang") + 1] if "--lang" in argv and argv.index("--lang") + 1 < len(argv) else "en"
        print(F.summary(argv[i + 1], lang))
        if "--csv" in argv and argv.index("--csv") + 1 < len(argv):
            got = F.read_any(Path(argv[i + 1]).read_text(encoding="utf-8", errors="replace"))
            Path(argv[argv.index("--csv") + 1]).write_text(F.to_csv(got["tab"]), encoding="utf-8", newline="\n")
        sys.exit(0)
    if "--guitest" in argv:
        from particle_lab.selfcheck import run_window_check
        sys.exit(_check(run_window_check, "guitest"))
    from particle_lab.gui import main
    main(argv[argv.index("--page") + 1] if "--page" in argv and argv.index("--page") + 1 < len(argv) else "nuclear")
