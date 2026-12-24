# -*- mode: python ; coding: utf-8 -*-
# PyInstaller spec of Physics Campus: one folder with the start screen and both laboratories, each as a program with and
# without a console window. Python, Tk, numpy, scipy and Pillow are shared.
#
# ase (the crystal page) is optional: its modules are taken out of the programs and put as plain files into
# extras/ase, which the launchers add to the search path. The Windows installer installs that folder only when the
# "crystal page" box is ticked; without it the crystal page says how to get it, as in a source installation.
# Voice commands are not part of this build (they need about 300 MB); the source installation (Install.bat) has them.
#
# Build:   python -m PyInstaller --noconfirm --clean packaging/physics_campus.spec
# Result:  dist/PhysicsCampus/  ("Physics Campus.exe", "Particle Lab.exe", "Optics Lab.exe" and their "(console)" twins)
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
# ase is analysed so that the standard modules it needs are bundled, but its own modules go to extras/ase (see above)
ASE_SKIP = ("ase.test", "ase.gui", "ase.visualize", "ase.cli", "ase.db", "ase.io.png", "ase.utils.sphinx")
hidden += collect_submodules("ase", filter=lambda n: not n.startswith(ASE_SKIP))

datas = []
for name in ("LICENSE", "THIRD_PARTY_LICENSES.md", "README.md", "CHANGELOG.md", "CITATION.cff", "PARTICLE_LAB.md", "OPTICS_LAB.md"):
    datas.append((os.path.join(ROOT, name), "."))
datas += [(os.path.join(ROOT, "assets"), "assets"), (os.path.join(ROOT, "docs"), "docs")]

import ase  # noqa: E402

ASE_DIR = os.path.dirname(ase.__file__)
for base, dirs, files in os.walk(ASE_DIR):
    rel = os.path.relpath(base, os.path.dirname(ASE_DIR))
    parts = rel.replace("\\", "/").split("/")
    dirs[:] = [d for d in dirs if d not in ("test", "tests", "gui", "__pycache__")]
    for f in files:
        if f.endswith((".py", ".json", ".txt", ".dat")) or f == "py.typed":
            datas.append((os.path.join(base, f), os.path.join("extras", *parts)))

EXCLUDES = ["matplotlib", "pytest", "IPython", "notebook", "jupyter", "torch", "pandas",
            "vosk", "sounddevice", "faster_whisper", "ctranslate2", "onnxruntime", "av", "tokenizers", "huggingface_hub"]


def analysis(script):
    a = Analysis([os.path.join(ROOT, script)], pathex=[ROOT], datas=datas, hiddenimports=hidden, excludes=EXCLUDES, noarchive=False)
    a.pure = [m for m in a.pure if not (m[0] == "ase" or m[0].startswith("ase."))]
    return a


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
