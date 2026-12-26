"""The laboratories of Physics Campus. A laboratory is a package of its own (particle_lab, optics_lab, ...) with a launcher
script next to it; adding one means adding its folder, its launcher, its icons and one entry in LABS, nothing in the
others. Statistical physics and thermodynamics is the third, quantum physics the fourth, solid state physics the fifth and
plasma physics the sixth.

Each laboratory starts as a separate program: from source as ``python launch_<key>_lab.py``, in the installed build as
``<exe>.exe`` next to the start screen's own program."""
from __future__ import annotations

import subprocess
import sys
from dataclasses import dataclass
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


@dataclass(frozen=True)
class Lab:
    key: str                                   # short name, also used on the command line (--lab particle)
    package: str                               # the laboratory's own package
    launcher: str                              # script in the repository root that starts its window
    exe: str                                   # name of its program in the installed build (without .exe)
    icon: str                                  # assets/icons/<icon>-icon-*.png and <icon>.ico
    name: tuple                                # (Turkish, English)
    desc: tuple                                # one sentence for the card (Turkish, English)
    pages: tuple                               # keys of its tabs (--page)
    accent: str                                # its colour on the card (the logo's main colour)


LABS: tuple = (
    Lab("particle", "particle_lab", "launch_particle_lab.py", "Particle Lab", "particle-lab",
        ("Nükleer ve Parçacık Fiziği Laboratuvarı", "Nuclear and Particle Physics Laboratory"),
        ("Çekirdek, bozunmalar, elektron saçılması, nötrino salınımı, maddeden geçiş, kristale çarpma, çarpışmalar, dedektör tasarımı (TURNA), FODO hızlandırıcısı, elektron linakı (TARLA) ve ışık kaynakları.",
         "Nuclei, decays, electron scattering, neutrino oscillation, particles through matter, a hit on a crystal, collisions, detector design (TURNA), a FODO accelerator, an electron linac (TARLA) and light sources."),
        ("nuclear", "decay", "scatter", "neutrino", "matter", "crystal", "events", "design", "ring", "linac", "light"), "#F28468"),
    Lab("optics", "optics_lab", "launch_optics_lab.py", "Optics Lab", "optics-laser-lab",
        ("Optik ve Lazer Laboratuvarı", "Optics and Laser Laboratory"),
        ("Gauss demetleri, polarizasyon, kırınım ve girişim, ince filmler, lazer, ikinci harmonik ve fotonik.",
         "Gaussian beams, polarisation, diffraction and interference, thin films, lasers, second harmonic and photonics."),
        ("beam", "polar", "waves", "film", "laser", "shg", "photon"), "#4DAFE8"),
    Lab("stat", "stat_lab", "launch_stat_lab.py", "Statistical Physics Lab", "stat-lab",
        ("İstatistiksel Fizik ve Termodinamik Laboratuvarı", "Statistical Physics and Thermodynamics Laboratory"),
        ("Ising modeli: Monte Carlo, Onsager ve Yang'ın kesin çözümleri, 4×4 örgüde tam sayım, 1B zincir. Rastgele yürüyüş ve difüzyon: ⟨r²⟩, Pólya, difüzyon denklemi. "
         "Kuantum dağılımları: Fermi ve Bose gazı, tuzakta Bose–Einstein yoğuşması, kara cisim. Isı sığası: Debye, Einstein, ölçüme uydurma, Schottky. İdeal gaz: sert diskler, çevrimler.",
         "Ising model: Monte Carlo, Onsager's and Yang's exact solutions, every state of a 4×4 lattice, the 1D chain. Random walk and diffusion: ⟨r²⟩, Pólya, the diffusion equation. "
         "Quantum distributions: Fermi and Bose gases, Bose–Einstein condensation in a trap, the black body. Heat capacity: Debye, Einstein, fitting a measurement, Schottky. Ideal gas: hard disks, cycles."),
        ("ising", "walk", "qstat", "heat", "ideal"), "#8FC46A"),
    Lab("quantum", "quantum_lab", "launch_quantum_lab.py", "Quantum Physics Lab", "quantum-lab",
        ("Kuantum Fiziği Laboratuvarı", "Quantum Physics Laboratory"),
        ("Bağlı durumlar: sonsuz ve sonlu kuyu, harmonik salınıcı, çift kuyu, Morse (H₂), doğrusal duvar; sayısal düzeyler kesin sonuçlarla, üst üste binmenin zamanla salınımı. "
         "Tünelleme: dikdörtgen engel, çift engelde rezonans, zaman içinde dalga paketi.",
         "Bound states: infinite and finite wells, harmonic oscillator, double well, Morse (H₂), linear wall; numerical levels against exact results, a superposition moving in time. "
         "Tunnelling: rectangular barrier, resonance in a double barrier, a wave packet in time."),
        ("bound", "tunnel"), "#9B8CF2"),
    Lab("solid", "solid_lab", "launch_solid_lab.py", "Solid State Physics Lab", "solid-lab",
        ("Katıhal Fiziği Laboratuvarı", "Solid State Physics Laboratory"),
        ("Fononlar: tek ve iki atomlu zincirin dağınımı, durum yoğunluğu, ısı sığası, sonlu zincirin kipleri. "
         "Elektron bantları: Kronig–Penney, grafende Dirac konisi ve Fermi hızı, iki atlamalı zincirde uç durumları.",
         "Phonons: dispersion of the monatomic and the diatomic chain, density of states, heat capacity, modes of a finite chain. "
         "Electron bands: Kronig–Penney, the Dirac cone and Fermi velocity of graphene, end states of a chain with two hoppings."),
        ("phonon", "bands"), "#3FB8AF"),
    Lab("plasma", "plasma_lab", "launch_plasma_lab.py", "Plasma Physics Lab", "plasma-lab",
        ("Plazma Fiziği Laboratuvarı", "Plasma Physics Laboratory"),
        ("Yörüngeler: düzgün alanda dönme, E×B ve ∇B sürüklenmeleri, manyetik ayna (Boris itici, kesin sonuçlarla). "
         "Dalgalar ve perdeleme: Debye perdelemesi, soğuk mıknatıslı plazmada iki dalga, iki akım kararsızlığı (PIC).",
         "Particle orbits: gyration in a uniform field, the E×B and grad-B drifts, the magnetic mirror (Boris push, against exact results). "
         "Waves and shielding: Debye shielding, the two waves of a cold magnetised plasma, the two-stream instability (PIC)."),
        ("orbit", "waves"), "#B07CFF"),
)


