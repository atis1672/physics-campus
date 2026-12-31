"""Event reading on the Collisions and decays tab (pls-7).

Physics: the measured values scatter around the true ones by the errors they show (pulls); the mass from p and beta
comes back to the PDG mass; the time of flight tells pi and K apart below the closed-form limit and says so above it;
electrons stop in the EM calorimeter with E/p near 1, hadrons in the hadronic one with a worse resolution, muons leave a
small signal and reach the muon chambers, photons have no track, neutrinos leave nothing and show only as missing
transverse energy; invariant masses of measured particles give the PDG masses; W -> mu nu gives a transverse mass with
an edge at m_W and no fit; the histogram of a run draws no extra random numbers for the missing energy or the CSV.
Window: it opens beside the 3D view at 125 % in both languages and themes with every button inside, a click on a track
selects it, the guess and the answer, the invariant mass of the particles picked, both CSV files, the report notes, and
closing goes on with the events. Catalogue: names starting with the search come first; "stable" only in one language."""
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
import tkinter as tk  # noqa: E402
from tkinter import filedialog  # noqa: E402
from tkinter import font as tkfont  # noqa: E402

from lab_common.decimals import shown  # noqa: E402
from particle_lab import events as V  # noqa: E402
from particle_lab import readout as R  # noqa: E402
from particle_lab.particles import P  # noqa: E402

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(errors="replace")
results = []


def check(name, ok, info=""):
    results.append(bool(ok))
    print(("PASS " if ok else "FAIL ") + name + ("" if ok else f"  [{str(info)[:400]}]"), flush=True)


def no_dialog(*a, **k):
    raise AssertionError("a file dialog was opened")


filedialog.askopenfilename = filedialog.asksaveasfilename = no_dialog
GEV = 1e-3
M = {k: P[k].mass * GEV for k in P}
det = V.Detector()
rng = np.random.default_rng(11)


def p4(key, p, eta=0.0, phi=None):
    phi = rng.uniform(0, 2 * np.pi) if phi is None else phi
    pt = p / np.cosh(eta)
    return (float(np.hypot(p, M[key])), pt * np.cos(phi), pt * np.sin(phi), pt * np.sinh(eta))


def csv_rows(text):
    lines = [ln for ln in text.splitlines() if not ln.startswith("#")]
    head = lines[0].split(",")
    return [dict(zip(head, ln.split(","))) for ln in lines[1:]]


def many(key, p, n=600, eta=0.0):
    out = []
    for _ in range(n):
        q = p4(key, p, eta)
        out.append((R.read(key, q, rng, det), q))
    return out


# ---------------------------------------------------------------- time of flight: closed form and the program
for a, b, want in (("pi+", "K+", 1.31), ("K+", "p", 2.21)):
    lim = R.tof_limit(M[a], M[b])
    L = R.R_TOF
    dt = L / R.C_M_NS * (np.sqrt(1 + M[b] ** 2 / lim ** 2) - np.sqrt(1 + M[a] ** 2 / lim ** 2))
    check(f"time of flight: {a}/{b} limit {lim:.3f} GeV/c (expected {want})", abs(lim - want) < 0.01, lim)
    check(f"time of flight: at that momentum the exact time difference is 3 sigma (within 6 %, the limit takes p >> m)", abs(dt / (3 * R.SIGMA_T) - 1) < 0.06, dt / (3 * R.SIGMA_T))

