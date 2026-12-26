# -*- mode: python ; coding: utf-8 -*-
# PyInstaller spec of Physics Campus: one folder with the start screen and every laboratory (campus.labs.LABS), each as a program with and
# without a console window. Python, Tk, numpy, scipy and Pillow are shared.
# Every page, the crystal page too, needs only these.
#
# Voice commands are not part of this build (they need about 300 MB); the source installation (Install.bat) has them.
#
# Build:   python -m PyInstaller --noconfirm --clean packaging/physics_campus.spec
# Result:  dist/PhysicsCampus/  ("Physics Campus.exe", "Particle Lab.exe", "Optics Lab.exe", "Statistical Physics Lab.exe", "Quantum Physics Lab.exe", "Solid State Physics Lab.exe", "Plasma Physics Lab.exe" and their "(console)" twins)
import os
import sys

from PyInstaller.utils.hooks import collect_submodules

ROOT = os.path.abspath(os.path.join(SPECPATH, ".."))
sys.path.insert(0, ROOT)
from campus.labs import LABS  # noqa: E402

PROGRAMS = [("launch_campus.py", "Physics Campus", "physics-campus")] + [(lab.launcher, lab.exe, lab.icon) for lab in LABS]
hidden = ["tkinter", "PIL._tkinter_finder"]
for pkg in ["lab_common", "campus"] + [lab.package for lab in LABS]:
    hidden += collect_submodules(pkg)

datas = []
for name in ("LICENSE", "THIRD_PARTY_LICENSES.md", "README.md", "CHANGELOG.md", "CITATION.cff", "PARTICLE_LAB.md", "OPTICS_LAB.md", "STAT_LAB.md", "QUANTUM_LAB.md", "SOLID_LAB.md", "PLASMA_LAB.md", "FLUKA_BRIDGE.md"):
    datas.append((os.path.join(ROOT, name), "."))
datas += [(os.path.join(ROOT, "assets"), "assets"), (os.path.join(ROOT, "docs"), "docs")]
# the licence text of every package passed on with the program (PyInstaller leaves most of them out): folder "licenses"
sys.path.insert(0, SPECPATH)
from bundle_licenses import licence_datas  # noqa: E402
sys.path.remove(SPECPATH)
datas += licence_datas()

EXCLUDES = ["ase", "matplotlib", "pytest", "IPython", "notebook", "jupyter", "torch", "pandas",
            "vosk", "sounddevice", "faster_whisper", "ctranslate2", "onnxruntime", "av", "tokenizers", "huggingface_hub"]


def analysis(script):
    return Analysis([os.path.join(ROOT, script)], pathex=[ROOT], datas=datas, hiddenimports=hidden, excludes=EXCLUDES, noarchive=False)


runs = [analysis(script) for script, _name, _icon in PROGRAMS]
MERGE(*[(a, os.path.splitext(script)[0], name) for a, (script, name, _icon) in zip(runs, PROGRAMS)])

parts = []
for a, (_script, name, icon) in zip(runs, PROGRAMS):
    ico = os.path.join(ROOT, "assets", "icons", icon + ".ico")
    pyz = PYZ(a.pure)
    for console in (False, True):
        parts.append(EXE(pyz, a.scripts, [], exclude_binaries=True, name=name + (" (console)" if console else ""), console=console,
                         icon=ico if sys.platform.startswith("win") else None))
for a in runs:
    parts += [a.binaries, a.datas]
coll = COLLECT(*parts, strip=False, upx=False, name="PhysicsCampus")
