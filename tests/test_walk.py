"""Statistical Physics and Thermodynamics Laboratory, random walk and diffusion tab: the exact results against independent
calculations, the walkers' Monte Carlo against them within its errors (and the errors themselves), the diffusion solver
against the exact solution and its order, research mode for the three experiments, the commands, and the window.

Independent checks used here: the probability to be at the origin in 3D summed term by term (not by the recurrence), the
renewal equation solved by the plain O(N²) sum (not by the series inverse), 1 − C(2m,m)/4^m for the 1D returns, Watson's
u(1) = 1.516386059151978 for the 3D sum, the binomial end distribution counted exactly for n = 10, and the solution of the
diffusion equation as a sine (absorbing) or cosine (reflecting) series instead of the method of images."""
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
from scipy.special import gammaln  # noqa: E402

from lab_common.decimals import shown  # noqa: E402
from stat_lab import walk as W  # noqa: E402
from stat_lab.commands import parse  # noqa: E402

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(errors="replace")
results = []


def check(name, ok, info=""):
    results.append(bool(ok))
    print(("PASS " if ok else "FAIL ") + name + ("" if ok else f"  [{info}]"), flush=True)


# ---------------------------------------------------------------------------------------------- exact results
p = W.binomial_end(np.arange(-12, 13), 10)
check("1D end distribution after 10 steps: sums to 1, odd sites empty, ⟨x²⟩ = 10, P(0) = C(10,5)/2^10",
      abs(p.sum() - 1) < 1e-12 and p[1::2].max() == 0 and abs((p * np.arange(-12, 13) ** 2).sum() - 10) < 1e-10
      and abs(p[12] - math.comb(10, 5) / 1024) < 1e-14, p)
direct = []
for m in range(81):
    k = np.arange(m + 1)
    t = 2 * (gammaln(m + 1) - gammaln(k + 1) - gammaln(m - k + 1)) + gammaln(2 * k + 1) - 2 * gammaln(k + 1)
    top = t.max()
    direct.append(math.exp(gammaln(2 * m + 1) - 2 * gammaln(m + 1) - m * math.log(36) + top) * np.exp(t - top).sum())
check("3D: the recurrence for u_2m agrees with the sum over the multinomials to 1e-12", np.max(np.abs(W.at_origin(80, 3) / np.array(direct) - 1)) < 1e-12)
small = [sum((math.comb(m, j) * math.comb(m - j, k)) ** 2 for j in range(m + 1) for k in range(m - j + 1)) * math.comb(2 * m, m) / 36 ** m for m in range(8)]
check("3D: u_2m for m < 8 against the multinomials counted in whole numbers", np.allclose(W.at_origin(7, 3), small, rtol=1e-13, atol=0), (W.at_origin(7, 3), small))
u3 = W.at_origin(400000, 3)
watson = float(u3.sum() + 2 * u3[-1] * 400000)          # tail Σ_{m>M} u ≈ c Σ m^(−3/2) ≈ 2 M u_M
check(f"3D: Σ u_2m with its tail = Watson's u(1) = 1.516386059 ({watson:.9f})", abs(watson - 1.516386059151978) < 1e-7, watson)
check("3D: Pólya's 0.340537 = 1 − 1/u(1)", abs(W.POLYA_3D - (1 - 1 / 1.516386059151978)) < 1e-12)


def renewal_plain(mx, d):
    u = W.at_origin(mx, d)
    f = np.zeros(mx + 1)
    for k in range(1, mx + 1):
        f[k] = u[k] - float(np.dot(f[1:k], u[k - 1:0:-1]))
    return f


for d in (1, 2, 3):
    check(f"{d}D: first-return probabilities by series inverse = the plain renewal sum (to 1e-15)", np.max(np.abs(W.first_return(1500, d) - renewal_plain(1500, d))) < 1e-15)
check("1D: returned within 2m steps = 1 − C(2m,m)/4^m (m = 10, 500)", abs(W.returned_by(20, 1)[0] - (1 - math.comb(20, 10) / 4 ** 10)) < 1e-14
      and abs(W.returned_by(1000, 1)[0] - (1 - math.comb(1000, 500) / 2 ** 1000)) < 1e-12)