# ---------------------------------------------------------------- pulls and masses
rows = many("mu-", 20.0)
pull = [(r.pt - np.hypot(q[1], q[2])) / r.pt_err for r, q in rows]
check("tracker: pT pulls of 20 GeV muons have a spread of 1", abs(np.std(pull) - 1) < 0.1 and abs(np.mean(pull)) < 0.15, (np.std(pull), np.mean(pull)))
check("muons above 2.5 GeV/c reach the muon chambers", all(r.layer == "muon" for r, _ in rows))
check("muons leave a small signal in the calorimeters (below 4 GeV)", max(r.energy for r, _ in rows) < 4.0)
check("a 1.5 GeV/c muon stops in the hadronic calorimeter", R.read("mu-", p4("mu-", 1.5), rng, det).layer == "hcal_mu")
k8 = many("K+", 0.8)
masses = [r.mass[0] for r, _ in k8 if r.mass]
check("kaons of 0.8 GeV/c: mass from p and beta gives the PDG mass (within 2 %)", len(masses) > 550 and abs(np.mean(masses) / M["K+"] - 1) < 0.02, np.mean(masses))
bpull = [(r.beta - (np.linalg.norm(q[1:]) / q[0])) / r.beta_err for r, q in k8]
check("time of flight: beta pulls have a spread of 1", abs(np.std(bpull) - 1) < 0.12, np.std(bpull))
check("kaons of 0.8 GeV/c: the time of flight rules out the pion", np.mean(["pi-" not in r.tof_allows for r, _ in k8]) > 0.99)
check("... and fits the kaon", np.mean(["K-" in r.tof_allows for r, _ in k8]) > 0.98)
k3 = many("K+", 3.0)
check("kaons of 3 GeV/c: the time of flight cannot tell pi, K and p apart", np.mean([R.verdict(r) == "hadrons_alike" for r, _ in k3]) > 0.8)
m2z = [abs(r.m2) / r.m2_err for r, _ in k3 if r.mass is None]
check("... and the mass is shown as m2, not told from zero", len(m2z) > 300 and np.median(m2z) < 2, len(m2z))
el = many("e-", 20.0)
ep = [r.energy / r.p for r, _ in el]
check("electrons stop in the EM calorimeter with E/p near 1", all(r.layer == "ecal" for r, _ in el) and abs(np.mean(ep) - 1) < 0.02, np.mean(ep))
epull = [(r.e_ecal - q[0]) / r.e_err for r, q in el]
check("EM calorimeter: energy pulls have a spread of 1", abs(np.std(epull) - 1) < 0.1, np.std(epull))
pi = many("pi+", 20.0)
spi = np.std([r.e_hcal / q[0] for r, q in pi])
check("pions stop in the hadronic calorimeter", all(r.layer == "hcal" for r, _ in pi))
check(f"hadronic resolution at 20 GeV ({spi:.3f}) is worse than the EM one ({np.std([r.e_ecal / q[0] for r, q in el]):.3f})", spi > 3 * np.std([r.e_ecal / q[0] for r, q in el]))
check("hadronic resolution at 20 GeV is 100 %/sqrt(E) (+) 5 % (within 12 %)", abs(spi / np.hypot(1 / np.sqrt(20), 0.05) - 1) < 0.12, spi)
g = R.read("gamma", p4("gamma", 30.0), rng, det)
check("a photon has no track and stops in the EM calorimeter", g.charge is None and g.pt is None and g.layer == "ecal" and g.e_ecal > 25)
check("a neutrino leaves nothing", R.read("nu", p4("nu", 30.0), rng, det).layer == "invisible")
check("a 0.2 GeV/c pion curls up in the tracker", R.read("pi+", p4("pi+", 0.2), rng, det).layer == "curled")
fwd = R.read("pi+", p4("pi+", 10.0, eta=2.2), rng, det)
check("|eta| > 1.6 is outside the acceptance and not measured", fwd.layer == "forward" and fwd.pt is None)
soft, _c = V.soft_tracks(4000, rng)
sr = [R.read("pi+", q, rng, det, main=False) for q in soft]
check("soft tracks: pT is measured exactly when there is a track (not outside the acceptance)", all((r.pt is None) == (r.layer == "forward") for r in sr),
      sorted({(r.layer, r.pt is None) for r in sr}))
ends = [r for r in sr if r.layer == "endcap"]
check(f"soft tracks: some leave through the end of the tracker before the time-of-flight layer ({len(ends)}): charge and pT, no beta",
      ends and all(r.charge is not None and r.pt is not None and r.beta is None for r in ends))
ev_soft = csv_rows(R.event_csv(sr[:400], V.PROCESSES["z_mumu"], det, 1, 1, (0.0, 0.0)))
check("event CSV: a charge is written exactly when a pT is", all((row["charge"] == "") == (row["pt"] == "") for row in ev_soft))
r1 = R.read("K+", (1.0, 0.5, 0.5, 0.2), np.random.default_rng([3, 4, 7]), det)
r2 = R.read("K+", (1.0, 0.5, 0.5, 0.2), np.random.default_rng([3, 4, 7]), det)
check("the same event stream gives the same reading", r1 == r2)

