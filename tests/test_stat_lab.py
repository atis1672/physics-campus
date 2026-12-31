"""Statistical Physics and Thermodynamics Laboratory, Ising tab: the exact results against independent calculations, the
Monte Carlo against them within its errors, the commands, and every experiment of the window in both languages.

Exact results checked here: Onsager's energy against the derivative of his free energy (a double integral done
independently); the heat capacity against the derivative of the energy; T_c and -sqrt 2 at T_c; Yang's magnetisation
against the formula written out again; the count of every state against a 2x2 lattice done by hand; the 1D chain against a
finite periodic chain counted state by state (Z = λ₊^N + λ₋^N) and against tanh and e^(2/T)/T."""
import itertools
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
from stat_lab import ising as I  # noqa: E402
from stat_lab.commands import parse  # noqa: E402

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(errors="replace")
results = []


def check(name, ok, info=""):
    results.append(bool(ok))
    print(("PASS " if ok else "FAIL ") + name + ("" if ok else f"  [{info}]"), flush=True)


def near(name, got, want, rel=1e-6, abs_=0.0):
    check(f"{name}: {got:.8g} (expected {want:.8g})", abs(got - want) <= max(rel * abs(want), abs_), (got, want))


# ---------------------------------------------------------------------------------------------- exact, 2D
near("T_c = 2/ln(1+sqrt 2) (Onsager 1944)", I.TC, 2.269185314, 1e-9)
near("energy at T_c is -sqrt 2", float(I.onsager_energy(I.TC + 1e-10)), -math.sqrt(2), 1e-7)
for t in (1.2, 1.8, 2.1, 2.5, 3.0, 5.0):
    b, db = 1 / t, 2e-4
    fb = [bb * I.onsager_free_energy(1 / bb, n=1200) for bb in (b - db, b + db)]
    near(f"energy = d(βf)/dβ from Onsager's double integral at T = {t}", (fb[1] - fb[0]) / (2 * db), float(I.onsager_energy(t)), 2e-5, 2e-5)
    du = (I.onsager_energy(t + 1e-5) - I.onsager_energy(t - 1e-5)) / 2e-5
    near(f"heat capacity = du/dT at T = {t}", float(I.onsager_heat(t)), float(du), 1e-5)
for t in (0.5, 1.5, 2.0, 2.2, 2.26):
    near(f"Yang's magnetisation (1 − sinh⁻⁴(2/T))^(1/8) at T = {t}", float(I.yang_magnetisation(t)), (1 - math.sinh(2 / t) ** -4) ** 0.125, 1e-12)
check("no spontaneous magnetisation at and above T_c", float(I.yang_magnetisation(I.TC)) == 0 and float(I.yang_magnetisation(3.0)) == 0)
near("low temperature: energy goes to -2", float(I.onsager_energy(0.3)), -2.0, 1e-6)
near("high temperature: energy goes to -2 tanh(1/T) (independent bonds) at T = 50", float(I.onsager_energy(50.0)), -2 * math.tanh(1 / 50), 5e-3)

# ---------------------------------------------------------------------------------------------- exact, finite lattice
for t in (1.0, 2.0, 3.5):
    z = e1 = e2 = m1 = 0.0
    for s in itertools.product((1, -1), repeat=4):            # 2x2 periodic: every bond counted twice
        g = np.array(s).reshape(2, 2)
        e = -float((g * np.roll(g, 1, 0) + g * np.roll(g, 1, 1)).sum())
        w = math.exp(-e / t)
        z, e1, e2, m1 = z + w, e1 + w * e, e2 + w * e * e, m1 + w * abs(g.sum())
    got = I.enumerate_lattice(2, [t])[0]
    near(f"2x2 by hand: <e> at T = {t}", got[0], e1 / z / 4, 1e-12)
    near(f"2x2 by hand: <|m|> at T = {t}", got[1], m1 / z / 4, 1e-12)
    near(f"2x2 by hand: c at T = {t}", got[2], (e2 / z - (e1 / z) ** 2) / (t * t * 4), 1e-10)
ex4 = I.enumerate_lattice(4, [1.0, 2.27, 4.0])
check("4x4: the energy rises with T, |m| falls", ex4[0, 0] < ex4[1, 0] < ex4[2, 0] and ex4[0, 1] > ex4[1, 1] > ex4[2, 1], ex4)

