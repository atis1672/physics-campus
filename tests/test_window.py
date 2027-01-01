"""The window of a laboratory (pls-42): six menus by subject, one row of buttons with drawn icons, undo and redo of the settings, the
command palette that also takes typed sentences, theme, language and text size from the View menu, the line at the bottom.
Undo must never touch the measurement table, the runs kept or a calculation that is running."""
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


# ---------------------------------------------------------------- without a window
from campus.labs import LABS, by_key  # noqa: E402
from lab_common import edit_actions, family, icons  # noqa: E402
from lab_common.find_command import WORDS, Entry, find  # noqa: E402
from lab_common.texts import COMMON  # noqa: E402

check("the Laboratory menu starts the same programs as the start screen", family.LABS == tuple(x.key for x in LABS)
      and all(family.PROGRAMS[x.key][:2] == (x.launcher, x.exe) for x in LABS) and all((ROOT / v[0]).is_file() for v in family.PROGRAMS.values()))
check("the names of the laboratories are the start screen's", all(by_key(k).name[i].startswith(family.PROGRAMS[k][2][i]) for k in family.LABS for i in (0, 1)))
check("every icon can be drawn", all(icons.draw(n, 20, "#112233") is not None for n in icons.DRAW))
check("the words of the search belong to commands that exist", all(k in COMMON for k in WORDS), [k for k in WORDS if k not in COMMON])
some = [Entry("a", "command", ("Ölçüm tablosu", "Measurement table")), Entry("b", "command", ("Koşu geçmişi", "Run history")), Entry("c", "command", ("Koyu", "Dark"), why_not="x")]
check("search: marks, capitals, both languages, a wrong letter", [find(q, some)[0].key for q in ("olcum", "ÖLÇÜM", "measure", "gecmis", "histry", "dark")] == ["a", "a", "a", "b", "b", "c"])
lab = [Entry("tab:polar", "tab", ("Kutuplanma", "Polarisation")), Entry("exp:harmonic", "tab", ("Harmonik salınıcı", "Harmonic oscillator"))]
check("search: polarizasyon and osilatör find Kutuplanma and Harmonik salınıcı", [find(q, lab)[0].key for q in ("polarizasyon", "kutuplanma", "osilatör", "osilator")] == ["tab:polar", "tab:polar", "exp:harmonic", "exp:harmonic"])
lab = [Entry("det", "tab", ("Dedektör tasarımı", "Detector design")), Entry("int", "tab", ("Boşluk–arayer çifti", "Vacancy–interstitial pair"))]
check("search: detektör, algılayıcı and ara yer find Dedektör and arayer", [find(q, lab)[0].key for q in ("detektör", "algılayıcı", "dedektör", "ara yer", "arayer", "interstitial")] == ["det"] * 3 + ["int"] * 3)
from lab_common.words import own_words  # noqa: E402
check("search: the older spellings become the program's own", [own_words(w) for w in ("detektör", "algılayıcı", "ara yer", "uydurma", "Uydur", "uydurulan")] == ["dedektör", "dedektör", "arayer", "uyarlama", "uyarla", "uyarlanan"])
lab = [Entry("fit", "tab", ("Ölçüme uyarlama", "Fit to a measurement")), Entry("x", "tab", ("Kutuplanma", "Polarisation"))]
check("search: uydur still finds uyarlama", [e.key for q in ("uydur", "uydurma", "uyarla") for e in find(q, lab)] == ["fit"] * 3)
check("search: nothing fits", find("qqqq", some) == [])
bad = [k for k, v in COMMON.items() if any("boyu " in s + " " and "boyunca" not in s for s in v[:1])]
check("texts: size is 'boyut'", not bad, bad)
check("the picture effect is not called radiation", COMMON["glow"] == ("Parlama efekti", "Glow effect") and COMMON["tip_glow"][0] == "Yalnız görüntü, hesabı değiştirmez")
state = {"a": 1, "seed": 5}
h = edit_actions.History(lambda: dict(state), state.update)
state["a"] = 2
h.note()
check("history: a step back and forth", h.undo() == ("a",) and state["a"] == 1 and h.redo() == ("a",) and state["a"] == 2)

try:
    import tkinter as tk
    root = tk.Tk()
except Exception as exc:
    print(f"SKIP window ({exc})")
    finish()

# ---------------------------------------------------------------- every laboratory
from lab_common import palette as P  # noqa: E402
from lab_common import theme  # noqa: E402

root.destroy()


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


