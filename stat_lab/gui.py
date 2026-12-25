"""Statistical Physics and Thermodynamics Laboratory window, on the window that the laboratories share (lab_common.shell).
This first version has the Ising tab; random walk and diffusion, quantum distributions, heat capacity and the ideal gas follow."""
from __future__ import annotations

from lab_common import shell
from stat_lab import commands
from stat_lab.pages.ising import IsingPage
from stat_lab.texts import HELP, text


class App(shell.LabApp):
    ICON = "stat-lab"
    NAME, FILES, HELP, commands = "Statistical Physics Lab", "stat_lab_", HELP, commands
    KEY, USES_SEED = "stat", True
    from stat_lab.guided import GUIDED
    from stat_lab import catalog as CATALOG
    from stat_lab.studies import STUDIES
    PAGES = {"ising": IsingPage}
    # what each tab reads its numbers from (STAT_LAB.md); shown in File → Export → Report
    SOURCES = {
        "ising": ("L. Onsager, *Phys. Rev.* 65, 117 (1944): T_c, energy and heat capacity of the square lattice",
                  "C.N. Yang, *Phys. Rev.* 85, 808 (1952): spontaneous magnetisation",
                  "R.J. Baxter, *Exactly Solved Models in Statistical Mechanics* (1982), ch. 7: the formulas as used here",
                  "N. Metropolis et al., *J. Chem. Phys.* 21, 1087 (1953); U. Wolff, *Phys. Rev. Lett.* 62, 361 (1989); R.H. Swendsen, J.-S. Wang, *Phys. Rev. Lett.* 58, 86 (1987): Monte Carlo",
                  "H.A. Kramers, G.H. Wannier, *Phys. Rev.* 60, 252 (1941): transfer matrix of the chain"),
    }

    def text(self, key, **kw):
        return text(self.lang, key, **kw)

    def route(self, d):
        if "kind" in d:
            return commands.PAGE_OF.get(d["kind"])
        if "algo" in d or "T" in d or "H" in d or "L" in d:
            return "ising"
        return None


def main(page: str = "ising"):
    shell.run(App, page)
