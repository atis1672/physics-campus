"""Check a built Physics Campus folder before it is packed:  python packaging/check_bundle.py dist/PhysicsCampus

Every program twice (with and without console), the data files the windows read, and none of the large packages that this
build is meant to be without (ase and matplotlib among them: every page computes with numpy and scipy alone)."""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from campus.labs import LABS  # noqa: E402

sys.path.insert(0, str(Path(__file__).resolve().parent))
from bundle_licenses import missing as missing_licences  # noqa: E402

PROGRAMS = ["Physics Campus"] + [lab.exe for lab in LABS]
DATA = ["LICENSE", "THIRD_PARTY_LICENSES.md", "README.md", "CITATION.cff", "PARTICLE_LAB.md", "OPTICS_LAB.md", "STAT_LAB.md", "QUANTUM_LAB.md", "SOLID_LAB.md", "PLASMA_LAB.md", "FLUKA_BRIDGE.md",
        "docs/GUIDED_EXPERIMENTS_TR.md", "docs/GUIDED_EXPERIMENTS_EN.md"] + [f"assets/icons/{lab.icon}-icon-256.png" for lab in LABS] + ["assets/icons/physics-campus-icon-256.png"]
NOT = ["matplotlib", "torch", "vosk", "faster_whisper", "ctranslate2", "onnxruntime", "ase"]


def problems(folder: Path, windows: bool) -> list[str]:
    out = []
    ext = ".exe" if windows else ""
    for name in PROGRAMS:
        for n in (name, name + " (console)"):
            if not (folder / (n + ext)).is_file():
                out.append(f"missing program: {n}{ext}")
    inside = folder / "_internal"
    for rel in DATA:
        if not (inside / rel).is_file():
            out.append(f"missing file: _internal/{rel}")
    for pkg in NOT:
        if (inside / pkg).exists():
            out.append(f"should not be bundled: _internal/{pkg}")
    if (inside / "extras").exists():
        out.append("an extras folder is bundled (it held ase before 1.1.0)")
    out += [f"licence text not in the package: {n}" for n in missing_licences(folder, windows)]
    return out


def size_mb(folder: Path) -> float:
    return sum(f.stat().st_size for f in folder.rglob("*") if f.is_file()) / 1e6


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(errors="replace")
    folder = Path(sys.argv[1] if len(sys.argv) > 1 else ROOT / "dist" / "PhysicsCampus")
    bad = problems(folder, sys.platform.startswith("win"))
    for line in bad:
        print("FAIL " + line)
    print(f"{folder}: {size_mb(folder):.0f} MB")
    print("bundle OK" if not bad else f"{len(bad)} problems")
    sys.exit(1 if bad else 0)