check("2D: returned within 2 steps = 1/4, within 4 steps = 1/4 + 5/64 ... (counted)", abs(W.returned_by(2, 2)[0] - 0.25) < 1e-15
      and abs(W.returned_by(4, 2)[0] - (0.25 + (36 / 256 - 1 / 16))) < 1e-15)
F3 = W.returned_by([10 ** 3, 10 ** 5, 4 * 10 ** 5], 3)
check("3D: F(n) rises towards 0.340537 from below, the gap shrinking like n^(−1/2)", F3[0] < F3[1] < F3[2] < W.POLYA_3D
      and 1.6 < (W.POLYA_3D - F3[1]) / (W.POLYA_3D - F3[2]) < 2.4, F3)
check("kurtosis of one coordinate: 3 − 2/n in 1D, 3 for Gaussian steps, → 3 in 3D", abs(W.kurtosis_exact(100, 1) - 2.98) < 1e-12
      and float(W.kurtosis_exact(50, 2, "gauss")) == 3.0 and abs(W.kurtosis_exact(10 ** 6, 3) - 3) < 1e-5)
check("D = 1/(2d) on the lattice, 1/2 for unit Gaussian steps", [W.diffusion_constant(d) for d in (1, 2, 3)] == [0.5, 0.25, 1 / 6] and W.diffusion_constant(3, "gauss") == 0.5)

# ---------------------------------------------------------------------------------------------- walkers, within their errors
for d in (1, 2, 3):
    pm, pk = [], []
    for s in range(30):
        r = W.results(W.walk(d, 1500, 300, seed=500 + s, keep=1, samples=4))
        pm.append((r["msd"][0] - 300) / r["msd"][1])
        pk.append((r["kurt"][0] - float(W.kurtosis_exact(300, d))) / r["kurt"][1])
    for name, q in (("⟨r²⟩", pm), ("⟨x⁴⟩/⟨x²⟩²", pk)):
        q = np.array(q)
        check(f"{d}D walkers, {name} over 30 seeds: mean pull {q.mean():+.2f}, spread {q.std():.2f} (errors neither too small nor too large)",
              abs(q.mean()) < 0.6 and 0.6 < q.std() < 1.45, q)
r = W.results(W.walk(2, 4000, 400, kind="gauss", seed=3))
check(f"Gaussian steps: ⟨r²⟩ = d n = 800 within 4σ ({r['msd'][0]:.1f} ± {r['msd'][1]:.1f}), D = 1/2", abs(r["msd"][0] - 800) < 4 * r["msd"][1]
      and abs(r["D"][0] - 0.5) < 4 * r["D"][1])
w = W.walk(1, 50, 37, seed=9, samples=37)
check("walk: samples at every step when asked, paths start at the origin, the last sample is the end point",
      list(w["t"]) == list(range(38)) and np.all(w["paths"][0] == 0) and np.allclose(w["paths"][-1, :, :], w["end"][:w["paths"].shape[1]]))
check("walk: the same seed gives the same walkers", np.array_equal(W.walk(3, 100, 50, seed=4)["end"], W.walk(3, 100, 50, seed=4)["end"]))
try:
    W.walk(3, 10 ** 6, 10 ** 3)
    refused = False
except ValueError:
    refused = True
check("walk: too much work is refused before it starts", refused)
for d, n in ((1, 200), (2, 400), (3, 600)):
    f = W.returns(d, 20000, n, seed=11)
    F, x = float((f > 0).mean()), float(W.returned_by(n, d)[0])
    e = math.sqrt(x * (1 - x) / 20000)
    check(f"{d}D returns within {n} steps: Monte Carlo {F:.4f} against exact {x:.4f} within 4σ ({(F - x) / e:+.1f} σ)", abs(F - x) < 4 * e)
    first = f[f > 0]
    check(f"{d}D returns: every first return is at an even step, none after n", np.all(first % 2 == 0) and first.max() <= n)

