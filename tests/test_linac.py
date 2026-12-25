"""Nuclear and Particle Physics Laboratory, linac tab: acceleration in TESLA cavities, the chicane and the infrared FEL against
independent calculations, research mode, the guided experiment, the catalogue, the commands and the window.

Independent checks used here: the gain of an electron with β = 1 (N·E·L·cos φ); the gain of an electron whose speed does not
change, from the transit-time integral done by scipy quad (a different method from the tracker); convergence in the step;
the crest found by the program against a brute-force scan; the energy spread of a Gaussian bunch from the cosine moments; the
R56 of the chicane from the closed derivative of its path length; T566/R56 → −3/2 at small angles; the linear compression
formula where the second order is small; the peak current of a Gaussian bunch Q/(√(2π)σt); the undulator resonance and
K = 0.934·B·λu[cm]; the published TARLA and TESLA figures."""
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

from particle_lab import linac as L  # noqa: E402
from particle_lab.commands import parse  # noqa: E402

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(errors="replace")
results = []


def check(name, ok, got=None):
    results.append((name, bool(ok)))
    print(("ok  " if ok else "FAIL") + " " + name + ("" if ok else f"   got: {got!r}"))


def near(name, got, want, rel=None, abs_=None):
    tol = abs_ if abs_ is not None else abs(want) * rel
    check(f"{name}: {got:.6g} (expected {want:.6g})", abs(got - want) <= tol, got)


# ---------------------------------------------------------------- the cavity and the published figures
near("TESLA cavity: 9 cells of λ/2 at 1.3 GHz give the active length of the paper (1.038 m)", L.ACTIVE, 1.038, rel=5e-4)
check("TARLA: 4 cavities in 2 cryomodules, at most 10 MV/m, 1300 MHz, gun 250 keV (IPAC2019, tarla-fel.org)",
      L.TARLA["cavities"][0] == 4 and L.TARLA["cryomodules"][0] == 2 and L.TARLA["gradient"][0] == 10 and L.TARLA["frequency_mhz"][0] == 1300
      and L.TARLA["gun_kev"][0] == 250)
check("TARLA: where the website and IPAC2019 differ (bunch charge, current, repetition) both values are kept",
      L.TARLA["bunch_pc"][0] == (77.0, 120.0) and L.TARLA["current_ma"][0] == (1.0, 1.5) and "IPAC2019" in L.TARLA["rep_khz"][1])
near("4 TESLA cavities at 10 MV/m give 41.5 MeV, so 15-40 MeV is in reach (published maximum 40)", L.gain_relativistic(4, 10, 0), 41.51, rel=1e-3)

# ---------------------------------------------------------------- tracking through a cavity
phis = np.radians(np.linspace(-170, 170, 35))
w, _t = L.through_cavity(np.full(phis.size, 2e5), np.zeros(phis.size), 10.0, phis)
err = np.max(np.abs((w - 2e5) - 10 * L.ACTIVE * np.cos(phis)))
check(f"β → 1 (200 GeV): the tracked gain is E·L·cos φ at every phase (largest difference {err:.2e} MeV)", err < 2e-4, err)

# a weak field: the speed hardly changes, so the gain is the transit-time integral at that speed (quad, not the tracker)
for w0 in (0.25, 1.0, 5.0):
    b = float(L.beta_of(w0))
    k, om = math.pi / L.CELL, 2 * math.pi * L.F_RF
    e_small = 1e-5
    worst = 0.0
    for phi in np.radians([-120, -60, -20, 0, 30, 90]):
        want = quad(lambda z: 2 * e_small * math.sin(k * z) * math.sin(om * z / (b * L.C) + phi), 0, L.ACTIVE, limit=400)[0]
        got = float(L.through_cavity([w0], [0.0], e_small, phi)[0][0]) - w0
        worst = max(worst, abs(got - want) / (2 * e_small * L.ACTIVE))
    check(f"weak field at {w0:g} MeV (β = {b:.4f}): the gain is the transit-time integral by quad at six phases (largest difference {worst:.1e} of E₀L)",
          worst < 2e-5, worst)

