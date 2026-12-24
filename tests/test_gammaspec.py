"""Gamma spectra in NaI(Tl) and HPGe (Particle Lab, Decays tab; pls-11).

Data: the NIST tables are read back at their own energies, NaI is the mass-weighted sum of Na and I, the edges of Ge and I
jump where NIST puts them, the partial coefficients match their tables and add up to the NIST total. Monte Carlo: the share of a narrow beam that
interacts is 1 - exp(-mu rho h); Klein-Nishina angles and energies follow the formula; energy is conserved; a very large
crystal absorbs nearly everything, a very small one only the photoelectric share. Spectra: the peak is at the line, its
width is the detector's resolution, the Compton edge, the single and double escape peaks and the Ge X-ray escape peak lie
where the formulas put them, the Co-60 sum peak grows as the source comes closer (about as the solid angle squared), the
fitted peak area is the number of full-energy events, the efficiency does not depend on activity or time, the same seed
gives the same spectrum. Files: energy-and-counts and counts-only layouts, bad files refused. Window: both kinds in both
languages, an own file gives its peaks and names the lines, the info says what is calculation and what is illustration."""
import os
import sys
import tempfile
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
os.environ["PHYSICS_CAMPUS_SETTINGS_DIR"] = tempfile.mkdtemp()
os.environ["PHYSICS_CAMPUS_LANG"] = "tr"

import dataclasses  # noqa: E402

import numpy as np  # noqa: E402

from particle_lab import gammaspec as G  # noqa: E402
from particle_lab.commands import parse  # noqa: E402

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(errors="replace")
results = []


def check(name, ok, info=""):
    results.append(bool(ok))
    print(("PASS " if ok else "FAIL ") + name + ("" if ok else f"  [{str(info)[:400]}]"), flush=True)


def near(name, got, want, rel=None, tol=None):
    ok = abs(got - want) <= (tol if tol is not None else rel * abs(want))
    check(f"{name}: {got:.6g} (expected {want:.6g})", ok)


# ---- data -------------------------------------------------------------------------------------------------------------
near("Ge at 1 MeV is NIST's 0.05727 cm2/g", float(G.mu_total(G.HPGE, 1000.0)[0]), 0.05727, rel=1e-6)
near("Ge at 100 keV is NIST's 0.5550 cm2/g", float(G.mu_total(G.HPGE, 100.0)[0]), 0.5550, rel=1e-6)
near("NaI at 1 MeV = 0.15337 Na + 0.84663 I (NIST 0.06100, 0.05841)", float(G.mu_total(G.NAI, 1000.0)[0]), 0.15337 * 0.06100 + 0.84663 * 0.05841, rel=1e-6)
near("mass fraction of Na in NaI", 22.98977 / (22.98977 + 126.90447), 0.15337, rel=1e-4)
near("Z/A of NaI", (11 + 53) / (22.98977 + 126.90447), G.NAI.za, rel=1e-4)
near("Z/A of Ge", 32 / 72.630, G.HPGE.za, rel=1e-4)
check("Ge K edge: the coefficient jumps about 7 times at 11.103 keV", 6.5 < G.mu_total(G.HPGE, 11.104)[0] / G.mu_total(G.HPGE, 11.102)[0] < 7.5,
      G.mu_total(G.HPGE, [11.102, 11.104]))
check("I K edge in NaI: a jump at 33.17 keV", G.mu_total(G.NAI, 33.18)[0] / G.mu_total(G.NAI, 33.16)[0] > 4)
# partial coefficients against the tables they come from (xraylib 4.3: Kissel photoelectric, Hubbell incoherent, EPDL97
# coherent; values read with xraylib in the cloud, xraylib itself is not needed here)
EL = {"Na": G.NAI.elems[0], "I": G.NAI.elems[1], "Ge": G.HPGE.elems[0]}
REF = {"Na": ((59.541, 0.053176), (661.657, 3.4245e-05), (999.0, 1.3723e-05), 0.1386, 0.01009),
       "I": ((59.541, 7.3625), (661.657, 0.010116), (999.0, 0.0041289), 0.11, 0.10734),
       "Ge": ((59.541, 1.8163), (661.657, 0.0017681), (999.0, 0.00071369), 0.12104, 0.050463)}
