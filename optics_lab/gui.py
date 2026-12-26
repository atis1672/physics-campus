"""Optics & Laser Lab window: seven tabs on the window that the laboratories share (lab_common.shell)."""
from __future__ import annotations

from pathlib import Path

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
    from optics_lab import catalog as CATALOG
    from optics_lab import theory as THEORY
    OWN_MATERIALS = True                      # n, k files, kept in the settings folder and usable by name on the Thin film tab

    @staticmethod
    def own_folder():
        from lab_common.settings import settings_path
        return settings_path().parent / "materials"

    def load_own_materials(self):
        from optics_lab import materials as M
        self.own = {}
        folder = self.own_folder()
        for f in sorted(folder.glob("*")) if folder.is_dir() else []:
            try:
                t = M.load_table(f, f.stem)
                self.own[t.name] = (t, f)
            except (ValueError, OSError):
                pass

    def own_entries(self):
        return [self.CATALOG.own_entry(n, t, f) for n, (t, f) in self.own.items()]

    def add_own_material(self, path=None):
        """Catalogue → Add your own material: read an n, k file (as the Thin film tab does), keep a copy, list it."""
        import shutil
        from tkinter import filedialog
        from lab_common.catalog import tr as ctr
        from optics_lab import materials as M
        path = path or filedialog.askopenfilename(parent=self.root, filetypes=[("n, k", "*.csv *.txt *.dat *.nk"), ("*", "*.*")])
        if not path:
            return None
        src = Path(path)
        name = "".join(c if c.isalnum() or c in "-_" else "_" for c in src.stem)[:40] or "material"
        try:
            table = M.load_table(src, name)                  # refuses a bad file before anything is copied
            name = table.name                                 # a name that a built-in material has gets "_file"
            folder = self.own_folder()
            folder.mkdir(parents=True, exist_ok=True)
            dest = folder / (name + (src.suffix or ".txt"))
            shutil.copyfile(src, dest)
            self.own[name] = (table, dest)
        except (ValueError, OSError) as exc:
            msg = self.t("error", e=exc)
            self.say(msg, error=True)
            return msg
        msg = ctr("c_added", self.lang, n=name)
        self.say(msg)
        return msg

    def remove_own_material(self, entry):
        from lab_common.catalog import tr as ctr
        from optics_lab import materials as M
        name = entry.key.split(":", 1)[1]
        table, f = self.own.pop(name, (None, None))
        M.TABLES.pop(name, None)
        try:
            if f is not None and Path(f).parent == self.own_folder():
                Path(f).unlink()
        except OSError:
            pass
        msg = ctr("c_removed", self.lang, n=name)
        self.say(msg)
        return msg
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
