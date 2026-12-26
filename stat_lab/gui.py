"""Statistical Physics and Thermodynamics Laboratory window, on the window that the laboratories share (lab_common.shell).
Tabs: the Ising model, random walk and diffusion, quantum distributions, heat capacity, the ideal gas."""
from __future__ import annotations

from lab_common import shell
from stat_lab import commands
from stat_lab.pages.ising import IsingPage
from stat_lab.pages.walk import WalkPage
from stat_lab.pages.qstat import QstatPage
from stat_lab.pages.heat import HeatPage
from stat_lab.pages.ideal import IdealPage
from stat_lab.texts import HELP, text


class App(shell.LabApp):
    ICON = "stat-lab"
    NAME, FILES, HELP, commands = "Statistical Physics Lab", "stat_lab_", HELP, commands
    KEY, USES_SEED = "stat", True
    from stat_lab.guided import GUIDED
    from stat_lab import catalog as CATALOG
    from stat_lab.studies import STUDIES
    from stat_lab import theory as THEORY
    PAGES = {"ising": IsingPage, "walk": WalkPage, "qstat": QstatPage, "heat": HeatPage, "ideal": IdealPage}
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
        "qstat": ("K. Huang, *Statistical Mechanics*, 2nd ed. (1987), ch. 8, 11, 12; R.K. Pathria, P.D. Beale, *Statistical Mechanics*, 3rd ed. (2011), ch. 7, 8: ideal quantum gases",
                  "J.E. Robinson, *Phys. Rev.* 83, 678 (1951): the Bose–Einstein integrals near η = 0",
                  "P. Borrmann, G. Franke, *J. Chem. Phys.* 98, 2484 (1993): canonical recursion; S. Grossmann, M. Holthaus, *Phys. Lett. A* 208, 188 (1995); W. Ketterle, N.J. van Druten, *Phys. Rev. A* 54, 656 (1996): finite N in a trap",
                  "M. Planck, *Ann. Phys.* 4, 553 (1901); CODATA 2018 constants (SciPy); C. Wyman, P.-P. Sloan, P. Shirley, *J. Comput. Graph. Tech.* 2, 1 (2013): colour matching fits"),
        "heat": ("P. Debye, *Ann. Phys.* 39, 789 (1912); A. Einstein, *Ann. Phys.* 22, 180 (1907)",
                 "C. Kittel, *Introduction to Solid State Physics*, 8th ed. (2005), ch. 5 table 1 (θ_D) and ch. 6 table 2 (γ)",
                 "N.W. Ashcroft, N.D. Mermin, *Solid State Physics* (1976), ch. 23; W. Schottky, *Phys. Z.* 23, 448 (1922)"),
        "ideal": ("B.J. Alder, T.E. Wainwright, *J. Chem. Phys.* 31, 459 (1959); D.C. Rapaport, *The Art of Molecular Dynamics Simulation*, 2nd ed. (2004), ch. 14: event-driven dynamics",
                  "D. Henderson, *Mol. Phys.* 30, 971 (1975): equation of state of hard disks; N. Clisby, B.M. McCoy, *J. Stat. Phys.* 122, 15 (2006): virial coefficients",
                  "S. Chapman, T.G. Cowling, *The Mathematical Theory of Non-Uniform Gases*, 3rd ed. (1970), ch. 16: Enskog collision rate",
                  "H.B. Callen, *Thermodynamics and an Introduction to Thermostatistics*, 2nd ed. (1985), ch. 4; Y.A. Çengel, M.A. Boles, *Thermodynamics*, 8th ed. (2015), ch. 9: the cycles"),
    }

    def text(self, key, **kw):
        return text(self.lang, key, **kw)

    def route(self, d):
        if "kind" in d:
            return commands.PAGE_OF.get(d["kind"])
        pg = getattr(self, "page", None)                     # a field the open tab has goes to that tab ("sıcaklık 0,3")
        if pg is not None and d and all(k in pg.vars for k in d):
            return pg.key
        if "algo" in d or "T" in d or "H" in d or "L" in d:
            return "ising"
        if any(k in d for k in ("dim", "step", "steps", "walkers", "bc", "start", "D", "length", "points", "tend", "dt")):
            return "walk"
        if any(k in d for k in ("qs", "N", "TK")):
            return "qstat"
        if any(k in d for k in ("mat", "theta", "gamma", "gap", "tfit", "atoms")):
            return "heat"
        if any(k in d for k in ("n", "eta", "per", "init", "cyc", "gas", "tc", "th", "ratio")):
            return "ideal"
        return None


def main(page: str = "ising"):
    shell.run(App, page)
