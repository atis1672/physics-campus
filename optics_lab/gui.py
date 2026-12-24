"""Optics & Laser Lab window: seven tabs on the window that the laboratories share (lab_common.shell)."""
from __future__ import annotations

from lab_common import shell
from optics_lab import commands
from optics_lab.materials import OutOfRange
from optics_lab.pages.beam import BeamPage
from optics_lab.pages.film import FilmPage
from optics_lab.pages.laser import LaserPage
from optics_lab.pages.photon import PhotonPage
from optics_lab.pages.polar import PolarPage
from optics_lab.pages.shg import ShgPage
from optics_lab.pages.waves import WavesPage
from optics_lab.texts import HELP, text


class App(shell.LabApp):
    ICON = "optics-laser-lab"
    NAME, FILES, HELP, commands = "Optics & Laser Lab", "optics_lab_", HELP, commands
    KEY = "optics"
    from optics_lab.guided import GUIDED
    PAGES = {"beam": BeamPage, "polar": PolarPage, "waves": WavesPage, "film": FilmPage, "laser": LaserPage, "shg": ShgPage, "photon": PhotonPage}
    # what each tab reads its numbers from (OPTICS_LAB.md, Data); shown in File → Export → Report. Beam and Diffraction use closed formulas only
    SOURCES = {
        "beam": (),
        "waves": (),
        "polar": ("F. Zernike, *J. Opt. Soc. Am.* 54, 1215 (1964) and *Appl. Opt.* 62, 4971 (2023): KDP index and r₆₃",
                  "K.W. Kirby, L.G. DeShazer, *J. Opt. Soc. Am. B* 4, 1072 (1987): KD*P",
                  "D.E. Zelmon et al., *J. Opt. Soc. Am. B* 14, 3319 (1997); *International Tables for Crystallography* D, 1.6: LiNbO₃",
                  "Northrop Grumman Synoptics: TGG Verdet constant"),
        "film": ("Schott data sheet: BK7", "I.H. Malitson, *J. Opt. Soc. Am.* 55, 1205 (1965): SiO₂", "M.J. Dodge, *Appl. Opt.* 23, 1980 (1984): MgF₂",
                 "I.H. Malitson, M.J. Dodge (1972): Al₂O₃", "J.R. DeVore, *J. Opt. Soc. Am.* 41, 416 (1951): TiO₂ (rutile)",
                 "P.B. Johnson, R.W. Christy, *Phys. Rev. B* 6, 4370 (1972): Ag, Au"),
        "laser": ("National Academies, *Laser Sources and Their Fundamental and Engineering Limits* (2014), table C-3: laser media",
                  "W. Koechner, *Solid-State Laser Engineering*: ruby"),
        "shg": ("K. Kato, *IEEE J. Quantum Electron.* 22, 1013 (1986): BBO", "K. Kato, E. Takaoka, *Appl. Opt.* 41, 5040 (2002): KTP",
                "D.E. Zelmon et al., *J. Opt. Soc. Am. B* 14, 3319 (1997): LiNbO₃", "F. Zernike, *J. Opt. Soc. Am.* 54, 1215 (1964): KDP",
                "K.W. Kirby, L.G. DeShazer, *J. Opt. Soc. Am. B* 4, 1072 (1987): KD*P"),
        "photon": ("Corning SMF-28 data sheets: fibre", "MIT MPB documentation, *Data Analysis Tutorial*; J.D. Joannopoulos et al., *Photonic Crystals*: photonic crystals",
                   "I.H. Malitson, *J. Opt. Soc. Am.* 55, 1205 (1965): SiO₂ (fibre cladding)"),
    }

    def text(self, key, **kw):
        return text(self.lang, key, **kw)

    def guard(self, fn, *a):
        def run():
            try:
                return fn(*a)
            except OutOfRange as exc:
                raise ValueError(self.t("out_range", m=exc.name, l=1000 * exc.lam, a=1000 * exc.lo, b=1000 * exc.hi)) from None
        return super().guard(run)

    def route(self, d):
        if "kind" in d:
            return commands.PAGE_OF[d["kind"]] if d["kind"] not in self.page.kinds else None
        if "medium" in d:
            return "laser"
        if "look" in d or "volts" in d and self.page.key != "polar":
            return "polar"
        return None


def main(page: str = "beam"):
    shell.run(App, page)
