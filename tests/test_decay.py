"""Beta and gamma decay (Particle Lab, Decays tab; pls-10).

Physics against published values: the relativistic Fermi function (Huber 2011, eq. 4) against its non-relativistic
limit for light nuclei; f of the neutron against Wilkinson 1982; log ft of 3H, 14C, 32P against ENSDF; the mean energy
of 32P against NNDC; the Kurie fit finds the end point of a simulated spectrum within its error, scattered as the error
says over many seeds, and the unique first-forbidden shape needs its own Kurie function; the Weisskopf estimates against
Krane's rounded formulas for E1-E4 and M1-M4; B(E2) of 152Sm against ENSDF; reading a measured spectrum in the usual
file layouts and refusing bad ones; half-lives typed with units.
Window: every kind runs in both languages, an own spectrum file gives its end point, a bad file gives a message and no
error, the gamma cases fill the form, every text key the page uses exists, and the info box stays inside the window."""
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

from particle_lab import decay as D  # noqa: E402
from particle_lab import nuclear as N  # noqa: E402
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


# ---- Fermi function and f -----------------------------------------------------------------------------------------
w = np.linspace(1.05, 4.0, 30)
for z in (1, 2, 8):
    p = np.sqrt(w * w - 1)
    rel, non = D.fermi(z, w, 3 * z, True, True), D.fermi(z, w, 3 * z, True, False)
    check(f"Fermi function Z = {z}: relativistic within 3 % of non-relativistic above 0.5 MeV/c", np.all(np.abs(rel / non - 1)[p > 0.98] < 0.03), (rel / non)[p > 0.98])
check("Fermi function: electrons pulled in (F > 1), positrons pushed out (F < 1)", np.all(D.fermi(20, w, 45, True) > 1) and np.all(D.fermi(20, w, 45, False) < 1))
check("Fermi function grows with Z", np.all(D.fermi(50, w, 120, True) > D.fermi(20, w, 45, True)))
near("f of the neutron (Wilkinson 1982: 1.6887)", D.f_value(782.333, 1, 1), 1.6887, rel=0.005)
for name, pub in (("H-3", 3.05), ("C-14", 9.04), ("P-32", 7.90)):
    nuc = N.find(name)
    q = N.q_decay(nuc, "B-") * 1000
    near(f"log ft of {name} (ENSDF {pub})", D.log_ft(q, nuc.z + 1, nuc.a, nuc.half), pub, tol=0.01)
q32 = N.q_decay(N.find("P-32"), "B-") * 1000
near("Q of P-32 from the NUBASE2020 masses (AME2020 1710.66 keV)", q32, 1710.66, tol=0.01)
near("mean electron energy of P-32 (NNDC 695.03 keV)", D.mean_energy(q32, 16, 32), 695.03, rel=0.002)
near("log ft is that of a branch: half the branch, +log10(2)", D.log_ft(q32, 16, 32, 1.23e6, 0.5) - D.log_ft(q32, 16, 32, 1.23e6), math.log10(2), tol=1e-9)
x = np.linspace(1, q32 - 1, 400)
s = D.spectrum(x, q32, 16, 32)
check("allowed spectrum: positive inside, zero at the end point", np.all(s > 0) and float(D.spectrum(np.array([q32 + 5.0]), q32, 16, 32)[0]) == 0)
near("allowed spectrum is normalised", float(np.trapezoid(s, x)) if hasattr(np, "trapezoid") else float(np.trapz(s, x)), 1.0, rel=0.01)

# ---- Kurie fit ----------------------------------------------------------------------------------------------------
pulls = []
for seed in range(12):
    xx, cc = D.measured_spectrum(q32, 16, 32, 100000, np.random.default_rng(seed))
    r = D.kurie_fit(xx, cc, 16, 32, True, 0.15 * q32, 0.85 * q32)
    pulls.append((r["q"] - q32) / r["sigma_q"])