# ---------------------------------------------------------------- invariant masses of measured particles
for key, hyp, want, tol in (("z_mumu", "mu-", 91.1876, 0.01), ("phi", "K-", 1.01946, 0.005), ("jpsi", "mu-", 3.0969, 0.01)):
    run = V.Run(V.PROCESSES[key], seed=4)
    q, _v, _m, sig = run.more(1500)
    ms, pulls = [], []
    for ev in q[sig][:300]:
        rd = [R.read(d, ev[j], rng, det, j) for j, d in enumerate(run.proc.daughters)]
        if any(r.pt is None for r in rd):
            continue
        m, s = R.invariant_mass(rd, [hyp] * len(rd))
        ms.append(m)
        pulls.append((m - V._mass(ev.sum(0))) / s)
    check(f"{key}: invariant mass of the measured tracks, median {np.median(ms):.5g} (PDG {want})", abs(np.median(ms) / want - 1) < tol, np.median(ms))
    check(f"{key}: the error of the invariant mass matches its scatter (pull spread {np.std(pulls):.2f})", 0.7 < np.std(pulls) < 1.4, np.std(pulls))
run = V.Run(V.PROCESSES["phi"], seed=4)
q, *_ = run.more(400)
rd = [R.read(d, q[0][j], rng, det, j) for j, d in enumerate(run.proc.daughters)]
check("phi: with the pion mass the invariant mass comes out lower than with the kaon mass",
      R.invariant_mass(rd, ["pi-", "pi-"])[0] < R.invariant_mass(rd, ["K-", "K-"])[0] - 0.1)

# ---------------------------------------------------------------- W -> mu nu: missing energy and transverse mass
w = V.PROCESSES["w_munu"]
run = V.Run(w, seed=8)
q, vert, mt, sig = run.more(20000)
check("W: no peak is fitted", run.fit() is None)
check(f"W: the transverse mass has its edge at m_W (median {np.median(mt[sig]):.1f}, above 90 GeV: {np.mean(mt[sig] > 90):.3f})",
      55 < np.median(mt[sig]) < 80 and np.mean(mt[sig] > 90) < 0.05)
check("W: the histogram peaks just below m_W", 70 < run.edges[np.argmax(run.counts)] < 82, run.edges[np.argmax(run.counts)])
a, b = np.array([[30.0, 0.0]]), np.array([[-30.0, 0.0]])
check("transverse mass of back-to-back 30 GeV vectors is 60 GeV", abs(V.transverse_mass(a, b)[0] - 60) < 1e-9)
diff = []
for ev in q[sig][:300]:
    rd = [R.read("mu+", ev[0], rng, det, 0)]
    met, _phi = R.missing_et(rd, ev.sum(0), rng)
    diff.append(met - np.hypot(ev[1][1], ev[1][2]))
check(f"W: missing transverse energy follows the neutrino (mean difference {np.mean(diff):.2f} GeV, spread {np.std(diff):.2f})",
      abs(np.mean(diff)) < 1.5 and np.std(diff) < 2 * R.RECOIL, (np.mean(diff), np.std(diff)))
lines = V.display(w, q[0], vert[0], det, rng)
check("W: the neutrino draws no line in the detector", all(R.P[V.KEYS[ln["pid"]]].key != "nu" for ln in lines) and all("p4" in ln for ln in lines))

# ---------------------------------------------------------------- the run draws nothing extra from its stream
for key in ("z_mumu", "kshort"):
    a = V.Run(V.PROCESSES[key], seed=21)
    out = a.more(800)[2]
    b_rng = np.random.default_rng(21)
    raw, _vv, sg = V.generate(V.PROCESSES[key], 800, b_rng)
    got, ok = V.measure(raw, V.PROCESSES[key], det, b_rng)
    check(f"{key}: the masses of a run are those of generate + measure alone (missing energy and CSV use another stream)",
          np.array_equal(out, V._mass(got.sum(1))[ok]))
old = V.KEEP
V.KEEP = 50
small = V.Run(V.PROCESSES["z_mumu"], seed=3)
small.more(200)
small.more(200)
V.KEEP = old
check("the run keeps at most KEEP events for the CSV", small.kept_n == 50 and sum(len(k[0]) for k in small.kept) == 50, small.kept_n)