for name, (*pes, inc100, coh100) in REF.items():
    for e, want in pes:
        near(f"{name}: photoelectric at {e:g} keV (Kissel) cm2/g", float(G.element_partials(EL[name], e)[0][0]), want, rel=0.006)
    p, i, c, _ = G.element_partials(EL[name], 100.0)
    near(f"{name}: incoherent at 100 keV (Hubbell 1975) cm2/g", float(i[0]), inc100, rel=0.003)
    near(f"{name}: coherent at 100 keV (EPDL97) cm2/g", float(c[0]), coh100, rel=0.003)
near("NaI: photoelectric at 662 keV, 0.15337 Na + 0.84663 I (xraylib NaI 0.0085692)", float(G.partials(G.NAI, 661.657)[0][0]), 0.0085692, rel=0.006)
near("NaI: K share at the I edge from the photoelectric jump 35.08/5.809", G.NAI.kx[0][4], 1 - 5.809 / 35.08, rel=1e-9)
for cr in (G.NAI, G.HPGE):
    e = cr.parts[-1][1][0]
    e = e[(e >= 20) & (e <= 1250)]                   # NIST's own energies (between them its log-log interpolation is off by up to 3 %)
    pe, co, pa = G.partials(cr, e)
    total = pe + co + pa + G.mu_coherent(cr, e)
    worst = float(np.max(abs(total / G.mu_total(cr, e) - 1)))
    check(f"{cr.key}: photoelectric + incoherent + coherent + pair = NIST total within 0.3 % at NIST's energies from 20 keV to 1.25 MeV (worst {100 * worst:.2f} %)", worst < 0.003)
    e2 = np.array([1500.0, 2000.0, 3000.0])
    t2 = sum(G.partials(cr, e2)) + G.mu_coherent(cr, e2)
    worst = float(np.max(abs(t2 / G.mu_total(cr, e2) - 1)))
    check(f"{cr.key}: the same within 3 % at 1.5-3 MeV, Maximon pair without Coulomb correction (worst {100 * worst:.2f} %)", worst < 0.03)
    check(f"{cr.key}: coherent scattering is left out of the tracking (track = total - coherent within 0.3 % at 600 keV)",
          abs(float(G.mu_track(cr, 600.0)[0] + G.mu_coherent(cr, 600.0)[0]) / float(G.mu_total(cr, 600.0)[0]) - 1) < 0.003)
    pe, co, pa = G.partials(cr, e)
    e = np.geomspace(20, 3000, 60)
    pe, co, pa = G.partials(cr, e)
    check(f"{cr.key}: no pair production below 1022 keV, photoelectric dominates at 50 keV, Compton at 1 MeV",
          np.all(pa[e < 1021.9] == 0) and pe[np.argmin(abs(e - 50))] > co[np.argmin(abs(e - 50))] and co[np.argmin(abs(e - 1000))] > 5 * pe[np.argmin(abs(e - 1000))])
near("I: pair production at 1332.5 keV, Maximon formula written out separately (2.2040e-4 cm2/g)", float(G.pair_nuclear(1332.5, 53, 126.90447)[0]), 2.2040e-4, rel=1e-3)
check("NaI: pair production at 1332 keV is not zero, and is about 0.4 % of the total",
      0.002 < float(G.partials(G.NAI, 1332.492)[2][0] / G.mu_track(G.NAI, 1332.492)[0]) < 0.006)
near("Klein-Nishina at 662 keV on NaI (cm2/g)", float(G.klein_nishina(661.657, G.NAI.za)), 0.6022141 * 0.2564 * G.NAI.za, rel=0.005)

