"""TURNA, the detector design tab (Particle Lab; pls-16).

Physics: the material constants are PDG's; the least-squares curvature error of equally spaced points equals Gluckstern's
exact formula; with many thin layers the multiple-scattering term equals the published continuous-medium formula
0.045 T m / (B L) sqrt(x/X0) (with the logarithm of PDG's theta0); a Monte Carlo written here (straight tracks, Gaussian hits,
Gaussian kicks in every layer, propagated layer by layer) gives the spread of the fitted curvature that the covariance
matrix predicts, and an unweighted fit is no better; both terms scale as 1/B; the reference design agrees with the
resolutions the Events tab assumes; the gamma-function profiles integrate to E and their maxima sit at t_max; the hadron
model holds 95 % at t_max + lambda_att and reproduces the lecture-note example (350 GeV); a muon needs at least the
minimum-ionisation loss of the layers to reach the muon system; the time-of-flight limits agree with the Events tab.
Window: the three kinds, light and dark, Turkish and English; no legend or label of a dashed mark lies on a curve; commands;
the info says what is calculation and what is illustration."""
import json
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
from particle_lab import design as D  # noqa: E402
from particle_lab import readout as RO  # noqa: E402
from particle_lab.commands import parse  # noqa: E402

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(errors="replace")
results = []


def check(name, ok, info=""):
    results.append(bool(ok))
    print(("PASS " if ok else "FAIL ") + name + ("" if ok else f"  [{str(info)[:400]}]"), flush=True)


# ---- data -------------------------------------------------------------------------------------------------------------
PDG = {"si": (9.370, 46.52), "pbwo4": (0.8903, 20.27), "fe": (1.757, 16.77), "be": (35.28, 42.10), "al": (8.897, 39.70), "scint": (41.31, 77.07)}
check("X0 and interaction lengths are PDG's (Atomic and Nuclear Properties)", all(D.MATERIALS[k][1:3] == v for k, v in PDG.items()))
check("PbWO4: critical energy 9.64 MeV, Molière radius 1.959 cm (PDG)", D.MATERIALS["pbwo4"][3:5] == (9.64, 1.959))
L = D.turna()
check("TURNA: 4 pixel and 6 strip layers, radii rising", [l.system for l in L].count("pixel") == 4 and [l.system for l in L].count("strip") == 6
      and all(a.r < b.r for a, b in zip(L, L[1:])))
ecal = next(l for l in L if l.system == "ecal")
check("ECAL: 23 cm of PbWO4 is 25.8 X0", abs(ecal.x0 - 23 / 0.8903) < 1e-9 and 25 < ecal.x0 < 26.5, ecal.x0)
check("material in front of the ECAL: 13.2 % X0 at eta = 0, times cosh(eta) further out", abs(float(D.budget(L, 0)) - 0.1323) < 5e-4
      and abs(float(D.budget(L, 1.2)) / float(D.budget(L, 0)) - math.cosh(1.2)) < 1e-12)
check("lambda to the end of the HCAL: about 8.7 at eta = 0 (ECAL 1.13, coil 0.25, HCAL 7.26)", abs(float(D.lambda_to(L, 0)) - 8.674) < 0.01, D.lambda_to(L, 0))

# ---- tracking ---------------------------------------------------------------------------------------------------------
for n in (5, 10, 20):
    eq = [D.Layer(f"x{i}", "strip", 0.1 + 0.9 * i / (n - 1), 0.0003, "si", 0.01, 25.0) for i in range(n)]
    s = D.track_fit(eq, 1.0, scatter=False)[2]
    check(f"{n} equally spaced points: least squares = Gluckstern's exact formula", abs(s / D.gluckstern_exact(n, 0.9, 25e-6) - 1) < 1e-9, s)
