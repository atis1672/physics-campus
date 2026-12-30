"""The settings at the left (pls-43): every setting on a row of its own with its unit in a column at the right of the box, what a setting
means on resting on it, rarely changed ones folded under "Advanced" that never act unseen, room for the results on a low screen,
the question about measurements that are in no file, the place of the window, undo in the measurement table."""
import faulthandler
import json
import os
import sys
import tempfile
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
TMP = Path(tempfile.mkdtemp())
os.environ["PHYSICS_CAMPUS_SETTINGS_DIR"] = str(TMP)
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(errors="replace")
results = []


def check(name, ok, info=""):
    results.append(bool(ok))
    print(("PASS " if ok else "FAIL ") + name + ("" if ok else f"  [{str(info)[:400]}]"), flush=True)


def finish():
    print(f"\n{sum(results)}/{len(results)} passed")
    sys.exit(0 if all(results) else 1)


faulthandler.dump_traceback_later(1000, exit=True)      # a window that never comes to rest fails here instead of hanging

# ---------------------------------------------------------------- without a window
from campus.labs import LABS  # noqa: E402
from lab_common.measure import rounded  # noqa: E402
from lab_common.page import list_need, split_label  # noqa: E402
from lab_common.texts import COMMON  # noqa: E402

check("a label parts into name and unit", split_label("Gradyan (MV/m)")[:2] == ("Gradyan", "MV/m") and split_label("Hücre sayısı")[:2] == ("Hücre sayısı", ""),
      [split_label("Gradyan (MV/m)"), split_label("Hücre sayısı")])
check("a value of about zero is written on the scale of its uncertainty", rounded(9e-16, 0.12) == "0.00 ± 0.12" and rounded(9.8123, 0.0461) == "9.812 ± 0.046"
      and rounded(2e-6, 3e-5) == "(0.2 ± 3.0)e-5" and rounded(1.234e-5, 3e-7) == "(1.234 ± 0.030)e-5", [rounded(9e-16, 0.12), rounded(2e-6, 3e-5)])
for lab in LABS:
    T = __import__(f"{lab.key}_lab.texts", fromlist=["T"]).T
    tips = {k[:-4] for k in T if k.endswith(".tip")}
    check(f"{lab.key}: every explanation belongs to a setting, in both languages", tips and all(k in T for k in tips) and all(all(T[k + ".tip"]) for k in tips),
          sorted(k for k in tips if k not in T))

import tkinter as tk
try:
    tk.Tk().destroy()
except tk.TclError as exc:                         # no screen: the rest needs a window
    print("SKIP the windows:", exc)
    finish()

def pump(s=0.05):
    end = time.time() + s
    while time.time() < end:
        root.update()
        time.sleep(0.005)


def labels(m):
    return [m.entrycget(i, "label") for i in range((m.index("end") or 0) + 1) if m.type(i) != "separator"]


def open_lab(key, lang="tr", mode="light", scaling=None, size="1320x740", **more):
    global root, app, errors
    (TMP / "settings.json").write_text(json.dumps({"theme": mode, "language": lang, **more}), encoding="utf-8")
    from lab_common import settings, textsize
    settings.set_language(lang)
    textsize._step = None
    root, errors = tk.Tk(), []
    if scaling:
        root.tk.call("tk", "scaling", scaling)
    root.report_callback_exception = lambda *e: errors.append(repr(e[1]))
    app = __import__(f"{key}_lab.gui", fromlist=["App"]).App(root)
    root.geometry(size + "+0+0")
    pump(0.3)
    return app


def fields(pg):
    return [(n, w) for n, w in pg.units.items() if w.winfo_ismapped()]


def inside(w, box):
    x, bx = w.winfo_rootx(), box.winfo_rootx()
    return x >= bx - 1 and x + w.winfo_width() <= bx + box.winfo_width() + 1