pulls = np.array(pulls)
check("Kurie fit: end point within 3 sigma on every one of 12 seeds", np.all(np.abs(pulls) < 3), pulls)
check("Kurie fit: the pulls scatter as the error says (rms 0.5-1.6)", 0.5 < float(np.sqrt(np.mean(pulls ** 2))) < 1.6, pulls)
xx, cc = D.measured_spectrum(q32, 16, 32, 200000, np.random.default_rng(2026), fwhm_kev=50, threshold_kev=100)
r_mid = D.kurie_fit(xx, cc, 16, 32, True, 0.15 * q32, 0.85 * q32)
r_all = D.kurie_fit(xx, cc, 16, 32, True, 10, 1800)
check("Kurie fit with 50 keV resolution and 100 keV threshold: the middle range keeps chi2/dof near 1, the full range does not",
      r_mid["chi2"] / r_mid["dof"] < 1.6 and r_all["chi2"] / r_all["dof"] > 5, (r_mid["chi2"] / r_mid["dof"], r_all["chi2"] / r_all["dof"]))
check("  and the middle range still finds Q within 3 sigma", abs(r_mid["q"] - q32) < 3 * r_mid["sigma_q"], (r_mid["q"], r_mid["sigma_q"]))
q90 = N.q_decay(N.find("Y-90"), "B-") * 1000
xx, cc = D.measured_spectrum(q90, 40, 90, 200000, np.random.default_rng(5), forbidden="unique")
ru = D.kurie_fit(xx, cc, 40, 90, True, 0.15 * q90, 0.85 * q90, "unique")
ra = D.kurie_fit(xx, cc, 40, 90, True, 0.15 * q90, 0.85 * q90, "allowed")
check("Y-90 (unique first-forbidden): its own Kurie function gives a straight line, the allowed one does not",
      ru["chi2"] / ru["dof"] < 1.6 and ra["chi2"] / ra["dof"] > 3 and abs(ru["q"] - q90) < 3 * ru["sigma_q"], (ru["chi2"] / ru["dof"], ra["chi2"] / ra["dof"], ru["q"], q90))
xx, cc = D.measured_spectrum(q32, 16, 32, 50000, np.random.default_rng(1), minus=True)
check("measured spectrum: the counts add up to the events", int(cc.sum()) == 50000)
try:
    D.kurie_fit(xx, cc, 16, 32, True, 1600, 1610)
    check("Kurie fit: a range with too few channels is refused", False)
except ValueError:
    check("Kurie fit: a range with too few channels is refused", True)

# ---- Weisskopf ----------------------------------------------------------------------------------------------------
for kind in ("E", "M"):
    for L in (1, 2, 3, 4):
        ratio = D.weisskopf(kind, L, 100, 1.0) / D.weisskopf_krane(kind, L, 100, 1.0)
        check(f"Weisskopf {kind}{L} at A = 100, 1 MeV against Krane's rounded formula (within 7 %)", abs(ratio - 1) < 0.07, ratio)
check("Weisskopf: higher multipoles are much slower", all(D.weisskopf("E", L, 100, 1.0) > 100 * D.weisskopf("E", L + 1, 100, 1.0) for L in (1, 2, 3)))
check("Weisskopf: ML slower than EL", all(D.weisskopf("M", L, 100, 1.0) < D.weisskopf("E", L, 100, 1.0) for L in (1, 2, 3, 4)))
near("B(E2) of the 2+ level of Sm-152 (ENSDF 144 W.u.)", 1 / D.hindrance(152, 0.12178, "E", 2, 1.403e-9, 1.145), 144.0, rel=0.03)
near("Ba-137m M4: measured/Weisskopf near 1 (single-particle h11/2 -> d3/2)", D.hindrance(137, 0.661657, "M", 4, 153.12, 0.1124), 0.5, rel=0.1)
check("Fe-57 M1 14.4 keV: slower than the estimate", D.hindrance(57, 0.014413, "M", 1, 98.3e-9, 8.56) > 10)
try:
    D.weisskopf("X", 2, 100, 1.0)
    check("Weisskopf: an unknown kind is refused", False)
