"""The settings at the left come to rest (pls-43): whatever the height of the window, the text size, the scaling, the language, the tab and
its experiment, the layout is finished after a few updates and then stays as it is. A form that moved its lists because the scroll bar
came, and lost the scroll bar because the lists had moved, froze the window for good.

    python tests/test_layout_rest.py [--all] [laboratory ...]

Every form is looked at with every scaling. The window is pulled to its five heights at 125 % with the normal and the largest text (on Windows,
where that is several times slower, in English only); --all does so everywhere (about 10 000 sizes of the window)."""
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


ALL = "--all" in sys.argv
faulthandler.dump_traceback_later(1000 if ALL else 540, exit=True)      # an endless layout fails here instead of hanging
import tkinter as tk
try:
    tk.Tk().destroy()
except tk.TclError as exc:                         # no screen: nothing to look at
    print("SKIP the windows:", exc)
    finish()

from campus.labs import LABS  # noqa: E402
from lab_common import textsize  # noqa: E402
from lab_common.page import Page  # noqa: E402
from lab_common.widgets import FormScroll  # noqa: E402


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


MOST = 40                                          # layouts of one state; a form at rest needs a few
count, endless = [0], []


def watched(real, name):
    def run(self, *a):
        count[0] += 1
        if count[0] > MOST:                        # let the endless one go, so that the test can say where it was
            endless.append((where[0], name))
            return None
        return real(self, *a)
    return run


where = [None]
FormScroll.fit = watched(FormScroll.fit, "FormScroll.fit")
Page.fit_lists = watched(Page.fit_lists, "Page.fit_lists")


def lists_and_names(pg):
    """How the names and lists are laid out: which row and column, and where a name wraps."""
    return tuple((str(w), w.grid_info().get("row"), w.grid_info().get("columnspan"), str(w.cget("wraplength")) if "wraplength" in w.keys() else "")
                 for w in pg.frame.winfo_children() if w.winfo_manager() == "grid")


def with_and_without_bar(pg):
    """The layout with the scroll bar shown and with it hidden: it has to be the same one. This is the cause of the endless layout itself,
    so it is looked at in every form, whether or not the fonts of this computer lead to the round."""
    f, out, real = app.form, [], app.form.fit
    f.fit = lambda: setattr(f, "asked", False)                 # the bar is put here by hand
    try:
        for shown in (True, False):
            f.bar.pack_forget()
            if shown:
                f.bar.pack(side="right", fill="y", before=f.canvas, padx=(4, 0))
            root.update()
            pg.fit_lists()
            root.update()
            out.append(lists_and_names(pg))
    finally:
        f.fit = real
        f.ask()
    return out


# Where the scroll bar comes and goes: the heights around the one at which the settings just fit above the results, closer than one row
# of the form, and the ordinary ones of a small and a large screen.
AROUND = (-30, -12, 1, 9)


def moves():
    """Is anything laid out again although nothing happened? A round can have two steps and look the same after each second one,
    so the calls are counted, not the places of the widgets compared."""
    before = count[0]
    for _ in range(5):
        root.update()
    return count[0] > before


def heights():
    f = app.form
    fits = root.winfo_height() - app.side.winfo_height() + f.body.winfo_reqheight() + f.foot.winfo_reqheight() + f.room()
    return sorted({min(max(fits + d, 480), 1000) for d in AROUND} | {800})


STEPS = textsize.STEPS
only = [a for a in sys.argv[1:] if a != "--all"] or ["particle", "solid", "plasma"]      # laboratories to look at; the others are in test_layout_rest_2.py
for lab in LABS:
    key = lab.key
    if key not in only:
        continue
    for scaling, lang, start in [(z, g, b) for z in (96 / 72, 120 / 72, 144 / 72) for g in ("tr", "en") for b in (0, STEPS[-1])]:
        pull = ALL or (scaling == 120 / 72 and (lang == "en" or not sys.platform.startswith("win")))
        if not pull and start == 0:                  # the largest text is the hard case
            continue
        # started at the normal size and changed while the window is open, and started at the largest size: a few notes keep the width they
        # were made with, so the two are not the same form
        count[0], where[0] = 0, (key, lang, "opening")
        del endless[:]
        open_lab(key, lang, "light", scaling, "1366x728", text_size=start)
        app.stop(quiet=True)
        root.minsize(1, 1)
        app.work = app.guard = lambda *_a: None      # only the layout is looked at: nothing is calculated meanwhile
        app.view.master.pack_forget()                # and nothing is drawn: the picture and the graphs have no part in it
        restless, follows, states, forms = [], [], 0, 0
        for step in ((STEPS if ALL else (0, STEPS[-1])) if start == 0 else (start,)):
            textsize.set_step(root, step)
            pump(0.12)
            for k, pg in app.pages.items():
                app.show_page(k)
                fc = pg.form_choice()
                for kind in (list(pg.maps[fc[0]]) if fc else [None]):
                    if kind is not None:
                        pg.choose(kind)
                    for on in ((False, True) if pg._more_button is not None else (False,)):
                        if pg._more_button is not None and pg.more_shown != on:
                            pg.toggle_more()
                        where[0], count[0] = (k, kind, f"text {step}", "Advanced open" if on else ""), 0
                        root.update()
                        shown, hidden = with_and_without_bar(pg)
                        forms += 1
                        if shown != hidden:
                            follows.append(where[0])
                        for h in (heights() if pull else ()):
                            where[0], count[0] = (k, kind, f"text {step}", f"height {h}", "Advanced open" if on else ""), 0
                            root.geometry(f"1366x{h}")
                            for _ in range(5):
                                root.update()
                            states += 1
                            if moves():
                                restless.append(where[0])
        what = f"{key}/{lang} at {round(scaling * 75)} %{', opened at the largest text' if start else ''}"
        check(f"{what}: no layout goes round in circles ({forms} forms, {states} heights)", not endless, endless[:4])
        check(f"{what}: names and lists stand the same with and without the scroll bar", not follows, (len(follows), follows[:4]))
        check(f"{what}: every form is at rest after a few updates", not restless, restless[:4])
        check(f"{what}: no error", not errors, errors)
        app.close()
finish()