SIZES = ((None, "1366x728", 0), (1.6667, "1536x800", 0), (1.6667, "1536x800", 2), (None, "1024x700", 0))
for lab in LABS:
    key = lab.key
    for n_, (scaling, size, step) in enumerate(SIZES):
        for lang in ("tr", "en"):
            open_lab(key, lang, "dark" if lang == "en" else "light", scaling, size, text_size=step)
            app.stop(quiet=True)
            app.work = app.guard = lambda *_a: None      # only the layout is looked at: nothing is calculated meanwhile
            wrong, low, nofold, cut, short = [], [], [], [], []
            for k, pg in app.pages.items():
                app.show_page(k)
                for kind in (getattr(pg, "kinds", None) or [None]):
                    if kind is not None and hasattr(pg, "set_kind"):
                        pg.set_kind(kind)
                    for on in ((False, True) if pg._more_button is not None else (False,)):
                        if pg._more_button is not None and pg.more_shown != on:
                            pg.toggle_more()
                        pump(0.03)
                        us = fields(pg)
                        if len({u.winfo_rootx() for _n, u in us}) > 1:
                            wrong.append((k, kind, "not in one line"))
                        for nm, u in us:
                            row = u.grid_info()["row"]
                            box = [w for w in pg.frame.grid_slaves(row=row, column=1)]
                            if not box or u.winfo_rootx() < box[0].winfo_rootx() + box[0].winfo_width() or not inside(u, app.form.canvas) or u.winfo_width() < u.winfo_reqwidth():
                                wrong.append((k, kind, nm))
                        for w in pg.frame.winfo_children():
                            if w.winfo_class() == "TCombobox" and w.winfo_ismapped() and list_need(w) > w.winfo_width():
                                short.append((k, kind, max(w.tk.splitlist(w.cget("values")), key=len), list_need(w), w.winfo_width()))
                            if w.winfo_class() == "Label" and w.winfo_ismapped() and w.winfo_reqwidth() > w.winfo_width():
                                cut.append((k, kind, "name", str(w.cget("text"))))
                            if w.winfo_class() in ("Label", "TEntry", "TCombobox", "TButton") and w.winfo_ismapped() and not inside(w, app.form.canvas):
                                cut.append((k, kind, w.winfo_class(), str(w.cget("text")) if w.winfo_class() == "Label" else ""))
                        if app.info_box.winfo_height() < app.px(110):
                            low.append((k, kind, on, app.info_box.winfo_height()))
                        if on is False and app.form.scrolls() and scaling is None and n_ == 0:
                            nofold.append((k, kind))
                    if pg._more_button is not None and pg.more_shown:
                        pg.toggle_more()
            what = f"{key}/{lang} {size}{' at 125 %' if scaling else ''}{' largest text' if step else ''}"
            check(f"{what}: units in one column right of their boxes, whole", not wrong, wrong[:6])
            check(f"{what}: nothing of the form is cut at the side", not cut, cut[:6])
            check(f"{what}: every list shows its longest entry whole, arrow and frame counted", not short, short[:6])
            check(f"{what}: the results keep their room, with Advanced open too", not low, low[:6])
            if n_ == 0:
                check(f"{what}: with Advanced closed the settings need no scrolling", not nofold, nofold[:6])
            check(f"{what}: no error", not errors, errors)
            app.close()

# ---------------------------------------------------------------- Advanced, explanations, the wheel
open_lab("particle", size="1366x728")
app.show_page("ring")
pump(0.1)
pg = app.page
adv = list(dict.fromkeys(n for n, _w in pg._more))
check("Advanced: closed at first, its settings keep their first values", not pg.more_shown and adv and not pg.changed_advanced() and all(not w.winfo_ismapped() for _n, w in pg._more))
name = "offset"
pg.vars[name].set("9")
pump(0.05)
check("Advanced: a changed setting inside is said on the closed button", COMMON["more_changed"][0].format(n=1) in str(pg._more_button.cget("text")), pg._more_button.cget("text"))
check("Advanced: resting on it lists the values, with the first value of the changed one", "9" in pg._more_tip() and COMMON["more_was"][0].format(v=pg.base[name]) in pg._more_tip(), pg._more_tip())
pg.toggle_more()
pump(0.2)
check("Advanced: opened, and the heading is in sight", pg.more_shown and pg._more_button.winfo_rooty() >= app.form.canvas.winfo_rooty() - 1
      and pg._more_button.winfo_rooty() + pg._more_button.winfo_height() <= app.form.canvas.winfo_rooty() + app.form.canvas.winfo_height())
