"""The other programs of Physics Campus as a laboratory sees them: names and how to start each one (Laboratory menu, command palette).

A laboratory imports neither the start screen nor another laboratory; it starts them as programs of their own. The list matches
campus.labs.LABS (tests/test_window.py checks it)."""
from __future__ import annotations

import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
START = "campus"                                             # the start screen
# key -> (script of the source installation, program of the installed build, (Turkish, English))
PROGRAMS = {
    "particle": ("launch_particle_lab.py", "Particle Lab", ("Nükleer ve Parçacık Fiziği", "Nuclear and Particle Physics")),
    "optics": ("launch_optics_lab.py", "Optics Lab", ("Optik ve Lazer", "Optics and Laser")),
    "stat": ("launch_stat_lab.py", "Statistical Physics Lab", ("İstatistiksel Fizik ve Termodinamik", "Statistical Physics and Thermodynamics")),
    "quantum": ("launch_quantum_lab.py", "Quantum Physics Lab", ("Kuantum Fiziği", "Quantum Physics")),
    "solid": ("launch_solid_lab.py", "Solid State Physics Lab", ("Katıhal Fiziği", "Solid State Physics")),
    "plasma": ("launch_plasma_lab.py", "Plasma Physics Lab", ("Plazma Fiziği", "Plasma Physics")),
    START: ("launch_campus.py", "Physics Campus", ("Başlangıç ekranı", "Start screen")),
}
LABS = tuple(k for k in PROGRAMS if k != START)


def name(key: str, lang: str) -> str:
    return PROGRAMS[key][2][0 if lang == "tr" else 1]


def command(key: str) -> list[str]:
    """What starts the program: the script with this Python, or the program next to this one in the installed build."""
    script, exe, _name = PROGRAMS[key]
    if getattr(sys, "frozen", False):
        f = Path(sys.executable).resolve().parent / (exe + (".exe" if sys.platform.startswith("win") else ""))
        cmd = [str(f)]
    else:
        f, py = ROOT / script, Path(sys.executable)
        if sys.platform.startswith("win") and py.name.lower() == "python.exe" and (py.parent / "pythonw.exe").exists():
            py = py.parent / "pythonw.exe"                   # no console window behind it
        cmd = [str(py), str(f)]
    if not f.exists():
        raise FileNotFoundError(str(f))
    return cmd


def start(key: str, popen=subprocess.Popen):
    """Start it as a separate program and return its process."""
    cmd, flags = command(key), 0
    if sys.platform.startswith("win"):
        flags = getattr(subprocess, "DETACHED_PROCESS", 0) | getattr(subprocess, "CREATE_NEW_PROCESS_GROUP", 0)
    cwd = Path(cmd[0]).resolve().parent if getattr(sys, "frozen", False) else ROOT
    return popen(cmd, cwd=str(cwd), creationflags=flags, stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, close_fds=True)
