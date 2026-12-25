"""Research mode (lab_common.research, the window and the command line), with the Ising study of the Statistical Physics Lab.

The engine: the grid of the sweep, the seed of every point, refusals, the joining of repeats (mean and standard error),
the files it writes (input again, every repeat, the joined table, SVG charts that are valid XML, the methods text with the
versions and seeds). The finite-size analysis on made-up curves with a known answer, then on a real Swendsen–Wang study,
whose Binder crossing and β/ν must agree with Onsager's T_c and 1/8 within their errors. The command line, and the window
at 125 % in both languages and themes."""
import json
import math
import os
import subprocess
import sys
import tempfile
import time
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
os.environ["PHYSICS_CAMPUS_SETTINGS_DIR"] = tempfile.mkdtemp()
os.environ["PHYSICS_CAMPUS_LANG"] = "tr"

from lab_common import research as R  # noqa: E402
import numpy as np  # noqa: E402
from lab_common.texts import COMMON  # noqa: E402
from stat_lab import ising as I  # noqa: E402
from stat_lab import studies as S  # noqa: E402

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(errors="replace")
results = []


def check(name, ok, info=""):
    results.append(bool(ok))
    print(("PASS " if ok else "FAIL ") + name + ("" if ok else f"  [{info}]"), flush=True)


STUDY = S.STUDIES[("ising", "lattice")]
BASE = dict(S.DEFAULT_FIELDS[("ising", "lattice")])
TMP = Path(tempfile.mkdtemp())

# ---------------------------------------------------------------------------------------------- the engine
spec = {"lab": "stat", "page": "ising", "experiment": "lattice", "fields": {"sweeps": "60"}, "sweep": {"field": "T", "start": 2.0, "stop": 2.3, "step": 0.1},
        "series": {"field": "L", "values": [4, 6]}, "repeats": 3, "seed": 10}
check("grid: start, stop and step, the stop included", R.grid(spec) == [2.0, 2.1, 2.2, 2.3], R.grid(spec))
check("grid: a list of values", R.grid({"sweep": {"values": [1, 3]}}) == [1.0, 3.0])
pts = R.points(spec)
check("points: series × sweep × repeats, each with its own seed counting up", len(pts) == 2 * 4 * 3 and [p[3] for p in pts] == list(range(10, 34)), pts[:4])
for bad, why in (({**spec, "sweep": {"field": "T", "start": 2, "stop": 1, "step": 0.1}}, "stop below start"),
                 ({**spec, "sweep": {"field": "T", "start": 0, "stop": 1, "step": 0}}, "no step"),
                 ({**spec, "sweep": {"field": "T", "start": 0, "stop": 10, "step": 0.001}}, "too many points"),
                 ({**spec, "sweep": {"field": "algo", "values": [1]}}, "a field that cannot be swept"),
                 ({**spec, "fields": {"nope": "1"}}, "a field the experiment does not have"),
                 ({**spec, "repeats": 0}, "no repeats"), ({**spec, "series": {"field": "L", "values": []}}, "an empty series")):
    try:
        R.check_spec(bad, STUDY, BASE)
        R.grid(bad)
        R.series_values(bad)
        check(f"refused: {why}", False)
    except R.ResearchError:
        check(f"refused: {why}", True)
rows = [{"series": None, "x": 1.0, "repeat": k, "seed": k, **{q: v for q, v in zip(("e", "m", "c", "chi", "u4"), (v, 0, 0, 0, 0))},
         **{q + "_err": 0.1 for q in ("e", "m", "c", "chi", "u4")}} for k, v in enumerate((1.0, 2.0, 4.0))]
c = R.combine(rows, STUDY)[0]
check("repeats joined: mean, and the spread over √n", math.isclose(c["e"], 7 / 3) and math.isclose(c["e_err"], math.sqrt(((1 - 7 / 3) ** 2 + (2 - 7 / 3) ** 2 + (4 - 7 / 3) ** 2) / 2) / math.sqrt(3)) and c["n"] == 3, c)
close = [{**r, "e": v} for r, v in zip(rows, (1.0, 1.01, 1.0))]
c3 = R.combine(close, STUDY)[0]
check("repeats that happen to agree: the runs' own errors joined (√Σσ²/n) set the error, not the small spread",
      math.isclose(c3["e_err"], math.sqrt(3 * 0.1 ** 2) / 3), c3["e_err"])
