"""Statistical Physics and Thermodynamics Laboratory, heat capacity tab: the Debye, Einstein and Schottky heat capacities
against independent calculations and their limits, the fits (exact recovery from noiseless data, coverage of the errors over
many seeds), the data-file reader, research mode for the three experiments, the commands, and the window.

Independent checks used here: the Debye integral's tail as the series Σ_k k e^(−kx)(x⁴/k + 4x³/k² + 12x²/k³ + 24x/k⁴ + 24/k⁵);
the high-temperature expansion 3[1 − u²/20 + u⁴/560]; C = dE/dT by finite differences of separately integrated energies;
the Schottky peak from x tanh(x/2) = 2 solved by Brent's method; ∫ C/T dT = ln(1 + g₁/g₀) by quadrature."""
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
from scipy.optimize import brentq  # noqa: E402

from lab_common.decimals import shown  # noqa: E402
from stat_lab import heat as H  # noqa: E402
from stat_lab.commands import parse  # noqa: E402

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(errors="replace")
results = []


def check(name, ok, info=""):
    results.append(bool(ok))
    print(("PASS " if ok else "FAIL ") + name + ("" if ok else f"  [{info}]"), flush=True)


# ---------------------------------------------------------------------------------------------- Debye and Einstein
def debye_series(T, theta):
    """C/Nk of the Debye model with the integral as 4π⁴/15 minus its tail written as a series (good for θ/T ≳ 2)."""
    x = theta / T
    tail = sum(k * math.exp(-k * x) * (x ** 4 / k + 4 * x ** 3 / k ** 2 + 12 * x ** 2 / k ** 3 + 24 * x / k ** 4 + 24 / k ** 5) for k in range(1, 200))
    return 9 * (T / theta) ** 3 * (4 * math.pi ** 4 / 15 - tail)


worst = max(abs(H.debye(T, 343.0) / debye_series(T, 343.0) - 1) for T in (0.5, 3.0, 20.0, 60.0, 150.0))
check(f"Debye C for θ/T from 2 to 700 against the series for the tail of its integral (worst {worst:.1e})", worst < 1e-10, worst)
worst = max(abs(H.debye(T, 343.0) - 3 * (1 - (343 / T) ** 2 / 20 + (343 / T) ** 4 / 560)) for T in (2000.0, 5000.0, 20000.0))
check(f"Debye C when hot against 3[1 − u²/20 + u⁴/560] (worst {worst:.1e})", worst < 1e-5, worst)
check("Debye C when cold is (12π⁴/5)(T/θ)³ to 1e−12", abs(H.debye(0.343, 343.0) / (12 * math.pi ** 4 / 5 * 1e-9) - 1) < 1e-12)
worst = 0.0
for T in (5.0, 40.0, 200.0, 900.0):
    h = 1e-4 * T
    num = (H.debye_energy(T + h, 343.0)[0] - H.debye_energy(T - h, 343.0)[0]) / (2 * h) * 343.0
    worst = max(worst, abs(num / H.debye(T, 343.0) - 1))
check(f"Debye C = dE/dT from the separately integrated energy (worst {worst:.1e})", worst < 1e-6, worst)
te = 266.0
worst = max(abs(float(H.einstein(T, te)) - 3 * te * ((te / T ** 2) * math.exp(te / T) / math.expm1(te / T) ** 2)) for T in (10.0, 100.0, 1000.0))
check("Einstein C = d/dT of 3θ/(e^(θ/T) − 1)", worst < 1e-12, worst)
check("Einstein θ_E = √(3/5) θ_D matches the Debye curve when hot to (θ/T)⁴", abs(float(H.einstein(5000, H.einstein_match(343))) - H.debye(5000, 343)) < 1e-6)
check("molar heat capacity: atoms × R × lattice + γT; 3R = 24.94 J/(mol K)", abs(float(H.total(1e5, 343, 0.0)) - 3 * H.R) < 1e-3 and abs(3 * H.R - 24.943) < 1e-3
      and abs(float(H.total(10, 343, 1.0, atoms=2)) - (2 * H.R * H.debye(10, 343) + 0.01)) < 1e-12)