for w0 in (0.25, 1.0):
    a = L.through_cavity(np.full(phis.size, w0), np.zeros(phis.size), 10.0, phis, 40, lowest=True)
    b2 = L.through_cavity(np.full(phis.size, w0), np.zeros(phis.size), 10.0, phis, 320, lowest=True)
    keep = (a[2] >= L.STOPPED) & (b2[2] >= L.STOPPED)
    check(f"{w0:g} MeV, 10 MV/m: 40 steps per cell agree with 320 within 1 keV wherever no electron stops", keep.sum() > 10 and np.max(np.abs(a[0] - b2[0])[keep]) < 1e-3
          and np.array_equal(a[2] >= L.STOPPED, b2[2] >= L.STOPPED), np.max(np.abs(a[0] - b2[0])[keep]))

for w0 in (0.25, 5.0, 100.0):
    p, g = L.crest_phase(w0, 10.0)
    fine = np.radians(np.linspace(math.degrees(p) - 3, math.degrees(p) + 3, 601))
    gains = L.through_cavity(np.full(fine.size, w0), np.zeros(fine.size), 10.0, fine)[0]
    near(f"crest at {w0:g} MeV against a scan in steps of 0.01°", math.degrees(p), math.degrees(float(fine[int(np.argmax(gains))])), abs_=0.012)
check("the crest moves back for slow electrons (−36.3° at 250 keV, −10.6° at 1 MeV, under 0.2° at 100 MeV)",
      abs(math.degrees(L.crest_phase(0.25, 10)[0]) + 36.3) < 0.05 and abs(math.degrees(L.crest_phase(1.0, 10)[0]) + 10.6) < 0.05
      and abs(math.degrees(L.crest_phase(100, 10)[0])) < 0.2)

# the shape of the π-mode field: zero at the irises, largest at the cell centres, opposite signs in neighbouring cells
irises = np.arange(L.CELLS + 1) * L.CELL
centres = (np.arange(L.CELLS) + 0.5) * L.CELL
t_peak = 0.25 / L.F_RF                                         # ωt = π/2 at phase 0
check("π mode: the field is zero at all ten irises", np.max(np.abs(L.field(irises, t_peak, 20.0, 0.0))) < 1e-9 * 20)
at_c = L.field(centres, t_peak, 20.0, 0.0)
check("π mode: the field is E₀ at the cell centres, with the sign changing from cell to cell", np.allclose(np.abs(at_c), 20.0) and np.all(at_c[:-1] * at_c[1:] < 0), at_c)
zz = np.linspace(0, L.ACTIVE, 9001)
check("π mode: nowhere in a cell is the field larger than at its centre", np.max(np.abs(L.field(zz, t_peak, 20.0, 0.0))) <= 20.0 + 1e-9)
g250 = L.crest_phase(0.25, 10.0)[1] - 0.25
check(f"a 250 keV electron gains at most {g250:.4f} MeV in a cavity, less than one at the speed of light ({10 * L.ACTIVE:.4f})", g250 < 10 * L.ACTIVE, g250)

# an independent integration: scipy solve_ivp with the field written out here, in t as the variable (the tracker steps in z)
from scipy.integrate import solve_ivp  # noqa: E402


def ivp_gain(w0, e_acc, phi):
    k, om = math.pi / L.CELL, 2 * math.pi * L.F_RF

    def rhs(t, y):                                             # y = (z, W); dz/dt = βc, dW/dt = βc·E_z
        z, wk = y
        g = 1 + wk / L.ME
        v = L.C * math.sqrt(max(1 - 1 / (g * g), 0.0))
        return [v, v * 2 * e_acc * math.sin(k * z) * math.sin(om * t + phi)]
    leave = lambda t, y: y[0] - L.ACTIVE  # noqa: E731
    leave.terminal = True
    sol = solve_ivp(rhs, (0, 1e-7), [0.0, w0], events=leave, rtol=1e-10, atol=[1e-12, 1e-10], max_step=2e-12)
    return float(sol.y_events[0][0][1]) - w0


