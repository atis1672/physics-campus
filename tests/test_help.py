"""Help → Physics and mathematics (F1) of all six laboratories: no tab and no kind of experiment is left without its text, in
Turkish and in English; every experiment has the six parts in order; the Equations of every experiment carry a "⚠" limit line;
the texts keep to the markup of lab_common.help_window (no backslash, no tab, cp1254-safe apart from the formula signs that the
window draws itself); the window opens at the open tab and kind, the list on the left names every topic and section, a search
jumps to another topic, the two Help menu entries exist, and both themes and both languages draw without an error."""
import importlib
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

from lab_common import help_program  # noqa: E402
from lab_common.version import AUTHORSHIP_SEAL  # noqa: E402
from lab_common import help_window as HW  # noqa: E402

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(errors="replace")
results = []


def check(name, ok, info=""):
    results.append((name, bool(ok)))
    print(("PASS " if ok else "FAIL ") + name + ("" if ok else f"  [{str(info)[:400]}]"), flush=True)


LABS = ("particle_lab", "optics_lab", "stat_lab", "quantum_lab", "solid_lab", "plasma_lab")


def app_class(lab):
    g = importlib.import_module(lab + ".gui")
    return next(c for c in vars(g).values() if isinstance(c, type) and "PAGES" in vars(c))


def wanted(lab, page, lang):
    """The ## headings the Help must have for a tab: the display name of every kind of experiment (and of every topic of the Nucleus)."""
    tx = importlib.import_module(lab + ".texts").text
    names = [tx(lang, "k_" + k) for k in getattr(page, "kinds", ())]
    if lab == "particle_lab" and not names and page.__name__ == "NuclearPage":
        from particle_lab.gui_nuclear import TOPICS
        names = [tx(lang, "t_" + k) for k in TOPICS]
    return names


# ---------------------------------------------------------------- the texts
for lab in LABS:
    A = app_class(lab)
    check(f"{lab}: the window class names its theory module", A.THEORY is not None and hasattr(A.THEORY, "TOPICS"))
    topics = A.THEORY.TOPICS
    check(f"{lab}: every tab has a topic, and no topic is left over", set(topics) == set(A.PAGES), (set(A.PAGES) ^ set(topics)))
    for key, P in A.PAGES.items():
        body = topics.get(key)
        if not body:
            continue
        for i, lang in enumerate(("tr", "en")):
            s = body[i]
            check(f"{lab}/{key}/{lang}: a title and some text", s.startswith("# ") and len(s) > 1500, len(s))
            h2 = HW.headings(s)
            miss = [w for w in wanted(lab, P, lang) if w not in h2]
            check(f"{lab}/{key}/{lang}: every kind of experiment has its own section, under its displayed name", h2 and not miss, miss)
            check(f"{lab}/{key}/{lang}: no section twice", len(h2) == len(set(h2)), h2)
            for sec in re.split(r"(?m)^## ", s)[1:]:
                name = sec.splitlines()[0]
                h3 = re.findall(r"(?m)^### (.+)$", sec)
                check(f"{lab}/{key}/{lang}/{name}: the six parts in order", tuple(h3) == HW.PARTS[lang], h3)
                eq = sec.split("### " + HW.PARTS[lang][1] + "\n")[1].split("\n### ")[0] if HW.PARTS[lang][1] in h3 else ""
                check(f"{lab}/{key}/{lang}/{name}: an equation and a ⚠ limit line under the equations",
                      any(ln.startswith("    ") and not ln.startswith("    ⚠") for ln in eq.splitlines()) and "\n    ⚠ " in "\n" + eq)
                srcs = sec.split("### " + HW.PARTS[lang][5] + "\n")[1] if HW.PARTS[lang][5] in h3 else ""
                check(f"{lab}/{key}/{lang}/{name}: sources named", len(srcs.strip()) > 20)
            check(f"{lab}/{key}/{lang}: no backslash or tab (the markup has none)", "\\" not in s and "\t" not in s)
            bad = [ln for ln in s.splitlines() if ln.startswith(" ") and not ln.startswith("    ")]
            check(f"{lab}/{key}/{lang}: indents are four spaces (equations) or none", not bad, bad[:2])
            if lang == "en":
                tr_ = [w for w in re.findall(r"\b\w+\b", s) if set(w) & set("ğışĞİŞ")]
                check(f"{lab}/{key}/en: no Turkish word in the English text", not tr_, tr_[:5])
        tr_h, en_h = HW.headings(body[0]), HW.headings(body[1])
        check(f"{lab}/{key}: Turkish and English have the same number of sections", len(tr_h) == len(en_h), (len(tr_h), len(en_h)))

