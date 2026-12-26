"""Random seed and experiment files.

Seed: on every page of the Particle Lab that draws random numbers, the same seed gives the same result, another seed another
one, "new seed at every start" shows the seed it drew so that the run can be repeated, a wrong seed gives a clear message,
and the seed row is shown only where it means something.
Experiment file: on every tab and every experiment of every laboratory, a saved file opens to the same state (tab,
experiment, every field, seed); an old, newer, damaged or foreign file gives a clear message in both languages and leaves
the window as it was; a file from an older version with fewer fields opens and says which fields kept their default."""
import json
import os
import re
import sys
import tempfile
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
os.environ["PHYSICS_CAMPUS_SETTINGS_DIR"] = tempfile.mkdtemp()
os.environ["PHYSICS_CAMPUS_LANG"] = "tr"

import numpy as np  # noqa: E402

from lab_common import experiment as EX  # noqa: E402

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(errors="replace")
results = []
TMP = Path(tempfile.mkdtemp())


def check(name, ok, info=""):
    results.append(bool(ok))
    print(("PASS " if ok else "FAIL ") + name + ("" if ok else f"  [{str(info)[:400]}]"), flush=True)


# ------------------------------------------------------------------------------------------- the file, without a window
d = EX.make("particle", "matter", {"energy": "150 MeV", "material": "water"}, seed=77, auto_seed=False, version="1.0.0")
f = TMP / "a.json"
EX.write(d, f)
back = EX.read(f, "particle", EX.LAB_NAMES)
check("file: written and read back the same", back["page"] == "matter" and back["fields"] == d["fields"] and back["seed"] == 77 and back["auto_seed"] is False, back)
check("file: plain UTF-8 JSON that a person can read", json.loads(f.read_text(encoding="utf-8"))["format"] == EX.FORMAT and f.read_text(encoding="utf-8").startswith("{\n"))
check("file: no temporary file left beside it", sorted(p.name for p in TMP.iterdir()) == ["a.json"], list(TMP.iterdir()))
bom = TMP / "bom.json"
bom.write_bytes(b"\xef\xbb\xbf" + f.read_bytes())
check("file: a copy saved by Notepad with a BOM still opens", EX.read(bom, "particle")["seed"] == 77)
for s, want in (("12345", 12345), (" 1 000 ", 1000), ("0", 0), ("4294967295", 4294967295), ("4294967296", None), ("-1", None), ("1.5", None), ("abc", None), ("", None)):
    check(f"seed typed as {s!r} reads as {want}", EX.parse_seed(s) == want, EX.parse_seed(s))


def broken(name, content, key, lab="particle"):
    p = TMP / name
    p.write_bytes(content if isinstance(content, bytes) else content.encode("utf-8"))
    try:
        EX.read(p, lab, EX.LAB_NAMES)
        check(f"file: {name} is refused ({key})", False, "it was read")
    except EX.ExperimentError as exc:
        check(f"file: {name} is refused ({key})", exc.key == key, exc.key)
    return p


good = json.loads(f.read_text(encoding="utf-8"))


def variant(**kw):
    x = dict(good)
    for k, v in kw.items():
        if v is None:
            x.pop(k, None)
        else:
            x[k] = v
    return json.dumps(x)


CASES = [("empty.json", b"", "x_broken"), ("cut.json", f.read_bytes()[:60], "x_broken"), ("binary.json", bytes(range(256)) * 4, "x_broken"),
         ("list.json", "[1, 2]", "x_not_ours"), ("other_program.json", '{"name": "something else"}', "x_not_ours"),
         ("no_version.json", variant(format_version=None), "x_old"), ("version0.json", variant(format_version=0), "x_old"), ("version_text.json", variant(format_version="1"), "x_old"),
         ("newer.json", variant(format_version=99, program_version="3.0.0"), "x_newer"), ("optics.json", variant(lab="optics"), "x_other_lab"),
         ("unknown_lab.json", variant(lab="plasma2"), "x_broken"), ("no_page.json", variant(page=None), "x_broken"), ("fields_list.json", variant(fields=[1]), "x_broken"),
         ("field_number.json", variant(fields={"energy": 5}), "x_broken"), ("seed_negative.json", variant(seed=-4), "x_broken"), ("seed_text.json", variant(seed="12"), "x_broken"),
         ("seed_huge.json", variant(seed=2 ** 40), "x_broken"), ("form_bad.json", variant(form={"name": "kind"}), "x_broken"), ("auto_text.json", variant(auto_seed="yes"), "x_broken"),
         ("huge.json", b" " * (EX.MAX_BYTES + 1), "x_not_ours")]