for w0 in (0.25, 1.0):
    worst = 0.0
    for phi_deg in (-60.0, -30.0, 0.0, 20.0):
        phi = math.radians(phi_deg)
        got = float(L.through_cavity([w0], [0.0], 10.0, phi)[0][0]) - w0
        worst = max(worst, abs(got - ivp_gain(w0, 10.0, phi)))
    check(f"{w0:g} MeV, 10 MV/m: the tracker agrees with solve_ivp (in t) at four phases within 0.5 keV (largest {1000 * worst:.3f} keV)", worst < 5e-4, worst)

# ---------------------------------------------------------------- a bunch through the linac
for ph in (0.0, -20.0, -40.0):
    r = L.linac(30.0, 4, 10.0, ph, 2.0, 5.0, n=6000, seed=3)
    m, s = L.spread_relativistic(4, 10.0, ph, 2.0, 5.0)
    near(f"30 MeV, 4 cavities, phase {ph:g}°: the mean gain is the cosine moment N·E·L·cos φ·e^(−σφ²/2)", r["w_mean"] - 30.0, m, abs_=4 * s / math.sqrt(6000) + 2e-3)
    near(f"30 MeV, phase {ph:g}°: the energy spread from the cosine moments", r["w_rms"], s, rel=0.06)
r = L.linac(30.0, 4, 10.0, 0.0, 2.0, 5.0, n=3000, seed=3)
near("30 MeV: the bunch length stays (the electrons all move at nearly c)", r["t_rms"], float(np.std(r["start"][0])), rel=0.002)
slow = L.linac(0.25, 4, 10.0, -40.0, 2.0, 1.0, n=2000, seed=3)
check(f"250 keV, 40° ahead of the crest, σE 1 keV: the bunch gets much shorter (velocity bunching, {1e12 * np.std(slow['start'][0]):.2f} → {1e12 * slow['t_rms']:.2f} ps)",
      slow["t_rms"] < 0.25 * np.std(slow["start"][0]), slow["t_rms"])
hot = L.linac(0.25, 4, 10.0, -40.0, 2.0, 10.0, n=2000, seed=3)
check(f"the same with σE 10 keV (4 % at 250 keV): the speed spread undoes it ({1e12 * hot['t_rms']:.2f} ps)", hot["t_rms"] > 3 * slow["t_rms"], hot["t_rms"])
late = L.linac(0.25, 1, 10.0, -70.0, 3.0, 10.0, n=2000, seed=3)
check(f"250 keV, a phase where the field first brakes: electrons that stop are counted and left out ({late['lost']})",
      0 < late["lost"] < 2000 and not late["ref_lost"] and len(late["end"][1]) == 2000 - late["lost"], late["lost"])
check("the reference electron itself stopped: said so (the page refuses it)", L.linac(0.25, 1, 10.0, -75.0, 3.0, 10.0, n=500, seed=3)["ref_lost"])
try:
    L.linac(0.25, 1, 10.0, 120.0, 0.5, 0.0, n=20, seed=1)
    all_stop = False
except ValueError:
    all_stop = True
check("every electron stopped: a ValueError (the page turns it into a sentence)", all_stop)

# ---------------------------------------------------------------- chicane
for th in (1.0, 5.0, 12.0):
    a = math.radians(th)
    lb, d1, d2 = 0.2, 1.0, 0.5
    dl = 4 * lb * (math.sin(a) - a * math.cos(a)) / math.sin(a) ** 2 + 2 * d1 * math.sin(a) / math.cos(a) ** 2
    near(f"chicane {th:g}°: R56 against the closed derivative tan θ · dL/dθ", L.chicane_r56(th, lb, d1, d2)[0], math.tan(a) * dl, rel=1e-6)