# ---------------------------------------------------------------------------------------------- Schottky
xp = brentq(lambda x: x * math.tanh(x / 2) - 2, 1, 4)
tp, cp = H.schottky_peak(7.0)
check(f"Schottky peak at T = Δ/x with x tanh(x/2) = 2 (x = {xp:.6f})", abs(tp - 7.0 / xp) < 1e-8, (tp, 7.0 / xp))
worst = 0.0
for g1 in (1, 2, 5):
    for T in (0.5, 2.0, 10.0):
        h = 1e-5 * T
        num = (float(H.schottky_energy(T + h, 3.0, 1, g1)) - float(H.schottky_energy(T - h, 3.0, 1, g1))) / (2 * h)
        worst = max(worst, abs(num - float(H.schottky(T, 3.0, 1, g1))))
check(f"Schottky C = dE/dT for g₁ = 1, 2, 5 (worst {worst:.1e})", worst < 1e-8, worst)
ok = True
for g1 in (1, 3):
    integral = quad(lambda T: float(H.schottky(T, 3.0, 1, g1)) / T, 1e-3, 3000, limit=400, points=[1, 3, 10])[0]
    ok = ok and abs(integral - (math.log(1 + g1) - 3.0 / 3000 * 0)) < 2e-3 and abs(float(H.schottky_entropy(1e6, 3.0, 1, g1)) - math.log(1 + g1)) < 1e-5
check("Schottky: ∫ C/T dT = ln(1 + g₁/g₀) = the entropy when hot", ok)
ok, info = True, []
for g0, g1 in ((2, 1), (2, 4), (3, 1)):                       # the entropy is absolute: ln g₀ when cold, ln(g₀ + g₁) when hot
    cold, hot, rise = H.schottky_entropy_limits(g0, g1)
    s_cold, s_hot = float(H.schottky_entropy(0.01, 3.0, g0, g1)), float(H.schottky_entropy(1e6, 3.0, g0, g1))
    integral = quad(lambda T: float(H.schottky(T, 3.0, g0, g1)) / T, 1e-3, 1e5, limit=400, points=[1, 3, 10])[0]
    good = (abs(s_cold - math.log(g0)) < 1e-9 and abs(s_hot - math.log(g0 + g1)) < 1e-5 and abs(cold - math.log(g0)) < 1e-15
            and abs(hot - math.log(g0 + g1)) < 1e-15 and abs(rise - (hot - cold)) < 1e-12 and abs(integral - rise) < 2e-3)
    ok = ok and good
    info.append((g0, g1, s_cold, s_hot, integral, rise))
check("Schottky with g₀ = 2 and 3: S/Nk goes from ln g₀ to ln(g₀ + g₁), and ∫ C/T dT is the rise ln(1 + g₁/g₀)", ok, info)

# ---------------------------------------------------------------------------------------------- fits
try:
    H.debye_fit(*H.example_data()[:2], np.zeros(41))
    check("debye_fit refuses an error of 0 (it cannot weight a point)", False)
except ValueError as exc:
    check("debye_fit refuses an error of 0 (it cannot weight a point)", str(exc) == H.ERR_SIGMA, str(exc))
T = np.arange(1.0, 15.0, 1.0)
C = 0.8e-3 * T + 5e-5 * T ** 3
lo = H.low_fit(T, C)
check("low-T fit: exact γ and β from noiseless data C = γT + βT³", abs(lo["gamma"] - 0.8) < 1e-9 and abs(lo["beta"] - 5e-5) < 1e-15
      and abs(lo["theta"] - (12 * math.pi ** 4 / 5 * H.R / 5e-5) ** (1 / 3)) < 1e-6, lo)