# full-energy efficiency at 25 cm against an independent Monte Carlo (own code, xraylib cross sections, photoelectric above
# 1 MeV as E^-1.6; 400 000 photons each, written for this check outside the program, Dec 25 2026)
INDEP = {("nai", 661.657): 2.423e-3, ("nai", 1332.492): 1.391e-3, ("hpge", 661.657): 1.036e-3, ("hpge", 1332.492): 6.351e-4}
rng_e = np.random.default_rng(25)
for (key, e), want in INDEP.items():
    cr = G.CRYSTALS[key]
    n = 200000
    pp, uu = G._entry(25.0, cr, n, rng_e)
    dep = np.zeros(n)
    G._transport(cr, pp, uu, np.full(n, e), np.arange(n), dep, rng_e)
    full = int((dep > e - 0.01).sum())
    got = G.solid_angle_fraction(cr, 25.0) * full / n
    near(f"{key} {e:g} keV at 25 cm: full-energy efficiency against the independent Monte Carlo (4 sigma)", got, want,
         tol=4 * got / np.sqrt(full) + 4 * want / np.sqrt(want / G.solid_angle_fraction(cr, 25.0) * 400000))

# ---- Monte Carlo pieces -----------------------------------------------------------------------------------------------
from scipy.integrate import quad  # noqa: E402

rng = np.random.default_rng(1)
for e in (100.0, 661.657, 1332.492):
    es = G._klein_nishina_sample(np.full(400000, e), rng)
    k = e / G.ME
    c = 1 - G.ME * (1 / es - 1 / e)

    def dsig(cc):
        p = 1 / (1 + k * (1 - cc))
        return 0.5 * p * p * (p + 1 / p - (1 - cc * cc))
    z = quad(dsig, -1, 1)[0]
    h, ed = np.histogram(c, bins=10, range=(-1, 1))
    want = np.array([quad(dsig, ed[i], ed[i + 1])[0] / z for i in range(10)]) * len(c)
    pulls = (h - want) / np.sqrt(want)
    check(f"Klein-Nishina sampling at {e:g} keV follows the formula in 10 angle bins (|pull| < 4)", np.all(np.abs(pulls) < 4), pulls)
    check("  and the scattered energy lies between the backscatter energy and E", es.min() >= G.backscatter(e) - 1e-9 and es.max() <= e + 1e-9)
u = rng.normal(size=(5000, 3))
u /= np.linalg.norm(u, axis=1)[:, None]
cc = rng.uniform(-1, 1, 5000)
v = G._rotate(u, cc, rng.uniform(0, 2 * np.pi, 5000))
check("rotation keeps the scattering angle and a unit length", np.allclose((u * v).sum(1), cc, atol=3e-3) and np.allclose(np.linalg.norm(v, axis=1), 1))
v = G._rotate(np.tile([0.0, 0.0, 1.0], (3, 1)), np.array([-0.9, 0.0, 0.9]), np.zeros(3))
check("rotation of a photon along +z by a backward angle points backward", np.allclose(v[:, 2], [-0.9, 0.0, 0.9]), v)

for cr in (G.NAI, G.HPGE):
    for e in (100.0, 661.657, 1332.492):
        n = 100000
        dep = np.zeros(n)
        G._transport(cr, np.zeros((n, 3)), np.tile([0.0, 0.0, 1.0], (n, 1)), np.full(n, e), np.arange(n), dep, np.random.default_rng(2))
        want = float(G.narrow_beam_fraction(cr, e)[0])
        near(f"{cr.key} {e:g} keV: share of a narrow beam that interacts = 1 - exp(-mu rho h)", float((dep > 0).mean()), want, tol=4 * np.sqrt(want * (1 - want) / n))
        check(f"{cr.key} {e:g} keV: no event leaves more than the photon's energy", dep.max() <= e + 1e-6)
big = dataclasses.replace(G.NAI, radius=200.0, height=400.0, kx=())
dep = np.zeros(20000)
G._transport(big, np.zeros((20000, 3)), np.tile([0.0, 0.0, 1.0], (20000, 1)), np.full(20000, 661.657), np.arange(20000), dep, np.random.default_rng(3))
check("a 4 m crystal absorbs at least 95 % of 662 keV photons fully (the rest backscatter out of the face)", (abs(dep - 661.657) < 1e-6).mean() > 0.95, (abs(dep - 661.657) < 1e-6).mean())
tiny = dataclasses.replace(G.HPGE, radius=0.01, height=0.02, kx=())
dep = np.zeros(400000)
G._transport(tiny, np.zeros((400000, 3)), np.tile([0.0, 0.0, 1.0], (400000, 1)), np.full(400000, 200.0), np.arange(400000), dep, np.random.default_rng(4))
pe, co, pa = G.partials(tiny, 200.0)
inter = dep > 0
near("a 0.2 mm Ge crystal: full absorption among interactions = photoelectric share", float((abs(dep[inter] - 200) < 1e-6).mean()), float(pe[0] / (pe + co + pa)[0]), tol=0.01)