c1 = R.combine(rows[:1], STUDY)[0]
check("one repeat: the run's own error", c1["e"] == 1.0 and c1["e_err"] == 0.1)

t0 = time.time()
rows = R.run(spec, STUDY, BASE)
check("run: every point measured, with its seed and the five quantities", len(rows) == 24 and all(all(math.isfinite(r[q]) for q in ("e", "m", "u4")) for r in rows)
      and [r["seed"] for r in rows] == list(range(10, 34)), len(rows))
again = R.run({**spec, "seed": 10}, STUDY, BASE)
check("run: the same input file gives the same numbers", [r["e"] for r in again] == [r["e"] for r in rows])
one = R.run({**spec, "series": {"field": "L", "values": [6]}, "seed": 10 + 12, "sweep": {"field": "T", "values": [2.0]}, "repeats": 1}, STUDY, BASE)[0]
check("run: any point can be repeated alone with its seed", one["e"] == next(r for r in rows if r["seed"] == 22)["e"], (one["e"], rows[12]))
stopped = R.run(spec, STUDY, BASE, stopped=lambda: len(seen) >= 5, progress=lambda k, n, r: seen.append(k)) if (seen := []) == [] else None
check("run: stops when asked and keeps what it measured", stopped is not None and 0 < len(stopped) < 24, len(stopped or []))
meta = R.meta_for("Physics Campus", "1.1.0", "Statistical Physics Lab", "Ising model", "Lattice", STUDY, spec, "en")
paths = R.write(TMP / "out", spec, rows, STUDY, "en", meta)
want = {"input", "results", "summary", "methods", "chart_e", "chart_m", "chart_c", "chart_chi", "chart_u4"}
check("write: input, every repeat, the joined table, one chart per quantity and the methods", want <= set(paths) and all(Path(p).is_file() for p in paths.values()), sorted(paths))
back = R.read_spec(paths["input"])
check("write: the input file comes back as it went in", {k: v for k, v in back.items() if k != "format"} == spec and back["format"] == R.FORMAT)
import csv  # noqa: E402
with open(paths["results"], encoding="utf-8") as fh:
    lines = [ln for ln in fh if not ln.startswith("#")]
tab = list(csv.DictReader(lines))
check("results.csv: one row per point, with the swept values, seed, values, errors and the exact values", len(tab) == 24 and {"L", "T", "seed", "e", "e_err", "e_exact", "u4"} <= set(tab[0])
      and math.isclose(float(tab[0]["e_exact"]), float(I.onsager_energy(2.0)), rel_tol=1e-6), tab[0])
with open(paths["summary"], encoding="utf-8") as fh:
    summ = list(csv.DictReader([ln for ln in fh if not ln.startswith("#")]))
check("summary.csv: one row per series and sweep value, with the number of repeats", len(summ) == 8 and all(r["n"] == "3" for r in summ))
bad_svg = []
for k, p in paths.items():
    if str(p).endswith(".svg"):
        try:
            root = ET.parse(p).getroot()
            assert root.tag.endswith("svg") and len(list(root)) > 5
        except Exception as exc:
            bad_svg.append((k, exc))
check("every chart is valid SVG with content", not bad_svg, bad_svg)
m = Path(paths["methods"]).read_text(encoding="utf-8")
import numpy  # noqa: E402
import scipy  # noqa: E402
check("methods: program, NumPy and SciPy versions, seeds, repeats, the swept field and the references", all(x in m for x in (
    "Physics Campus 1.1.0", f"NumPy {numpy.__version__}", f"SciPy {scipy.__version__}", "seed starts at 10", "Repeats: 3", "Swept field: T, 4 values",
    "Onsager, Phys. Rev. 65, 117 (1944)", "input.json")), m[:400])
mt = R.methods(spec, STUDY, "tr", {**meta, "lab": "İstatistiksel"}, 24, [])
check("methods in Turkish", "Yöntem" in mt and "Taranan alan" in mt and "tohum 10 ile başlar" in mt)