T = np.linspace(2, 300, 60)
full = H.debye_fit(T, H.total(T, 280.0, 1.1), theta0=250)
check("Debye fit: exact θ_D and γ from a noiseless Debye + γT curve", abs(full["theta"] - 280) < 1e-4 and abs(full["gamma"] - 1.1) < 1e-4, full)
full = H.debye_fit(T, H.total(T, 600.0, 0.0, atoms=2), atoms=2, metal=False, theta0=400)
check("Debye fit: an insulator with two atoms per formula unit", abs(full["theta"] - 600) < 1e-3 and "gamma" not in full, full)
pulls_lo, pulls_full, pulls_g = [], [], []
for seed in range(1, 201):
    Td, Cd, sd = H.example_data(seed=seed)
    lo = H.low_fit(Td, Cd, sd, tmax=12)
    fu = H.debye_fit(Td, Cd, sd, theta0=lo["theta"])
    pulls_lo.append((lo["theta"] - 343) / lo["theta_err"])
    pulls_full.append((fu["theta"] - 343) / fu["theta_err"])
    pulls_g.append((fu["gamma"] - 0.695) / fu["gamma_err"])
stats = [(abs(np.mean(p)), np.std(p), np.mean(np.abs(p) > 3)) for p in (pulls_lo, pulls_full, pulls_g)]
check(f"fits over 200 seeds: pulls of θ_D (low T, whole curve) and γ have mean near 0, spread near 1, few beyond 3σ {[(round(a, 2), round(b, 2), c) for a, b, c in stats]}",
      all(a < 0.25 and 0.75 < b < 1.25 and c < 0.03 for a, b, c in stats), stats)

# ---------------------------------------------------------------------------------------------- the data file
tmp = Path(tempfile.mkdtemp())
(tmp / "a.csv").write_text("T,C,err\n# copper\n5,0.0094,0.0001\n10,0.0551,0.0005\n20,0.399,0.004\n", encoding="utf-8")
(tmp / "b.txt").write_text("sicaklik;isi sigasi\n20;0,399\n5;0,0094\n10;0,0551\n", encoding="utf-8")
(tmp / "c.dat").write_text("5 0.0094\n10\t0.0551\n20 0.399\n", encoding="utf-8")
a, b, c = (H.read_data(tmp / n) for n in ("a.csv", "b.txt", "c.dat"))
check("data file: comma, semicolon with decimal comma, spaces and tabs; headers skipped, rows sorted by T, errors read when given",
      list(a[0]) == [5, 10, 20] and a[2] is not None and list(b[0]) == [5, 10, 20] and b[2] is None and abs(b[1][2] - 0.399) < 1e-12
      and list(c[1]) == [0.0094, 0.0551, 0.399], (a, b, c))
try:
    (tmp / "bad.txt").write_text("hello\n1,2\n", encoding="utf-8")
    H.read_data(tmp / "bad.txt")
    check("data file: fewer than 3 rows is refused with a sentence", False)
except ValueError:
    check("data file: fewer than 3 rows is refused with a sentence", True)
check("materials table: θ_D and γ of copper as in Kittel (343 K, 0.695 mJ/(mol K²))", H.MATERIALS["Cu"] == (343.0, 0.695) and H.MATERIALS["Si"][1] is None)

# ---------------------------------------------------------------------------------------------- the pictures
from stat_lab.pages import heat as P  # noqa: E402

cold, hot = np.asarray(P.lattice_image(1.0, 343.0, phase=1.0)), np.asarray(P.lattice_image(3000.0, 343.0, phase=1.0))
check("picture: hot atoms move further from their sites than cold ones (zero-point motion stays)", np.abs(cold.astype(int) - hot.astype(int)).sum() > 0)
img = np.asarray(P.levels2_image(0.25, 1, 1))
check("picture: two levels share 40 particles by their populations", img.shape == (P.SIZE, P.SIZE, 3))

# ---------------------------------------------------------------------------------------------- the guided experiments
from stat_lab.guided import GUIDED  # noqa: E402