# ---- spectra ----------------------------------------------------------------------------------------------------------
sp = G.simulate("Cs-137", "hpge", 10, np.random.default_rng(2026), 37000, 600)
sp2 = G.simulate("Cs-137", "hpge", 10, np.random.default_rng(2026), 37000, 600)
check("same seed, same spectrum", np.array_equal(sp.counts, sp2.counts))
r = G.fit_line(G.HPGE, sp.edges, sp.counts, 661.657)
near("HPGe: 662 keV peak at the line (keV)", r["centroid"], 661.657, tol=4 * r["d_centroid"] + 0.01)
near("HPGe: its width is the detector's resolution (keV)", r["fwhm"], float(G.fwhm(G.HPGE, 661.657)), tol=4 * r["d_fwhm"] + 0.02)
full = int(((sp.deposits > 661.657 - 1e-6) & (sp.deposits < 661.657 + 1e-6)).sum()) * sp.scale
near("HPGe: fitted area = full-energy events of the simulation", r["area"], full, tol=4 * r["d_area"])
x = 0.5 * (sp.edges[1:] + sp.edges[:-1])
ce = float(G.compton_edge(661.657))
below = sp.counts[(x > ce - 40) & (x < ce - 10)].mean()
above = sp.counts[(x > ce + 10) & (x < ce + 40)].mean()
check(f"HPGe: the continuum drops at the Compton edge {ce:.1f} keV", below > 2 * above, (below, above))
ba = G.fit_line(G.HPGE, sp.edges, sp.counts, 32.06)
check("HPGe: the barium X-rays at 32 keV make a peak", ba["area"] > 10 * ba["d_area"], ba)
sp = G.simulate("Cs-137", "nai", 10, np.random.default_rng(2026), 37000, 600)
r = G.fit_line(G.NAI, sp.edges, sp.counts, 661.657)
near("NaI: FWHM 7 % at 662 keV (keV)", r["fwhm"], 0.07 * 661.657, rel=0.03)
eff_nai = r["area"] / (37000 * 600 * 0.851)
check("NaI 3″×3″ at 10 cm, 662 keV: full-energy efficiency between 1 % and 1.6 % (bare crystal)", 0.010 < eff_nai < 0.016, eff_nai)
sp = G.simulate("Cs-137", "nai", 10, np.random.default_rng(7), 370000, 60)
r2 = G.fit_line(G.NAI, sp.edges, sp.counts, 661.657)
near("the efficiency does not depend on activity and time (10x activity, 1/10 time)", r2["area"] / (370000 * 60 * 0.851), eff_nai, rel=0.02)
n = 200000
dep = np.zeros(n)
G._transport(G.HPGE, np.zeros((n, 3)), np.tile([0.0, 0.0, 1.0], (n, 1)), np.full(n, 2614.5), np.arange(n), dep, np.random.default_rng(5))
for e, what in ((2614.5, "full-energy"), (2614.5 - G.ME, "single escape"), (2614.5 - 2 * G.ME, "double escape")):
    exact = int((abs(dep - e) < 1e-6).sum())
    nearby = int(((dep > e - 30) & (dep < e - 10)).sum())
    check(f"HPGe 2614.5 keV pencil beam: a {what} line at {e:.1f} keV stands above its surroundings", exact > 2 * nearby / 20 and exact > 100, (exact, nearby))
sums = []
for d in (2.0, 10.0):
    s = G.simulate("Co-60", "hpge", d, np.random.default_rng(6), 37000, 600)
    rs = G.peak_fit(s.edges, s.counts, 2505.72, 4.0, near=1.0)
    sums.append((rs["area"], G.solid_angle_fraction(G.HPGE, d)))