eq = [D.Layer(f"x{i}", "strip", 0.1 + 0.9 * i / 99, 0.0003, "si", 0.01, 25.0) for i in range(100)]
check("100 points: the large-N form sqrt(720/(N+4)) within 1 %", abs(D.track_fit(eq, 1.0, scatter=False)[2] / D.gluckstern(100, 0.9, 25e-6) - 1) < 0.01)
for n in (10, 50, 200):
    f = 0.10
    th = [D.Layer(f"x{i}", "strip", 0.05 + 0.95 * i / (n - 1), 0.0003, "si", f / n, 10.0) for i in range(n)]
    b = D.track_fit(th, 10.0, 0.0, 2.0, mass=0.0, hits=False)[0]
    pub = 0.045 / (2.0 * 0.95) * math.sqrt(f) * (1 + 0.038 * math.log(f))
    check(f"{n} thin layers, 10 % X0: scattering term = 0.045/(B L) sqrt(x) (1 + 0.038 ln x) within 3 %", abs(b / pub - 1) < 0.03, (b, pub))

# Monte Carlo of the fit: hits with Gaussian errors, a Gaussian kick in every layer (theta0 with the logarithm of the whole
# stack, as design.track_fit takes it), propagated outwards; then the generalised least-squares fit with the covariance
rng = np.random.default_rng(16)
pt, eta, bf, mass = 2.0, 0.5, 2.0, 0.13957
meas = [l for l in L if l.sigma_um > 0]
r = np.array([l.r for l in meas])
sig = np.array([l.sigma_um for l in meas]) * 1e-6
inner = [l for l in L if l.r < r.max()]
x_all = sum(l.x0 for l in inner) * math.cosh(eta)
p = pt * math.cosh(eta)
thetas = np.array([D.theta0(l.x0 * math.cosh(eta), p, mass, x_all) * math.cosh(eta) for l in inner])
r_sc = np.array([l.r for l in inner])
n_mc = 6000
y = np.zeros((n_mc, len(r)))
kicks = rng.normal(size=(n_mc, len(inner))) * thetas
for j, rr in enumerate(r):
    y[:, j] = (kicks * np.clip(rr - r_sc, 0, None)).sum(axis=1)
y += rng.normal(size=y.shape) * sig
V = np.diag(sig ** 2)
for k, l in enumerate(inner):
    d = np.clip(r - l.r, 0, None)
    V += thetas[k] ** 2 * np.outer(d, d)
A = np.column_stack([np.ones_like(r), r, r * r / 2])
W = np.linalg.solve(V, A)
est = np.linalg.solve(A.T @ W, (y @ W).T).T
kappa = D.KAPPA * bf / pt
want = D.track_fit(L, pt, eta, bf, mass)
check("Monte Carlo: spread of the fitted curvature = what the covariance says (2 GeV pion, eta 0.5) within 4 %",
      abs(est[:, 2].std() / want[2] - 1) < 0.04, (est[:, 2].std(), want[2]))
check("Monte Carlo: spread of the impact parameter likewise within 4 %", abs(est[:, 0].std() * 1e6 / want[1] - 1) < 0.04, (est[:, 0].std() * 1e6, want[1]))
plain = np.polyfit(r, y.T, 2)[0] * 2
check("an unweighted fit of the same tracks does worse", plain.std() > est[:, 2].std(), (plain.std(), est[:, 2].std()))
a2, b2 = D.resolution_terms(L, 2.0)
a1, b1 = D.resolution_terms(D.turna(b=1.0), 1.0)
check("both terms scale as 1/B", abs(a1 / a2 - 2) < 1e-9 and abs(b1 / b2 - 2) < 1e-9)
check("the reference design is close to what the Events tab assumes (a = 3e-4 within 20 %, b = 0.8 % within 30 %)",
      abs(a2 / 3e-4 - 1) < 0.2 and abs(b2 / 0.008 - 1) < 0.3, (a2, b2))
check("pT resolution is set by scattering at 1 GeV/c and by the hits at 1000 GeV/c",
      abs(D.track_fit(L, 1.0)[0] / b2 - 1) < 0.1 and abs(D.track_fit(L, 1000.0)[0] / (a2 * 1000) - 1) < 0.05)