for name, content, key in CASES:
    broken(name, content, key)
try:
    EX.read(TMP / "missing.json", "particle")
    check("file: a file that is not there is refused (x_missing)", False)
except EX.ExperimentError as exc:
    check("file: a file that is not there is refused (x_missing)", exc.key == "x_missing", exc.key)

# ----------------------------------------------------------------------------------------------------- the windows
try:
    import tkinter as tk
    root = tk.Tk()
    root.destroy()
except Exception as exc:
    print(f"SKIP windows ({exc})")
    print(f"\n{sum(results)}/{len(results)} passed")
    sys.exit(0 if all(results) else 1)


def settle(app, root, limit=120.0):
    """Let a calculation in its thread finish and every message it sent arrive."""
    t0 = time.time()
    while time.time() - t0 < limit:
        root.update()
        if app.worker is None and app.q.empty():
            root.update()
            return True
        time.sleep(0.01)
    return False


def snap(x):
    """Everything in x as plain values, arrays by their bytes, so that two results can be compared exactly."""
    if isinstance(x, np.ndarray):
        return ("a", x.shape, str(x.dtype), x.tobytes())
    if isinstance(x, dict):
        return tuple((k, snap(v)) for k, v in x.items())
    if isinstance(x, (list, tuple)):
        return tuple(snap(v) for v in x)
    if hasattr(x, "__dict__") and not callable(x):
        return snap({k: v for k, v in vars(x).items() if not k.startswith("_")})
    return x


from lab_common.texts import COMMON  # noqa: E402
from particle_lab import crystal as X  # noqa: E402

errors = []
root = tk.Tk()
root.report_callback_exception = lambda *e: errors.append(repr(e[1]))
from particle_lab.gui import App as Particle  # noqa: E402

app = Particle(root)
root.update()
check("particle: the window opens", app.failed is None and not errors, (app.failed, errors))
check("particle: the Experiment menu is in the menu row at the top", app.exp_button.winfo_ismapped() and app.exp_button.cget("text") == COMMON["exp"][0]
      and app.exp_button.master is app.menu_bar)


def topic(t):
    pg = app.pages["nuclear"]
    pg.set_topic(t)
    root.update()


# what each random experiment gives: (set it up, run it and return its result)
def matter():
    app.show_page("matter")
    pg = app.page
    pg.put("n_show", 8)
    pg.put("n_total", 120)
    app.start()
    settle(app, root)
    return snap(pg.table()[1])


def events():
    app.show_page("events")
    app.start()
    pg = app.page
    pg.running = False                        # the window draws events as time passes; take three steps by hand instead
    for _ in range(3):
        pg.next()
    return snap((pg.run.counts, pg.run.n, pg.run.accepted, pg.lines))


def ring():
    app.show_page("ring")
    app.page.put("n_total", 60)
    app.start()
    app.page.running = False                  # the start state, before time moves the beam on
    b = app.page.beam
    return snap((b.x, b.xp, b.y, b.yp, b.dp, b.phi))


def nuclear(t, what):
    def run():
        app.show_page("nuclear")
        topic(t)
        pg = app.page
        if t == "fission":
            pg.put("count", 200)
        app.start()
        out = snap(what(pg))                  # the start state, before time moves it on
        app.stop(quiet=True)
        return out
    return run


def crystal():
    app.show_page("crystal")
    hit = app.page.read()
    return hit.seed


RANDOM = [("matter", matter), ("events", events), ("ring", ring), ("nuclear chain", nuclear("chain", lambda p: p.hist)),
          ("nuclear reaction", nuclear("reaction", lambda p: p.parts)), ("nuclear fission", nuclear("fission", lambda p: (p.sums, p.yield_, p.axis))),
          ("nuclear rutherford", nuclear("rutherford", lambda p: (p.r_a, p.tab))), ("crystal (seed of the hit)", crystal)]