from particle_lab import commands as CMD  # noqa: E402
check("commands: 'W bozonu başlat' and 'W boson start' choose W -> mu nu", CMD.parse("W bozonu başlat") == CMD.parse("W boson start") == [("process", "w_munu"), ("run", None)])

# ---------------------------------------------------------------- CSV
run = V.Run(V.PROCESSES["z_mumu"], seed=5)
run.more(300)
text = R.run_csv(run)
body = [ln for ln in text.splitlines() if not ln.startswith("#")]
check("all events CSV: seed, field and counts in the header", "seed = 5" in text and "field = 2 T" in text and f"accepted = {run.accepted}" in text)
check("all events CSV: one row per muon of every accepted event", len(body) == 1 + 2 * run.accepted and body[0].startswith("event,particle,px"), len(body))
rd = [R.read(d, run.kept[0][1][0][j], rng, det, j) for j, d in enumerate(run.proc.daughters)]
ev_text = R.event_csv(rd, run.proc, run.det, 5, 17, (3.0, 0.5), {0: "μ"}, {1})
ev_rows = [ln.split(",") for ln in ev_text.splitlines() if not ln.startswith("#")]
check("event CSV: a row per particle, the guess, and true values only where the answer was shown",
      len(ev_rows) == 3 and ev_rows[1][21] == "μ" and ev_rows[1][22] == "" and ev_rows[2][22] == "mu-", ev_rows)
check("event CSV: event number, missing energy and seed in the header", "event = 17" in ev_text and "seed = 5" in ev_text and "missing transverse energy = 3" in ev_text)

# ---------------------------------------------------------------- catalogue (from the review of pls-6)
from lab_common import catalog as C  # noqa: E402
from particle_lab import catalog as PC  # noqa: E402

for lang, stable in (("tr", "kararlı"), ("en", "stable")):
    es = PC.entries(lambda k: k, lang)
    hits = C.find(es, "U-", None, lang)
    check(f"catalogue {lang}: names that start with the search come first (U-...)", hits and all(h.name.startswith("U-") for h in hits[:20])
          and [h.name.startswith("U-") for h in hits] == sorted([h.name.startswith("U-") for h in hits], reverse=True), [h.name for h in hits[:5]])
    u215 = C.details(next(e for e in es if e.name == "U-215"), lang)
    check(f"catalogue {lang}: a branch NUBASE gives no share for shows '?', not 0 % (U-215: B+ ?)", "B+ ?" in u215 and "B+ 0 %" not in u215, u215[:300])
    fe = next(e for e in es if e.name == "Fe-56")
    text_fe = C.details(fe, lang)
    check(f"catalogue {lang}: a stable nuclide reads only '{stable}'", fe.main == stable and "/" not in fe.main and "kararlı / stable" not in text_fe, (fe.main, text_fe[:200]))

# ---------------------------------------------------------------- window (125 %, both languages and themes)
from lab_common.settings import write_settings  # noqa: E402

errors = []


def wait_event(app, root, page, limit=30):
    t0 = time.time()
    while page.event is None and time.time() - t0 < limit:
        root.update()
        time.sleep(0.02)
    for _ in range(10):
        root.update()


def inside(widget, win):
    x, y, w, h = widget.winfo_rootx(), widget.winfo_rooty(), widget.winfo_width(), widget.winfo_height()
    return widget.winfo_ismapped() and x >= win.winfo_rootx() - 1 and y >= win.winfo_rooty() - 1 and x + w <= win.winfo_rootx() + win.winfo_width() + 1 \
        and y + h <= win.winfo_rooty() + win.winfo_height() + 1


# ---------------------------------------------------------------- one measurement: the held event shows what the run measured
from particle_lab.gui_readout import GUESS_KEY  # noqa: E402


def close(a, b, rel=2e-5):
    return abs(float(a) - float(b)) <= rel * max(abs(float(b)), 1e-3)


write_settings(theme="light")
os.environ["PHYSICS_CAMPUS_LANG"] = "en"
root = tk.Tk()
root.tk.call("tk", "scaling", 1.6667)
root.report_callback_exception = lambda *e: errors.append(repr(e[1]))
from particle_lab.gui import App  # noqa: E402
app = App(root)
root.update()
if app.lang != "en":
    app.set_language("en")
    root.update()