# ---------------------------------------------------------------------------------------------- the diffusion equation


def series_solution(x, t, length, D, bc, start, x0, width):
    """Independent exact solution: the eigenfunctions of the interval (sines for absorbing, cosines for reflecting ends),
    with the initial condition projected numerically."""
    xs = np.linspace(0, length, 20001)
    u0 = W.exact_profile(xs, 0.0, length, D, bc, start, x0, width) if start == "step" else np.exp(-(xs - x0) ** 2 / (2 * width ** 2)) / math.sqrt(2 * math.pi * width ** 2)
    out = np.zeros_like(x, dtype=float)
    if bc == "reflecting":
        out += np.trapezoid(u0, xs) / length if hasattr(np, "trapezoid") else np.trapz(u0, xs) / length
    for k in range(1, 400):
        q = k * math.pi / length
        phi, phix = (np.sin(q * xs), np.sin(q * x)) if bc == "absorbing" else (np.cos(q * xs), np.cos(q * x))
        integ = np.trapezoid(u0 * phi, xs) if hasattr(np, "trapezoid") else np.trapz(u0 * phi, xs)
        out += 2 / length * integ * math.exp(-D * q * q * t) * phix
    return out


x = np.linspace(0, 10, 101)
for bc in ("absorbing", "reflecting"):
    for start in ("peak", "step"):
        a = W.exact_profile(x, 0.7, 10, 1.3, bc, start, 5.0, 0.25)
        b = series_solution(x, 0.7, 10, 1.3, bc, start, 5.0, 0.25)
        check(f"exact solution, {bc} ends, {start}: images = eigenfunction series (to 1e-6)", np.max(np.abs(a - b)) < 1e-6, np.max(np.abs(a - b)))
for bc in ("absorbing", "reflecting"):
    for start in ("peak", "step"):
        errs = []
        for n in (51, 101, 201, 401):
            h = 10 / (n - 1)
            errs.append(W.profile_error(W.diffuse(10, 1.0, bc, start, n, 2.0, h / 2, frames=2), 10, 1.0, bc, start))
        order = [math.log2(errs[i] / errs[i + 1]) for i in range(3)]
        check(f"Crank–Nicolson, {bc} ends, {start}: error falls 4× per halving of h and Δt (order {order[-1]:.2f}), {errs[-1]:.1e} at 401 points",
              all(1.9 < o < 2.15 for o in order) and errs[-1] < 1e-5, (errs, order))
s = W.diffuse(10, 1.0, "reflecting", "step", 101, 5.0, 0.5)
check("reflecting ends: ∫u dx is kept to rounding, also with DΔt/h² = 50", np.max(np.abs(s["mass"] - 5.0)) < 1e-10, s["mass"])
check("a step start with a large time step gives no wiggles (Rannacher start): 0 ≤ u ≤ 1", s["u"].min() > -1e-9 and s["u"].max() < 1 + 1e-9, (s["u"].min(), s["u"].max()))
s = W.diffuse(10, 1.0, "absorbing", "peak", 401, 4.0, 0.005)
em = W.exact_mass(s["t"][[5, 30, -1]], 10, 1.0, "absorbing", "peak")
check("absorbing ends: ∫u dx falls as the exact solution's (to 1e-5)", np.max(np.abs(s["mass"][[5, 30, -1]] - em)) < 1e-5, (s["mass"][[5, 30, -1]], em))
try:
    W.diffuse(10, 1, "absorbing", "peak", 101, 10.0, 1e-7)
    refused = False
except ValueError:
    refused = True
check("diffusion: too many time steps are refused before the run", refused)

# ---------------------------------------------------------------------------------------------- commands
for text, want in (("rastgele yürüyüş başlat", [("kind", "walk"), ("run", None)]), ("boyut 3 adım 500", [("dim", "3"), ("steps", 500)]),
                   ("başlangıca dönüş", [("kind", "return")]), ("difüzyon yansıtan basamak", [("kind", "diffusion"), ("bc", "reflecting"), ("start", "step")]),
                   ("random walk dimension 1 steps 200 walkers 500", [("kind", "walk"), ("dim", "1"), ("steps", 200), ("walkers", 500)]),
                   ("Pólya", [("kind", "return")]), ("gaussian step", [("step", "gauss")]), ("dimension 4", []), ("L 64", [("L", 64)])):
    check(f"command: {text!r}", parse(text) == want, parse(text))

