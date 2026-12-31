"""Guided experiments and safety lines.

At least one guided experiment per tab of every laboratory (a tab with more chooses in the sheet); every number its text gives is checked against the program and the
published value; it names only fields that its tab has; in the window it opens beside the laboratory without blocking it,
hides the answer until asked, and sets the tab up (fields, experiment, seed) so that Start runs without an error; the
worksheets in docs/ are up to date; every experiment has three levels (question, going deeper, research) in the window, the
worksheets and README. The Through matter page and every Laser experiment show their safety line."""
import os
import subprocess
import sys
import tempfile
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
os.environ["PHYSICS_CAMPUS_SETTINGS_DIR"] = tempfile.mkdtemp()
os.environ["PHYSICS_CAMPUS_LANG"] = "tr"

from lab_common.decimals import shown  # noqa: E402
from lab_common.guided import PARTS  # noqa: E402
from lab_common.texts import COMMON  # noqa: E402
from optics_lab.guided import GUIDED as OPTICS  # noqa: E402
from particle_lab.guided import GUIDED as PARTICLE  # noqa: E402
from stat_lab.guided import GUIDED as STAT  # noqa: E402
from quantum_lab.guided import GUIDED as QUANTUM  # noqa: E402
from solid_lab.guided import GUIDED as SOLID  # noqa: E402
from plasma_lab.guided import GUIDED as PLASMA  # noqa: E402

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(errors="replace")
results = []


def check(name, ok, info=""):
    results.append(bool(ok))
    print(("PASS " if ok else "FAIL ") + name + ("" if ok else f"  [{str(info)[:400]}]"), flush=True)


# ------------------------------------------------------------------------------------------------- the list itself
from optics_lab.texts import T as OPTICS_TEXTS  # noqa: E402
from particle_lab.texts import T as PARTICLE_TEXTS  # noqa: E402
from stat_lab.texts import T as STAT_TEXTS  # noqa: E402
from quantum_lab.texts import T as QUANTUM_TEXTS  # noqa: E402
from solid_lab.texts import T as SOLID_TEXTS  # noqa: E402
from plasma_lab.texts import T as PLASMA_TEXTS  # noqa: E402

for lab, texts in (("particle", PARTICLE_TEXTS), ("optics", OPTICS_TEXTS), ("stat", STAT_TEXTS), ("quantum", QUANTUM_TEXTS), ("solid", SOLID_TEXTS), ("plasma", PLASMA_TEXTS)):
    clash = [k for k in COMMON if texts.get(k) != COMMON[k]]
    check(f"{lab}: no text of the laboratory hides a text of the window frame (a button would read wrong)", not clash, clash)
for lab, guided in (("particle", PARTICLE), ("optics", OPTICS), ("stat", STAT), ("quantum", QUANTUM), ("solid", SOLID), ("plasma", PLASMA)):
    keys = [g.key for g in guided]
    check(f"{lab}: names of the guided experiments are unique", len(set(keys)) == len(keys), keys)
    for g in guided:
        for part in PARTS + ("title",):
            tr, en = getattr(g, part)
            check(f"{lab}/{g.key}: {part} in Turkish and English", tr.strip() and en.strip() and tr != en, (tr[:60], en[:60]))
        for k, v in g.fields.items():
            num = v.split()[0] if v and v[0].isdigit() else None
            if num:
                check(f"{lab}/{g.key}: the settings text gives {k} = {num}", shown(num, "tr") in g.settings[0] and num in g.settings[1], g.settings)
        rows = g.check()
        check(f"{lab}/{g.key}: has checks", len(rows) >= 2, rows)
        for what, got, want, tol in rows:
            ok = abs(got - want) <= tol * abs(want) if tol else got == want
            check(f"{lab}/{g.key}: {what}: {got:.4g} (expected {want:g})", ok)

from particle_lab import crystal as X  # noqa: E402

check("crystal: an atomic weight for every metal", set(X.MASS) == set(X.METALS))

