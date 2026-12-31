"""Elastic electron scattering on nuclei (Particle Lab, Scattering tab; pls-15).

Physics: the Mott cross section is Rutherford times cos²(θ/2) times the recoil factor, written here from the formula; q
follows from the energies; the analytic form factors of the uniform sphere and the oscillator equal a numerical Fourier
transform of their densities (scipy quad, written here on its own); every density holds Z protons and has the measured rms
radius; F ≈ 1 − q²⟨r²⟩/6 at small q; the oscillator's first zero is where its formula puts it; the radii are those of Angeli
and Marinova (2013); r0 comes out near the textbook 1.2 fm; the centre of Pb-208 is at the saturation density. Window: both
kinds in both languages, commands, the info says what is calculation and what is illustration."""
import math
import os
import sys
import tempfile
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
os.environ["PHYSICS_CAMPUS_SETTINGS_DIR"] = tempfile.mkdtemp()
os.environ["PHYSICS_CAMPUS_LANG"] = "tr"

import numpy as np  # noqa: E402
from scipy.integrate import quad  # noqa: E402

from lab_common.decimals import shown  # noqa: E402
from particle_lab import scatter as S  # noqa: E402
from particle_lab.commands import parse  # noqa: E402

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(errors="replace")
results = []


def check(name, ok, info=""):
    results.append(bool(ok))
    print(("PASS " if ok else "FAIL ") + name + ("" if ok else f"  [{str(info)[:400]}]"), flush=True)


# ---- data -------------------------------------------------------------------------------------------------------------
ANGELI = {"C-12": (2.4702, 0.0022), "O-16": (2.6991, 0.0052), "Ca-40": (3.4776, 0.0019), "Ni-58": (3.7745, 0.0014), "Sn-120": (4.6519, 0.0021),
          "Au-197": (5.4371, 0.0038), "Pb-208": (5.5012, 0.0013)}                  # At. Data Nucl. Data Tables 99, 69 (2013), via IAEA
check("rms charge radii are those of Angeli and Marinova 2013", all(S.NUCLEI[k][3:] == v for k, v in ANGELI.items()))

# ---- cross sections ---------------------------------------------------------------------------------------------------
e, th, z, m = 420.0, np.radians([20, 45, 60, 90, 120]), 6, 12 * 931.49410242
ruth = (z / 137.035999084 * 197.3269804 / (2 * e)) ** 2 / np.sin(th / 2) ** 4 * 10
check("Rutherford (β = 1) in mb/sr from the formula", np.allclose(S.rutherford(e, th, z), ruth, rtol=1e-12))
rec = 1 / (1 + 2 * e / m * np.sin(th / 2) ** 2)
check("Mott = Rutherford × cos²(θ/2) × E'/E", np.allclose(S.mott(e, th, z, m), ruth * np.cos(th / 2) ** 2 * rec, rtol=1e-12))
check("q = 2 sqrt(E E') sin(θ/2) / ħc", np.allclose(S.q_transfer(e, th, m), 2 * np.sqrt(e * e * rec) * np.sin(th / 2) / 197.3269804, rtol=1e-12))
check("a point nucleus has F = 1: cross section = Mott", np.allclose(S.mott(e, th, z, m) * S.form_factor("point", z, 2.47, S.q_transfer(e, th, m)) ** 2, S.mott(e, th, z, m)))

# ---- densities and form factors ---------------------------------------------------------------------------------------
for name in ("C-12", "Ca-40", "Pb-208"):
    zz, _a, _m, rms, _e = S.NUCLEI[name]
    for model in (("sphere", "ho", "fermi") if zz <= 8 else ("sphere", "fermi")):
        rmax = 30.0
        brk = [S.sphere_radius(rms)] if model == "sphere" else None
        charge = quad(lambda r: 4 * math.pi * r * r * S.density(model, zz, rms, r), 0, rmax, points=brk, limit=400)[0]
        r2 = quad(lambda r: 4 * math.pi * r ** 4 * S.density(model, zz, rms, r), 0, rmax, points=brk, limit=400)[0] / charge
        check(f"{name} {model}: the density holds Z protons and has the measured rms", abs(charge - zz) < 1e-4 * zz and abs(math.sqrt(r2) - rms) < 2e-4, (charge, math.sqrt(r2)))
        worst = 0.0
        for q in (0.3, 0.8, 1.5, 2.5):
            ft = quad(lambda r: 4 * math.pi * r * math.sin(q * r) / q * S.density(model, zz, rms, r), 0, rmax, points=brk, limit=400)[0] / zz
            worst = max(worst, abs(ft - float(S.form_factor(model, zz, rms, q))))
        check(f"{name} {model}: F(q) equals a numerical Fourier transform of the density", worst < 2e-5, worst)
        q = 0.02
        slope = (1 - float(S.form_factor(model, zz, rms, q))) / (q * q * rms * rms / 6)
        check(f"{name} {model}: F ≈ 1 − q²⟨r²⟩/6 at small q", abs(slope - 1) < 2e-3, slope)