def by_key(key: str) -> Lab:
    for lab in LABS:
        if lab.key == key:
            return lab
    raise KeyError(f"no laboratory '{key}'; there are: {', '.join(x.key for x in LABS)}")


def is_frozen() -> bool:
    return bool(getattr(sys, "frozen", False))


def command(key: str, page: str | None = None) -> list[str]:
    """The command that starts a laboratory in its own process."""
    lab = by_key(key)
    if is_frozen():
        exe = Path(sys.executable).resolve().parent / (lab.exe + (".exe" if sys.platform.startswith("win") else ""))
        if not exe.exists():
            raise FileNotFoundError(f"{lab.exe} was not found next to this program: {exe}")
        cmd = [str(exe)]
    else:
        script = ROOT / lab.launcher
        if not script.exists():
            raise FileNotFoundError(f"{lab.launcher} was not found: {script}")
        py = Path(sys.executable)
        if sys.platform.startswith("win") and py.name.lower() == "python.exe" and (py.parent / "pythonw.exe").exists():
            py = py.parent / "pythonw.exe"           # no console window behind the laboratory
        cmd = [str(py), str(script)]
    if page:
        if page not in lab.pages:
            raise ValueError(f"{lab.key} has no page '{page}'; it has: {', '.join(lab.pages)}")
        cmd += ["--page", page]
    return cmd


def open_lab(key: str, page: str | None = None, popen=subprocess.Popen):
    """Start a laboratory as a separate program and return its process."""
    cmd = command(key, page)
    flags = 0
    if sys.platform.startswith("win"):
        flags = getattr(subprocess, "DETACHED_PROCESS", 0) | getattr(subprocess, "CREATE_NEW_PROCESS_GROUP", 0)
    cwd = Path(cmd[0]).resolve().parent if is_frozen() else ROOT
    return popen(cmd, cwd=str(cwd), creationflags=flags, stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, close_fds=True)