for name, run in RANDOM:
    app.seed_auto.set(False)
    app.seed_var.set("12345")
    a = run()
    b = run()
    check(f"seed: {name}: the same seed gives the same result", a == b and a is not None)
    app.seed_var.set("12346")
    c = run()
    check(f"seed: {name}: another seed gives another result", c != a)
    app.seed_auto.set(True)
    n = run()
    shown = app.seed_var.get()
    check(f"seed: {name}: a new seed is drawn and shown", EX.parse_seed(shown) is not None and shown != "12346" and app.last_seed == int(shown), shown)
    app.seed_auto.set(False)
    again = run()
    check(f"seed: {name}: the shown seed repeats that run", again == n)
    check(f"seed: {name}: no error", app.failed is None and not errors, (app.failed, errors))

hit = X.Hit("Cu", 4, 30.0, "random", 50.0, 60.0, 9)
r1, r2 = X.run_hit(hit), X.run_hit(hit)
check("seed: crystal: the same seed gives the same hit (direction, heat, atoms at the end)", np.array_equal(r1.positions, r2.positions) if hasattr(r1, "positions") else snap(r1) == snap(r2))

app.seed_auto.set(False)
app.seed_var.set("abc")
app.show_page("matter")
app.start()
settle(app, root)
check("seed: a seed that is not a whole number stops the start with a clear message", app.status.cget("text") == COMMON["bad_seed"][0] and app.page.tally is None, app.status.cget("text"))
app.seed_var.set("12345")

for key, want in (("matter", True), ("events", True), ("ring", True), ("light", False), ("crystal", True)):
    app.show_page(key)
    root.update()
    check(f"seed row: {'shown' if want else 'hidden'} on {key}", bool(app.seed_row.winfo_ismapped()) == want)
app.show_page("nuclear")
for t, want in (("chart", False), ("chain", True), ("shell", False), ("fission", True)):
    topic(t)
    root.update()
    check(f"seed row: {'shown' if want else 'hidden'} on nuclear / {t}", bool(app.seed_row.winfo_ismapped()) == want)

app.show_page("matter")
app.seed_var.set("31")
matter()
csv_path = TMP / "matter.csv"
app.save_data(str(csv_path))
check("seed: the data file says which seed made it", "# seed: 31" in csv_path.read_text(encoding="utf-8").splitlines()[1], csv_path.read_text(encoding="utf-8")[:200])


# ------------------------------------------------------------------------------------------ experiment file round trip
def state(a):
    d = a.experiment()
    d.pop("saved_at")
    return d


def chooser(pg):
    return getattr(pg, "set_kind", None) or getattr(pg, "set_topic")


def roundtrip(a, label):
    """On every tab and experiment: change the form, save, change it again, open, and compare."""
    n = 0
    for key, pg in a.pages.items():
        a.show_page(key)
        root.update()
        form = pg.form_choice()
        choices = list(pg.kinds) if hasattr(pg, "kinds") and pg.kinds else (list(type(pg).__mro__[0].__dict__.get("TOPICS", ())) or None)
        if form is not None and form[0] == "topic":
            from particle_lab.gui_nuclear import TOPICS
            choices = list(TOPICS)
        for ch in (choices or [None]):
            if ch is not None:
                chooser(pg)(ch)
                root.update()
            skip = form[0] if form else None
            for k in list(pg.vars):
                if k == skip:
                    continue
                if k in pg.maps:
                    pg.put(k, list(pg.maps[k])[-1])
            for k in list(pg.vars):
                if k != skip and k not in pg.maps:
                    pg.vars[k].set(pg.vars[k].get() + " ")
            if a.USES_SEED and pg.uses_seed():
                a.seed_auto.set(False)
                a.seed_var.set("4242")
            want = state(a)
            # a numbered name: experiment names such as KD*P hold letters that Windows does not allow in a file name
            path = TMP / f"{label}_{key}_{n}.json"
            saved = a.save_experiment(str(path))
            check(f"{label}: {key}{' / ' + ch if ch else ''}: saved", saved == str(path) and path.is_file(), a.status.cget("text"))
            if ch is not None:
                other = next(c for c in choices if c != ch)
                pg.choose(other)
            for k in list(pg.vars):
                if k not in pg.maps:
                    pg.vars[k].set("1")
            a.seed_var.set("1")
            a.seed_auto.set(True)
            msg = a.open_experiment(str(path))
            root.update()
            got = state(a)
            check(f"{label}: {key}{' / ' + ch if ch else ''}: the saved file opens to the same state", got == want and a.page.key == key and msg and "x_" not in msg,
                  {k: (want["fields"].get(k), got["fields"].get(k)) for k in set(want["fields"]) | set(got["fields"]) if want["fields"].get(k) != got["fields"].get(k)} or (want.get("form"), got.get("form"), want["seed"], got["seed"], msg))
            n += 1
    check(f"{label}: no error while opening {n} experiment files", a.failed is None and not errors, (a.failed, errors))


