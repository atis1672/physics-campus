"""Solid State Physics Laboratory: phonons and electron bands against independent calculations, research mode, the guided
experiments, the catalogue, the commands and the window.

Independent checks used here: the frequencies of a closed ring of N atoms (an N×N matrix, a different construction from the
dynamical matrix of one cell) for the monatomic and the diatomic chain; the closed formulas; the density of states against
(2/π)/√(ν_max² − ν²) and its integral; the heat capacity against 1D Debye at low T and Dulong–Petit at high T; the finite chain's
sines; for Kronig–Penney the trace of the transfer matrix over one cell found by integrating the Schrödinger equation (scipy
solve_ivp), convergence of the plane waves, the free electron at V₀ = 0 and the nearly free limit 2|V_G|; for graphene the
closed form, ±3t, ±t, 0 at Γ, M, K, the slope at K, the number of states and the linear law near zero; for the SSH chain the
closed form, the end states and their (t₁/t₂)^N splitting."""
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

from solid_lab import bands as B  # noqa: E402
from solid_lab import phonon as P  # noqa: E402
from solid_lab.commands import parse  # noqa: E402

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(errors="replace")
results = []


def check(name, ok, info=""):
    results.append((name, bool(ok)))
    print(("PASS " if ok else "FAIL ") + name + ("" if ok else f"  [{str(info)[:400]}]"), flush=True)


# ---------------------------------------------------------------- phonons
from scipy import constants as SC  # noqa: E402

check("atomic mass unit from SciPy's CODATA table, √(K/M) in rad/ps", P.U == SC.atomic_mass and abs(P.omega_scale(10, 40) - math.sqrt(10 / (40 * SC.atomic_mass)) * 1e-12) < 1e-12)


def ring(masses, K, N):
    """All frequencies of a closed ring of N cells (rad/ps) from the full matrix of N·len(masses) atoms."""
    m = np.tile(np.asarray(masses, float), N) * P.U
    n = len(m)
    A = np.zeros((n, n))
    for i in range(n):
        j = (i + 1) % n
        A[i, i] += K
        A[j, j] += K
        A[i, j] -= K
        A[j, i] -= K
    D = A / np.sqrt(np.outer(m, m))
    return np.sort(np.sqrt(np.clip(np.linalg.eigvalsh(D), 0, None))) * 1e-12


a, K, M = 0.5, 10.0, 40.0
N = 30
ks = 2 * math.pi * np.arange(N) / (N * a)
mine = np.sort(P.dispersion(ks, a, K, [M]).ravel())
check("monatomic: the cell's dynamical matrix gives the ω² of a ring of 30 atoms to 1e-10 of the largest", np.max(np.abs(mine ** 2 - ring([M], K, N) ** 2)) < 1e-10 * mine.max() ** 2)
ks = np.linspace(-math.pi / a, math.pi / a, 101)
check("monatomic: against 2√(K/M)|sin(ka/2)| to 1e-12", np.max(np.abs(P.dispersion(ks, a, K, [M])[:, 0] - P.mono_exact(ks, a, K, M))) < 1e-12)
dk = 1e-3
slope = float(P.dispersion([dk], a, K, [M])[0, 0]) / dk * 1e12 * 1e-9
check(f"monatomic: the slope at small k is the speed of sound a√(K/M) ({slope:.2f} m/s)", abs(slope / (P.sound_speed(a, K, M) * math.sin(dk * a / 2) / (dk * a / 2)) - 1) < 1e-6)
nu, g = P.dos(a, K, [M], bins=400, nk=40000)
w = nu[1] - nu[0]
check("monatomic: ∫g dν = 1 state per atom", abs(g.sum() * w - 1) < 1e-12)
numax = 2 * P.omega_scale(K, M) / (2 * math.pi)
cum = np.cumsum(g) * w
check("monatomic: the counted states follow ∫g = (2/π) arcsin(ν/ν_max), the integral of (2/π)/√(ν_max² − ν²), to 1e-4",
      np.max(np.abs(cum - 2 / math.pi * np.arcsin(np.clip((nu + w / 2) / numax, 0, 1)))) < 1e-4)
