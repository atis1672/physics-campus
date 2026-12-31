"""Statistical Physics and Thermodynamics Laboratory, ideal gas tab: the event-driven molecular dynamics of hard disks and the
ideal-gas cycles against independent calculations, research mode for both experiments, the guided experiments, the commands
and the window.

Independent checks used here: a head-on and a glancing collision of two disks worked out by hand; the collision time against
a fine brute-force time stepping; energy conservation and no overlaps; the ideal gas law P = NkT/A at a very low area fraction;
the pressure from the walls against the pressure from the collisions (two different estimates from one run); Henderson's
equation of state and the exact second and third virial coefficients; the Enskog collision rate; ⟨v⁴⟩/⟨v²⟩² = 2 of the 2D
Maxwell distribution. For the cycles: the net work as the area of the P–V polygon (shoelace formula, no integral), the first
law around the cycle, ΔS = 0, and the closed efficiency formulas."""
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

from lab_common.decimals import shown  # noqa: E402
from stat_lab import ideal as G  # noqa: E402
from stat_lab.commands import parse  # noqa: E402

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(errors="replace")
results = []


def check(name, ok, info=""):
    results.append(bool(ok))
    print(("PASS " if ok else "FAIL ") + name + ("" if ok else f"  [{info}]"), flush=True)


# ---------------------------------------------------------------------------------------------- formulas
check("virial coefficients: 4(4/3 − √3/π) = 3.12802 (exact B3), B4 4.25785", abs(G.VIRIAL[2] - 3.128018) < 1e-6 and G.VIRIAL[3] == 4.25785, G.VIRIAL)
check("Henderson: (1 + η²/8)/(1 − η)² = 1.5703125 at η = 0.2 and → 1 + 2η at low η",
      abs(float(G.z_henderson(0.2)) - 1.5703125) < 1e-12 and abs((float(G.z_henderson(1e-4)) - 1) / 1e-4 - 2) < 1e-3)
v = np.linspace(0, 20, 200001)
f = G.maxwell_2d(v, 1.3)
check("2D Maxwell: normalised, ⟨v²⟩ = 2kT/m, ⟨v⁴⟩/⟨v²⟩² = 2",
      abs(np.trapezoid(f, v) - 1) < 1e-8 and abs(np.trapezoid(v * v * f, v) - 2.6) < 1e-6
      and abs(np.trapezoid(v ** 4 * f, v) / np.trapezoid(v * v * f, v) ** 2 - 2) < 1e-6)
check("the area fraction gives the diameter: N π σ²/4 = η", abs(100 * math.pi * G.sigma_of(0.3, 100) ** 2 / 4 - 0.3) < 1e-14)

# ---------------------------------------------------------------------------------------------- two disks by hand
n = 2
sig = G.sigma_of(0.01, n)
# head-on: equal masses exchange their velocities; with the walls far away nothing else happens first
rng = np.random.default_rng(0)
G_pos = np.array([[0.4, 0.5], [0.6, 0.5]])
G_vel = np.array([[1.0, 0.0], [-1.0, 0.0]])
r = G_pos[1] - G_pos[0]
vrel = G_vel[1] - G_vel[0]
b = r @ vrel
t_hand = (-b - math.sqrt(b * b - (vrel @ vrel) * (r @ r - sig * sig))) / (vrel @ vrel)
check("collision time of two approaching disks: (|r| − σ)/|v_rel| for a head-on collision", abs(t_hand - (0.2 - sig) / 2) < 1e-15)
# the same time by brute-force stepping
dt, t, a, bb = 1e-6, 0.0, G_pos[0].copy(), G_pos[1].copy()
while np.linalg.norm(bb - a) > sig:
    a += G_vel[0] * dt
    bb += G_vel[1] * dt
    t += dt
check(f"collision time against brute-force stepping (dt = 1e-6): {t:.6f} and {t_hand:.6f}", abs(t - t_hand) < 2e-6)
# a glancing collision: the velocity component along the line of centres is exchanged, the other kept
nrm = np.array([math.cos(0.3), math.sin(0.3)])
v1, v2 = np.array([1.0, 0.2]), np.array([-0.5, 0.1])
dv = (v2 - v1) @ nrm
w1, w2 = v1 + dv * nrm, v2 - dv * nrm
check("an elastic collision keeps momentum and energy and swaps the normal components",
      np.allclose(w1 + w2, v1 + v2) and abs(w1 @ w1 + w2 @ w2 - v1 @ v1 - v2 @ v2) < 1e-14 and abs(w1 @ nrm - v2 @ nrm) < 1e-14)