# ---------------------------------------------------------------------------------------------- the analysis, known answers
made = []
for L, slope in ((8, -0.5), (16, -1.0), (32, -2.0)):
    for T in (2.2, 2.25, 2.3, 2.35, 2.4):
        mm = L ** -0.125 * (1 + 0.0 * T)
        made.append({"series": L, "x": T, "u4": 0.61 + slope * (T - 2.3), "u4_err": 0.002, "m": mm, "m_err": 0.001 * mm, "chi": L ** 1.75, "chi_err": 0.01 * L ** 1.75})
cr = S.crossings(made)
check("crossings: straight lines through 2.3 cross at 2.3, with a finite error", len(cr) == 2 and all(abs(t - 2.3) < 1e-12 and 0 < e < 0.01 for _a, _b, t, e in cr), cr)
k, e = S.power_fit(S.at_tc(made, "m"))
check("power law: m = L^(−1/8) gives the slope −1/8", abs(k + 0.125) < 1e-12 and e > 0, (k, e))
k, e = S.power_fit(S.at_tc(made, "chi"))
check("power law: chi = L^(7/4) gives 7/4", abs(k - 1.75) < 1e-12, (k, e))
lines, charts = S._analyse_lattice({"sweep": {"field": "T"}, "series": {"field": "L"}}, made, "en")
check("analysis: names the crossings and both exponents, says how the values at T_c were found, and draws two charts", len(lines) == 5
      and "β/ν = 0.1250" in lines[2] and "γ/ν = 1.7500" in lines[3] and "quadratic" in lines[4] and f"{I.TC:.6f}" in lines[4]
      and [n for n, _s in charts] == ["analysis_binder_crossing.svg", "analysis_magnetisation_at_tc.svg"], lines)
check("analysis: nothing for a sweep that is not T with a series of L", S._analyse_lattice({"sweep": {"field": "H"}, "series": None}, made, "en") == ([], []))

# a curved quantity at T_c: the quadratic through three temperatures, a point at T_c itself taken as it is
curved = [{"series": 32, "x": T, "chi": 14.07 + 200 * (T - I.TC) - 9000 * (T - I.TC) ** 2, "chi_err": 0.1} for T in (2.24, 2.26, 2.28, 2.30)]
how = []
q = S.at_tc(curved, "chi", how)
check("value at T_c: a quadratic through the three nearest temperatures is exact for a parabola (a straight line would be 0.9 low)",
      abs(q[0][1] - 14.07) < 1e-9 and how == ["quadratic"] and q[0][2] > 0, (q, how))
how = []
q = S.at_tc(curved + [{"series": 32, "x": I.TC, "chi": 14.5, "chi_err": 0.2}], "chi", how)
check("value at T_c: a point measured at T_c is taken directly", q == [(32.0, 14.5, 0.2)] and how == ["direct"], (q, how))
grid_spec = {"lab": "stat", "page": "ising", "experiment": "lattice", "sweep": {"field": "T", "start": 2.15, "stop": 2.4, "step": 0.025},
             "series": {"field": "L", "values": [8, 16]}}
done = R.complete(grid_spec, STUDY)
check("input file: the exact T_c is added to a sweep of T across it with a series of L, and shown in the file", done["sweep"]["extra"] == [I.TC]
      and len(R.grid(done)) == len(R.grid(grid_spec)) + 1 and any(abs(v - I.TC) < 1e-12 for v in R.grid(done)), done["sweep"])
check("input file: nothing added for a sweep of H, or when the file already says which extra points",
      "extra" not in R.complete({**grid_spec, "sweep": {"field": "H", "start": 0, "stop": 1, "step": 0.5}}, STUDY)["sweep"]
      and R.complete({**grid_spec, "sweep": {**grid_spec["sweep"], "extra": []}}, STUDY)["sweep"]["extra"] == [])