# ---------------------------------------------------------------------------------------------- exact, chain
for t, h in ((1.0, 0.0), (0.7, 0.3), (2.0, -0.5)):
    n = 10
    z = mm = 0.0
    for s in itertools.product((1, -1), repeat=n):
        s = np.array(s)
        e = -float((s * np.roll(s, 1)).sum()) - h * s.sum()
        w = math.exp(-e / t)
        z, mm = z + w, mm + w * s.sum()
    k, x = 1 / t, h / t
    lam = [math.exp(k) * math.cosh(x) + sg * math.sqrt(math.exp(2 * k) * math.sinh(x) ** 2 + math.exp(-2 * k)) for sg in (1, -1)]
    near(f"chain: Z of 10 spins = λ₊¹⁰ + λ₋¹⁰ (T = {t}, H = {h})", z, lam[0] ** n + lam[1] ** n, 1e-10)
    if h != 0:
        r = I.chain(t, h)
        near(f"chain: m of 10 spins approaches the infinite chain (T = {t}, H = {h})", mm / z / n, float(r["m"]), 0.05)
for t in (0.5, 1.0, 3.0):
    r = I.chain(t)
    near(f"chain: e = -tanh(1/T) at T = {t}", float(r["u"]), -math.tanh(1 / t), 1e-7)
    near(f"chain: c = (1/T)²/cosh²(1/T) at T = {t}", float(r["c"]), (1 / t) ** 2 / math.cosh(1 / t) ** 2, 1e-4)
    near(f"chain: χ = e^(2/T)/T at T = {t}", float(r["chi"]), math.exp(2 / t) / t, 1e-6)
from stat_lab.pages.ising import chain_sample  # noqa: E402
smp = chain_sample(1.0, 0.0, n=2000, rows=20, seed=3)
corr = float((smp[:, 1:] * smp[:, :-1]).mean())
near("chain picture: neighbours agree as tanh(1/T) on average (drawn exactly)", corr, math.tanh(1.0), 0.03)

# ---------------------------------------------------------------------------------------------- Monte Carlo
for alg in ("metropolis", "wolff", "sw"):
    for t in (1.8, 2.27, 3.0):
        ex = I.enumerate_lattice(4, [t])[0]
        r = I.run(4, t, 30000, algorithm=alg, seed=11)[0].results()
        for q, col in (("e", 0), ("m", 1)):
            z = (r[q][0] - ex[col]) / r[q][1]
            check(f"Monte Carlo {alg}, 4x4, T = {t}: <{q}> within 4σ of the count of every state ({z:+.1f} σ)", abs(z) < 4, (r[q], ex[col]))
r = I.run(32, 1.5, 1500, seed=5)[0].results()
near("Metropolis, 32x32, T = 1.5: <|m|> close to Yang (finite size is small far below T_c)", r["m"][0], float(I.yang_magnetisation(1.5)), 3e-3)
near("Metropolis, 32x32, T = 1.5: <e> close to Onsager", r["e"][0], float(I.onsager_energy(1.5)), 3e-3)
r = I.run(32, 3.5, 1500, seed=5)[0].results()
near("Metropolis, 32x32, T = 3.5: <e> close to Onsager", r["e"][0], float(I.onsager_energy(3.5)), 0.01)
# odd lattices: the checkerboard fails across the periodic edge, so the classes must still have no neighbours
for L in range(3, 12):
    cl = I.checkerboard(L)
    ok = all(not (c & np.roll(c, 1, 0)).any() and not (c & np.roll(c, 1, 1)).any() for c in cl) and sum(int(c.sum()) for c in cl) == L * L
    check(f"update classes of an {L}x{L} lattice: no two neighbours in one class, every spin in one", ok)


def lnz_rows(L, b):
    """ln Z of the periodic L×L lattice from the row transfer matrix (2^L states), independent of the program."""
    st = np.array(list(itertools.product((1, -1), repeat=L)))
    tm = np.exp(b * ((st * np.roll(st, 1, 1)).sum(1)[:, None] + st @ st.T))
    return float(np.log(np.sum(np.linalg.eigvals(tm) ** L).real))