a, al = S.ho_a(6, 2.4702), 4 / 3
check("oscillator: the first zero is at q a = sqrt(2 (2 + 3α) / α)", abs(S.first_zero("ho", 6, 2.4702) - math.sqrt(2 * (2 + 3 * al) / al) / a) < 1e-4)
check("uniform sphere: the first zero is at q R = 4.4934", abs(S.first_zero("sphere", 82, 5.5012) * S.sphere_radius(5.5012) - 4.4934) < 1e-3)
r0, dr0 = S.r0_fit()
check("r0 from the seven radii is near the textbook 1.2 fm", 1.15 < r0 < 1.30 and dr0 < 0.05, (r0, dr0))
pb = S.NUCLEI["Pb-208"]
check("the centre of Pb-208 is at the saturation density, about 0.16 nucleons per fm³", abs(S.density("fermi", pb[0], pb[3], 0.0) * pb[1] / pb[0] - 0.16) < 0.005)
check("Fermi c of Pb-208 near the de Vries et al. 1987 value 6.62 fm (their a 0.546 fm, ours 0.52)", abs(S.fermi_c(pb[3]) - 6.62) < 0.1, S.fermi_c(pb[3]))

# ---- commands ---------------------------------------------------------------------------------------------------------
check("commands: 'Mott saçılması' and 'çekirdek boyu'", ("kind", "mott") in parse("Mott saçılması") and parse("çekirdek boyu") == [("kind", "sizes")])
check("commands: 'scattering' opens the tab", parse("scattering") == [("page", "scatter")])

# ---- window -----------------------------------------------------------------------------------------------------------
try:
    import tkinter as tk
    tk.Tk().destroy()
    window = True
except Exception as exc:
    window = False
    print(f"SKIP window ({exc})")
if window:
    from particle_lab.gui import App
    for lang in ("tr", "en"):
        root = tk.Tk()
        root.tk.call("tk", "scaling", 1.6667)
        errors = []
        root.report_callback_exception = lambda *e: errors.append(repr(e[1]))

        def pump(s=0.3):
            end = time.time() + s
            while time.time() < end:
                root.update()
                time.sleep(0.01)
        app = App(root, "scatter")
        app.set_language(lang)
        root.geometry("1320x774+0+0")
        pump()
        info = app.info_box.get("1.0", "end")
        check(f"{lang}: the tab opens on carbon at 420 MeV with its minimum at 50°", shown("50.0°", lang) in info and not errors and app.failed is None, (info[:300], errors))
        check(f"{lang}: the info says what is calculation and what is illustration", ("Hesap:" in info and "Gösterim:" in info) if lang == "tr" else ("Calculation:" in info and "Illustration:" in info))
        pg = app.page
        pg.put("target", "Pb-208")
        app.start()
        pump(0.8)
        info = app.info_box.get("1.0", "end")
        check(f"{lang}: lead uses the Fermi density and warns about Coulomb distortion", "Fermi" in info and ("Born" in info) and not errors, info[:400])
        pg.put("model", "ho")
        app.start()
        pump(0.3)
        check(f"{lang}: the oscillator is refused for lead, with a message", app.failed is None and ("Z ≤ 8" in app.status.cget("text")), app.status.cget("text"))
        app.command("çekirdek boyu" if lang == "tr" else "nuclear size")
        pump(0.5)
        info = app.info_box.get("1.0", "end")
        check(f"{lang}: the sizes kind fits r0", pg.kind == "sizes" and shown("r₀ = 1.238", lang) in info and not errors, info[:200])
        tbl = pg.table()
        check(f"{lang}: its table lists the seven nuclei", tbl is not None and len(tbl[1]) == 7)
        app.close()

print(f"\n{sum(results)}/{len(results)} passed")
sys.exit(0 if all(results) else 1)