r56, t566 = L.chicane_r56(2.0, 0.2, 1.0, 0.5)
near("chicane 2°: T566/R56 is −3/2 at small angles", t566 / r56, -1.5, rel=0.01)
near("chicane 1°: the small-angle formula 2θ²(d1 + 2Lb/3)", L.r56_small_angle(1.0, 0.2, 1.0), L.chicane_r56(1.0, 0.2, 1.0, 0.5)[0], rel=2e-3)
c = L.compress(30, 20.8, -10, 2.0, 1.0, 77, 4.0, 0.2, 1.0, 0.5, n=40000, seed=2)
near("compression with a small R56: the exact tracking gives the linear formula", c["sigma1"], c["sigma_linear"], rel=0.01)
near("the peak current of the Gaussian bunch before the chicane is Q/(√(2π)σt) (histogram)", c["i0"], 77e-12 / (math.sqrt(2 * math.pi) * 2e-12), rel=0.06)
check("the chirp of a phase ahead of the crest is negative (the tail has more energy)", c["h"] < 0 and L.compress(30, 20.8, 10, 2, 1, 77, 4, 0.2, 1, 0.5, n=500)["h"] > 0)
best = None
for th in np.linspace(14, 26, 49):
    cc = L.compress(30, 20.8, -10, 2.0, 1.0, 77, float(th), 0.2, 1.0, 0.5, n=8000, seed=2)
    if best is None or cc["sigma1"] < best[1]:
        best = (cc["r56"], cc["sigma1"], cc["full"])
near("the shortest bunch comes where R56 = −1/h (full compression)", best[0], best[2], rel=0.05)

# ---------------------------------------------------------------- infrared FEL
near("U90 at 15 MeV, K = 3.048: λ = λu(1 + K²/2)/(2γ²)", 1e6 * float(L.fel_wavelength(15, 90, 3.048)), 90e-3 * (1 + 3.048 ** 2 / 2) / (2 * (1 + 15 / L.ME) ** 2) * 1e6, rel=1e-12)
lo = 1e6 * float(L.fel_wavelength(40, 25, 0.061))
hi = 1e6 * float(L.fel_wavelength(15, 90, 3.048))
check(f"U25 and U90 over 15–40 MeV reach {lo:.2g}–{hi:.3g} µm; the paper's design range is 2.5–250 µm (within 25 %, K read as the peak value)",
      abs(lo / 2.5 - 1) < 0.25 and abs(hi / 250 - 1) < 0.25, (lo, hi))
check("the TARLA FEL range 5–350 µm (website) lies inside or near what U25 and U90 reach at 15–40 MeV", lo < 5 and hi > 0.75 * 350)
near("K = 0.934·B[T]·λu[cm]: 1 T and 10 cm", L.k_of_field(1.0, 100), 9.337, rel=1e-3)
x = np.linspace(-2, 2, 40001) / 40
y = L.spectrum(x, 40)
half = x[y >= 0.5]
near("the line of one electron has a full width 0.886/N", half.max() - half.min(), 0.8859 / 40, rel=0.003)

# ---------------------------------------------------------------- commands
for text, want in (("linak başlat", [("page", "linac"), ("run", None)]), ("chicane start", [("kind", "chicane"), ("run", None)]), ("şikan", [("kind", "chicane")]),
                   ("kızılötesi FEL 25 MeV", [("kind", "irfel"), ("energy", 25.0)]), ("RF kovukları 5 MeV", [("kind", "rf"), ("energy", 5.0)]),
                   ("linear accelerator", [("page", "linac")]), ("FEL start", [("kind", "fel"), ("run", None)]), ("hızlandırıcı başlat", [("page", "ring"), ("run", None)])):
    got = parse(text)
    check(f"command {text!r} -> {want}", got == want, got)

# ---------------------------------------------------------------- research mode
from lab_common import research as R  # noqa: E402
from particle_lab.studies import FIELDS_CHICANE, FIELDS_RF, STUDIES  # noqa: E402

st = STUDIES[("linac", "rf")]
spec = {"lab": "particle", "page": "linac", "experiment": "rf", "fields": {"w_inj": "30", "count": "800"}, "sweep": {"field": "phase", "start": -40, "stop": 0, "step": 20},
        "repeats": 1, "seed": 1}