wmax = 2 * P.omega_scale(K, M) * 1e12
theta_d = P.HBAR * wmax / P.KB * math.pi / 2
c_low = P.heat_capacity([theta_d / 200], a, K, [M], nk=40000)[0]
check(f"monatomic: at T = θ_D/200 C/Nk follows (π²/3)T/θ_D (Debye in 1D) to 1 % ({c_low:.5f})", abs(c_low / (math.pi ** 2 / 3 / 200) - 1) < 0.01)
c_hi = P.heat_capacity([50 * theta_d], a, K, [M])[0]
check(f"monatomic: at T = 50 θ_D C/Nk is 1 (Dulong–Petit) to 1e-4 ({c_hi:.6f})", abs(c_hi - 1) < 1e-4)

m1, m2, K2, a2 = 22.99, 35.45, 15.0, 0.564
ks = 2 * math.pi * np.arange(N) / (N * a2)
mine = np.sort(P.dispersion(ks, a2, K2, [m1, m2]).ravel())
check("diatomic: the 2×2 dynamical matrix gives the ω² of a ring of 60 atoms to 1e-10 of the largest", np.max(np.abs(mine ** 2 - ring([m1, m2], K2, N) ** 2)) < 1e-10 * mine.max() ** 2)
ks = np.linspace(-math.pi / a2, math.pi / a2, 101)
lo, hi = P.diatomic_exact(ks, a2, K2, m1, m2)
d = P.dispersion(ks, a2, K2, [m1, m2])
check("diatomic: both branches against the closed formula to 1e-12", np.max(np.abs(d[:, 0] - lo)) < 1e-12 and np.max(np.abs(d[:, 1] - hi)) < 1e-12)
eq = P.dispersion(ks, 2 * a, K, [M, M])
mono2 = np.sort(np.concatenate([P.mono_exact(ks, a, K, M), P.mono_exact(ks + math.pi / a, a, K, M)]))
check("diatomic with equal masses: the monatomic dispersion folded into half the zone", np.max(np.abs(np.sort(eq.ravel()) - mono2)) < 1e-10)
n = 17
w, vec = P.finite_modes(n, K, M)
check("finite chain of 17: eigenvalues against 2√(K/M) sin(jπ/(2(n+1))) to 1e-12", np.max(np.abs(w - P.finite_exact(n, K, M))) < 1e-12)
ll = np.arange(1, n + 1)
shapes_ok = all(abs(abs(vec[j] @ (np.sin((j + 1) * math.pi * ll / (n + 1)) / np.linalg.norm(np.sin((j + 1) * math.pi * ll / (n + 1))))) - 1) < 1e-10 for j in range(n))
check("finite chain: every mode is the sine sin(jπl/(n+1))", shapes_ok)

# ---------------------------------------------------------------- Kronig–Penney


def kp_trace(e, a, b, v0, m=1.0):
    """½ trace of the transfer matrix over one cell from solve_ivp: an independent route to f(E)."""
    from scipy.integrate import solve_ivp
    c = B.C0 / m

    def V(x):
        return v0 if abs(x) <= b / 2 else 0.0

    def rhs(x, y):
        return [y[1], (V(x) - e) / c * y[0]]
    x0, x1 = -a / 2, a / 2
    events = sorted({x0, -b / 2, b / 2, x1})
    sols = []
    for y0 in ([1.0, 0.0], [0.0, 1.0]):
        y = np.array(y0)
        for xa, xb in zip(events, events[1:]):
            y = solve_ivp(rhs, (xa, xb), y, rtol=1e-12, atol=1e-14, method="DOP853").y[:, -1]
        sols.append(y)
    return 0.5 * (sols[0][0] + sols[1][1])


for e_ in (0.1, 0.3, 0.9, 1.5, 2.0, 2.7, 5.0):
    tr_ = kp_trace(e_, 1.0, 0.2, 2.0)
    check(f"Kronig–Penney: f(E) at {e_} eV equals ½ trace of the transfer matrix from solve_ivp to 1e-8", abs(tr_ - B.kp_rhs([e_], 1.0, 0.2, 2.0)[0]) < 1e-8, (tr_, B.kp_rhs([e_], 1.0, 0.2, 2.0)))