# ---------------------------------------------------------------------------------------------- research mode
from lab_common import research as R  # noqa: E402
from stat_lab.studies import DEFAULT_FIELDS, STUDIES  # noqa: E402

st = STUDIES[("walk", "walk")]
spec = {"lab": "stat", "page": "walk", "experiment": "walk", "fields": {"walkers": "1500"}, "sweep": {"field": "steps", "values": [100, 200, 400, 800]},
        "series": {"field": "dim", "values": [1, 3]}, "repeats": 2, "seed": 21}
rows = R.combine(R.run(spec, st, dict(DEFAULT_FIELDS[("walk", "walk")])), st)
lines, charts = st.analyse(spec, rows, "en")
exps = [ln for ln in lines if "diffusion exponent" in ln]
ok = len(exps) == 2
for ln in exps:
    k, e = (float(v) for v in ln.split("exponent) = ")[1].split("; ")[0].split(" ± "))
    ok = ok and abs(k - 1) < 3 * e
check("research, walkers: the diffusion exponent of each d agrees with 1 within 3σ, D with 1/(2d), and a log–log chart", ok
      and sum("D, weighted mean" in ln for ln in lines) == 2 and [n for n, _s in charts] == ["analysis_msd_loglog.svg"], lines)
check("research, walkers: the exact ⟨r²⟩ and D are in the summary", st.exact({"steps": "200", "dim": "3"}, "msd") == 200 and st.exact({"dim": "3"}, "D") == 1 / 6)
st = STUDIES[("walk", "return")]
spec = {"lab": "stat", "page": "walk", "experiment": "return", "fields": {"walkers": "4000"}, "sweep": {"field": "steps", "values": [50, 200, 800]},
        "series": {"field": "dim", "values": [2, 3]}, "repeats": 1, "seed": 5}
