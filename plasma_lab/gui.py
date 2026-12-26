"""Plasma Physics Laboratory window, on the window that the laboratories share (lab_common.shell).
Tabs: particle orbits (gyration, drifts, the magnetic mirror), waves and shielding (Debye, cold plasma waves, two-stream PIC)."""
from __future__ import annotations

from lab_common import shell
from plasma_lab import commands
from plasma_lab.pages.orbit import OrbitPage
from plasma_lab.pages.waves import WavesPage
from plasma_lab.texts import HELP, text


class App(shell.LabApp):
    ICON = "plasma-lab"
    NAME, FILES, HELP, commands = "Plasma Physics Lab", "plasma_lab_", HELP, commands
    KEY, USES_SEED = "plasma", False
    from plasma_lab.guided import GUIDED
    from plasma_lab import catalog as CATALOG
    from plasma_lab.studies import STUDIES
    from plasma_lab import theory as THEORY
    PAGES = {"orbit": OrbitPage, "waves": WavesPage}
    # what each tab reads its numbers from (PLASMA_LAB.md); shown in File → Export → Report
    SOURCES = {
        "orbit": ("F.F. Chen, *Introduction to Plasma Physics and Controlled Fusion*, 3rd ed. (2016), ch. 2: single-particle motions, drifts, the magnetic mirror",
                  "J.P. Boris, Proc. 4th Conf. Num. Sim. Plasmas (1970); C.K. Birdsall, A.B. Langdon, *Plasma Physics via Computer Simulation* (1991), ch. 4: the Boris push",
                  "CODATA 2018 constants (SciPy): e, mₑ, m_p, m_d, m_α, c"),
        "waves": ("F.F. Chen (2016), ch. 1, 4: Debye shielding, waves in a cold plasma; T.H. Stix, *Waves in Plasmas* (1992), ch. 1–2: S, D, P, R, L",
                  "G. Gouy (1910), D.L. Chapman (1913), D.C. Grahame, *Chem. Rev.* 41, 441 (1947): the potential and the charge of the screened plate",
                  "C.K. Birdsall, A.B. Langdon (1991), ch. 2–5: one-dimensional electrostatic PIC; two-stream instability",
                  "CODATA 2018 constants (SciPy): ε₀, e, mₑ"),
    }

    def text(self, key, **kw):
        return text(self.lang, key, **kw)

    def route(self, d):
        if "kind" in d:
            return commands.PAGE_OF.get(d["kind"])
        pg = getattr(self, "page", None)
        if pg is not None and d and all(k in pg.vars or (pg.key == "waves" and k in ("n0", "pitch")) for k in d):
            return pg.key
        if any(k in d for k in ("species", "W", "pitch", "spp", "E", "Lg", "L", "Rm")):
            return "orbit"
        if any(k in d for k in ("n0", "T", "phi0", "ne", "theta", "wf", "kappa", "np", "ng", "tend")):
            return "waves"
        return pg.key if pg is not None else None


def main(page: str = "orbit"):
    shell.run(App, page)