roundtrip(app, "particle")

# a file that cannot be written (here: a folder of that name) gives the error in the status line and leaves no half file
blocked = TMP / "blocked.json"
blocked.mkdir()
before = sorted(p.name for p in TMP.iterdir())
got = app.save_experiment(str(blocked))
check("save: a place that cannot be written says so and leaves nothing behind", got is None and app.status.cget("text").startswith(COMMON["error"][0].split("{")[0])
      and sorted(p.name for p in TMP.iterdir()) == before, (got, app.status.cget("text")))

app.show_page("ring")
app.seed_auto.set(False)
app.seed_var.set("777")
cross = TMP / "cross.json"
app.save_experiment(str(cross))
app.show_page("light")
app.open_experiment(str(cross))
root.update()
check("particle: a file of another tab switches to that tab and shows its seed", app.page.key == "ring" and app.seed_var.get() == "777" and app.seed_row.winfo_ismapped())

# a file from an older version: one field missing, one choice no longer known, one field this version does not have
app.show_page("matter")
app.page.put("thickness", 7)
old = json.loads(cross.read_text(encoding="utf-8"))
old.update(page="matter", fields={"energy": "200 MeV", "material": "plutonium-glass", "colour": "blue"}, seed=5)
older = TMP / "older.json"
older.write_text(json.dumps(old), encoding="utf-8")
msg = app.open_experiment(str(older))
root.update()
pg = app.page
check("old file: opens, takes the fields it has", pg.vars["energy"].get() == "200 MeV" and app.seed_var.get() == "5", (pg.vars["energy"].get(), app.seed_var.get()))
check("old file: the missing and unknown fields are named in the message", "material" in msg and "colour" in msg and "thickness" in msg, msg)
check("old file: a field it lacks has its default value, not the last one typed", pg.vars["thickness"].get() == "20", pg.vars["thickness"].get())

# every refused file: a clear message in both languages, and the window as it was
for lang in ("tr", "en"):
    if app.lang != lang:
        app.set_language(lang)
        root.update()
    app.show_page("events")
    app.page.put("n_events", 777)
    before = state(app)
    i = 0 if lang == "tr" else 1
    texts = {k: v[i] for k, v in COMMON.items()}
    for name, _c, key in CASES + [("missing.json", None, "x_missing")]:
        msg = app.open_experiment(str(TMP / name))
        root.update()
        pattern = "^" + ".*".join(re.escape(part.split("}")[-1]) for part in texts[key].split("{")) + "$"
        ok_text = msg == app.status.cget("text") and name in msg and re.match(pattern, msg, re.S)
        check(f"{lang}: {name}: clear message, window unchanged", ok_text and state(app) == before and app.page.key == "events", (msg, app.page.key))
    m = app.open_experiment(str(TMP / "optics.json"))
    check(f"{lang}: a file of the Optics Lab names both laboratories", "Optics Lab" in m and "Particle Lab" in m, m)
    m = app.open_experiment(str(TMP / "newer.json"))
    check(f"{lang}: a newer file names the version that saved it and asks for an update", "3.0.0" in m and ("güncelleyin" in m if lang == "tr" else "Update" in m), m)
    bad_page = TMP / "bad_page.json"
    bad_page.write_text(variant(page="plasma"), encoding="utf-8")
    m = app.open_experiment(str(bad_page))
    check(f"{lang}: a tab this version lacks is named", "plasma" in m and state(app) == before, m)
    bad_kind = TMP / "bad_kind.json"
    bad_kind.write_text(json.dumps(dict(good, page="nuclear", form={"name": "topic", "value": "quarks"})), encoding="utf-8")
    m = app.open_experiment(str(bad_kind))
    check(f"{lang}: an experiment this version lacks is named, the window stays", "quarks" in m and state(app) == before and app.page.key == "events", m)
app.close()
check("particle: no error in the window", not errors, errors)

# ------------------------------------------------------------------------------------------------------ the Optics Lab
root = tk.Tk()
root.report_callback_exception = lambda *e: errors.append(repr(e[1]))
from optics_lab.gui import App as Optics  # noqa: E402