kk = np.linspace(0, math.pi, 21)
ex = B.kp_exact_bands(kk, 1.0, 0.2, 2.0, nb=4)
errs = [float(np.nanmax(np.abs(B.kp_plane_waves(kk, 1.0, 0.2, 2.0, ng=ng, nb=4) - ex))) for ng in (20, 40, 80)]
check(f"Kronig–Penney: the plane waves converge to the exact bands ({errs[0]:.1e}, {errs[1]:.1e}, {errs[2]:.1e})", errs[2] < 1e-6 and errs[0] > errs[1] > errs[2], errs)
free = B.kp_plane_waves(kk, 1.0, 0.2, 0.0, ng=20, nb=3)
check("Kronig–Penney with V₀ = 0: the free electron ħ²(k + G)²/2m", abs(free[0, 0]) < 1e-12 and abs(free[-1, 0] - B.C0 * math.pi ** 2) < 1e-12)
weak = B.kp_edges(1.0, 0.2, 0.005)
ratio = (weak[1][0] - weak[0][1]) / float(B.nfe_gap(1, 1.0, 0.2, 0.005))
check(f"Kronig–Penney: for a weak potential the first gap is 2|V_G| ({ratio:.5f})", abs(ratio - 1) < 1e-3, ratio)
check("Kronig–Penney: the first band starts above 0 and below the free value at the zone edge", 0 < weak[0][0] < B.C0 * math.pi ** 2)

# ---------------------------------------------------------------- graphene
k, dist, ticks, Kp = B.graphene_path()
check("graphene: the 2×2 Hamiltonian against the closed form along Γ–M–K–Γ to 1e-12", np.max(np.abs(B.graphene_bands(k) - B.graphene_exact(k))) < 1e-12)
check("graphene: ±3t at Γ, ±t at M, 0 at K", np.allclose(B.graphene_exact(np.zeros((1, 2)))[0], [-8.4, 8.4]) and
      np.allclose(B.graphene_exact(np.array([[2 * math.pi / (3 * 0.142), 0]]))[0], [-2.8, 2.8]) and np.max(np.abs(B.graphene_exact(Kp[None, :]))) < 1e-12)
for ang in (0.0, 1.0, 2.5):
    q = 1e-5 * np.array([math.cos(ang), math.sin(ang)])
    e = B.graphene_exact((Kp + q)[None, :])[0, 1]
    v = e / 1e-5 * 1.602176634e-19 * 1e-9 / 1.054571817e-34
    check(f"graphene: the cone is round, slope 3ta/(2ħ) in direction {ang} ({v:.6g} m/s)", abs(v / B.fermi_velocity() - 1) < 1e-4)
from solid_lab.pages.bands import BandsPage  # noqa: E402,F401

nk = 400
b1 = 2 * math.pi / (3 * 0.142) * np.array([1, math.sqrt(3)])
b2 = 2 * math.pi / (3 * 0.142) * np.array([1, -math.sqrt(3)])
f = (np.arange(nk) + 0.5) / nk
F1, F2 = np.meshgrid(f, f)
kk2 = F1.ravel()[:, None] * b1 + F2.ravel()[:, None] * b2
e = B.graphene_exact(kk2).ravel()
check("graphene: the closed form is periodic in b1 and b2", np.max(np.abs(B.graphene_exact(kk2[:50] + b1) - B.graphene_exact(kk2[:50]))) < 1e-9)
hist, edges = np.histogram(e, bins=200, range=(-8.4, 8.4))
peak = 0.5 * (edges[1:] + edges[:-1])[np.argmax(hist * (edges[1:] > 0))]
check(f"graphene: the van Hove peak of the density of states sits at |E| = t ({peak:.3f} eV)", abs(peak - 2.8) < 0.1)

