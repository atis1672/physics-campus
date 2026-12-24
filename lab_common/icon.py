"""Window icons of Physics Campus: assets/icons/<name>-icon-<size>.png (Tk iconphoto) and, on Windows, <name>.ico."""
from __future__ import annotations

import sys
from pathlib import Path

NAMES = ("physics-campus", "particle-lab", "optics-laser-lab")
SIZES = (256, 48, 32)


def icon_dir() -> Path:
    """assets/icons in the source tree or, in the installed build, next to the program."""
    base = Path(getattr(sys, "_MEIPASS", Path(__file__).resolve().parent.parent))
    return base / "assets" / "icons"


def icon_png(name: str, size: int) -> Path:
    return icon_dir() / f"{name}-icon-{size}.png"


def icon_ico(name: str) -> Path:
    return icon_dir() / f"{name}.ico"


def apply_app_icon(root, name: str = "physics-campus") -> bool:
    """Give a Tk window the icon. A missing file or an old Tk is not an error. True when an icon was set."""
    ok = False
    try:
        import tkinter as tk

        imgs = [tk.PhotoImage(file=str(p)) for p in (icon_png(name, s) for s in SIZES) if p.exists()]
        if imgs:
            root.iconphoto(True, *imgs)
            root._app_icon_ref = imgs          # Tk drops the images if nothing keeps a reference
            ok = True
        ico = icon_ico(name)
        if sys.platform.startswith("win") and ico.exists():
            root.iconbitmap(default=str(ico))
    except Exception:
        pass
    return ok