app = Optics(root)
root.update()
check("optics: no seed row (its pictures use fixed seeds)", not app.seed_row.winfo_ismapped())
roundtrip(app, "optics")
d = app.experiment()
check("optics: its files have no seed", d["seed"] is None and d["lab"] == "optics")
m = app.open_experiment(str(TMP / "a.json"))
check("optics: a Particle Lab file is refused with both names", "Particle Lab" in m and "Optics Lab" in m, m)
app.close()
check("optics: no error in the window", not errors, errors)

# ------------------------------------------------------------------------------------------------------ the Statistical Physics Lab
root = tk.Tk()
root.report_callback_exception = lambda *e: errors.append(repr(e[1]))
from stat_lab.gui import App as Stat  # noqa: E402

app = Stat(root)
root.update()
check("stat: the seed row is shown (Monte Carlo)", app.seed_row.winfo_ismapped())
roundtrip(app, "stat")
app.show_page("ising")
app.page.set_kind("lattice")
app.seed_auto.set(False)
app.seed_var.set("77")
d = app.experiment()
check("stat: its files keep the seed", d["seed"] == 77 and d["lab"] == "stat", d)
m = app.open_experiment(str(TMP / "a.json"))
check("stat: a Particle Lab file is refused with both names", "Particle Lab" in m and "Statistical Physics Lab" in m, m)
app.close()
check("stat: no error in the window", not errors, errors)

# ------------------------------------------------------------------------------------------------------ the Quantum Physics Lab
root = tk.Tk()
root.report_callback_exception = lambda *e: errors.append(repr(e[1]))
from quantum_lab.gui import App as Quantum  # noqa: E402

app = Quantum(root)
root.update()
check("quantum: no seed row (nothing random)", not app.seed_row.winfo_ismapped())
roundtrip(app, "quantum")
app.show_page("tunnel")
app.page.set_kind("resonant")
app.page.put("w", "6")
d = app.experiment()
check("quantum: its files have no seed and keep the experiment and a field", d["seed"] is None and d["lab"] == "quantum" and d["form"]["value"] == "resonant"
      and d["fields"]["w"] == "6", d)
m = app.open_experiment(str(TMP / "a.json"))
check("quantum: a Particle Lab file is refused with both names", "Particle Lab" in m and "Quantum Physics Lab" in m, m)
app.close()
check("quantum: no error in the window", not errors, errors)

# ------------------------------------------------------------------------------------------------------ the Solid State Physics Lab
root = tk.Tk()
root.report_callback_exception = lambda *e: errors.append(repr(e[1]))
from solid_lab.gui import App as Solid  # noqa: E402

app = Solid(root)
root.update()
check("solid: no seed row (nothing random)", not app.seed_row.winfo_ismapped())
roundtrip(app, "solid")
app.show_page("phonon")
app.page.set_kind("diatomic")
app.page.put("M2", "50")
d = app.experiment()
check("solid: its files have no seed and keep the experiment and a field", d["seed"] is None and d["lab"] == "solid" and d["form"]["value"] == "diatomic"
      and d["fields"]["M2"] == "50", d)
m = app.open_experiment(str(TMP / "a.json"))
check("solid: a Particle Lab file is refused with both names", "Particle Lab" in m and "Solid State Physics Lab" in m, m)
app.close()
check("solid: no error in the window", not errors, errors)

# ------------------------------------------------------------------------------------------------------ the Plasma Physics Lab
root = tk.Tk()
root.report_callback_exception = lambda *e: errors.append(repr(e[1]))
from plasma_lab.gui import App as Plasma  # noqa: E402

app = Plasma(root)
root.update()
check("plasma: no seed row (nothing random)", not app.seed_row.winfo_ismapped())
roundtrip(app, "plasma")
app.show_page("orbit")
app.page.set_kind("mirror")
app.page.put("Rm", "5")
d = app.experiment()
check("plasma: its files have no seed and keep the experiment and a field", d["seed"] is None and d["lab"] == "plasma" and d["form"]["value"] == "mirror"
      and d["fields"]["Rm"] == "5", d)
m = app.open_experiment(str(TMP / "a.json"))
check("plasma: a Particle Lab file is refused with both names", "Particle Lab" in m and "Plasma Physics Lab" in m, m)
app.close()
check("plasma: no error in the window", not errors, errors)

print(f"\n{sum(results)}/{len(results)} passed")
sys.exit(0 if all(results) else 1)