ratio = sums[0][0] / sums[1][0]
geom = (sums[0][1] / sums[1][1]) ** 2
check(f"Co-60 sum peak grows from 10 to 2 cm by {ratio:.0f} times, the order of (Ω₂/Ω₁₀)² = {geom:.0f} (intrinsic efficiency falls off axis)", 0.3 * geom < ratio < 1.2 * geom,
      (ratio, geom))
s = G.simulate("Am-241", "hpge", 5, np.random.default_rng(8), 37000, 600)
x = 0.5 * (s.edges[1:] + s.edges[:-1])
esc = 59.541 - 9.886
m = (x > esc - 1) & (x < esc + 1)
side = ((x > esc - 6) & (x < esc - 3)) | ((x > esc + 3) & (x < esc + 6))
check(f"HPGe Am-241: Ge X-ray escape peak at {esc:.2f} keV", s.counts[m].mean() > 3 * s.counts[side].mean(), (s.counts[m].mean(), s.counts[side].mean()))
check("HPGe resolution: 0.9 keV at 122 keV, 1.85 keV at 1332 keV (typical data sheets)", abs(G.fwhm(G.HPGE, 122) - 0.92) < 0.05 and abs(G.fwhm(G.HPGE, 1332.492) - 1.85) < 0.03)
check("solid angle of the front face at 25 cm: Ω/4π ≈ πr²/(4πd²)", abs(G.solid_angle_fraction(G.NAI, 25) / (3.81 ** 2 / (4 * 25 ** 2)) - 1) < 0.04)
check("a Gaussian on a flat background: fitted area within 2 % of the true 10000",
      abs(G.peak_fit(np.arange(0, 201.0), np.random.default_rng(9).poisson(50 + 10000 / (5 * np.sqrt(2 * np.pi)) * np.exp(-0.5 * ((np.arange(0.5, 200) - 100) / 5) ** 2)),
                     100, 20)["area"] / 10000 - 1) < 0.02)
try:
    G.peak_fit(np.arange(0, 201.0), np.random.default_rng(9).poisson(np.full(200, 50.0)), 100, 20, near=3)
    check("a flat spectrum: no peak", False)
except ValueError:
    check("a flat spectrum: no peak", True)

# ---- files ------------------------------------------------------------------------------------------------------------
tmp = Path(tempfile.mkdtemp())
cnt = np.random.default_rng(10).poisson(100, 64)
(tmp / "two.csv").write_text("E;N\n" + "\n".join(f"{i * 0.5:.1f};{c}".replace(".", ",") for i, c in enumerate(cnt)), encoding="utf-8")
edges, counts, cal = G.read_gamma(tmp / "two.csv")
check("read_gamma: energy and counts (decimal comma), calibrated", cal and len(counts) == 64 and abs(edges[1] - edges[0] - 0.5) < 1e-9 and list(counts) == list(cnt))
(tmp / "one.txt").write_text("# channel counts\n" + "\n".join(str(c) for c in cnt), encoding="utf-8")
edges, counts, cal = G.read_gamma(tmp / "one.txt")
check("read_gamma: counts alone, channel numbers as energy", not cal and abs(edges[0] + 0.5) < 1e-9 and list(counts) == list(cnt))
for name, text in (("mixed.txt", "1\n2\n3;4\n" + "5\n" * 20), ("neg.csv", "\n".join(f"{i};{-1 if i == 30 else 5}" for i in range(40))), ("short.csv", "1;2\n2;3\n"),
                   ("bad.csv", "\n".join(f"{i};x" for i in range(30)))):
    (tmp / name).write_text(text, encoding="utf-8")
    try:
        G.read_gamma(tmp / name)
        check(f"read_gamma refuses {name}", False)
    except ValueError:
        check(f"read_gamma refuses {name}", True)

# ---- commands ---------------------------------------------------------------------------------------------------------
for sentence, want in (("gama spektrumu başlat", [("kind", "gspec"), ("run", None)]), ("HPGe", [("kind", "gspec")]), ("kendi gama spektrumum", [("kind", "gown")]),
                       ("gama", [("beam", "gamma")])):
    check(f"command: {sentence}", parse(sentence) == want, parse(sentence))