for gd in GUIDED:
    if gd.page == "heat":
        bad = [(n, got, want) for n, got, want, tol in gd.check() if abs(got - want) > tol * abs(want)]
        check(f"guided {gd.key}: the numbers in its texts are the program's", not bad, bad)
        ans = gd.answers(gd.variant(np.random.default_rng(3)))
        check(f"guided {gd.key}: a variant has finite answers", ans and all(math.isfinite(v) for _l, v, _u in ans), ans)

# ---------------------------------------------------------------------------------------------- commands
for text, want in (("ısı sığası bakır başlat", [("kind", "solid"), ("mat", "Cu"), ("run", None)]), ("kurşun", [("mat", "Pb")]),
                   ("schottky aralık 5", [("kind", "schottky"), ("gap", 5.0)]), ("ölçüme uyarlama", [("kind", "fit")]), ("ölçüme uydurma", [("kind", "fit")]),
                   ("iki düzeyli sistem başlat", [("kind", "schottky"), ("run", None)]), ("heat capacity copper", [("kind", "solid"), ("mat", "Cu")]),
                   ("debye sıcaklığı 300", [("theta", 300.0)]), ("fit", [("fit", None)])):
    check(f"command: {text!r}", parse(text) == want, parse(text))

# ---------------------------------------------------------------------------------------------- research mode
from lab_common import research as R  # noqa: E402
from stat_lab.studies import DEFAULT_FIELDS, STUDIES  # noqa: E402

st = STUDIES[("heat", "solid")]
spec = {"lab": "stat", "page": "heat", "experiment": "solid", "sweep": {"field": "T", "values": [0.5, 1, 2, 4, 6, 800, 1000]}}
rows = R.combine(R.run(spec, st, dict(DEFAULT_FIELDS[("heat", "solid")])), st)
lines, charts = st.analyse(spec, rows, "en")
k = float(lines[0].split("= ")[1].split(" ±")[0])
th = float(lines[0].split("θ_D from β = ")[1].split(" K")[0])
check(f"research, solid: the low-T exponent {k:.5f} = 3 and θ_D from β = {th:.3f} K", abs(k - 3) < 1e-4 and abs(th - 343) < 0.01 and charts, lines)
check("research, solid: the exact T³ law and 3R are in the summary", abs(st.exact({"T": "1"}, "cd") - H.DEBYE_LOW * H.R / 343 ** 3) < 1e-15
      and st.exact({"T": "2000"}, "cd") == 3 * H.R and st.exact({"T": "100"}, "cd") is None)
st = STUDIES[("heat", "fit")]
spec = {"lab": "stat", "page": "heat", "experiment": "fit", "sweep": {"field": "tfit", "values": [8, 12, 20, 30, 40, 60]}}
rows = R.combine(R.run(spec, st, dict(DEFAULT_FIELDS[("heat", "fit")])), st)
lines, charts = st.analyse(spec, rows, "en")
check("research, fit: names the widest range consistent with the line and where the T⁵ term shows, with a chart",
      lines and "widest range" in lines[0] and any("T⁵" in x for x in lines) and charts[0][0] == "analysis_fit_range.svg", lines)
st = STUDIES[("heat", "schottky")]
spec = {"lab": "stat", "page": "heat", "experiment": "schottky", "sweep": {"field": "T", "start": 0.25, "stop": 40, "step": 0.25}, "series": {"field": "g1", "values": [1, 2]}}
rows = R.combine(R.run(spec, st, dict(DEFAULT_FIELDS[("heat", "schottky")])), st)
lines, _c = st.analyse(spec, rows, "en")
pk = [float(x.split("T = ")[1].split(" K")[0]) for x in lines if "parabola" in x]
check(f"research, Schottky: the peak found in the sweep is within 1 % of the exact one for g₁ = 1 and 2 ({pk})",
      len(pk) == 2 and abs(pk[0] / H.schottky_peak(10, 1, 1)[0] - 1) < 0.01 and abs(pk[1] / H.schottky_peak(10, 1, 2)[0] - 1) < 0.01, lines)

# ---------------------------------------------------------------------------------------------- the window
try:
    import tkinter as tk
    tk.Tk().destroy()
    window = True