out = subprocess.run([sys.executable, str(ROOT / "tools" / "make_worksheets.py"), "--check"], cwd=str(ROOT), capture_output=True, text=True, encoding="utf-8",
                     errors="replace")
check("docs: the worksheets are up to date (python tools/make_worksheets.py)", out.returncode == 0, out.stdout + out.stderr)
for lang, f in (("tr", "GUIDED_EXPERIMENTS_TR.md"), ("en", "GUIDED_EXPERIMENTS_EN.md")):
    text = (ROOT / "docs" / f).read_text(encoding="utf-8")
    student, _, teacher = text.partition("## " + ("Eğitmen notu" if lang == "tr" else "Instructor note"))
    i = 0 if lang == "tr" else 1
    check(f"docs/{f}: every experiment, answers only in the instructor part",
          all(g.title[i] in student and g.title[i] in teacher and g.answer[i] not in student and g.answer[i] in teacher for g in PARTICLE + OPTICS + STAT + QUANTUM + SOLID + PLASMA))
    check(f"docs/{f}: the prediction with room to write in the student part, what you will see only in the instructor part",
          all(g.predict[i] in student and g.observe[i] not in student and g.observe[i] in teacher for g in PARTICLE + OPTICS + STAT + QUANTUM + SOLID + PLASMA) and student.count("." * 90) == 2 * len(PARTICLE + OPTICS + STAT + QUANTUM + SOLID + PLASMA))
    check(f"docs/{f}: three levels for every experiment in the student part (question, going deeper, research), with the note on levels",
          all(g.question[i] in student and g.deeper[i] in student and g.research[i] in student for g in PARTICLE + OPTICS + STAT + QUANTUM + SOLID + PLASMA)
          and ("Üç düzey" if lang == "tr" else "Three levels") in student)
readme = (ROOT / "README.md").read_text(encoding="utf-8")
check("README: the three levels in Turkish and English", "**Üç düzey:**" in readme and "**Three levels:**" in readme and "doktora" in readme.lower() and "doctorate" in readme.lower())

# ------------------------------------------------------------------------------------------------------ the windows
try:
    import tkinter as tk
    tk.Tk().destroy()
except Exception as exc:
    print(f"SKIP windows ({exc})")
    print(f"\n{sum(results)}/{len(results)} passed")
    sys.exit(0 if all(results) else 1)



def settle(app, root, limit=120.0):
    t0 = time.time()
    while time.time() - t0 < limit:
        root.update()
        if app.worker is None and app.q.empty():
            root.update()
            return True
        time.sleep(0.01)
    return False