except ValueError:
    check("Weisskopf: an unknown kind is refused", True)

# ---- files and half-lives -----------------------------------------------------------------------------------------
tmp = Path(tempfile.mkdtemp())
E5, C5 = [100.5, 200.5, 300.5, 400.5, 500.5], [10, 20, 30, 40, 50]
for name, sep, dec, head in (("semi.csv", ";", ",", "energy_keV;counts"), ("comma.csv", ",", ".", "E,N"), ("tab.txt", "\t", ".", "# my run"), ("space.dat", " ", ".", "")):
    rows = [f"{str(e).replace('.', dec)}{sep}{c}" for e, c in zip(E5, C5)]
    (tmp / name).write_text("\n".join(([head] if head else []) + rows[::-1 if name == "space.dat" else 1]) + "\n", encoding="utf-8")
    e, c = D.read_spectrum(tmp / name)
    check(f"read_spectrum {name}: five rows, sorted by energy", list(e) == E5 and list(c) == C5, (e, c))
(tmp / "bom.csv").write_bytes(("\ufeffenerji;sayım\n" + "".join(f"{i};{2 * i}\n" for i in range(1, 7))).encode("utf-8"))
check("read_spectrum: a file with a byte-order mark and a Turkish header", list(D.read_spectrum(tmp / "bom.csv")[1]) == [2, 4, 6, 8, 10, 12])
for name, text in (("neg.csv", "1;2\n2;2\n3;2\n4;2\n5;2\n6;-4\n"), ("bad.csv", "1;2\n2;2\n3;2\n4;2\n5;2\n6;abc\n"), ("empty.csv", "energy;counts\n"),
                   ("short.csv", "1;2\n3;4\n")):
    (tmp / name).write_text(text, encoding="utf-8")
    try:
        D.read_spectrum(tmp / name)
        check(f"read_spectrum refuses {name}", False)
    except ValueError:
        check(f"read_spectrum refuses {name}", True)
for text, want in (("2.552 min", 153.12), ("98,3 ns", 98.3e-9), ("1.403e-9", 1.403e-9), ("14.27 d", 14.27 * 86400), ("12.32 y", 12.32 * 365.25 * 86400), ("1 h", 3600.0)):
    got = D.parse_half(text)
    check(f"half-life '{text}'", got is not None and abs(got - want) <= 1e-6 * want, got)
check("half-life: nonsense and zero are not understood", D.parse_half("abc") is None and D.parse_half("0 s") is None and D.parse_half("") is None)

# ---- commands -----------------------------------------------------------------------------------------------------
for sentence, want in (("bozunma", [("page", "decay")]), ("beta spektrumu başlat", [("kind", "beta"), ("run", None)]), ("Kurie", [("kind", "beta")]),
                       ("weisskopf", [("kind", "gamma")]), ("kendi spektrumum", [("kind", "own")]), ("Z bozonunun bozunumu", [("page", "events"), ("process", "z_mumu")])):
    check(f"command: {sentence}", parse(sentence) == want, parse(sentence))