# coverage: errors from few repeats must not be too small. A known power law (7/4) and known U4 lines through T* = 2.265, each
# repeat with 3 % (U4: 0.004) Gaussian noise and that same error reported by the run, through combine, at_tc, power_fit and
# crossings. A 3σ pull should be rare (0.3 % for Gaussian errors) and the spread of the pulls not above 1.
rng = np.random.default_rng(2024)
for reps, temps in [(r, (2.22, 2.25, 2.28, 2.31)) for r in (2, 3, 4, 8)] + [(r, (2.22, 2.25, I.TC, 2.28, 2.31)) for r in (2, 3)]:
    pg, pc = [], []
    for _trial in range(1500):
        rows_c = []
        for L in (8, 16, 32):
            for T in temps:
                true = L ** 1.75 * (1 + 0.5 * (T - I.TC))
                ut = 0.61 + {8: -2.0, 16: -4.0, 32: -8.0}[L] * (T - 2.265)
                for r in range(reps):
                    rows_c.append({"series": L, "x": T, "repeat": r, "seed": 0, "e": 0.0, "e_err": 0.0, "m": 0.5, "m_err": 0.01, "c": 0.0, "c_err": 0.0,
                                   "chi": true * (1 + 0.03 * rng.standard_normal()), "chi_err": 0.03 * true,
                                   "u4": ut + 0.004 * rng.standard_normal(), "u4_err": 0.004})
        joined = R.combine(rows_c, STUDY)
        k, e = S.power_fit(S.at_tc(joined, "chi"))
        pg.append((k - 1.75) / e)
        for a_, b_, t, e in S.crossings(joined)[:1]:
            pc.append((t - 2.265) / e)
    for name, p in (("γ/ν", pg), ("U4 crossing", pc)):
        p = np.array(p)
        sd, tail = float(np.std(p)), float(np.mean(np.abs(p) > 3))
        where = " (with the extra point at T_c)" if len(temps) == 5 else ""
        check(f"coverage with {reps} repeats{where}, {name}: spread of the pulls {sd:.2f} (not above 1.1), beyond 3σ {100 * tail:.1f} % (not above 1 %)",
              sd <= 1.1 and tail <= 0.01, (sd, tail))

# ---------------------------------------------------------------------------------------------- a real study
real = {"lab": "stat", "page": "ising", "experiment": "lattice", "fields": {"algo": "sw", "sweeps": "1500"}, "sweep": {"field": "T", "start": 2.2, "stop": 2.35, "step": 0.05},
        "series": {"field": "L", "values": [8, 16, 32]}, "repeats": 3, "seed": 1}
real = R.complete(real, STUDY)
t0 = time.time()
rr = R.combine(R.run(real, STUDY, BASE), STUDY)
mr = R.methods(real, STUDY, "en", {**R.meta_for("Physics Campus", "1.1.0", "Statistical Physics Lab", "Ising model", "Lattice", STUDY, real, "en", BASE)}, 1, [])
check("methods of a Swendsen–Wang study: names Swendsen–Wang and its paper, and no other algorithm", "Swendsen–Wang cluster Monte Carlo" in mr
      and "Phys. Rev. Lett. 58, 86 (1987)" in mr and "Metropolis" not in mr and "Wolff" not in mr, mr[:600])
mt = R.methods(real, STUDY, "tr", R.meta_for("Physics Campus", "1.1.0", "İstatistiksel", "Ising", "Örgü", STUDY, real, "tr", BASE), 1, [])
check("methods of a Swendsen–Wang study in Turkish: the same", "Swendsen–Wang küme Monte Carlo" in mt and "58, 86 (1987)" in mt and "Metropolis" not in mt and "Wolff" not in mt)
mm_ = R.methods({**real, "fields": {"algo": "metropolis"}}, STUDY, "en", R.meta_for("P", "1", "S", "I", "L", STUDY, {**real, "fields": {"algo": "metropolis"}}, "en", BASE), 1, [])
check("methods of a Metropolis study: Metropolis and its paper only", "Metropolis Monte Carlo" in mm_ and "J. Chem. Phys. 21, 1087 (1953)" in mm_
      and "Swendsen" not in mm_ and "Wolff" not in mm_ and "added for the analysis: 2.26919" in mm_, mm_[:700])
took = time.time() - t0
for a, b, t, e in S.crossings(rr):
    check(f"Swendsen–Wang study: U4 of L = {a} and {b} cross within 3σ of Onsager's T_c ({t:.4f} ± {e:.4f})", abs(t - I.TC) < 3 * e, (t, e))