# ---- showers ----------------------------------------------------------------------------------------------------------
for e, ph in ((10, False), (100, True), (1000, False)):
    tot = quad(lambda t: float(D.em_profile(t, e, 9.64, ph)), 0, 200, limit=200)[0]
    tt = np.linspace(0.01, 40, 40000)
    tmax = tt[np.argmax(D.em_profile(tt, e, 9.64, ph))]
    check(f"em profile {e} GeV {'photon' if ph else 'electron'}: integral = E, maximum at ln(E/Ec) {'+' if ph else '-'} 0.5",
          abs(tot / e - 1) < 1e-6 and abs(tmax - D.em_tmax(e, 9.64, ph)) < 0.01, (tot, tmax))
    check(f"  contained fraction = integral of the profile (12 X0, {e} GeV)", abs(float(D.em_contained(12, e, 9.64, ph)) - quad(lambda t: float(D.em_profile(t, e, 9.64, ph)), 0, 12)[0] / e) < 1e-6)
check("50 GeV electron: 0.4 % leaks out of 25.8 X0 of PbWO4", abs(1 - float(D.em_contained(25.834, 50, 9.64)) - 0.0041) < 2e-4)
for e in (20, 100, 350):
    check(f"hadron model {e} GeV: 95 % at t_max + E^0.3, maximum at 0.2 ln E + 0.7", abs(float(D.had_contained(D.had_l95(e), e)) - 0.95) < 1e-9
          and abs(np.linspace(0.01, 15, 30000)[np.argmax(D.had_profile(np.linspace(0.01, 15, 30000), e))] - D.had_tmax(e)) < 0.01)
check("lecture example, 350 GeV pions: 95 % within 1.9 + 5.8 λ", abs(D.had_tmax(350) - 1.87) < 0.01 and abs(350 ** 0.3 - 5.80) < 0.01)
check("lecture example: about 11 λ for 99 % (model within 5 %)", abs(D.depth_for(0.99, 350, em=False) / 11 - 1) < 0.05, D.depth_for(0.99, 350, em=False))
check("ATLAS Tile 98 % depth at 100 GeV: 9.1 λ (mean), 7.6 λ (peak)", abs(float(D.tile_98(100)) - 9.07) < 0.01 and abs(float(D.tile_98(100, "peak")) - 7.61) < 0.01)

# ---- muons and time of flight -----------------------------------------------------------------------------------------
mip = sum((l.x_x0 * D.MATERIALS[l.material][1] if l.x_x0 is not None else l.dr * 100) *
          (D.MATERIALS[l.material][5] if l.material != "hcal" else (20 * 11.43 + 4 * 2.052) / 24) for l in L[:next(i for i, l in enumerate(L) if l.key == "M1")]) / 1000
reach = D.muon_reach(L)
check("muon to the first station: at least the minimum-ionisation loss of the layers, at most 40 % above it", mip < reach < 1.4 * mip, (mip, reach))
check("  and close to the Events tab's stopping limit (2.5 GeV/c) within 25 %", abs(reach / RO.MU_STOP - 1) < 0.25, reach)
for m1, m2 in ((0.13957, 0.493677), (0.493677, 0.938272)):
    f = lambda q: D.tof_separation(q, m1, m2) - 3  # noqa: E731
    lo, hi = 0.5, 10.0
    for _ in range(60):
        mid = 0.5 * (lo + hi)
        lo, hi = (mid, hi) if f(mid) > 0 else (lo, mid)
    check(f"3σ time-of-flight limit {m1:.3f}/{m2:.3f}: within 6 % of the Events tab (straight path, p >> m)", abs(lo / RO.tof_limit(m1, m2) - 1) < 0.06, (lo, RO.tof_limit(m1, m2)))
check("a track below 0.3 B R / 2 does not reach the time-of-flight layer", D.tof_separation(0.3, 0.13957, 0.493677) is None)

# ---- commands ---------------------------------------------------------------------------------------------------------
check("'turna' and 'detector design' open the design tab", parse("turna") == [("page", "design")] and parse("detector design") == [("page", "design")],
      (parse("turna"), parse("detector design")))