tip = pg.tip("focal")
check("a setting explains itself: what it is, its unit, the first value", all(x in tip for x in ("odak", COMMON["tip_unit"][0].format(u="m"), COMMON["tip_base"][0].format(v=pg.base["focal"]))), tip)
app.show_page("matter")
pump(0.1)
boxes = [w for w in app.page.frame.winfo_children() if w.winfo_class() == "TCombobox"]
before = [w.get() for w in boxes]
for w in boxes:
    w.event_generate("<Button-5>", x=4, y=4)
    w.event_generate("<Button-4>", x=4, y=4)
pump(0.05)
check("the wheel over a list changes nothing", [w.get() for w in boxes] == before)
app.close()

# ---------------------------------------------------------------- measurements that are in no file
from lab_common import shell as SH  # noqa: E402

open_lab("optics")
asked = []
answer = [None]
SH.messagebox.askyesnocancel = lambda *a, **k: (asked.append(a), answer[0])[1]
app.ask_new()
check("nothing measured: a new experiment asks nothing", not asked)
mw = app.open_measure()
mw.e_x.insert(0, "1"); mw.e_y.insert(0, "2"); mw.add()
mw.e_x.insert(0, "2"); mw.e_y.insert(0, "4"); mw.add()
pump(0.05)
rows = list(mw.table.rows)
check("the table takes the readings", len(rows) == 2 and app.unsaved() == [app.page.key], rows)
mw.tree.selection_set("0"); mw.delete(); pump(0.05)
check("a deleted reading comes back with undo, and goes again with redo", len(mw.table.rows) == 1 and (mw.steps.undo(), list(mw.table.rows) == rows)[1]
      and (mw.steps.redo(), len(mw.table.rows) == 1)[1] and (mw.steps.undo(), list(mw.table.rows) == rows)[1], mw.table.rows)
app.ask_new(); pump(0.05)
check("readings in no file: a new experiment asks, and Cancel keeps them", len(asked) == 1 and list(app.table_for(app.page.key).rows) == rows)
closed = []
real, app.close = app.close, lambda: closed.append(1)
app.ask_close()
check("closing asks too, and Cancel keeps the window", len(asked) == 2 and not closed)
path = TMP / "x.json"
SH.filedialog.asksaveasfilename = lambda **k: str(path)
answer[0] = True
app.ask_close()
check("Yes saves the experiment with its readings, then closes", closed == [1] and path.is_file() and "2" in path.read_text(encoding="utf-8") and not app.unsaved())
app.ask_close()
check("once saved, nothing is asked", len(asked) == 3 and closed == [1, 1], len(asked))
app.close = real
place = json.loads((TMP / "settings.json").read_text(encoding="utf-8")).get("window_" + app.KEY, {})
check("the place and size of the window are kept", place.get("at") == root.geometry(), (place, root.geometry()))    # Windows makes it no wider than its screen
app.close()
(TMP / "settings.json").write_text(json.dumps({"language": "tr", "theme": "light", "window_" + app.KEY: {"at": "940x650+20+10", "full": False}}), encoding="utf-8")
root = tk.Tk(); errors = []
app = __import__("optics_lab.gui", fromlist=["App"]).App(root); pump(0.4)
check("and it opens there again", root.geometry().startswith("940x650"), root.geometry())
app.close()
(TMP / "settings.json").write_text(json.dumps({"language": "tr", "theme": "light", "window_" + app.KEY: {"at": "1100x650+9000+10", "full": False}}), encoding="utf-8")
root = tk.Tk()
app = __import__("optics_lab.gui", fromlist=["App"]).App(root); pump(0.3)
check("a place that is off the screen (another monitor) is not used", root.winfo_rootx() < root.winfo_screenwidth() - 200, root.geometry())
app.close()
check("no error in the windows", not errors, errors)
finish()
