"""Solid State Physics Laboratory window, on the window that the laboratories share (lab_common.shell).
Tabs: phonons (chains), electron bands (Kronig–Penney, graphene, the SSH chain)."""
from __future__ import annotations

from lab_common import shell
from solid_lab import commands
from solid_lab.pages.bands import BandsPage
from solid_lab.pages.phonon import PhononPage
from solid_lab.texts import HELP, text


class App(shell.LabApp):
    ICON = "solid-lab"
    NAME, FILES, HELP, commands = "Solid State Physics Lab", "solid_lab_", HELP, commands
    KEY, USES_SEED = "solid", False
    from solid_lab.guided import GUIDED
    from solid_lab import catalog as CATALOG
    from solid_lab.studies import STUDIES
    from solid_lab import theory as THEORY
    PAGES = {"phonon": PhononPage, "bands": BandsPage}
    # what each tab reads its numbers from (SOLID_LAB.md); shown in File → Export → Report
    SOURCES = {
        "phonon": ("N.W. Ashcroft, N.D. Mermin, *Solid State Physics* (1976), ch. 22: the monatomic and the diatomic chain",
                   "C. Kittel, *Introduction to Solid State Physics*, 8th ed. (2005), ch. 4 and 5: dispersion, density of states, Debye",
                   "CODATA 2018 constants (SciPy): u, ħ, k_B"),
        "bands": ("R. de L. Kronig, W.G. Penney, *Proc. R. Soc. A* 130, 499 (1931): the chain of square barriers",
                  "P.R. Wallace, *Phys. Rev.* 71, 622 (1947); A.H. Castro Neto et al., *Rev. Mod. Phys.* 81, 109 (2009): graphene by tight binding, t ≈ 2.8 eV",
                  "W.P. Su, J.R. Schrieffer, A.J. Heeger, *Phys. Rev. Lett.* 42, 1698 (1979): the chain with alternating hoppings",
                  "CODATA 2018 constants (SciPy): ħ²/(2mₑ)"),
    }

    def text(self, key, **kw):
        return text(self.lang, key, **kw)

    def route(self, d):
        if "kind" in d:
            return commands.PAGE_OF.get(d["kind"])
        pg = getattr(self, "page", None)
        if pg is not None and d and all(k in pg.vars for k in d):
            return pg.key
        if any(k in d for k in ("K", "M", "M2", "kf", "n", "j", "branch")):
            return "phonon"
        if any(k in d for k in ("b", "V0", "m", "t", "acc", "t1", "t2", "cells")):
            return "bands"
        return pg.key if pg is not None else None


def main(page: str = "phonon"):
    shell.run(App, page)
