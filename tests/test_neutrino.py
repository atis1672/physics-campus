"""Neutrino oscillations (Particle Lab, Neutrinos tab; pls-15).

Physics: the PMNS matrix is unitary and built from the NuFIT 6.0 numbers; vacuum probabilities agree with the textbook sum
over mass splittings (written here independently); probabilities in matter agree with an independent numerical solution of
the Schrödinger equation (scipy's solve_ivp); probabilities add up to one; CPT holds in vacuum; with theta12 = theta13 = 0
three flavours reduce to two; the two-flavour matter angle reaches maximal mixing at the MSW resonance; the first maxima fall
where T2K and DUNE put their beams and where JUNO sits for the solar term; averaging over an energy band damps fast
oscillations to their mean. Window: both kinds in both languages, presets and commands, the info says what is calculation
and what is illustration, the tab is in the Nuclei group of the tab row; on the first drawing of the Scattering and Neutrinos tabs
no legend lies on a curve (light and dark, Turkish and English)."""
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
from scipy.integrate import solve_ivp  # noqa: E402

from lab_common.decimals import shown  # noqa: E402
from particle_lab import neutrino as NU  # noqa: E402
from particle_lab.commands import parse  # noqa: E402

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(errors="replace")
results = []


def check(name, ok, info=""):
    results.append(bool(ok))
    print(("PASS " if ok else "FAIL ") + name + ("" if ok else f"  [{str(info)[:400]}]"), flush=True)


# ---- parameters -----------------------------------------------------------------------------------------------------
check("NuFIT 6.0 (IC19) normal ordering as in its table 1", NU.NUFIT["normal"] == (0.307, 0.561, 0.02195, 177.0, 7.49e-5, 2.534e-3))
check("NuFIT 6.0 (IC19) inverted ordering as in its table 1", NU.NUFIT["inverted"] == (0.308, 0.562, 0.02224, 285.0, 7.49e-5, -2.510e-3))
io = NU.Mixing.ordering("inverted")
check("inverted ordering: NuFIT gives dm32, dm31 = dm32 + dm21", abs(io.dm31 - (-2.510e-3 + 7.49e-5)) < 1e-12, io.dm31)
for name in ("normal", "inverted"):
    u = NU.Mixing.ordering(name).pmns()
    check(f"{name}: the PMNS matrix is unitary", np.abs(u @ u.conj().T - np.eye(3)).max() < 1e-14)
    m = NU.Mixing.ordering(name)
    check(f"{name}: |U_e3|^2 = sin^2 theta13", abs(abs(u[0, 2]) ** 2 - m.s13) < 1e-14)
    check(f"{name}: J (Jarlskog) from U equals the angle formula", abs(np.imag(u[0, 0] * u[1, 1] * np.conj(u[0, 1]) * np.conj(u[1, 0]))
          - (math.sqrt(m.s12 * (1 - m.s12) * m.s23 * (1 - m.s23) * m.s13) * (1 - m.s13) * math.sin(math.radians(m.delta_deg)))) < 1e-14)


# ---- vacuum: the textbook formula, written here on its own ----------------------------------------------------------
def textbook(m, a, b, l_km, e_gev, anti=False):
    u = m.pmns().conj() if anti else m.pmns()
    d = (0.0, m.dm21, m.dm31)
    p = float(a == b)
    for i in range(3):
        for j in range(i):
            x = np.conj(u[a, i]) * u[b, i] * u[a, j] * np.conj(u[b, j])
            ph = 1.26693 * (d[i] - d[j]) * l_km / e_gev
            p += -4 * x.real * math.sin(ph) ** 2 + 2 * x.imag * math.sin(2 * ph)
    return p


worst = 0.0
for name in ("normal", "inverted"):
    m = NU.Mixing.ordering(name)
    for a in range(3):
        for anti in (False, True):
            for l_km, e in ((295, 0.6), (1300, 2.5), (52.5, 0.004), (12700, 8.0)):
                p = NU.probabilities(m, NU.FLAVOURS[a], l_km, e, 0.0, anti)
                worst = max(worst, max(abs(p[b] - textbook(m, a, b, l_km, e, anti)) for b in range(3)))
check("vacuum: every probability equals the textbook sum over splittings (2 orderings, 3 flavours, nu and anti, 4 baselines)", worst < 1e-12, worst)
m = NU.Mixing.ordering()
check("vacuum: CPT, P(numu -> nue) = P(anti nue -> anti numu)", abs(NU.probabilities(m, "mu", 1300, 2.5)[0] - NU.probabilities(m, "e", 1300, 2.5, 0, True)[1]) < 1e-12)
p = NU.probabilities(m, "mu", np.array([10, 300, 1300, 5000.0]), np.array([0.3, 0.6, 2.5, 10.0]), 2.8)
check("matter: the three probabilities add up to one", np.abs(p.sum(-1) - 1).max() < 1e-12)


