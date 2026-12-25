"""Licence texts of the packages inside the Windows installer.

PyInstaller copies the code of NumPy, SciPy and Pillow but (except for NumPy) not their licence files. BSD and MIT-CMU allow
passing the code on only together with the licence text, and the texts of SciPy and Pillow also cover the libraries their
wheels carry (OpenBLAS, LAPACK, the GCC runtime; libjpeg, zlib, FreeType and others). physics_campus.spec therefore puts
them into the folder "licenses" of the package, one sub-folder for each package and version, with the licence of the
Windows Python (which also holds the terms of Tcl/Tk), and check_bundle.py stops the build when one is missing.
"""
from __future__ import annotations

import re
import sys
from importlib import metadata
from pathlib import Path

PACKAGES = ["numpy", "scipy", "pillow"]           # everything requirements.txt brings into the built program
REQUIRED = list(PACKAGES)                         # a build without the licence of one of these is not published
_NAME = re.compile(r"licen[cs]e|copying|notice", re.I)


def licence_datas(packages=PACKAGES) -> list[tuple[str, str]]:
    """(file, folder in the package) for the licence files that each installed package lists in its own metadata."""
    out = []
    for name in packages:
        try:
            dist = metadata.distribution(name)
        except metadata.PackageNotFoundError:
            continue
        for f in dist.files or []:
            # .../<name>.dist-info/LICENSE.txt or .../<name>.dist-info/licenses/<path>
            parts = f.parts
            if len(parts) < 2 or not parts[0].endswith(".dist-info") or not (parts[1] == "licenses" or _NAME.search(parts[-1])):
                continue
            src = Path(dist.locate_file(f))
            if src.is_file():
                sub = parts[2:-1] if parts[1] == "licenses" else parts[1:-1]
                out.append((str(src), "/".join(("licenses", f"{name}-{dist.version}") + tuple(sub))))
    python = Path(sys.base_prefix) / "LICENSE.txt"          # python.org builds for Windows; it also holds the terms of Tcl/Tk
    if python.is_file():
        out.append((str(python), "licenses/Python"))
    return out


def missing(folder, windows: bool = False) -> list[str]:
    """Names in REQUIRED (and on Windows the Python licence) without a licence file in the built folder."""
    bases = [Path(folder) / "_internal" / "licenses", Path(folder) / "licenses"]
    out = [n for n in REQUIRED if not any(p.is_file() for b in bases for d in b.glob(f"{n}-*") for p in d.rglob("*"))]
    if windows and not any((b / "Python" / "LICENSE.txt").is_file() for b in bases):
        out.append("Python")
    return out