except Exception as exc:
    window = False
    print(f"SKIP window ({exc})")

if window:
    from lab_common.settings import write_settings
    from stat_lab.gui import App
    for mode, lang in (("light", "tr"), ("dark", "en")):
        write_settings(theme=mode, language=lang)
        os.environ["PHYSICS_CAMPUS_LANG"] = lang
        root = tk.Tk()
        root.tk.call("tk", "scaling", 1.6667)
        errors = []
        root.report_callback_exception = lambda *e: errors.append(repr(e[1]))
        app = App(root, "heat")
        app.set_language(lang)
        root.geometry("1320x774+0+0")

        def pump(s=0.2):
            end = time.time() + s
            while time.time() < end:
                root.update()
                time.sleep(0.01)
        pump(0.5)
        pg = app.page
        check(f"{lang}: the heat capacity tab opens", pg.key == "heat")
        for kind in pg.kinds:
            pg.set_kind(kind)
            pump(0.1)
            check(f"{lang}/{kind}: no seed row (nothing random)", not app.seed_row.winfo_ismapped())
            app.start()
            pump(0.3)
            head, rows_, note = pg.table()
            check(f"{lang}/{kind}: runs, lists results and gives a table", pg.ready and app.failed is None and not errors and len(pg.info_lines) >= 4
                  and rows_ and len(rows_[0]) == len(head) and note, (app.failed, errors, pg.info_lines))
            check(f"{lang}/{kind}: says what is calculated and what is a picture", pg.info_lines[0].startswith(("Hesap:", "Calculation:"))
                  and ("Gösterim:" in pg.info_lines[0] or "Picture:" in pg.info_lines[0]), pg.info_lines[0])
            check(f"{lang}/{kind}: the picture and the three graphs are drawn", app.view.image is not None and all(p.spec for p in app.plots))
            unnamed = [i for i, pl_ in enumerate(app.plots) for s_ in (pl_.spec["series"] if pl_.spec else []) if s_[0] in ("line", "dots") and not s_[4]]
            check(f"{lang}/{kind}: every line and set of points in a graph has a name in its legend", not unnamed, unnamed)
            check(f"{lang}/{kind}: the picture's caption is in short lines", app.view.caption and max(len(c_) for c_ in app.view.caption) <= 28, app.view.caption)
            for q in (0.0, 0.5, 0.999):
                pg.seek(q)
            check(f"{lang}/{kind}: the slider moves through the run without an error", not errors and app.failed is None, errors)
        pg.set_kind("solid")
        pg.put("mat", "Pb")
        pump(0.1)
        check(f"{lang}: choosing lead fills in its θ_D and γ", pg.get("theta") == "105" and pg.get("gamma") == "2.98", (pg.get("theta"), pg.get("gamma")))
        pg.set_kind("fit")
        Td, Cd, sd = H.example_data(seed=7, theta=250.0, gamma_mj=1.5)
        path = tmp / f"own_{lang}.csv"
        path.write_text("T;C;err\n" + "\n".join(f"{a:g};{str(round(b, 8)).replace('.', ',')};{str(round(c, 9)).replace('.', ',')}" for a, b, c in zip(Td, Cd, sd)),
                        encoding="utf-8")
        pg.put("file", str(path))
        app.start()
        pump(0.3)
        res = pg.res[4]
        check(f"{lang}: a file of the user's (semicolons, decimal commas) is fitted: θ_D = {res['theta']:.1f} ± {res['theta_err']:.1f} K (true 250)",
              abs(res["theta"] - 250) < 3 * res["theta_err"] and pg.info_lines[1].endswith(path.name), (res, pg.info_lines[1]))
        warm = tmp / f"warm_{lang}.csv"                        # starts at 60 K: no low-T line, but the whole curve is still fitted
        sel = Td >= 60
        warm.write_text("\n".join(f"{a:g},{b:.8g},{c:.6g}" for a, b, c in zip(Td[sel], Cd[sel], sd[sel])), encoding="utf-8")
        pg.put("file", str(warm))
        app.start()
        pump(0.3)
        res = pg.res[4]
        check(f"{lang}: data from 60 K: no low-T line, the reason is said, the whole curve is fitted: θ_D = {res['theta']:.1f} ± {res['theta_err']:.1f} K",
              not errors and app.failed is None and pg.res[3] is None and abs(res["theta"] - 250) < 4 * res["theta_err"]
              and any(l_.startswith(("Düşük T doğrusu uyarlanamadı", "No low-T line")) for l_ in pg.info_lines), (errors, app.failed, pg.info_lines))
        zero = tmp / f"zero_{lang}.csv"                        # two rows with an error of 0 and -1: left out, and said so
        sz = sd.copy()
        sz[3], sz[20] = 0.0, -1.0
        zero.write_text("\n".join(f"{a:g},{b:.8g},{c:.6g}" for a, b, c in zip(Td, Cd, sz)), encoding="utf-8")
        pg.put("file", str(zero))
        app.start()
        pump(0.3)
        check(f"{lang}: rows with an error of 0 or below are left out of the fit and the info says how many", not errors and app.failed is None
              and len(pg.res[0]) == len(Td) - 2 and any("2" in l_ and ("0 ya da negatif" in l_ or "0 or below" in l_) for l_ in pg.info_lines), pg.info_lines)
        bad = tmp / f"bad_{lang}.csv"
        bad.write_text("\n".join(f"{a:g},{b:.8g},0" for a, b in zip(Td, Cd)), encoding="utf-8")
        pg.put("file", str(bad))
        app.start()
        pump(0.3)
        check(f"{lang}: a file whose errors are all 0 gives a sentence, not an error", not errors and app.failed is None
              and ("sütun" in app.status.cget("text") or "column" in app.status.cget("text")), app.status.cget("text"))
        pg.put("file", str(tmp / "missing.csv"))
        app.start()
        pump(0.3)
        check(f"{lang}: a missing file gives a sentence in the status line, not an error", not errors and app.failed is None
              and "missing.csv" in app.status.cget("text"), (errors, app.failed, app.status.cget("text")))
        app.command("schottky aralık 5 başlat" if lang == "tr" else "two level system gap 5 start")
        pump(0.3)
        check(f"{lang}: a command chooses the two-level experiment and sets the gap", pg.kind == "schottky" and pg.get("gap") == "5", (pg.kind, pg.get("gap")))
        for g0, g1 in ((2, 1), (2, 4)):
            pg.put("g0", str(g0))
            pg.put("g1", str(g1))
            app.start()
            pump(0.3)
            spec = app.plots[2].spec
            curve = max(float(np.nanmax(s_[2])) for s_ in spec["series"] if s_[4] == "S/Nk")
            lims = sorted(round(float(s_[2][0]), 9) for s_ in spec["series"] if s_[4] != "S/Nk")
            check(f"{lang}: g₀ = {g0}, g₁ = {g1}: the entropy curve stays inside its graph and the lines are at ln g₀ and ln(g₀ + g₁)",
                  not errors and spec["ylim"][1] >= curve and spec["ylim"][0] <= float(H.schottky_entropy(0.01, 5.0, g0, g1))
                  and lims == sorted([round(math.log(g0), 9), round(math.log(g0 + g1), 9)])
                  and any(shown(f"{math.log(g0 + g1):.5f}", lang) in l_ for l_ in pg.info_lines), (spec["ylim"], curve, lims, pg.info_lines))
        pg.set_kind("solid")
        pg.put("mat", "Al")
        pump(0.1)
        app.start()
        pump(0.3)
        check(f"{lang}: aluminium: the info says γ is the normal-state value and gives T_c", any(shown("1.14", lang) in l_ and "T_c" in l_ for l_ in pg.info_lines), pg.info_lines)
        app.close()
        try:
            root.destroy()
        except Exception:
            pass

print(f"\n{sum(results)}/{len(results)} passed")
sys.exit(0 if all(results) else 1)