for L, t in ((5, 3.0), (5, 2.0), (7, 2.5)):
    want = -(lnz_rows(L, 1 / t + 1e-5) - lnz_rows(L, 1 / t - 1e-5)) / 2e-5 / (L * L)
    r = I.run(L, t, 20000, seed=4)[0].results()
    z = (r["e"][0] - want) / r["e"][1]
    check(f"Metropolis on an odd {L}x{L} lattice at T = {t}: <e> within 4σ of the row transfer matrix ({want:.5f}; {z:+.1f} σ)", abs(z) < 4, (r["e"], want))
near("row transfer matrix agrees with the count of every state (4x4, T = 2.27)", -(lnz_rows(4, 1 / 2.27 + 1e-5) - lnz_rows(4, 1 / 2.27 - 1e-5)) / 2e-5 / 16,
     float(I.enumerate_lattice(4, [2.27])[0][0]), 1e-6)

# estimators: values from the whole series, errors from a jackknife and the autocorrelation time
rng = np.random.default_rng(1)
for rho in (0.0, 0.5, 0.9):
    x = np.empty(200000)
    x[0] = 0.0
    noise = rng.normal(size=len(x))
    for i in range(1, len(x)):
        x[i] = rho * x[i - 1] + noise[i]
    want = 0.5 * (1 + rho) / (1 - rho)
    near(f"autocorrelation time of an AR(1) series with ρ = {rho}: (1+ρ)/(2(1−ρ))", I.tau_int(x), want, 0.08)
ser = I.Series(2.0, 4, rng.normal(-1.5, 0.2, 40000), rng.choice([-1.0, 1.0], 40000) * rng.uniform(0.6, 1.0, 40000))
r = ser.results()
near("c is N·var(e)/T² of the whole series", r["c"][0], 16 * float(np.var(ser.e)) / 4.0, 1e-9)
near("χ is N·var(|m|)/T of the whole series", r["chi"][0], 16 * float(np.var(np.abs(ser.m))) / 2.0, 1e-9)
near("error of <e> for independent samples: σ/√n", r["e"][1], 0.2 / math.sqrt(40000), 0.08)
check("no warning for independent samples", r["warn"] == (), r["warn"])
r = I.run(48, 2.3, 1000, seed=1)[0].results()
check("Metropolis at L = 48, T = 2.3, 1000 sweeps (the page's defaults moved to T_c): the program warns that c and χ cannot be trusted",
      r["warn"] == ("too_short",) and r["tau"][1] > 15, r["tau"])
ref = I.run(16, 2.3, 30000, algorithm="wolff", seed=21)[0].results()
check(f"long Wolff reference, L = 16, T = 2.3: short autocorrelation, no warning (τ = {ref['tau'][1]:.2f})", ref["warn"] == () and ref["tau"][1] < 3, ref["tau"])
for seed in (2, 3, 4):
    m = I.run(16, 2.3, 3000, seed=seed)[0].results()
    for q in ("chi", "c", "u4", "m"):
        z = (m[q][0] - ref[q][0]) / math.hypot(m[q][1], ref[q][1])
        check(f"Metropolis L = 16, T = 2.3, 3000 sweeps, seed {seed}: {q} = {m[q][0]:.4g} ± {m[q][1]:.2g} agrees with the long reference "
              f"{ref[q][0]:.4g} ± {ref[q][1]:.2g} ({z:+.1f} σ)", abs(z) < 4, (m[q], ref[q]))
a, b = I.run(16, 2.3, 200, seed=9)[0], I.run(16, 2.3, 200, seed=9)[0]
check("the same seed gives the same series", np.array_equal(a.e, b.e) and np.array_equal(a.m, b.m))
check("another seed gives another series", not np.array_equal(a.e, I.run(16, 2.3, 200, seed=10)[0].e))
r = I.run(16, 2.0, 400, h=0.5, seed=2)[0].results()
check("a field along +1 keeps the lattice magnetised", r["m"][0] > 0.95, r)
try:
    I.run(8, 2.0, 10, h=0.1, algorithm="wolff")
    check("Wolff refuses a field", False)
except ValueError:
    check("Wolff refuses a field", True)
calls = []
s, _ = I.run(8, 2.0, 1000, stopped=lambda: len(calls) > 5, every=lambda *a: calls.append(1))
check("a run stops when asked and keeps what it measured", 0 < len(s.e) < 1000, len(s.e))