# a formula of the Help against the code: the bucket height of the Ring tab, with a synchronous phase away from zero
import math  # noqa: E402
from particle_lab import accelerator as ACC  # noqa: E402
for kw in (dict(particle="e-", p_gev=3.0, radiate=True), dict(accel_mev=0.5), dict(accel_mev=0.2, p_gev=1.0)):
    r_ = ACC.Ring(**kw)
    ps = math.asin(r_.sin_phase())
    b2 = r_.volt_mv * r_.z * 1e-3 / (math.pi * (r_.p_gev / r_.energy_gev) ** 2 * r_.harmonic * abs(r_.slip()) * r_.energy_gev)
    closed = math.sqrt(b2 * (2 * math.cos(ps) - (math.pi - 2 * ps) * math.sin(ps)))
    check(f"Help, Ring: (δ_max)² = (eV/(πβ²h|η|E))[2cos φ_s − (π − 2φ_s) sin φ_s] is the program's bucket height ({kw}, φ_s = {math.degrees(ps):.1f}°)",
          ps > 0.1 and abs(closed / r_.bucket_height() - 1) < 1e-9, (closed, r_.bucket_height()))
for i_, lang_ in ((0, "tr"), (1, "en")):
    ring_ = __import__("particle_lab.theory", fromlist=["TOPICS"]).TOPICS["ring"][i_]
    check(f"Help, Ring/{lang_}: the bucket height is written with 2cos φ_s − (π − 2φ_s) sin φ_s, the separatrix with θ = φ_s − sgn(η)φ",
          "[2cos φ_s − (π − 2φ_s) sin φ_s]" in ring_ and "θ = φ_s − sgn(η)φ" in ring_ and "(π − φ_s − φ) sin φ_s" not in ring_)

check("the commands of every laboratory are shown without signs beyond U+FFFF (Tk 8.6 search crashes on them)",
      all(max(map(ord, HW.plain(app_class(l).HELP[i], "tr"))) <= 0xFFFF for l in LABS for i in (0, 1)))
check("use of the program: every section in both languages, each one '## ' section",
      help_program.SECTIONS and all(len(p) == 2 and all(x.startswith("## ") and x.count("\n## ") == 0 and "\\" not in x for x in p) for p in help_program.SECTIONS))

# ---------------------------------------------------------------- the window
try:
    import tkinter as tk
    tk.Tk().destroy()
    window = True
except Exception as exc:
    window = False
    print(f"SKIP window ({exc})")