# ---- matter: an independent numerical solution ----------------------------------------------------------------------
def ode(m, a, l_km, e_gev, rho, anti=False):
    u = m.pmns().conj() if anti else m.pmns()
    h = (u * np.array([0.0, m.dm21, m.dm31])) @ u.conj().T
    v = 7.6324e-5 * rho * e_gev * (-1 if anti else 1)                # 2 sqrt(2) G_F N_e E for Y_e = 1/2, eV^2
    h[0, 0] += v
    k = 2 * 1.26693 / e_gev                                           # rad per km per eV^2
    y0 = np.zeros(3, complex)
    y0[a] = 1
    s = solve_ivp(lambda _x, y: -1j * k * (h @ y), (0, l_km), y0, rtol=1e-11, atol=1e-13, method="DOP853")
    return np.abs(s.y[:, -1]) ** 2


worst = 0.0
for name in ("normal", "inverted"):
    m = NU.Mixing.ordering(name)
    for anti in (False, True):
        for l_km, e, rho in ((1300, 2.5, 2.848), (810, 2.0, 2.84), (7000, 6.0, 4.5)):
            worst = max(worst, float(np.abs(NU.probabilities(m, "mu", l_km, e, rho, anti) - ode(m, 1, l_km, e, rho, anti)).max()))
check("matter: the exact solution agrees with solve_ivp (2 orderings, nu and anti, 3 baselines)", worst < 1e-7, worst)

# ---- limits ---------------------------------------------------------------------------------------------------------
m2 = NU.Mixing(s12=0.0, s23=0.5, s13=0.0, delta_deg=0.0, dm21=7.5e-5, dm31=2.5e-3)
ls, es = np.array([100, 295, 810, 1300.0]), np.array([0.5, 0.6, 2.0, 2.5])
three = NU.probabilities(m2, "mu", ls, es)[:, 2]
two = NU.two_flavour(1.0, 2.5e-3 - 7.5e-5, ls, es)                     # nu_mu and nu_tau are then made of nu_2 and nu_3: dm32
check("three flavours with theta12 = theta13 = 0 are two flavours (mu -> tau, splitting dm32)", np.abs(three - two).max() < 1e-12, np.abs(three - two).max())
c2 = math.cos(2 * math.asin(math.sqrt(0.1)))
s22 = 1 - c2 ** 2
eres = NU.resonance_gev(2.5e-3, c2, 3.0)
lm = math.pi / 2 * eres / (1.26693 * 2.5e-3 * math.sqrt(s22))                  # first maximum of the matter oscillation at resonance
check("two flavours: at the MSW resonance mixing is maximal (P reaches 1)", abs(NU.two_flavour(s22, 2.5e-3, lm, eres, 3.0) - 1) < 1e-9, NU.two_flavour(s22, 2.5e-3, lm, eres, 3.0))
check("two flavours: antineutrinos see no resonance in the same case", NU.two_flavour(s22, 2.5e-3, lm, eres, 3.0, anti=True) < 0.2)

# ---- published set-ups ------------------------------------------------------------------------------------------------
m = NU.Mixing.ordering()
e1 = lambda l_km: 1.26693 * m.dm31 * l_km / (math.pi / 2)  # noqa: E731
check("T2K: first maximum at 295 km is at 0.60 GeV, where its off-axis beam peaks", abs(e1(295) - 0.60) < 0.01, e1(295))
check("DUNE: first maximum at 1300 km is at 2.66 GeV (beam chosen for about 2.5 GeV)", abs(e1(1300) - 2.66) < 0.01, e1(1300))
esol = 1.26693 * m.dm21 * 52.5 / (math.pi / 2) * 1000
check("JUNO: 52.5 km is at the first maximum of the solar term for 3.2 MeV (reactor spectrum 2-8 MeV)", 3.0 < esol < 3.4, esol)
es = np.linspace(0.002, 0.008, 200)
pee = NU.probabilities(m, "e", 1.65, es, 0.0, True)[:, 0]
check("Daya Bay: the deepest deficit at 1.65 km is about sin^2 2theta13", abs((1 - pee.min()) - 4 * m.s13 * (1 - m.s13)) < 0.003, (1 - pee.min(), 4 * m.s13 * (1 - m.s13)))
pe = NU.averaged(m, "e", 180.0, np.array([0.004]), 0.0, True, 0.3)[0, 0]
mean = 1 - 0.5 * 4 * m.s12 * (1 - m.s12) * (1 - m.s13) ** 2 - 0.5 * 4 * m.s13 * (1 - m.s13)
check("KamLAND distance with a wide energy band: survival tends to its averaged value", abs(pe - mean) < 0.08, (pe, mean))
check("averaging with zero width is the plain probability", np.allclose(NU.averaged(m, "mu", 1300, np.array([2.5]), 2.8)[0], NU.probabilities(m, "mu", 1300, 2.5, 2.8)))

# ---- commands ---------------------------------------------------------------------------------------------------------
check("commands: 'DUNE nötrino başlat'", parse("DUNE nötrino başlat") == [("page", "neutrino"), ("nuexp", "dune"), ("run", None)], parse("DUNE nötrino başlat"))
check("commands: 'neutrino oscillation'", parse("neutrino oscillation") == [("page", "neutrino")], parse("neutrino oscillation"))
check("commands: Tokai to Kamioka is T2K, Daya Bay", parse("Tokai Kamioka") == [("nuexp", "t2k")] and parse("Daya Bay") == [("nuexp", "dayabay")])