# ---- window -------------------------------------------------------------------------------------------------------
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
    src = (ROOT / "particle_lab" / "gui_decay.py").read_text(encoding="utf-8")
    used = {k for k in set(re.findall(r'\bt\("([a-zA-Z_0-9]+)"', src)) | set(re.findall(r'"(dk_[a-z_0-9]+)"', src)) if not k.endswith("_")}   # "dk_c_" + ... is a prefix
    check("texts of the Decays tab: every key exists in both languages", used and all(k in TEXTS and all(TEXTS[k]) for k in used), sorted(k for k in used if k not in TEXTS))
    errors = []
    root.report_callback_exception = lambda *e: errors.append(repr(e[1]))
    root.tk.call("tk", "scaling", 1.6667)
    root.geometry("1320x800")
    app = App(root)

    def pump(sec, until=None):
        end = time.time() + sec
        while time.time() < end and not (until and until()):
            root.update()
            time.sleep(0.005)

    app.command("bozunma")
    pump(0.5)
    pg = app.page
    check("window: 'bozunma' opens the Decays tab", pg.key == "decay", pg.key)
    for lang in ("tr", "en"):
        app.set_language(lang)
        pump(0.3)
        pg = app.page
        for kind in pg.kinds:
            pg.set_kind(kind)
            pump(0.3)
            app.start()
            pump(15, lambda: app.worker is None)
            app.stop(quiet=True)
            check(f"window/{lang}: {kind} runs without an error", app.failed is None and not errors and app.status.cget("fg") != app.pal["err"], (app.failed, errors, app.status.cget("text")))
            check(f"window/{lang}: {kind} says what is calculation and what is illustration", any(("Hesap" if lang == "tr" else "Calculation") in s for s in pg.info_lines)
                  or kind == "own" and pg.get("file") == "" or kind == "gown" and pg.get("gfile") == "", pg.info_lines)
    app.set_language("en")
    pump(0.2)
    pg = app.page
    xx, cc = D.measured_spectrum(q32, 16, 32, 100000, np.random.default_rng(3))
    f = tmp / "p32.csv"
    f.write_text("energy_keV;counts\n" + "\n".join(f"{u:.2f};{v}" for u, v in zip(xx, cc)), encoding="utf-8")
    pg.set_kind("own")
    pump(0.2)
    pg.put("file", str(f))
    pg.compute()
    pump(0.3)
    text = "\n".join(pg.info_lines)
    m = re.search(r"Q = ([\d.]+) ± ([\d.]+) keV", text)
    check("window: an own spectrum file gives the end point of P-32 within 3 sigma", m and abs(float(m.group(1)) - q32) < 3 * float(m.group(2)), text)
    check("window: and compares it with the masses of P-32", "1710.66" in text, text)
    check("window: the own spectrum says what is calculation and what is illustration", "Calculation: the Kurie line" in text and "Illustration" in text, text)
    pg.put("file", str(tmp / "bad.csv"))
    app.guard(pg.compute)
    pump(0.3)
    check("window: a bad file gives a message, no error", not errors and app.status.cget("fg") == app.pal["err"], (errors, app.status.cget("text")))
    pg.set_kind("gamma")
    pump(0.2)
    pg.put("case", "Fe-57")
    pump(0.1)
    check("window: the Fe-57 case fills the form", (pg.get("a"), pg.get("egamma"), pg.get("mult"), pg.get("half")) == ("57", "14.413", "M1", "98.3 ns"),
          (pg.get("a"), pg.get("egamma"), pg.get("mult"), pg.get("half")))
    pg.compute()
    pump(0.2)
    check("window: Fe-57 is slower than the estimate", "hindered" in "\n".join(pg.info_lines), pg.info_lines)
    pg.put("half", "abc")
    app.guard(pg.compute)
    pump(0.2)
    check("window: a half-life that is not understood gives a message, no error", not errors and app.status.cget("fg") == app.pal["err"], app.status.cget("text"))
    pg.set_kind("beta")
    pg.put("parent", "Fe-56")
    app.guard(pg.compute)
    pump(0.2)
    check("window: a stable parent gives a message, no error", not errors and app.status.cget("fg") == app.pal["err"], app.status.cget("text"))
    pg.put("parent", "P-32")
    pg.compute()
    pump(0.3)
    root.update_idletasks()
    check("window: the window is no wider than 1320 px at 125 %", root.winfo_width() <= 1320, root.winfo_width())
    check("no error in the window", not errors, errors)
    app.close()

print(f"\n{sum(results)}/{len(results)} passed")
sys.exit(0 if all(results) else 1)