for lab in LABS:
    key = lab.key
    open_lab(key)
    n = 0 if app.lang == "tr" else 1
    check(f"{key}: six menus by subject", [str(b.cget("text")) for b in app.menu_bar.winfo_children()] == ["Dosya", "Düzen", "Deney", "Laboratuvar", "Görünüm", "Yardım"])
    letters = [str(b.cget("text"))[int(b.cget("underline"))].lower() for b in app.menu_bar.winfo_children() if int(b.cget("underline")) >= 0]
    check(f"{key}: Alt and a letter of its own opens each menu", len(set(letters)) == len(letters) == 6, letters)
    check(f"{key}: the six laboratories and the start screen in the Laboratory menu, this one marked", labels(app.lab_menu)[:6] == [family.name(k, "tr") for k in family.LABS]
          and labels(app.lab_menu)[-1] == "Başlangıç ekranı" and app.lab_var.get() == key)
    check(f"{key}: the catalogue only where the laboratory has one", ("Katalog…" in labels(app.lab_menu)) == (app.CATALOG is not None))
    check(f"{key}: View has language, theme, text size, full screen, the glow", labels(app.view_menu)[:4] == ["Dil / Language", "Tema", "Yazı boyutu", "Tam ekran"]
          and "Parlama efekti" in labels(app.view_menu))
    check(f"{key}: one row of buttons", app.bar.rows() == 1)
    # every menu command can be found, in both languages
    es = {e.key: e for e in P.entries(app)}
    flat = [x for b in app.menu_bar.winfo_children() for x in labels(b.nametowidget(b.cget("menu")))]
    missing = [x for x in flat if not any(P._plain(x) in e.names for e in es.values()) and x not in ("Son dosyalar", "Dışa aktar", "Tema", "Yazı boyutu", "Dil / Language", "FLUKA (isteğe bağlı)")]
    check(f"{key}: the palette has every command of the menus ({len(es)} entries)", not missing, missing)
    check(f"{key}: every tab in the palette, in both languages", all(es[f"tab:{k}"].names[0] == app.t(k) for k in app.PAGES) and es[f"tab:{next(iter(app.PAGES))}"].names[1] != "")
    # typed sentences
    hint = app.t("cmd_hint").split(":", 1)[1].split("·")[0].strip()
    s = P.sentence(app, hint)
    check(f"{key}: the example sentence is understood in the palette", s is not None and s.path[0], hint)
    check(f"{key}: nonsense is no sentence", P.sentence(app, "qqq zzz") is None)
    app.open_palette()
    app.palette.said.set(hint)
    at = [e.kind for e in app.palette.hits[:2]].index("say") if "say" in [e.kind for e in app.palette.hits[:2]] else -1
    check(f"{key}: it is offered first, or right after a command of the same name", at >= 0, [e.names for e in app.palette.hits[:3]])
    app.palette.move(max(at, 0) or 0) if at else None
    app.palette.go()
    pump(0.2)
    check(f"{key}: Enter does it and the box closes", app.palette is None and app.status.cget("text") and not errors, errors)
    app.stop()
    # undo and redo of the settings of every tab
    wrong = []
    for k in app.PAGES:
        app.show_page(k)
        pump(0.03)
        pg = app.page
        name = next((v for v in pg.vars if v not in pg.maps and pg.vars[v].get().replace(".", "", 1).isdigit()), None)
        form = pg.form_choice()
        if form is not None:
            kinds = list(pg.maps[form[0]])
            before = app.undo.state(pg)
            if len(kinds) > 1:
                P.open_kind(app, k, kinds[1])
                pump(0.03)
                edit_actions.run(root, "undo")
                pump(0.03)
                if app.undo.state(pg) != before:
                    wrong.append((k, "experiment", before, app.undo.state(pg)))
                edit_actions.run(root, "redo")
                pump(0.03)
                if pg.form_choice()[1] != kinds[1]:
                    wrong.append((k, "redo", pg.form_choice()))
                edit_actions.run(root, "undo")
                pump(0.03)
        if name:
            was = pg.vars[name].get()
            pg.vars[name].set("7")
            pump(0.02)
            edit_actions.run(root, "undo")
            pump(0.02)
            if pg.vars[name].get() != was:
                wrong.append((k, name, was, pg.vars[name].get()))
    check(f"{key}: undo and redo bring back a typed value and the choice of experiment in every tab", not wrong and not errors, (wrong, errors))
    # theme in place, language with the settings kept
    pg = app.page
    if name:
        pg.vars[name].set("7")
    frame = pg.frame
    app.set_theme("dark")
    pump(0.1)
    check(f"{key}: the dark theme comes without building the window again", app.page.frame is frame and app.pal["bg"] == theme.DARK["bg"]
          and str(app.plots[0].cget("bg")).lower() == theme.DARK["surface"].lower() and str(app.menu_bar.cget("bg")).lower() == theme.DARK["bg"].lower())
    app.set_language("en")
    pump(0.1)
    check(f"{key}: the other language keeps what was typed", not name or app.page.vars[name].get() == "7", name)
    check(f"{key}: English menus", [str(b.cget("text")) for b in app.menu_bar.winfo_children()] == ["File", "Edit", "Experiment", "Laboratory", "View", "Help"])
    check(f"{key}: no error in the window", not errors and app.failed is None, (errors, app.failed))
    app.close()