check("'calorimetry' picks the calorimeter experiment", parse("calorimetry") == [("kind", "calorimetry")], parse("calorimetry"))
check("'kalorimetre' still sets the matter preset", ("preset", "calorimeter") in parse("kalorimetre"), parse("kalorimetre"))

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
    for theme in ("light", "dark"):
        for lang in ("tr", "en"):
            with open(os.path.join(os.environ["PHYSICS_CAMPUS_SETTINGS_DIR"], "settings.json"), "w", encoding="utf-8") as fh:
                json.dump({"theme": theme, "language": lang}, fh)
            os.environ["PHYSICS_CAMPUS_LANG"] = lang
            root = tk.Tk()
            root.tk.call("tk", "scaling", 1.6667)
            errors = []
            root.report_callback_exception = lambda *e: errors.append(repr(e[1]))

            def pump(s=0.3):
                end = time.time() + s
                while time.time() < end:
                    root.update()
                    time.sleep(0.01)
            app = App(root, "design")
            app.set_language(lang)
            root.geometry("1320x774+0+0")
            pump(0.4)
            for kind in ("tracking", "calorimetry", "timing"):
                if app.page.kind != kind:
                    app.page.set_kind(kind)
                pump(0.4)
                info = app.info_box.get("1.0", "end")
                check(f"{theme} {lang} {kind}: results and the calculation/illustration note, no error",
                      not errors and app.failed is None and (("Hesap:" in info and "Gösterim:" in info) if lang == "tr" else ("Calculation:" in info and "Illustration:" in info)),
                      (info[:300], errors))
                bad = []
                for i, g in enumerate(app.plots):
                    pts = getattr(g, "curve_pts", np.zeros((0, 2)))
                    for bx in list(getattr(g, "legend_boxes", [])) + list(getattr(g, "mark_boxes", [])):
                        if bx and len(pts) and ((pts[:, 0] >= bx[0]) & (pts[:, 0] <= bx[2]) & (pts[:, 1] >= bx[1]) & (pts[:, 1] <= bx[3])).any():
                            bad.append((i, g.spec["title"], bx))
                check(f"{theme} {lang} {kind}: no legend and no label of a dashed mark covers a curve", not bad and all(g.spec for g in app.plots), bad)
                v = app.view
                vw, vh = v.winfo_width(), v.winfo_height()
                fx, fy, _fd = v.project(np.concatenate([np.asarray(q, float).reshape(-1, 3) for q, *_r in v.frames]), vw, vh)
                check(f"{theme} {lang} {kind}: the whole detector drawn is inside the 3D view", fx.min() >= -1 and fx.max() <= vw + 1 and fy.min() >= -1 and fy.max() <= vh + 1,
                      (fx.min(), fx.max(), fy.min(), fy.max(), vw, vh))
            if theme == "light":
                app.page.set_kind("calorimetry")
                app.page.put("particle", "pi")
                app.start()
                pump(0.5)
                info = app.info_box.get("1.0", "end")
                check(f"{lang}: a pion gives the λ depth and the ATLAS Tile comparison", "Tile" in info and "λ" in info and not errors, info[:300])
                app.command("izleyici" if lang == "tr" else "tracker")
                pump(0.4)
                check(f"{lang}: the command picks the tracker", app.page.kind == "tracking")
                app.page.put("b_t", "1")
                app.start()
                pump(0.5)
                info = app.info_box.get("1.0", "end")
                check(f"{lang}: at 1 T the resolution at 100 GeV/c doubles to 5.41 %", shown("5.41", lang) in info and not errors, info[:400])
                tbl = app.page.table()
                check(f"{lang}: the table has a row for each momentum", tbl is not None and len(tbl[1]) == 90 and len(tbl[0]) == 3)
            app.close()
            try:
                root.destroy()
            except Exception:
                pass

print(f"\n{sum(results)}/{len(results)} passed")
sys.exit(0 if all(results) else 1)
