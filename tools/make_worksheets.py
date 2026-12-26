"""Write the worksheets of the guided experiments (student sheet and instructor note, Turkish and English) into docs/.

    python tools/make_worksheets.py          write them
    python tools/make_worksheets.py --check  exit code 1 if they differ from what the program holds (tests/test_guided.py)"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from lab_common.guided import worksheet  # noqa: E402
from lab_common.version import __version__  # noqa: E402
from optics_lab.guided import GUIDED as OPTICS  # noqa: E402
from particle_lab.guided import GUIDED as PARTICLE  # noqa: E402
from stat_lab.guided import GUIDED as STAT  # noqa: E402
from quantum_lab.guided import GUIDED as QUANTUM  # noqa: E402
from solid_lab.guided import GUIDED as SOLID  # noqa: E402
from plasma_lab.guided import GUIDED as PLASMA  # noqa: E402

LABS = {"tr": [("Nükleer ve Parçacık Fiziği Laboratuvarı", PARTICLE), ("Optik ve Lazer Laboratuvarı", OPTICS), ("İstatistiksel Fizik ve Termodinamik Laboratuvarı", STAT), ("Kuantum Fiziği Laboratuvarı", QUANTUM), ("Katıhal Fiziği Laboratuvarı", SOLID), ("Plazma Fiziği Laboratuvarı", PLASMA)],
        "en": [("Nuclear and Particle Physics Laboratory", PARTICLE), ("Optics and Laser Laboratory", OPTICS), ("Statistical Physics and Thermodynamics Laboratory", STAT), ("Quantum Physics Laboratory", QUANTUM), ("Solid State Physics Laboratory", SOLID), ("Plasma Physics Laboratory", PLASMA)]}
FILES = {"tr": ROOT / "docs" / "GUIDED_EXPERIMENTS_TR.md", "en": ROOT / "docs" / "GUIDED_EXPERIMENTS_EN.md"}


def texts() -> dict:
    return {lang: worksheet(LABS[lang], lang, __version__) for lang in FILES}


def main(argv) -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(errors="replace")
    stale = []
    for lang, text in texts().items():
        f = FILES[lang]
        old = f.read_text(encoding="utf-8") if f.exists() else None
        if "--check" in argv:
            if old != text:
                stale.append(f.name)
        elif old != text:
            f.parent.mkdir(exist_ok=True)
            f.write_text(text, encoding="utf-8", newline="\n")
            print(f"written: {f.relative_to(ROOT)}")
    if stale:
        print("out of date: " + ", ".join(stale) + " (run python tools/make_worksheets.py)")
    return 1 if stale else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