rows = R.run(spec, st, FIELDS_RF)
summ = R.combine(rows, st)
dev = max(abs(r["w"] - st.exact({"w_inj": "30", "phase": str(r["x"])}, "w")) for r in summ)
check(f"research: a phase sweep at 30 MeV follows the β = 1 formula within 2 keV ({dev * 1000:.2f} keV)", dev < 2e-3, dev)
lines, charts = st.analyse(spec, summ, "tr")
check("research: the analysis names the largest difference and the smallest spread, and draws the chart", len(lines) == 3 and charts and charts[0][1].startswith("<svg"), lines)
bad = R.run({**spec, "fields": {"w_inj": "0.25", "count": "50", "n_cav": "1"}, "sweep": {"field": "phase", "start": 120, "stop": 120, "step": 1}}, st, FIELDS_RF)
check("research: a point where the reference electron stops is left empty, not an error", math.isnan(bad[0]["w"]))
st2 = STUDIES[("linac", "chicane")]
spec2 = {"lab": "particle", "page": "linac", "experiment": "chicane", "fields": {"spread_kev": "1"}, "sweep": {"field": "theta", "start": 2, "stop": 6, "step": 2}, "repeats": 1, "seed": 1}
rows2 = R.combine(R.run(spec2, st2, FIELDS_CHICANE), st2)
dev2 = max(abs(r["sigma"] - st2.exact({"spread_kev": "1", "theta": str(r["x"])}, "sigma")) / r["sigma"] for r in rows2)
check(f"research: chicane sweep at small R56 agrees with the linear formula within 1 % ({100 * dev2:.2f} %)", dev2 < 0.01, dev2)
tmp = Path(tempfile.mkdtemp())
R.write(tmp / "rf", spec, rows, st, "en", {"program": "Physics Campus", "version": "test", "lab": "Particle Lab", "page": "Linac", "experiment": "RF", "sweep_label": "phase", "series_label": ""})
check("research: the study writes its folder (input, results, summary, methods)", all((tmp / "rf" / f).exists() for f in ("methods.md", "results.csv", "summary.csv")),
      sorted(p.name for p in (tmp / "rf").glob("*")))

# ---------------------------------------------------------------- guided experiment and catalogue
from particle_lab.guided import GUIDED  # noqa: E402

g = next((x for x in GUIDED if x.key == "linac"), None)
check("guided experiment: the linac has one, with three levels", g is not None and g.page == "linac" and all(g.deeper) and all(g.research))
for what, got, want, tol in g.check():
    near(f"guided: {what}", got, want, rel=tol)
ans = g.answers({**g.fields, **g.variant(np.random.default_rng(4))})
check("guided: every student's answers are numbers", all(math.isfinite(v) for _l, v, _u in ans), ans)

from particle_lab import catalog as CAT  # noqa: E402
from particle_lab.texts import text as ptext  # noqa: E402

es = {e.key: e for e in CAT.entries(lambda k: ptext("tr", k), "tr")}
check("catalogue: TARLA, the TESLA cavity, U25 and U90, each with its source and a use in the linac tab",
      all(k in es and es[k].source and es[k].use and es[k].use[0] == "linac" for k in ("acc:tarla", "acc:tesla", "acc:u25", "acc:u90")))

# ---------------------------------------------------------------- the window
try:
    import tkinter as tk
    tk.Tk().destroy()
    window = True
except Exception as exc:
    window = False
    print(f"SKIP window ({exc})")