rows = R.combine(R.run(spec, st, dict(DEFAULT_FIELDS[("walk", "return")])), st)
lines, _c = st.analyse(spec, rows, "en")
chis = [float(ln.split("χ² = ")[1].split(" ")[0]) for ln in lines]
check("research, returns: χ² against the exact values is reasonable for 3 points (below 16)", len(chis) == 2 and max(chis) < 16, lines)
st = STUDIES[("walk", "diffusion")]
spec = {"lab": "stat", "page": "walk", "experiment": "diffusion", "fields": {"dt": "0.0005", "tend": "1"}, "sweep": {"field": "points", "values": [26, 51, 101, 201]}, "repeats": 1, "seed": 1}
rows = R.combine(R.run(spec, st, dict(DEFAULT_FIELDS[("walk", "diffusion")])), st)
lines, charts = st.analyse(spec, rows, "en")
k = float(lines[0].split("= ")[1].split(" ±")[0])
check(f"research, diffusion: order of convergence {k:.3f} ≈ 2, with a chart", abs(k - 2) < 0.1 and charts and charts[0][0] == "analysis_convergence.svg", lines)
m = R.methods(spec, st, "en", R.meta_for("Physics Campus", "1.1.0", "Statistical Physics Lab", "Random walk", "Diffusion", st, spec, "en", DEFAULT_FIELDS[("walk", "diffusion")]), len(rows), lines)
check("research, diffusion: the methods text names Crank–Nicolson, Rannacher and the images", "Crank–Nicolson" in m and "Rannacher" in m and "images" in m)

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
    from stat_lab.texts import T
    check("texts: every key of the laboratory has Turkish and English", all(isinstance(v, tuple) and len(v) == 2 and all(v) for v in T.values()))
    for mode, lang in (("light", "tr"), ("dark", "en")):
        write_settings(theme=mode, language=lang)
        os.environ["PHYSICS_CAMPUS_LANG"] = lang
        root = tk.Tk()
        root.tk.call("tk", "scaling", 1.6667)
        errors = []
        root.report_callback_exception = lambda *e: errors.append(repr(e[1]))
        app = App(root, "walk")
        app.set_language(lang)
        root.geometry("1320x774+0+0")

        def pump(s=0.2):
            end = time.time() + s
            while time.time() < end:
                root.update()
                time.sleep(0.01)

        def settle(limit=90):
            t0 = time.time()
            while time.time() - t0 < limit and (app.worker is not None or not app.page.ready) and not app.failed and not errors:
                pump(0.05)
            pump(0.2)
        pump(0.5)
        pg = app.page
        check(f"{lang}: the walk tab opens", pg.key == "walk")
        small = {"walk": {"steps": "300", "walkers": "500"}, "return": {"steps": "400", "walkers": "4000"}, "diffusion": {"points": "101", "tend": "1"}}
        for kind in pg.kinds:
            pg.set_kind(kind)
            pump(0.1)
            for k, v in small[kind].items():
                pg.put(k, v)
            if kind != "diffusion":
                app.seed_auto.set(False)
                app.seed_var.set("5")
            check(f"{lang}/{kind}: the seed row is shown only where random numbers are drawn", app.seed_row.winfo_ismapped() == (kind != "diffusion"))
            app.start()
            settle()
            head, rows, note = pg.table()
            check(f"{lang}/{kind}: runs, lists results and gives a table", pg.ready and app.failed is None and not errors and len(pg.info_lines) >= 4
                  and rows and len(rows[0]) == len(head) and note, (app.failed, errors, pg.info_lines))
            check(f"{lang}/{kind}: says what is calculated and what is a picture", pg.info_lines[0].startswith(("Hesap:", "Calculation:"))
                  and ("Gösterim:" in pg.info_lines[0] or "Picture:" in pg.info_lines[0]), pg.info_lines[0])
            check(f"{lang}/{kind}: the picture and the three graphs are drawn", app.view.image is not None and all(p.spec for p in app.plots))
            unnamed = [i for i, pl_ in enumerate(app.plots) for s_ in (pl_.spec["series"] if pl_.spec else []) if s_[0] == "line" and not s_[4]]
            check(f"{lang}/{kind}: every line drawn in a graph has a name in its legend", not unnamed, unnamed)
            for q in (0.0, 0.5, 0.999):
                pg.seek(q)
            check(f"{lang}/{kind}: the slider moves through the run without an error", not errors and app.failed is None, errors)
        pg.set_kind("walk")
        pg.put("dim", "1")
        app.start()
        settle()
        first = [r[1] for r in pg.table()[1][1:40]]
        app.start()
        settle()
        check(f"{lang}: the same seed repeats the walk exactly", [r[1] for r in pg.table()[1][1:40]] == first)
        line = next(x for x in pg.info_lines if x.startswith("D ="))
        check(f"{lang}: the D line names the exact 1/(2d)", shown("0.50000", lang) in line, line)
        pg.put("walkers", "1000000")
        pg.put("steps", "1000")
        app.start()
        pump(0.2)
        check(f"{lang}: a walk that would take too long is refused with a sentence", app.worker is None and app.failed is None and not errors, app.status.cget("text"))
        app.command("başlangıca dönüş boyut 2 başlat" if lang == "tr" else "return dimension 2 start")
        pump(0.1)
        check(f"{lang}: a command chooses the return experiment, sets d and starts it", pg.kind == "return" and pg.get("dim") == "2" and app.worker is not None,
              (pg.kind, pg.get("dim"), app.worker))
        app.stop()
        pump(0.5)
        check(f"{lang}: Stop ends the run at once", (app.worker is None or not app.worker.is_alive()) and not errors and app.failed is None)
        app.close()
        try:
            root.destroy()
        except Exception:
            pass

print(f"\n{sum(results)}/{len(results)} passed")
sys.exit(0 if all(results) else 1)