if window:
    from lab_common.settings import write_settings
    for lab in LABS:
        A = app_class(lab)
        for mode, lang in (("light", "tr"), ("dark", "en")):
            write_settings(theme=mode, language=lang)
            os.environ["PHYSICS_CAMPUS_LANG"] = lang
            root = tk.Tk()
            root.tk.call("tk", "scaling", 1.6667)
            errors = []
            root.report_callback_exception = lambda *e: errors.append(repr(e[1]))
            app = A(root)
            app.set_language(lang)
            root.geometry("1320x774+0+0")

            def pump(s=0.2):
                end = time.time() + s
                while time.time() < end:
                    root.update()
                    time.sleep(0.01)
            pump(0.4)
            labels = [app.help_menu.entrycget(i, "label") for i in range(app.help_menu.index("end") + 1) if app.help_menu.type(i) == "command"]
            check(f"{lab}/{lang}: the Help menu has the physics and the commands", app.t("h_theory") in labels and app.t("h_commands") in labels, labels)
            opened = []
            for key, P in A.PAGES.items():
                app.show_page(key)
                pump(0.2)
                pg = app.page
                kinds = list(getattr(pg, "kinds", ())) or [None]
                for kind in kinds:
                    if kind:
                        pg.set_kind(kind)
                        pump(0.05)
                    if lab == "particle_lab" and key == "nuclear":
                        pg.set_topic("shell")
                        pump(0.05)
                    app.help()
                    pump(0.05)
                    hw = app.help_win
                    sec = app.t(f"k_{kind}") if kind else (app.t("t_shell") if key == "nuclear" and lab == "particle_lab" else None)
                    sel = hw.tree.selection()
                    ok = hw.key == key and (sec is None or (sel and sel[0] != key and hw.tree.item(sel[0], "text") == sec and hw.goto(sec)))
                    opened.append(ok)
                    if not ok:
                        check(f"{lab}/{lang}/{key}/{kind}: F1 opens at the tab and the kind", False, (hw.key, sel, sec))
            check(f"{lab}/{lang}: F1 opens at the open tab and the chosen kind, for all {len(opened)}", all(opened))
            hw = app.help_win
            names = [hw.tree.item(i, "text") for i in hw.tree.get_children()]
            check(f"{lab}/{lang}: the list names the commands, the use of the program and every tab",
                  len(names) == len(A.PAGES) + 2 and names[0] == HW.tr("hw_commands", lang) and names[1] == HW.tr("hw_program", lang), names)
            check(f"{lab}/{lang}: every topic lists its sections", all(hw.tree.get_children(k) for k in A.PAGES))
            panes = [hw.win.nametowidget(str(x)) for w in hw.win.winfo_children() if w.winfo_class() == "Panedwindow" for x in w.panes()]
            check(f"{lab}/{lang}: both panes have their own pointer, not the resize arrow of the divider", len(panes) == 2 and all(str(x.cget("cursor")) == "arrow" for x in panes))
            hw.show("_program")
            check(f"{lab}/{lang}: Help shows the seal of the authors", AUTHORSHIP_SEAL in hw.text.get("1.0", "end"))
            pump(0.05)
            check(f"{lab}/{lang}: the use of the program shows, with its limit line", "⚠" in hw.text.get("1.0", "end") and hw.text.tag_ranges("lim"))
            last = list(A.PAGES)[-1]
            hw.show(last)
            pump(0.05)
            check(f"{lab}/{lang}: equations and limits have their own look", hw.text.tag_ranges("eq") and hw.text.tag_ranges("lim") and hw.text.tag_ranges("h3"))
            first = list(A.PAGES)[0]
            word = HW.headings(A.THEORY.TOPICS[first][0 if lang == "tr" else 1])[0]
            hw.q.set(word)
            pump(0.05)
            check(f"{lab}/{lang}: a search for a section of another tab opens that tab and marks the match", hw.key == first and hw.hit_list, (hw.key, word))
            hw.show("_commands")                                       # the list of commands has 🎤 (beyond U+FFFF)
            pump(0.05)
            hw.q.set("qqzz")
            pump(0.05)
            check(f"{lab}/{lang}: a search over the commands (with a sign beyond U+FFFF) does not crash Tk", hw.alive())
            hw.q.set("🎤")
            pump(0.05)
            check(f"{lab}/{lang}: a search for the microphone sign itself does not crash Tk", hw.alive())
            hw.q.set("zzqqxx")
            pump(0.05)
            check(f"{lab}/{lang}: a search with no match says so", hw.hits_lbl.cget("text") == HW.tr("hw_none", lang))
            hw.q.set("")
            other = "en" if lang == "tr" else "tr"
            hw.lang_box.current(0 if other == "tr" else 1)
            hw.lang_box.event_generate("<<ComboboxSelected>>")
            pump(0.05)
            check(f"{lab}/{lang}: the window's own language can be switched", hw.lang == other and hw.win.title() == HW.tr("hw_title", other))
            app.help(commands=True)
            pump(0.05)
            check(f"{lab}/{lang}: Help → Commands opens the list of commands", app.help_win.key == "_commands" and len(app.help_win.text.get("1.0", "end")) > 200)
            app.help_win.close()
            check(f"{lab}/{lang}: no error in the window", not errors, errors[:2])
            app.close()
            try:
                root.destroy()
            except Exception:
                pass

failed = [n_ for n_, ok in results if not ok]
print(f"\n{len(results) - len(failed)}/{len(results)} checks passed")
sys.exit(1 if failed else 0)