if window:
    from lab_common.settings import write_settings
    from particle_lab.gui import App
    for mode, lang in (("light", "tr"), ("dark", "en")):
        write_settings(theme=mode, language=lang)
        os.environ["PHYSICS_CAMPUS_LANG"] = lang
        root = tk.Tk()
        root.tk.call("tk", "scaling", 1.6667)
        errors = []
        root.report_callback_exception = lambda *e: errors.append(repr(e[1]))
        app = App(root)
        app.set_language(lang)
        root.geometry("1320x774+0+0")

        def pump(s=0.2):
            end = time.time() + s
            while time.time() < end:
                root.update()
                time.sleep(0.01)
        app.show_page("linac")
        pump(0.8)
        pg = app.page
        check(f"{lang}: the linac tab opens in the Accelerators group", pg.key == "linac" and any("linac" in tabs for _g, tabs in app.GROUPS))
        for kind in pg.kinds:
            pg.set_kind(kind)
            pump(0.3)
            app.start()
            pump(1.5)
            head, rows_, note = pg.table()
            check(f"{lang}/{kind}: runs, lists results and gives a table", pg.ready and app.failed is None and not errors and len(pg.info_lines) >= 4
                  and rows_ and len(rows_[0]) == len(head) and note, (app.failed, errors, pg.info_lines))
            check(f"{lang}/{kind}: says what is calculated and what is a picture", pg.info_lines[0].startswith(("Hesap:", "Calculation:"))
                  and ("Gösterim:" in pg.info_lines[0] or "Picture:" in pg.info_lines[0]), pg.info_lines[0])
            check(f"{lang}/{kind}: the three graphs are drawn", all(p.spec for p in app.plots))
            check(f"{lang}/{kind} at 125 %: every line of the results is in sight", app.info_box.yview()[1] >= 0.999, app.info_box.yview())
            from tkinter import font as tkfont
            ls_ = tkfont.Font(font=app.info_box.cget("font")).metrics("linespace")
            need_ = int(app.info_box.count("1.0", "end", "displaylines")[0])
            room_ = app.info_box.winfo_height() // ls_
            check(f"{lang}/{kind} at 125 %: two lines to spare in the results box, for taller fonts such as Segoe UI ({need_} of {room_})",
                  need_ + 2 <= room_, (need_, room_))
            unnamed = [i for i, pl_ in enumerate(app.plots) for s_ in (pl_.spec["series"] if pl_.spec else []) if s_[0] == "points" and not s_[4]]
            check(f"{lang}/{kind}: every set of points has a name", not unnamed, unnamed)
            check(f"{lang}/{kind}: the picture's caption is short", app.view.caption and max(len(c_) for c_ in app.view.caption) <= 60, app.view.caption)
            for q in (0.0, 0.5, 0.999):
                pg.seek(q)
            check(f"{lang}/{kind}: the slider moves through the run without an error", not errors and app.failed is None, errors)
        pg.set_kind("rf")
        pump(0.3)
        pg.put("phase", "85")
        pg.put("w_inj", "0.25")
        pg.put("n_cav", "1")
        app.start()
        pump(0.8)
        check(f"{lang}: a phase where the reference electron stops gives a sentence, not an error", not errors and app.failed is None, (errors, app.failed))
        pg.tarla()
        pump(0.8)
        check(f"{lang}: the TARLA button writes the published values back", pg.get("w_inj") == "0.25" and pg.get("n_cav") == "4" and pg.get("e_acc") == "10" and pg.ready)
        pg.set_kind("irfel")
        pump(0.3)
        pg.put("und", "U25")
        pg.undulator_chosen()
        pump(0.3)
        check(f"{lang}: choosing U25 writes its period and number of periods and keeps K in its range", pg.get("period") == "25" and pg.get("periods") == "60"
              and 0.061 <= float(pg.get("k")) <= 0.653, (pg.get("period"), pg.get("k")))
        app.command("linak 5 MeV" if lang == "tr" else "linac 5 MeV")
        pump(0.5)
        check(f"{lang}: a command sets the energy of the experiment", pg.key == "linac" and pg.get("w_mev") == "5", pg.get("w_mev"))
        w = app.open_research()
        pump(0.3)
        check(f"{lang}: research mode offers the experiment of the tab", w.study is not None)
        w.close()
        app.close()
        try:
            root.destroy()
        except Exception:
            pass

failed = [n for n, ok in results if not ok]
print(f"\n{len(results) - len(failed)}/{len(results)} checks passed")
sys.exit(1 if failed else 0)