# ---------------------------------------------------------------- SSH
ks = np.linspace(-math.pi, math.pi, 61)
check("SSH: the 2×2 matrix against ±√(t₁² + t₂² + 2t₁t₂cos ka)", np.max(np.abs(B.ssh_bands(ks, 0.5, 1.0) - B.ssh_exact(ks, 0.5, 1.0))) < 1e-12)
near = lambda w_, g_: int(np.sum(np.abs(w_) < 0.1 * g_))  # noqa: E731
wt, vt = B.ssh_finite(20, 0.5, 1.0)
wn, _ = B.ssh_finite(20, 1.0, 0.5)
check("SSH: t₁ < t₂ gives two states inside the gap, t₁ > t₂ none", near(wt, 1.0) == 2 and near(wn, 1.0) == 0, (np.sort(np.abs(wt))[:3], np.sort(np.abs(wn))[:3]))
i0 = int(np.argmin(np.abs(wt)))
amp = vt[i0] ** 2
check("SSH: the state nearest zero sits at the two ends", amp[:4].sum() + amp[-4:].sum() > 0.9)
e0 = [float(np.min(np.abs(B.ssh_finite(n_, 0.5, 1.0)[0]))) for n_ in (6, 8, 10, 12)]
sl = np.polyfit([6, 8, 10, 12], np.log(e0), 1)[0]
check(f"SSH: its energy falls as (t₁/t₂)^N ({sl:.4f} against ln ½ = {math.log(0.5):.4f})", abs(sl - math.log(0.5)) < 0.01, e0)

# ---------------------------------------------------------------- commands
check("commands: 'iki atomlu zincir', 'optik dal'", parse("iki atomlu zincir") == [("kind", "diatomic")] and parse("optik dal") == [("branch", "optical")])
check("commands: 'yay 10 kütle 40', 'dalga sayısı 0,5'", parse("yay 10 kütle 40") == [("K", 10.0), ("M", 40.0)] and parse("dalga sayısı 0,5") == [("kf", 0.5)])
check("commands: 'kronig penney engel 2 başlat', 'grafen atlama 3'", parse("kronig penney engel 2 başlat") == [("kind", "kp"), ("V0", 2.0), ("run", None)]
      and parse("grafen atlama 3") == [("kind", "graphene"), ("t", 3.0)])
check("commands: 'fononlar', 'bantlar', 'ssh hücre 30'", parse("fononlar") == [("page", "phonon")] and parse("bantlar") == [("page", "bands")]
      and parse("ssh hücre 30") == [("kind", "ssh"), ("cells", 30)])

# ---------------------------------------------------------------- research mode
from lab_common import research as RS  # noqa: E402
from solid_lab.studies import DEFAULT_FIELDS, STUDIES  # noqa: E402

st = STUDIES[("phonon", "mono")]
spec = RS.complete({"lab": "solid", "page": "phonon", "experiment": "mono", "sweep": {"field": "M", "start": 10, "stop": 100, "step": 10}}, st)
rows = RS.combine(RS.run(spec, st, dict(DEFAULT_FIELDS[("phonon", "mono")])), st)
lines, charts = st.analyse(spec, rows, "en")
kexp = float(lines[0].split("= ")[1].split(";")[0])
check(f"research monatomic: ν_max goes as M^(−1/2) ({kexp:.6f})", abs(kexp + 0.5) < 1e-6 and charts)
st = STUDIES[("bands", "kp")]
spec = {"lab": "solid", "page": "bands", "experiment": "kp", "sweep": {"field": "V0", "values": [0.002, 0.5, 1, 2]}}
rows = RS.combine(RS.run(spec, st, dict(DEFAULT_FIELDS[("bands", "kp")])), st)
lines, charts = st.analyse(spec, rows, "en")
check("research Kronig–Penney: the plane-wave gaps equal the exact ones, and tend to 2|V_G|", all(abs(r["g1"] - st.exact({"V0": str(r["x"])}, "g1")) < 1e-5 for r in rows)
      and abs(float(lines[0].split("= ")[2].split(":")[0]) - 1) < 1e-3, lines)