# ---------------------------------------------------------------------------------------------- commands
for text, want in (("Ising başlat", {"page": "ising", "run": None}), ("sıcaklık 2,3", {"T": 2.3}), ("temperature 2.3", {"T": 2.3}),
                   ("tarama", {"kind": "scan"}), ("temperature scan start", {"kind": "scan", "run": None}), ("Wolff", {"algo": "wolff"}),
                   ("alan 0,1", {"H": 0.1}), ("L 64", {"L": 64}), ("tam sayım", {"kind": "exact"}), ("every state", {"kind": "exact"}),
                   ("zincir T 1.5", {"kind": "chain", "T": 1.5}), ("Swendsen Wang", {"algo": "sw"}), ("lattice L 24 wolff start", {"kind": "lattice", "L": 24, "algo": "wolff", "run": None})):
    check(f"command: {text}", dict(parse(text)) == want, parse(text))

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
        app = App(root)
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
        check(f"{lang}: the seed row is shown on the Ising tab", app.seed_row.winfo_ismapped())
        pg = app.page
        small = {"lattice": {"L": "24", "sweeps": "300"}, "scan": {"L": "8", "t_lo": "1.5", "t_hi": "3.5", "steps": "5", "sweeps": "300"},
                 "exact": {"sweeps": "3000"}, "chain": {}}
        for kind in pg.kinds:
            pg.set_kind(kind)
            pump(0.1)
            for k, v in small[kind].items():
                pg.put(k, v)
            app.seed_auto.set(False)
            app.seed_var.set("5")
            app.start()
            settle()
            head, rows, note = pg.table()
            check(f"{lang}/{kind}: runs, lists results and gives a table", pg.ready and app.failed is None and not errors and len(pg.info_lines) >= 3
                  and rows and len(rows[0]) == len(head) and note, (app.failed, errors, pg.info_lines))
            check(f"{lang}/{kind}: says what is calculated and what is a picture", pg.info_lines[0].startswith(("Hesap:", "Calculation:"))
                  and ("Gösterim:" in pg.info_lines[0] or "Picture:" in pg.info_lines[0]), pg.info_lines[0])
            check(f"{lang}/{kind}: the picture and the three graphs are drawn", app.view.image is not None and all(p.spec for p in app.plots))
            for q in (0.0, 0.5, 0.999):
                pg.seek(q)
            check(f"{lang}/{kind}: the slider moves through the run without an error", not errors and app.failed is None, errors)
        pg.set_kind("lattice")
        pg.put("L", "16")
        pg.put("sweeps", "300")
        app.start()
        settle()
        first = list(pg.series.e)
        app.start()
        settle()
        check(f"{lang}: the same seed repeats the run exactly", list(pg.series.e) == first)
        line = next(x for x in pg.info_lines if "Onsager" in x and ("⟨e⟩" in x))
        check(f"{lang}: the energy line names Onsager's value for comparison", shown(f"{float(I.onsager_energy(2.0)):.5f}", lang) in line, line)
        pg.put("H", "0.2")
        pg.put("algo", "wolff")
        try:
            app.start()
            refused = False
        except ValueError:
            refused = True
        pump(0.2)
        check(f"{lang}: Wolff with a field is refused with a sentence, not an error", app.failed is None and not errors and "Wolff" in app.status.cget("text"),
              (app.failed, errors, app.status.cget("text"), refused))
        pg.put("H", "0")
        pg.put("algo", "metropolis")
        pg.put("L", "256")
        pg.put("sweeps", "200000")
        app.start()
        pump(0.2)
        check(f"{lang}: a run that would take too long is refused before it starts", app.worker is None and app.failed is None and not errors, app.status.cget("text"))
        pg.put("L", "64")
        pg.put("sweeps", "50000")
        app.start()
        pump(0.3)
        app.stop()
        pump(0.5)
        check(f"{lang}: Stop ends a long run at once", (app.worker is None or not app.worker.is_alive()) and not errors and app.failed is None)
        app.command("tarama başlat" if lang == "tr" else "scan start")
        pump(0.2)
        check(f"{lang}: a command chooses the scan and starts it", pg.kind == "scan" and app.worker is not None, (pg.kind, app.worker))
        app.stop(quiet=True)
        app.close()
        try:
            root.destroy()
        except Exception:
            pass

print(f"\n{sum(results)}/{len(results)} passed")
sys.exit(0 if all(results) else 1)