app.show_page("events")
root.update()
pg = app.page
tmp = Path(tempfile.mkdtemp())
for key in V.PROCESSES:
    for seed, keep in ((2026, None), (7, None), (11, 0)):
        if keep is not None:
            V.KEEP, old_keep = keep, V.KEEP
        app.stop(quiet=True)
        pg.put("process", key)
        app.seed_auto.set(False)
        app.seed_var.set(str(seed))
        app.start()
        wait_event(app, root, pg)
        w = pg.toggle_hold()
        root.update()
        ev = pg.event
        tag = f"{key} seed {seed}" + (" (after the CSV limit)" if keep is not None else "")
        main = [r for r in pg.readings if r.main]
        seen = [d for d in ev["proc"].daughters if d != "nu"]
        check(f"{tag}: the decay products are in the list, in order", [r.truth for r in main] == seen, ([r.truth for r in main], seen))
        for r in main:
            w.guesses[r.index] = R.NAME[r.truth]
        w.tree.selection_set([str(r.index) for r in main])
        root.update()
        w.show_mass(main)
        label = w.mass.cget("text")
        if ev["proc"].mt:
            mu = main[0]
            m_win = float(np.sqrt(max(2 * mu.pt * ev["met"][0] * (1 - np.cos(mu.phi - ev["met"][1])), 0)))
        else:
            m_win = R.invariant_mass(main, [GUESS_KEY[R.NAME[r.truth]] for r in main])[0]
        check(f"{tag}: with the right guesses the window gives the measured mass of the run ({m_win:.6g} = {ev['m']:.6g})", abs(m_win - ev["m"]) <= 1e-7 * ev["m"], (m_win, ev["m"]))
        shown = f"{ev['m']:.4g}"
        check(f"{tag}: the window and the 3D caption show the same number ({shown})", shown in label and shown in app.view.caption[0] and f"{ev['n']}" in app.view.caption[0],
              (label, app.view.caption))
        if keep is None:
            ev_csv = csv_rows((tmp / "e.csv").read_text(encoding="utf-8")) if w.save_event(str(tmp / "e.csv")) else []
            all_csv = csv_rows((tmp / "a.csv").read_text(encoding="utf-8")) if w.save_run(str(tmp / "a.csv")) else []
            mine = [r for r in all_csv if r["event"] == str(ev["n"])]
            dec = [r for r in ev_csv if r["from_decay"] == "1"]
            check(f"{tag}: the event is in All events as CSV under the same number", len(mine) == len(seen) and len(dec) == len(seen), (len(mine), len(dec), ev["n"]))
            if len(mine) == len(dec) == len(seen):
                check(f"{tag}: event CSV and All events CSV give the same momenta", all(close(a[c], b[c]) for a, b in zip(dec, mine) for c in ("px", "py", "pz")),
                      [(a["px"], b["px"]) for a, b in zip(dec, mine)])
                head = (tmp / "e.csv").read_text(encoding="utf-8")
                met_ev = float(head.split("missing transverse energy = ")[1].split(" GeV")[0])
                check(f"{tag}: ... the same missing energy and mass", close(met_ev, mine[0]["met"]) and close(mine[0]["mass"], ev["m"]), (met_ev, mine[0]["met"], mine[0]["mass"], ev["m"]))
        else:
            V.KEEP = old_keep
        w.close()
        root.update()
app.stop(quiet=True)
check("no error while holding every kind of event", app.failed is None and not errors, (app.failed, errors))
root.destroy()