# ---------------------------------------------------------------------------------------------- the gas
t0 = time.time()
run = G.disks(200, 0.2, per_disk=100, seed=11)
took = time.time() - t0
p_end = run["pics"][-1]
d = np.sqrt(((p_end[:, None] - p_end[None]) ** 2).sum(-1))
np.fill_diagonal(d, 9)
check(f"molecular dynamics: 200 disks, 100 collisions per disk, in {took:.1f} s; no overlaps and every centre inside the box",
      d.min() >= run["sigma"] * (1 - 1e-9) and np.all(p_end >= run["sigma"] / 2 - 1e-9) and np.all(p_end <= 1 - run["sigma"] / 2 + 1e-9), d.min() / run["sigma"])
check("molecular dynamics: the energy is kept (kT = 1 at the end)", abs(run["kT"] - 1) < 1e-9, run["kT"])
check("molecular dynamics: the requested number of collisions", run["pairs"] == 200 * 100 // 2, run["pairs"])
zw, zv = run["z_wall"], run["z_vir"]
check(f"pressure: walls {zw[0]:.4f} ± {zw[1]:.4f} and collisions {zv[0]:.4f} ± {zv[1]:.4f} agree (two estimates from one run)",
      abs(zw[0] - zv[0]) < 3 * math.hypot(zw[1], zv[1]), (zw, zv))
zh = float(G.z_henderson(0.2))
check(f"pressure at η = 0.2 against Henderson {zh:.4f} (within 3σ plus the 2 % that walls and N = 200 bring)", abs(zv[0] - zh) < 3 * zv[1] + 0.02 * zh, zv)
check(f"collision rate {run['nu']:.3f} against Enskog {run['nu_enskog']:.3f} within 6 %", abs(run["nu"] / run["nu_enskog"] - 1) < 0.06)
half = run["speeds"][len(run["speeds"]) // 2:].ravel()
kr = G.kurtosis_ratio(run["speeds"])
check(f"speeds: equal at the start (⟨v⁴⟩/⟨v²⟩² = {kr[0]:.4f}) and Maxwell in the second half ({np.mean(half ** 4) / np.mean(half ** 2) ** 2:.3f})",
      abs(kr[0] - 1) < 0.01 and abs(np.mean(half ** 4) / np.mean(half ** 2) ** 2 - 2) < 0.12)
check("speeds: Boltzmann's H falls from the start to the end", G.h_function(run["speeds"][0]) > 5 * G.h_function(half))
low = G.disks(100, 0.002, per_disk=30, seed=5)
check(f"ideal gas law: at η = 0.002 the walls give Z = {low['z_wall'][0]:.4f} ± {low['z_wall'][1]:.4f} (ideal 1, virial 1 + 2η)",
      abs(low["z_wall"][0] - float(G.z_virial(0.002))) < 3 * low["z_wall"][1] + 0.01, low["z_wall"])
dense = G.disks(200, 0.45, per_disk=60, seed=6)
check(f"dense gas, η = 0.45: Z = {dense['z_vir'][0]:.3f} near Henderson {float(G.z_henderson(0.45)):.3f}, well above the series to η³ {float(G.z_virial(0.45)):.3f}",
      abs(dense["z_vir"][0] / float(G.z_henderson(0.45)) - 1) < 0.05 and dense["z_vir"][0] > float(G.z_virial(0.45)) + 0.2, dense["z_vir"])
same = G.disks(50, 0.1, per_disk=20, seed=3)["z_vir"][0] == G.disks(50, 0.1, per_disk=20, seed=3)["z_vir"][0]
check("the same seed gives the same run", same)
for bad, kw in (("too many disks", dict(n=G.MAX_DISKS + 1)), ("area fraction 0.7", dict(eta=0.7))):
    try:
        G.disks(**kw)
        check(f"refused: {bad}", False)
    except ValueError:
        check(f"refused: {bad}", True)

# ---------------------------------------------------------------------------------------------- cycles
worst, info = 0.0, []
for name, ratio in (("carnot", 120), ("otto", 8), ("diesel", 8), ("stirling", 8)):
    for gas in ("mono", "di"):
        o = G.cycle(name, gas, 300, 1500, ratio)
        V = np.concatenate([lg["V"] for lg in o["legs"]])
        P = np.concatenate([lg["P"] for lg in o["legs"]])
        area = 0.5 * abs(np.sum(V * np.roll(P, -1) - np.roll(V, -1) * P))       # shoelace: the enclosed area of the closed P–V path
        e1 = abs(o["W"] - area) / o["W"]
        e2 = abs(sum(lg["Q"] for lg in o["legs"]) - o["W"]) / o["W"]               # first law around the cycle: Σ Q = W
        e3 = abs(o["eff"] - o["eff_exact"])
        worst = max(worst, e1 if e1 > 1e-4 else 0, e2, e3)
        info.append((name, gas, round(e1, 7), e2, e3, o["dS"]))
        ok = e1 < 1e-4 and e2 < 1e-12 and e3 < 1e-8 and abs(o["dS"]) < 1e-9 and abs(o["clausius"]) < 1e-3
        check(f"cycle {name}, {gas}: W = area of the P–V loop ({e1:.1e}), Σ Q = W, efficiency {o['eff']:.6f} = formula, ΔS = 0, Σ∫dQ/T ≈ 0", ok, info[-1])
o = G.cycle("stirling", "di", 300, 1500, 8)
check("Stirling: with an ideal regenerator the efficiency is Carnot's", abs(o["eff_regen"] - 0.8) < 1e-9, o["eff_regen"])
check("Otto: the efficiency does not depend on the temperatures", abs(G.cycle("otto", "di", 300, 1500, 8)["eff"] - G.cycle("otto", "di", 250, 2500, 8)["eff"]) < 1e-9)
check("every cycle stays below Carnot", all(G.cycle(c, "di", 300, 1500, r)["eff"] <= 0.8 + 1e-12 for c, r in (("otto", 8), ("diesel", 12), ("stirling", 8))))
check("the cycle starts at 1 atm at its largest volume", abs(G.cycle("otto")["states"][0][0] - 101325) < 1e-6)
for bad, args in (("Carnot with too small a ratio", ("carnot", "di", 300, 1500, 8)), ("Otto with T_hot below the compression temperature", ("otto", "di", 300, 600, 8)),
                  ("Diesel heated past V_max", ("diesel", "mono", 300, 5000, 3)), ("t_hot below t_cold", ("otto", "di", 500, 400, 8))):
    try:
        G.cycle(*args)
        check(f"refused: {bad}", False)
    except ValueError:
        check(f"refused: {bad}", True)
check("Carnot: the smallest ratio is that of the two adiabats, (T_h/T_c)^(1/(γ−1))", abs(G.carnot_min_ratio("di", 300, 1500) - 5 ** 2.5) < 1e-9)

# ---------------------------------------------------------------------------------------------- the pictures
from stat_lab.pages import ideal as P  # noqa: E402

img = np.asarray(P.disks_image(run["pics"][0], run["speeds"][0], run["sigma"], 4.0))
check("picture: the disks in their box", img.shape == (P.SIZE, P.SIZE, 3) and img.std() > 5)
a, b = np.asarray(P.piston_image(0.2, 0.0)), np.asarray(P.piston_image(0.9, 1.0))
check("picture: the piston moves with the volume and the gas takes the colour of its temperature", np.abs(a.astype(int) - b.astype(int)).sum() > 0)

# ---------------------------------------------------------------------------------------------- the guided experiments
from stat_lab.guided import GUIDED  # noqa: E402

for gd in GUIDED:
    if gd.page == "ideal":
        bad = [(nm, got, want) for nm, got, want, tol in gd.check() if abs(got - want) > tol * abs(want)]
        check(f"guided {gd.key}: the numbers in its texts are the program's", not bad, bad)
        ans = gd.answers(gd.variant(np.random.default_rng(3)))
        check(f"guided {gd.key}: a variant has finite answers", ans and all(math.isfinite(v) for _l, v, _u in ans), ans)

# ---------------------------------------------------------------------------------------------- commands
for text, want in (("sert diskler alan kesri 0,3 başlat", [("kind", "disks"), ("eta", 0.3), ("run", None)]),
                   ("otto çevrimi hacim oranı 10", [("kind", "cycle"), ("cyc", "otto"), ("ratio", 10.0)]),
                   ("iki atomlu gaz diesel", [("kind", "cycle"), ("cyc", "diesel"), ("gas", "di")]),
                   ("carnot sıcak 1200 soğuk 300", [("kind", "cycle"), ("cyc", "carnot"), ("tc", 300.0), ("th", 1200.0)]),
                   ("hard disks area fraction 0.4 start", [("kind", "disks"), ("eta", 0.4), ("run", None)]),
                   ("ideal gas", [("page", "ideal")]), ("disk 300", [("n", 300)]), ("maxwell boltzmann", [("qs", "mb")]),
                   ("fermi gazı", [("qs", "fd")]), ("fit", [("fit", None)])):
    check(f"command: {text!r}", parse(text) == want, parse(text))

# ---------------------------------------------------------------------------------------------- research mode
from lab_common import research as R  # noqa: E402
from stat_lab.studies import DEFAULT_FIELDS, STUDIES  # noqa: E402

st = STUDIES[("ideal", "disks")]
spec = {"lab": "stat", "page": "ideal", "experiment": "disks", "sweep": {"field": "eta", "values": [0.05, 0.2, 0.4]}, "repeats": 2,
        "fields": {"n": "100", "per": "40"}}
rows = R.combine(R.run(spec, st, {**DEFAULT_FIELDS[("ideal", "disks")], "n": "100", "per": "40"}), st)
lines, charts = st.analyse(spec, rows, "en")
check("research, disks: three area fractions, compared with Henderson, a chart of the equation of state",
      len(rows) == 3 and lines and "Henderson" in lines[0] and charts and charts[0][0] == "analysis_equation_of_state.svg", lines)
check("research, disks: the exact column is Henderson's Z", abs(st.exact({"eta": "0.3"}, "zv") - float(G.z_henderson(0.3))) < 1e-15 and st.exact({}, "kurt") == 2.0)
st = STUDIES[("ideal", "cycle")]
spec = {"lab": "stat", "page": "ideal", "experiment": "cycle", "sweep": {"field": "ratio", "values": [4, 6, 8, 10]}}
rows = R.combine(R.run(spec, st, dict(DEFAULT_FIELDS[("ideal", "cycle")])), st)
lines, _c = st.analyse(spec, rows, "en")
diff = float(lines[0].split("formula ")[1])
check(f"research, cycle: the efficiency from the integrals equals the formula at every ratio (largest difference {diff:.1e})", diff < 1e-8, lines)
check("research, cycle: the highest efficiency is at the largest ratio", "= 10" in lines[1], lines)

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
        app = App(root, "ideal")
        app.set_language(lang)
        root.geometry("1320x774+0+0")

        def pump(s=0.2):
            end = time.time() + s
            while time.time() < end:
                root.update()
                time.sleep(0.01)

        def wait_done(s=60, refused=False):
            """Until the run is ready; for an input the tab refuses (refused=True) only until nothing is running, since ready never comes."""
            end = time.time() + s
            while time.time() < end and not (app.page.ready and app.worker is None) and not (app.failed or errors) and not (refused and app.worker is None):
                root.update()
                time.sleep(0.01)
            pump(0.3)
        pump(0.5)
        pg = app.page
        check(f"{lang}: the ideal gas tab opens", pg.key == "ideal")
        for kind in pg.kinds:
            pg.set_kind(kind)
            pump(0.1)
            check(f"{lang}/{kind}: a seed row only for the disks", app.seed_row.winfo_ismapped() == (kind == "disks"))
            if kind == "disks":
                pg.put("n", "100")
                pg.put("per", "30")
            app.start()
            wait_done()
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
        pg.set_kind("cycle")
        pump(0.1)
        pg.put("cyc", "carnot")
        pump(0.1)
        r_ = float(pg.get("ratio"))
        check(f"{lang}: choosing Carnot offers a volume ratio its adiabats allow ({r_:g})", r_ > G.carnot_min_ratio("di", 300, 1500), r_)
        app.start()
        wait_done()
        check(f"{lang}: the Carnot cycle runs with it, efficiency 0.8", not errors and app.failed is None and abs(pg.res["eff"] - 0.8) < 1e-9, (errors, app.failed))
        pg.put("ratio", "3")
        app.start()
        wait_done(refused=True)
        check(f"{lang}: too small a ratio for Carnot gives a sentence, not an error", not errors and app.failed is None and shown("55.9", lang) in app.status.cget("text"),
              app.status.cget("text"))
        pg.set_kind("disks")
        pg.put("eta", "0.9")
        app.start()
        wait_done(refused=True)
        check(f"{lang}: an area fraction out of range gives a sentence, not an error", not errors and app.failed is None, (errors, app.failed))
        app.command("otto çevrimi hacim oranı 10 başlat" if lang == "tr" else "otto cycle volume ratio 10 start")
        wait_done()
        check(f"{lang}: a command chooses the cycle and sets the ratio", pg.kind == "cycle" and pg.get("cyc") == "otto" and pg.get("ratio") == "10"
              and abs(pg.res["eff"] - float(G.otto_efficiency(10, 1.4))) < 1e-8, (pg.kind, pg.get("cyc"), pg.get("ratio")))
        app.close()
        try:
            root.destroy()
        except Exception:
            pass

print(f"\n{sum(results)}/{len(results)} passed")
sys.exit(0 if all(results) else 1)
