"""Quantum Physics Laboratory window, on the window that the laboratories share (lab_common.shell).
Tabs: bound states (six potentials in one dimension), tunnelling (barriers and a wave packet)."""
from __future__ import annotations

from lab_common import shell
from quantum_lab import commands
from quantum_lab.pages.bound import BoundPage
from quantum_lab.pages.tunnel import TunnelPage
from quantum_lab.texts import HELP, text


class App(shell.LabApp):
    ICON = "quantum-lab"
    NAME, FILES, HELP, commands = "Quantum Physics Lab", "quantum_lab_", HELP, commands
    KEY, USES_SEED = "quantum", False
    from quantum_lab.guided import GUIDED
    from quantum_lab import catalog as CATALOG
    from quantum_lab.studies import STUDIES
    from quantum_lab import theory as THEORY
    PAGES = {"bound": BoundPage, "tunnel": TunnelPage}
    # what each tab reads its numbers from (QUANTUM_LAB.md); shown in File → Export → Report
    SOURCES = {
        "bound": ("D.J. Griffiths, D.F. Schroeter, *Introduction to Quantum Mechanics*, 3rd ed. (2018), ch. 2: the wells and the oscillator",
                  "P.M. Morse, *Phys. Rev.* 34, 57 (1929); K.P. Huber, G. Herzberg, *Constants of Diatomic Molecules* (1979): H₂, D_e = 4.7446 eV, ω_e = 4401.21 cm⁻¹",
                  "M. Abramowitz, I.A. Stegun, *Handbook of Mathematical Functions* (1964), §10.4: zeros of Airy's function",
                  "L.F. Richardson, *Phil. Trans. R. Soc. A* 226, 299 (1927); J. Crank, P. Nicolson, *Proc. Camb. Phil. Soc.* 43, 50 (1947): the numerical methods",
                  "CODATA 2018 constants (SciPy): ħ²/(2mₑ)"),
        "tunnel": ("E. Merzbacher, *Quantum Mechanics*, 3rd ed. (1998), ch. 6: the rectangular barrier and transfer matrices",
                   "R. Tsu, L. Esaki, *Appl. Phys. Lett.* 22, 562 (1973); L.L. Chang, L. Esaki, R. Tsu, *Appl. Phys. Lett.* 24, 593 (1974): resonant tunnelling",
                   "G. Breit, E. Wigner, *Phys. Rev.* 49, 519 (1936): the shape of a resonance",
                   "A. Goldberg, H.M. Schey, J.L. Schwartz, *Am. J. Phys.* 35, 177 (1967): wave packets on a barrier by Crank–Nicolson",
                   "I. Vurgaftman, J.R. Meyer, L.R. Ram-Mohan, *J. Appl. Phys.* 89, 5815 (2001): effective mass of GaAs, 0.067 mₑ"),
    }

    def text(self, key, **kw):
        return text(self.lang, key, **kw)

    def route(self, d):
        if "kind" in d:
            return commands.PAGE_OF.get(d["kind"])
        pg = getattr(self, "page", None)                     # a field the open tab has goes to that tab
        if pg is not None and d and all(k in pg.vars for k in d):
            return pg.key
        if any(k in d for k in ("E", "w", "sigma")):
            return "tunnel"
        if any(k in d for k in ("hw", "b", "alpha", "F")):
            return "bound"
        return pg.key if pg is not None else None


def main(page: str = "bound"):
    shell.run(App, page)