for theme in ("light", "dark"):
    write_settings(theme=theme)
    for lang in ("tr", "en"):
        os.environ["PHYSICS_CAMPUS_LANG"] = lang
        root = tk.Tk()
        root.tk.call("tk", "scaling", 1.6667)
        root.report_callback_exception = lambda *e: errors.append(repr(e[1]))
        from particle_lab.gui import App  # noqa: E402
        from particle_lab.texts import T  # noqa: E402
        i = 0 if lang == "tr" else 1
        app = App(root)
        root.update()
        if app.lang != lang:
            app.set_language(lang)
            root.update()
        app.show_page("events")
        root.update()
        pg = app.page
        tag = f"{theme} {lang}"
        pg.toggle_hold()
        check(f"{tag}: nothing to hold before Start says so", pg.reader is None and app.status.cget("text") == T["ro_none"][i])
        pg.put("process", "phi")
        app.seed_auto.set(False)
        app.seed_var.set("2026")
        app.start()
        wait_event(app, root, pg)
        check(f"{tag}: an event shows", pg.event is not None, app.failed)
        w = pg.toggle_hold()
        root.update()
        root.update_idletasks()
        n_lines = sum(1 for ln in pg.lines if not ln.get("flight"))
        check(f"{tag}: holding opens the reading window, not modal, a row per particle", w is not None and w.alive() and root.grab_current() is None
              and len(w.tree.get_children()) == n_lines == len(pg.readings))
        held_text = app.status.cget("text")
        check(f"{tag}: the status line says the event is held, and it fits at 125 %", held_text == T["ro_held"][i].format(n=pg.event["n"])
              and tkfont.Font(root=root, font=app.status.cget("font")).measure(held_text) <= app.status.winfo_width(), (held_text, app.status.winfo_width()))
        check(f"{tag}: the line before Start fits too", tkfont.Font(root=root, font=app.status.cget("font")).measure(T["ro_none"][i]) <= app.status.winfo_width())
        check(f"{tag}: the button now goes on with the events", pg.hold_button.cget("text") == T["ro_go"][i] and not pg.running)
        check(f"{tag}: the window has the colours of the theme", root.winfo_rgb(w.win.cget("bg")) == root.winfo_rgb(app.pal["bg"]))
        btns = [c for f in w.win.winfo_children() if isinstance(f, tk.Frame) for c in f.winfo_children() if c.winfo_class() == "TButton"]
        check(f"{tag}: every button of the window is inside it at 125 %", len(btns) >= 5 and all(inside(b, w.win) for b in btns),
              [(b.cget("text"), b.winfo_rooty() + b.winfo_height(), w.win.winfo_rooty() + w.win.winfo_height()) for b in btns])
        check(f"{tag}: the window fits on the screen", w.win.winfo_rooty() + w.win.winfo_height() <= root.winfo_screenheight()
              and w.win.winfo_rootx() + w.win.winfo_width() <= root.winfo_screenwidth())
        v = app.view
        check(f"{tag}: the middle of the 3D view stays in sight", v.winfo_rootx() + v.winfo_width() / 2 > w.win.winfo_rootx() + w.win.winfo_width(),
              (v.winfo_rootx(), v.winfo_width(), w.win.winfo_rootx(), w.win.winfo_width()))
        heads = [w.tree.heading(c, "text") for c in w.tree["columns"]]
        check(f"{tag}: column headings in the language of the window", heads[2] == T["ro_col_pt"][i] and heads[3] == T["ro_col_layer"][i], heads)
        # a click on the end of a main track selects it
        main = [k for k, r in enumerate(pg.readings) if r.main]
        k = main[-1]
        pts = pg.lines[pg.read_line[k]]["pts"][:, [2, 0, 1]]
        px, py, _d = v.project(pts[-1], v.winfo_width(), v.winfo_height())
        others = [k2 for k2 in range(len(pg.readings)) if k2 != k]
        w.tree.selection_set(str(others[0]))
        root.update()
        pg.pick(float(px), float(py))
        root.update()
        check(f"{tag}: a click on a track selects it in the list", w.tree.selection() == (str(k),) or str(k) in w.tree.selection(), (w.tree.selection(), k))
        # guess both kaons, reveal, invariant mass
        w.tree.selection_set([str(x) for x in main])
        root.update()
        w.guess_box.set("K")
        w.set_guess()
        root.update()
        txt = w.mass.cget("text")
        m_shown = float(txt.split(":")[1].split("±")[0].replace(",", "."))
        check(f"{tag}: invariant mass of the two kaons with the kaon guess is the phi mass ({m_shown})", abs(m_shown - 1.0195) < 0.01, txt)
        check(f"{tag}: the answer is hidden until asked", "K⁺" not in w.info.get("1.0", "end") and "✓" not in str(w.tree.item(str(main[0]), "values")))
        w.reveal()
        root.update()
        vals = [str(w.tree.item(str(x), "values")[4]) for x in main]
        check(f"{tag}: after Show the answer each guess is marked right", all(T["ro_right"][i].split(":")[0] in s for s in vals), vals)
        rows_q = [(w.tree.item(str(r.index), "values")[1], w.tree.item(str(r.index), "values")[2]) for r in pg.readings if r.charge is not None]
        check(f"{tag}: in the list a charge stands exactly where a pT does", all((str(q) == "–") == (str(pt) == "–") for q, pt in rows_q), rows_q)
        check(f"{tag}: the last line of the details (the answer) is in sight", w.info.dlineinfo("end-1c linestart") is not None and w.info.yview()[1] >= 0.999,
              (w.info.yview(), w.info.cget("height")))
        check(f"{tag}: and the details give the true particle", "K⁺" in w.info.get("1.0", "end") or "K⁻" in w.info.get("1.0", "end"))
        tmp = Path(tempfile.mkdtemp())
        f1, f2 = w.save_event(str(tmp / "ev.csv")), w.save_run(str(tmp / "all.csv"))
        e_text = (tmp / "ev.csv").read_text(encoding="utf-8")
        check(f"{tag}: Save the event as CSV writes the held event with the seed", "seed = 2026" in e_text and e_text.count("\n") == 6 + 1 + len(pg.readings), e_text[:300])
        check(f"{tag}: All events as CSV writes the run", (tmp / "all.csv").read_text(encoding="utf-8").count(",K+,") == pg.run.kept_n)
        rep = __import__("lab_common.report", fromlist=["report"]).report(app)
        check(f"{tag}: the report gives the detector model, the formulas, the sources and the held event",
              T["ro_r_head"][i] in rep and R.RESOLUTIONS[1][i] in rep and R.FORMULAS[2] in rep and R.SOURCES in rep and T["ro_r_held"][i] in rep)
        n_before = pg.run.n
        w.close()
        for _ in range(40):
            root.update()
            time.sleep(0.03)
        check(f"{tag}: closing the window leaves the event and goes on", not pg.held and pg.reader is None and pg.hold_button.cget("text") == T["ro_hold"][i]
              and (pg.run.n > n_before or pg.run.n >= pg.total), (pg.held, pg.run.n, n_before))
        # W: transverse mass and the neutrino
        app.stop(quiet=True)
        pg.put("process", "w_munu")
        app.start()
        wait_event(app, root, pg)
        w = pg.toggle_hold()
        root.update()
        check(f"{tag}: W: the window gives the transverse mass", "m_T" in w.mass.cget("text"), w.mass.cget("text"))
        check(f"{tag}: W: the neutrino is not in the list", all(r.truth != "nu" for r in pg.readings))
        w.reveal_all()
        root.update()
        check(f"{tag}: W: with all answers the neutrino's true pT is shown beside the missing energy", T["ro_nu"][i].split(";")[0] in w.info.get("1.0", "end"))
        w.tree.selection_set(str(next(r.index for r in pg.readings if r.main)))
        root.update()
        check(f"{tag}: W: with the answer and the neutrino, the whole details box is in sight", w.info.yview()[1] >= 0.999, (w.info.yview(), w.info.cget("height")))
        btns = [c for f in w.win.winfo_children() if isinstance(f, tk.Frame) for c in f.winfo_children() if c.winfo_class() == "TButton"]
        check(f"{tag}: W: ... and every button is still inside the window", all(inside(b, w.win) for b in btns))
        check(f"{tag}: W: the caption says transverse mass", ("enine kütle" if lang == "tr" else "transverse mass") in v.caption[0], v.caption)
        w.close()
        root.update()
        app.stop(quiet=True)
        # two guided experiments on this tab: the sheet chooses
        gw = app.open_guided("tof")
        root.update()
        titles = list(gw.chooser["values"]) if gw.chooser is not None else []
        check(f"{tag}: the sheet of a tab with two guided experiments has a list of them", len(titles) == 2 and gw.chooser.get() == titles[1], titles)
        gw.chooser.current(0)
        gw.chooser.event_generate("<<ComboboxSelected>>")
        root.update()
        check(f"{tag}: choosing in the list shows that experiment", gw.g.key == "zpeak" and gw.g.title[i] in gw.box.get("1.0", "end"))
        gw.close()
        check(f"{tag}: no error in the window", app.failed is None and not errors, (app.failed, errors))
        app.close() if hasattr(app, "close") else root.destroy()
        try:
            root.destroy()
        except tk.TclError:
            pass

print(f"\n{sum(results)}/{len(results)} passed")
sys.exit(0 if all(results) else 1)