k, e = S.power_fit(S.at_tc(rr, "m"))
check(f"Swendsen–Wang study: β/ν within 3σ of 1/8 ({-k:.4f} ± {e:.4f})", abs(-k - 0.125) < 3 * e, (k, e))
k, e = S.power_fit(S.at_tc(rr, "chi"))
check(f"Swendsen–Wang study: γ/ν within 3σ of 7/4 ({k:.4f} ± {e:.4f})", abs(k - 1.75) < 3 * e, (k, e))
wolff = {**real, "fields": {"algo": "wolff", "sweeps": "1200"}, "series": {"field": "L", "values": [8, 16]}, "repeats": 2, "seed": 7}
rw = R.combine(R.run(wolff, STUDY, BASE), STUDY)
for a_, b_, t, e in S.crossings(rw):
    check(f"Wolff study: U4 of L = {a_} and {b_} cross within 3σ of Onsager's T_c ({t:.4f} ± {e:.4f})", abs(t - I.TC) < 3 * e, (t, e))
k, e = S.power_fit(S.at_tc(rw, "chi"))
check(f"Wolff study: γ/ν within 3σ of 7/4 ({k:.4f} ± {e:.4f})", abs(k - 1.75) < 3 * e, (k, e))
u4c = [r["u4"] for r in rr if r["series"] == 32 and abs(r["x"] - 2.25) < 1e-9]
check("Swendsen–Wang study: U4 near T_c close to the universal 0.611 (Kamieniarz and Blöte 1993)", u4c and abs(u4c[0] - 0.611) < 0.03, u4c)
print(f"(study of {len(rr)} points in {took:.0f} s)")

# ---------------------------------------------------------------------------------------------- the command line
f = TMP / "cli.json"
f.write_text(json.dumps({**spec, "fields": {"sweeps": "40"}, "series": {"field": "L", "values": [4]}, "repeats": 1}), encoding="utf-8")
out = subprocess.run([sys.executable, str(ROOT / "launch_stat_lab.py"), "--research", str(f), "--out", str(TMP / "cli_out"), "--lang", "tr"],
                     capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=300)
check("command line: runs a study without the window and writes it", out.returncode == 0 and (TMP / "cli_out" / "methods.md").is_file()
      and "Yöntem" in (TMP / "cli_out" / "methods.md").read_text(encoding="utf-8"), out.stdout[-400:] + out.stderr[-400:])