errors = []
for lab, mod, guided, cls_pages in (("particle", "particle_lab.gui", PARTICLE, None), ("optics", "optics_lab.gui", OPTICS, None), ("stat", "stat_lab.gui", STAT, None), ("quantum", "quantum_lab.gui", QUANTUM, None), ("solid", "solid_lab.gui", SOLID, None), ("plasma", "plasma_lab.gui", PLASMA, None)):
    root = tk.Tk()
    root.report_callback_exception = lambda *e: errors.append(repr(e[1]))
    App = __import__(mod, fromlist=["App"]).App
    app = App(root)
    root.update()
    check(f"{lab}: a guided experiment for every tab", set(g.page for g in guided) == set(App.PAGES), ([g.page for g in guided], list(App.PAGES)))
    menu = app.exp_button.nametowidget(app.exp_button.cget("menu"))
    labels = [menu.entrycget(i, "label") for i in range((menu.index("end") or 0) + 1) if menu.type(i) == "command"]
    check(f"{lab}: the Experiment menu offers the guided experiment", COMMON["guided"][0 if app.lang == "tr" else 1] in labels, labels)
    for lang in ("tr", "en"):
        if app.lang != lang:
            app.set_language(lang)
            root.update()
        i = 0 if lang == "tr" else 1
        for g in guided:
            app.show_page(g.page)
            root.update()
            check(f"{lab}/{lang}/{g.key}: the status line points to it", app.status.cget("text") == COMMON["gd_hint"][i], app.status.cget("text"))
            app.predictions.pop(g.key, None)
            w = app.open_guided(g.key)
            root.update()
            text = w.box.get("1.0", "end")
            check(f"{lab}/{lang}/{g.key}: the sheet opens, beside the window and not modal, asking for the prediction first", w.alive() and root.grab_current() is None
                  and g.title[i] in text and g.predict[i] in text and g.question[i] not in text and g.observe[i] not in text, root.grab_current())
            w.pred_box.insert("1.0", "tahmin / prediction")
            w.save_prediction()
            root.update()
            text = w.box.get("1.0", "end")
            check(f"{lab}/{lang}/{g.key}: after the prediction it shows what you will see and the question at three levels",
                  g.question[i] in text and g.observe[i] in text and g.deeper[i] in text and g.research[i] in text)
            check(f"{lab}/{lang}/{g.key}: the answer is hidden until asked", g.answer[i] not in text and w.btn_answer.cget("text") == COMMON["gd_show"][i])
            w.toggle()
            text = w.box.get("1.0", "end")
            check(f"{lab}/{lang}/{g.key}: and shown with the limits when asked", g.answer[i] in text and g.limits[i] in text and w.btn_answer.cget("text") == COMMON["gd_hide"][i])
            if lang == "en":
                continue
            other = next((p for p in App.PAGES if p != g.page), None)
            if other is not None:
                app.show_page(other)                          # set up from another tab, as a student would
            else:                                             # a laboratory with one tab: from another experiment of it
                app.page.set_kind(next(k for k in app.page.kinds if k != g.form))
            root.update()
            msg = w.apply()
            root.update()
            pg = app.page
            form = pg.form_choice()
            got = {k: pg.get(k) for k in g.fields}
            check(f"{lab}/{g.key}: sets up its tab, experiment and fields", pg.key == g.page and (form is None and g.form is None or form[1] == g.form)
                  and got == g.fields and msg == COMMON["gd_done"][i].format(t=g.title[i]), (pg.key, form, {k: (v, g.fields[k]) for k, v in got.items() if v != g.fields[k]}, msg))
            if g.seed is not None and app.USES_SEED and pg.uses_seed():
                check(f"{lab}/{g.key}: with its seed, fixed", app.seed_var.get() == str(g.seed) and not app.seed_auto.get())
            if g.page == "crystal":                           # its simulation takes minutes; the guided part is the line under the form
                check(f"{lab}/{g.key}: the line under the form gives 68 eV", "68" in pg.note.cget("text"), pg.note.cget("text"))
                continue
            app.start()
            settle(app, root)
            for _ in range(5):
                root.update()
            status = app.status.cget("text")
            check(f"{lab}/{g.key}: Start runs without an error", app.failed is None and not errors and app.status.cget("fg") != app.pal["err"], (app.failed, errors, status))
            app.stop(quiet=True)
        w.close()
        root.update()
        check(f"{lab}/{lang}: the sheet closes", not w.alive())

    # safety lines, in both languages and themes as they are
    if lab == "particle":
        for lang in ("tr", "en"):
            app.set_language(lang)
            root.update()
            app.show_page("matter")
            root.update()
            s = app.page.safety_label
            check(f"particle/{lang}: Through matter shows its safety line", s.winfo_ismapped() and "Geant4" in s.cget("text") and s.cget("fg") == app.pal["warn"], s.cget("text"))
    elif lab == "optics":
        app.show_page("laser")
        for lang in ("tr", "en"):
            app.set_language(lang)
            root.update()
            pg = app.page
            for kind in pg.kinds:
                pg.set_kind(kind)
                root.update()
                s = pg.safety_label
                check(f"optics/{lang}: Laser / {kind} shows its safety line", s.winfo_ismapped() and s.cget("text") == pg.t("safety_laser") and s.cget("fg") == app.pal["warn"],
                      s.cget("text"))
    app.close()
check("no error in the windows", not errors, errors)

print(f"\n{sum(results)}/{len(results)} passed")
sys.exit(0 if all(results) else 1)