# ---- window -----------------------------------------------------------------------------------------------------------
try:
    import tkinter as tk
    root = tk.Tk()
except Exception as exc:
    root = None
    print(f"SKIP window ({exc})")
if root is not None:
    import re

    from particle_lab.gui import App
    from particle_lab.texts import T as TEXTS
    src = (ROOT / "particle_lab" / "gui_gamma.py").read_text(encoding="utf-8")
    used = set(re.findall(r'\bt\("([a-zA-Z_0-9]+)"', src)) | set(re.findall(r'"(dk_[a-z_0-9]+|dp_[a-z_0-9]+)"', src))
    check("texts of the gamma kinds: every key exists in both languages", used and all(k in TEXTS and all(TEXTS[k]) for k in used), sorted(k for k in used if k not in TEXTS))
    errors = []
    root.report_callback_exception = lambda *e: errors.append(repr(e[1]))
    app = App(root)

    def pump(sec, until=None):
        end = time.time() + sec
        while time.time() < end and not (until and until()):
            root.update()
            time.sleep(0.005)
    app.command("gama spektrumu")
    pump(0.3)
    pg = app.page
    check("window: 'gama spektrumu' opens the gamma spectrum kind of the Decays tab", pg.key == "decay" and pg.kind == "gspec", (pg.key, pg.kind))
    check("window: the gamma spectrum shows the seed, the gamma transition does not", app.seed_row.winfo_manager() != "" and (pg.set_kind("gamma") or True)
          and not app.seed_row.winfo_manager())
    for lang in ("tr", "en"):
        app.set_language(lang)
        pump(0.2)
        pg = app.page
        for src_, det in (("Cs-137", "nai"), ("Co-60", "hpge"), ("Ba-133", "hpge"), ("Na-22", "nai")):
            pg.set_kind("gspec")
            pg.put("gsource", src_)
            pg.put("detector", det)
            app.start()
            pump(20, lambda: app.worker is None)
            app.stop(quiet=True)
            text = "\n".join(pg.info_lines)
            check(f"window/{lang}: {src_} with {det} runs, fits its lines and says what is calculation", app.failed is None and not errors
                  and ("Hesap:" if lang == "tr" else "Calculation:") in text and text.count("keV") > 4, (app.failed, errors, text[:300]))
    app.set_language("en")
    pump(0.2)
    pg = app.page
    sp = G.simulate("Co-60", "hpge", 10, np.random.default_rng(11), 37000, 600)
    f = tmp / "co60.txt"
    f.write_text("\n".join(str(c) for c in sp.counts), encoding="utf-8")
    pg.set_kind("gown")
    pg.put("gfile", str(f))
    pg.put("detector", "hpge")
    pg.put("cal_a", "0.125")
    pg.put("cal_b", "0.25")
    pg.compute()
    pump(0.2)
    text = "\n".join(pg.info_lines)
    check("window: an own HPGe spectrum (counts alone, calibrated by a + b·channel) gives both Co-60 peaks and names them",
          "Co-60, 1173.23 keV" in text and "Co-60, 1332.49 keV" in text and "energy = 0.125 + 0.25·channel" in text, text)
    check("window: and says what is calculation and what is illustration", "Calculation:" in text and "Illustration:" in text, text)
    pg.put("peaks", "1332.5")
    pg.compute()
    pump(0.2)
    check("window: typed peak energies fit just those", sum(1 for s in pg.info_lines if s.startswith("Peak")) == 1, pg.info_lines)
    pg.put("peaks", "abc")
    app.guard(pg.compute)
    pump(0.2)
    check("window: peak energies that are not numbers give a message, no error", not errors and app.status.cget("fg") == app.pal["err"], app.status.cget("text"))
    pg.put("peaks", "")
    pg.put("gfile", str(tmp / "bad.csv"))
    app.guard(pg.compute)
    pump(0.2)
    check("window: a bad file gives a message, no error", not errors and app.status.cget("fg") == app.pal["err"], app.status.cget("text"))
    check("no error in the window", not errors, errors)
    app.close()

print(f"\n{sum(results)}/{len(results)} passed")
sys.exit(0 if all(results) else 1)