f.write_text(json.dumps({**spec, "lab": "optics"}), encoding="utf-8")
out = subprocess.run([sys.executable, str(ROOT / "launch_stat_lab.py"), "--research", str(f)], capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=120)
check("command line: an input file of another laboratory is refused with a sentence", out.returncode == 1 and "optics" in out.stdout and "Traceback" not in out.stderr, out.stdout + out.stderr)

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

    def inside(widget, top) -> bool:
        x0, y0 = top.winfo_rootx(), top.winfo_rooty()
        x, y = widget.winfo_rootx(), widget.winfo_rooty()
        return x >= x0 - 1 and y >= y0 - 1 and x + widget.winfo_width() <= x0 + top.winfo_width() + 1 and y + widget.winfo_height() <= y0 + top.winfo_height() + 1

    def all_widgets(w):
        out = []
        for c in w.winfo_children():
            out += [c] + all_widgets(c)
        return out
    for mode, lang in (("light", "tr"), ("dark", "en"), ("dark", "tr"), ("light", "en")):
        write_settings(theme=mode, language=lang)
        os.environ["PHYSICS_CAMPUS_LANG"] = lang
        root = tk.Tk()
        root.tk.call("tk", "scaling", 1.6667)
        errors = []
        root.report_callback_exception = lambda *e: errors.append(repr(e[1]))
        app = App(root)
        app.set_language(lang)
        root.geometry("1320x774+0+0")
        i = 0 if lang == "tr" else 1

        def pump(s=0.2):
            end = time.time() + s
            while time.time() < end:
                root.update()
                time.sleep(0.01)
        pump(0.5)
        menu = app.exp_menu
        labels = [menu.entrycget(k, "label") for k in range((menu.index("end") or 0) + 1) if menu.type(k) == "command"]
        check(f"{lang}/{mode}: the Experiment menu offers research mode", COMMON["rs_menu"][i] in labels, labels)
        w = app.open_research()
        pump(0.3)
        tag = f"{lang}/{mode} 125 %"
        check(f"{tag}: the research window fits a 1536 x 864 screen", w.win.winfo_width() <= 1536 and w.win.winfo_height() <= 864 - 48, (w.win.winfo_width(), w.win.winfo_height()))
        cut = [str(x) for x in all_widgets(w.win) if x.winfo_ismapped() and not inside(x, w.win)]
        cut += [str(x) for x in all_widgets(w.win) if x.winfo_class() in ("TButton", "Label") and x.winfo_ismapped() and x.winfo_width() < x.winfo_reqwidth() - 1]
        check(f"{tag}: nothing in it is cut off", not cut, cut[:5])
        check(f"{tag}: in the colours of the theme", root.winfo_rgb(w.win.cget("bg")) == root.winfo_rgb(app.pal["bg"]))
        check(f"{tag}: it starts from the study's sweep and counts the points", w.field_of(w.v["sweep"].get()) == "T" and w.field_of(w.v["series"].get()) == "L"
              and w.count.cget("text") == COMMON["rs_points"][i].format(n=len(R.points(w.spec()))), w.count.cget("text"))
        if lang == "tr" and mode == "light":
            w.v["step"].set("x")
            pump(0.05)
            check("a bad step is said, not run", w.count.cget("text").startswith(COMMON["rs_bad"][0].split("{")[0]) and w.run() is None)
            w.v["step"].set("0.05")
            w.v["folder"].set("")
            check("no folder: says so", w.run() is None and w.msg.cget("text") == COMMON["rs_no_folder"][0])
            folder = TMP / "win"
            w.v["folder"].set(str(folder))
            w.v["start"].set("1.8")
            w.v["stop"].set("2.7")
            w.v["step"].set("0.3")
            w.v["values"].set("4, 8")
            w.v["repeats"].set("1")
            w.v["seed"].set("5")
            app.page.put("algo", "sw")
            app.page.put("sweeps", "400")
            saved = w.save_input(str(TMP / "win_input.json"))
            check("save input file: what the window shows, with the experiment's fields", saved and json.loads(Path(saved).read_text(encoding="utf-8"))["fields"]["algo"] == "sw")
            w.run()
            t0 = time.time()
            while w.thread is not None and time.time() - t0 < 120:
                pump(0.1)
            check("Run: the study runs in the background and is written (4 temperatures and the exact T_c, 2 sizes)", w.paths and (folder / "methods.md").is_file() and len(w.rows) == 10 and not errors
                  and w.msg.cget("text") == COMMON["rs_done"][0].format(n=10, f=str(folder)), (w.msg.cget("text"), errors))
            check("Run: the window shows the analysis and the files", "T*" in w.out.get("1.0", "end") and "methods.md" in w.out.get("1.0", "end"), w.out.get("1.0", "end"))
            w.v["values"].set("9")
            w.v["repeats"].set("3")
            app.page.put("sweeps", "1000")
            check("open input file: brings the study and the fields back", w.open_input(str(TMP / "win_input.json")) == "ok" and w.v["values"].get() == "4, 8"
                  and w.v["repeats"].get() == "1" and app.page.get("sweeps") == "400")
            other = TMP / "other.json"
            other.write_text(json.dumps({**json.loads(Path(saved).read_text(encoding="utf-8")), "experiment": "chain"}), encoding="utf-8")
            msg = w.open_input(str(other))
            check("open input file: one of another experiment is refused with a sentence", msg and "chain" in msg and not errors, msg)
            w.v["values"].set("16, 32")
            w.v["repeats"].set("5")
            app.page.put("sweeps", "20000")
            w.run()
            pump(0.4)
            w.toggle()
            t0 = time.time()
            while w.thread is not None and time.time() - t0 < 30:
                pump(0.1)
            check("Stop: a long study stops and what was measured is written", w.thread is None and w.msg.cget("text").startswith(COMMON["rs_stopped"][0].split("{")[0]) and not errors,
                  w.msg.cget("text"))
            w.close()
            app.page.set_kind("chain")
            pump(0.2)
            w = app.open_research()
            pump(0.1)
            check("an experiment without research mode says so", any(x.winfo_class() == "Label" and x.cget("text") == COMMON["rs_no_study"][0] for x in all_widgets(w.win)))
        w.close()
        check(f"{tag}: no error", not errors and app.failed is None, (errors, app.failed))
        app.close()
        try:
            root.destroy()
        except Exception:
            pass

print(f"\n{sum(results)}/{len(results)} passed")
sys.exit(0 if all(results) else 1)