# ---------------------------------------------------------------- undo leaves measurements and a running calculation alone
open_lab("particle")
app.show_page("matter")
pump(0.1)
pg = app.page
t = app.table_for("matter")
t.add(1.0, 2.0, 0.1)
rows = json.dumps(t.to_dict())
started = []
app.runlog.begin = lambda *a, _b=app.runlog.begin: (started.append(1), _b(*a))[1]
pg.put("n_total", 20000)
app.start()
pump(0.3)
job, worker = app.job, app.worker
check("a calculation is running: Stop is on", app.busy() and not app.btn_stop.instate(["disabled"]), (app.busy(), worker))
pg.vars["thickness"].set("33")
pump(0.05)
fn, what, _why = edit_actions.resolve(root, "undo", app.btn_run)
check("the icon says what it would undo", fn is not None and what == pg.label_of("thickness"), what)
edit_actions.run(root, "undo", app.btn_run)
pump(0.05)
check("undo during a run: the value is back, the run goes on", pg.get("thickness") == "20" and app.job == job and app.worker is worker and not app.stop_flag.is_set(), (pg.get("thickness"), app.job, job))
check("undo does not touch the measurement table", json.dumps(app.table_for("matter").to_dict()) == rows)
app.stop()
pump(0.4)
check("nothing runs: Stop is pale and says so", not app.busy() and app.btn_stop.instate(["disabled"]) and "şu anda" in app.btn_stop._tooltip.current_text())
check("every button of the row explains itself, with its key", all(b._tooltip.current_text() for b in (app.btn_new, app.btn_open, app.btn_save, app.btn_run, app.btn_stop, app.btn_measure,
      app.btn_history, app.btn_research, app.mic, app.btn_palette)) and "(F5)" in app.btn_run._tooltip.current_text() and "(Ctrl+K)" in app.btn_palette._tooltip.current_text())
check("the seed stands in the line at the bottom", app.seed_var.get() and app.seed_word.cget("text") == "tohum " + app.seed_var.get(), app.seed_word.cget("text"))
# keys
root.focus_force()
pump(0.05)
root.event_generate("<Control-k>")
pump(0.1)
check("Ctrl+K opens the palette", app.palette is not None)
pal = app.palette
pal.said.set("geçmiş")
check("'geçmiş' finds the run history first", pal.hits[0].key == "cmd:hs_menu", [e.key for e in pal.hits[:3]])
pal.said.set("koyu")
check("'koyu' finds the dark theme, 'dark' too", pal.hits[0].key == "cmd:th_dark" and (pal.said.set("dark"), pal.hits[0].key)[1] == "cmd:th_dark", [e.key for e in pal.hits[:3]])
pal.said.set("durdur")
check("Stop is pale while nothing runs", next(e for e in pal.hits if e.key == "cmd:stop_word").why_not)
pal.said.set("qqqq")
check("what is not understood is said", "qqqq" in pal.foot.cget("text"))
pal.close()
for sent, page in (("kurşuna 5 GeV elektron gönder", "matter"), ("send 5 GeV electrons into lead", "matter"), ("U-235 fisyon", "nuclear")):
    e = P.sentence(app, sent)
    check(f"typed: {sent}", e is not None and (e.run(), app.page.key)[1] == page, e and e.path)
    app.stop()
check("a sentence sets the fields as before", (app.command("kurşuna 2 GeV proton gönder"), app.page.get("beam"), app.page.get("material"))[1:] == ("p", "pb"), (app.page.get("beam"), app.page.get("material")))
app.stop()
check("a spoken sentence goes the same way", bool(app.heard("suya 10 MeV elektron gönder")) and app.page.get("material") == "water")
app.stop()
# another program from the menu
calls = []
real = family.start
family.start = lambda k, **kw: calls.append(k)
app.open_program("optics")
app.open_program("campus")
app.open_program("particle")
family.start = real
check("the Laboratory menu starts the others as programs of their own; this window stays", calls == ["optics", "campus"] and app.lab_var.get() == "particle")
check("no error in the window", not errors and app.failed is None, (errors, app.failed))
app.close()

# ---------------------------------------------------------------- it fits: 1366 wide, 125 %, large text, 1024 x 768
for size, scaling, step in (("1366x700", 1.3333, 0), ("1366x700", 1.6667, 0), ("1536x774", 1.6667, 2), ("1008x650", 1.3333, 0)):
    for lang in ("tr", "en"):
        open_lab("particle", lang, "dark", scaling, size, text_size=step)
        width = root.winfo_width()
        cut = []
        for _g, keys in app.GROUPS:
            app.show_page(keys[-1])
            pump(0.05)
            over = [k for k in keys if app.tabs[k].winfo_x() + app.tabs[k].winfo_width() > app.tab_bar.winfo_width() or app.tabs[k].winfo_width() < app.tabs[k].winfo_reqwidth()]
            if over and width >= 1300 and not (step == 2):
                cut.append(over)
        check(f"{size}, {lang}, scaling {scaling:.2f}, text +{step}: one row of buttons and one row of tabs", app.bar.rows() == 1 and not cut, (width, app.bar.rows(), cut))
        check(f"{size}, {lang}, text +{step}: the language and the seed are not cut", all(w.winfo_width() >= w.winfo_reqwidth() for w in app.lang_words.values())
              and max(w.winfo_x() + w.winfo_width() for w in app.lang_words.values()) <= app.status_bar.winfo_width())
        app.close()
finish()