# ---- window -----------------------------------------------------------------------------------------------------------
try:
    import tkinter as tk
    root = tk.Tk()
    root.tk.call("tk", "scaling", 1.6667)
except Exception as exc:
    root = None
    print(f"SKIP window ({exc})")
if root is not None:
    from particle_lab.gui import App
    errors = []
    root.report_callback_exception = lambda *e: errors.append(repr(e[1]))

    def pump(s=0.3):
        end = time.time() + s
        while time.time() < end:
            root.update()
            time.sleep(0.01)
    for lang in ("tr", "en"):
        if lang == "en":
            root = tk.Tk()
            root.tk.call("tk", "scaling", 1.6667)
            root.report_callback_exception = lambda *e: errors.append(repr(e[1]))
        app = App(root, "neutrino")
        app.set_language(lang)
        root.geometry("1320x774+0+0")
        pump()
        pg = app.page
        info = app.info_box.get("1.0", "end")
        check(f"{lang}: the tab opens on DUNE with its numbers", pg.key == "neutrino" and shown("0.0723", lang) in info and not errors and app.failed is None, (info[:200], errors))
        check(f"{lang}: the info says what is calculation and what is illustration", ("Hesap:" in info and "Gösterim:" in info) if lang == "tr" else ("Calculation:" in info and "Illustration:" in info))
        check(f"{lang}: the tab sits in the Nuclei group, the group row shows its three tabs",
              app.group == "g_nuclear" and all(app.tabs[k].winfo_ismapped() for k in ("nuclear", "decay", "neutrino")) and not app.tabs["matter"].winfo_ismapped())
        app.command("juno")
        pump()
        check(f"{lang}: 'juno' sets 52.5 km, 4 MeV, reactor antineutrinos", pg.get("l_km") == "52.5" and pg.get("anti") == "anti" and pg.get("initial") == "e", (pg.get("l_km"), pg.get("anti")))
        check(f"{lang}: the third graph compares both orderings for reactor neutrinos", app.plots[2].spec is not None and len(app.plots[2].spec["series"]) == 2)
        pg.set_kind("two")
        pump()
        check(f"{lang}: two flavours open with their numbers, no error", "sin² 2θ" in app.info_box.get("1.0", "end") and not errors and app.failed is None, errors)
        tbl = pg.table()
        check(f"{lang}: the table has energy and both probabilities", tbl is not None and tbl[0] == ["E_GeV", "P_appearance", "P_survival"] and len(tbl[1]) == 400)
        app.start()
        pump(1.0)
        check(f"{lang}: the animation runs and draws the neutrino", app.view.dots is not None and len(app.view.dots[0]) > 50 and not errors)
        app.show_page("matter")
        pump()
        check(f"{lang}: another group shows its own tabs", app.group == "g_matter" and app.tabs["crystal"].winfo_ismapped() and not app.tabs["neutrino"].winfo_ismapped())
        app.group_buttons["g_nuclear"].invoke()
        pump()
        check(f"{lang}: the group button goes back to the tab last open in it", app.page.key == "neutrino", app.page.key)
        app.close()
    try:
        root.destroy()
    except Exception:
        pass

    # ---- legends: on the first drawing of both new tabs no legend lies on a curve (1320 x 774, 125 %, light and dark, TR and EN)
    import json
    for theme in ("light", "dark"):
        for lang in ("tr", "en"):
            with open(os.path.join(os.environ["PHYSICS_CAMPUS_SETTINGS_DIR"], "settings.json"), "w", encoding="utf-8") as fh:
                json.dump({"theme": theme, "language": lang}, fh)
            os.environ["PHYSICS_CAMPUS_LANG"] = lang
            for page in ("scatter", "neutrino"):
                kinds = ("mott", "sizes") if page == "scatter" else ("three", "two")
                for kind in kinds:
                    root = tk.Tk()
                    root.tk.call("tk", "scaling", 1.6667)
                    app = App(root, page)
                    root.geometry("1320x774+0+0")
                    if app.page.kind != kind:
                        app.page.set_kind(kind)
                    pump(0.4)
                    bad = []
                    for i, g in enumerate(app.plots):
                        pts = getattr(g, "curve_pts", np.zeros((0, 2)))
                        for b in list(getattr(g, "legend_boxes", [])) + list(getattr(g, "mark_boxes", [])):
                            if b and len(pts) and ((pts[:, 0] >= b[0]) & (pts[:, 0] <= b[2]) & (pts[:, 1] >= b[1]) & (pts[:, 1] <= b[3])).any():
                                bad.append((i, g.spec["title"], b))
                    check(f"{theme} {lang} {page}/{kind}: no legend and no label of a dashed mark covers a curve", not bad and all(g.spec for g in app.plots), bad)
                    app.close()

print(f"\n{sum(results)}/{len(results)} passed")
sys.exit(0 if all(results) else 1)