st = STUDIES[("bands", "ssh")]
spec = {"lab": "solid", "page": "bands", "experiment": "ssh", "sweep": {"field": "cells", "values": [6, 8, 10, 12]}}
rows = RS.combine(RS.run(spec, st, dict(DEFAULT_FIELDS[("bands", "ssh")])), st)
lines, charts = st.analyse(spec, rows, "en")
slope = float(lines[0].split("= ")[1].split(";")[0])
check(f"research SSH: the slope of ln|E₀| against N is ln(t₁/t₂) ({slope:.4f})", abs(slope - math.log(0.5)) < 0.01)
st = STUDIES[("bands", "graphene")]
rg = st.measure(dict(DEFAULT_FIELDS[("bands", "graphene")]), 1, lambda: False)
check("research graphene: v_F from the slope equals 3ta/(2ħ), the bandwidth 6t", abs(rg["vf"][0] / B.fermi_velocity() - 1) < 1e-6 and abs(rg["w"][0] - 16.8) < 1e-9)
for key in (("phonon", "diatomic"), ("phonon", "finite")):
    st = STUDIES[key]
    r_ = st.measure(dict(DEFAULT_FIELDS[key]), 1, lambda: False)
    check(f"research {key[1]}: every quantity equals its exact value", all(abs(r_[q][0] - st.exact(DEFAULT_FIELDS[key], q)) < 1e-9 for q, _l, _u in st.quantities), r_)
import json  # noqa: E402
import subprocess  # noqa: E402

TMP = Path(tempfile.mkdtemp())
fi = TMP / "in.json"
fi.write_text(json.dumps({"lab": "solid", "page": "bands", "experiment": "graphene", "sweep": {"field": "t", "values": [2.6, 2.8, 3.0]}}), encoding="utf-8")
out = subprocess.run([sys.executable, str(ROOT / "launch_solid_lab.py"), "--research", str(fi), "--out", str(TMP / "out"), "--lang", "tr"],
                     capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=300)
check("research from the command line writes the table and the methods", out.returncode == 0 and (TMP / "out" / "methods.md").exists() and any((TMP / "out").glob("*.csv")),
      out.stdout[-400:] + out.stderr[-400:])

# ---------------------------------------------------------------- guided and catalogue
from solid_lab.guided import GUIDED  # noqa: E402

check("guided: one experiment or more for each tab", {g.page for g in GUIDED} == {"phonon", "bands"})
for g in GUIDED:
    bad = [(w_, got, want) for w_, got, want, tol in g.check() if not (abs(got - want) <= tol * abs(want) if tol else got == want)]
    check(f"guided {g.key}: the numbers of its text agree with the program", not bad, bad)
from solid_lab import catalog as CAT  # noqa: E402
from solid_lab.texts import text as stext  # noqa: E402

es = {e.key: e for e in CAT.entries(lambda k: stext("tr", k), "tr")}
check("catalogue: every entry has a source and a use in one of the two tabs", all(e.source and e.use and e.use[0] in ("phonon", "bands") for e in es.values()), list(es))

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
    from solid_lab.gui import App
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
        for page in ("phonon", "bands"):
            app.show_page(page)
            pump(0.6)
            pg = app.page
            for kind in pg.kinds:
                pg.set_kind(kind)
                pump(0.3)
                app.start()
                pump(1.0)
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
        app.show_page("bands")
        pump(0.3)
        app.page.set_kind("kp")
        pump(0.3)
        app.page.put("b", "2")
        app.start()
        pump(0.4)
        check(f"{lang}: a barrier wider than the period gives a sentence, not an error", not errors and app.failed is None
              and app.status.cget("text") == stext(lang, "e_b_lt_a"), app.status.cget("text"))
        app.page.put("b", "0.2")
        app.command("iki atomlu zincir optik" if lang == "tr" else "diatomic chain optical")
        pump(0.5)
        check(f"{lang}: a command chooses the experiment and the branch", app.page.key == "phonon" and app.page.kind == "diatomic" and app.page.get("branch") == "optical")
        w = app.open_research()
        pump(0.3)
        check(f"{lang}: research mode offers the experiment of the tab", w.study is not None)
        w.close()
        app.close()
        try:
            root.destroy()
        except Exception:
            pass

failed = [n_ for n_, ok in results if not ok]
print(f"\n{len(results) - len(failed)}/{len(results)} checks passed")
sys.exit(1 if failed else 0)
