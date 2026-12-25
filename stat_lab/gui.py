"""Statistical Physics and Thermodynamics Laboratory window, on the window that the laboratories share (lab_common.shell).
Tabs: the Ising model, random walk and diffusion; quantum distributions, heat capacity and the ideal gas follow."""
from __future__ import annotations

from lab_common import shell
from stat_lab import commands
from stat_lab.pages.ising import IsingPage
from stat_lab.pages.walk import WalkPage
from stat_lab.texts import HELP, text


class App(shell.LabApp):
    ICON = "stat-lab"
    NAME, FILES, HELP, commands = "Statistical Physics Lab", "stat_lab_", HELP, commands
    KEY, USES_SEED = "stat", True
    from stat_lab.guided import GUIDED
    from stat_lab import catalog as CATALOG
    from stat_lab.studies import STUDIES
    PAGES = {"ising": IsingPage, "walk": WalkPage}
    # what each tab reads its numbers from (STAT_LAB.md); shown in File → Export → Report
    SOURCES = {
        "ising": ("L. Onsager, *Phys. Rev.* 65, 117 (1944): T_c, energy and heat capacity of the square lattice",
                  "C.N. Yang, *Phys. Rev.* 85, 808 (1952): spontaneous magnetisation",
                  "R.J. Baxter, *Exactly Solved Models in Statistical Mechanics* (1982), ch. 7: the formulas as used here",
                  "N. Metropolis et al., *J. Chem. Phys.* 21, 1087 (1953); U. Wolff, *Phys. Rev. Lett.* 62, 361 (1989); R.H. Swendsen, J.-S. Wang, *Phys. Rev. Lett.* 58, 86 (1987): Monte Carlo",
                  "H.A. Kramers, G.H. Wannier, *Phys. Rev.* 60, 252 (1941): transfer matrix of the chain"),
        "walk": ("A. Einstein, *Ann. Phys.* 17, 549 (1905): ⟨r²⟩ = 2dDt",
                 "G. Pólya, *Math. Ann.* 84, 149 (1921): return to the origin; G.N. Watson, *Q. J. Math.* 10, 266 (1939): 0.340537 in 3D",
                 "W. Feller, *An Introduction to Probability Theory and Its Applications*, vol. 1, 3rd ed. (1968), ch. III and XIII: u_2m and the renewal equation",
                 "J. Crank, P. Nicolson, *Proc. Camb. Phil. Soc.* 43, 50 (1947); R. Rannacher, *Numer. Math.* 43, 309 (1984): the numerical solution",
                 "J. Crank, *The Mathematics of Diffusion*, 2nd ed. (1975), ch. 2–4: exact solutions, method of images"),
    }

    def text(self, key, **kw):
        return text(self.lang, key, **kw)

    def route(self, d):
        if "kind" in d:
            return commands.PAGE_OF.get(d["kind"])
        if "algo" in d or "T" in d or "H" in d or "L" in d:
            return "ising"
        if any(k in d for k in ("dim", "step", "steps", "walkers", "bc", "start", "D", "length", "points", "tend", "dt")):
            return "walk"
        return None


def main(page: str = "ising"):
    shell.run(App, page)
