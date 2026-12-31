"""Decimal numbers as they are shown (a comma in Turkish and Russian, a point in English) and as they are typed (both).

The texts and the typed lists need no window; with a display every number field of every tab is filled once with a comma and the
experiment is started: the program must read it like the point."""
import os
import re
import sys
import tempfile
import time
import tkinter as tk
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
os.environ["PHYSICS_CAMPUS_SETTINGS_DIR"] = tempfile.mkdtemp()
os.environ["PHYSICS_CAMPUS_LANG"] = "tr"
from lab_common.decimals import shown, shown_svg, typed_list  # noqa: E402

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(errors="replace")
results = []


def check(name, ok, info=""):
    results.append(bool(ok))
    print(("PASS " if ok else "FAIL ") + name + ("" if ok else f"  [{str(info)[:1500]}]"), flush=True)


# ------------------------------------------------------------------------------------------------------------------ the texts
SHOWN = {
    "R = 0.5 ± 0.02 nm": "R = 0,5 ± 0,02 nm", "-1.5e-10 eV": "-1,5e-10 eV", "%5.41": "%5,41", "×1.25": "×1,25", "0.2–0.5 Å": "0,2–0,5 Å",
    "0.5, 1.0, 2": "0,5; 1,0; 2", "(0.5, 0.25)": "(0,5; 0,25)", "Oran 0.5.": "Oran 0,5.", "2.27'de": "2,27'de", "T = 2.27, L = 16": "T = 2,27, L = 16",
    "1, 2, 3": "1, 2, 3",
}
KEPT = ["Physics Campus 1.1.0", "sürüm 2.5", "Python 3.12", "NuFIT 6.0", "§ 2.6", "tablo 2.3", "10.5281/zenodo.25696249", "https://doi.org/10.1103/PhysRev.85.808",
        "kosu_0.5.csv", "/home/a/0.5/run.json", r"C:\veri 0.5\run 2.csv", "arXiv:1604.01415", "results.csv", "xraylib 4.3", "CC BY 4.0"]
bad = [(a, shown(a, "tr")) for a, b in SHOWN.items() if shown(a, "tr") != b or shown(b, "tr") != b or shown(a, "ru") != b]
check("a decimal comma in Turkish and Russian, and doing it twice changes nothing more", not bad, bad)
bad = [(a, shown(a, "tr")) for a in KEPT if shown(a, "tr") != a]
check("versions, sections, addresses, DOIs and file names keep the point", not bad, bad)
check("English texts do not change", all(shown(a, "en") == a for a in [*SHOWN, *KEPT]))
svg = '<svg><path d="M0.5,1.5 L2.5,3.5"/><text x="1.5" y="2.5">0.25 nm</text></svg>'
check("only the words of an SVG drawing change, not its coordinates", shown_svg(svg, "tr") == svg.replace("0.25 nm", "0,25 nm"), shown_svg(svg, "tr"))
LISTS = {"0,5; 1": ["0.5", "1"], "0.5, 1": ["0.5", "1"], "0,5 1": ["0.5", "1"], "1,2,3": ["1", "2", "3"], "0.5,1.5": ["0.5", "1.5"], "8 16 32": ["8", "16", "32"], "": []}
bad = [(s, lang, typed_list(s, lang)) for s, v in LISTS.items() for lang in ("tr", "en") if s != "0,5 1" or lang == "tr" if typed_list(s, lang) != v]
check("a typed list is read with a comma or a point", not bad, bad)
check("a single comma: one number in Turkish, two in English", typed_list("1,5", "tr") == ["1.5"] and typed_list("1,5", "en") == ["1", "5"])

# ------------------------------------------------------------------------------------------------- the fields and what is shown
def texts(w):
    """Every text on the screen under w, without what stands in the entry fields (they show what was typed)."""
    c = w.winfo_class()
    if c == "Text":
        yield w.get("1.0", "end")
    elif c == "Canvas":
        yield from (w.itemcget(i, "text") for i in w.find_all() if w.type(i) == "text")
    elif c == "TCombobox":
        yield w.get()
    elif c not in ("Entry", "TEntry", "Spinbox", "TSpinbox", "Listbox"):
        try:
            yield str(w.cget("text"))
        except tk.TclError:
            pass
    for k in w.winfo_children():
        yield from texts(k)


try:
    root = tk.Tk()
except tk.TclError as exc:
    print(f"SKIP the fields: no display ({exc})")
    root = None
if root is not None:
    from campus.labs import LABS  # noqa: E402
    for lab in LABS:
        root.destroy()
        root = tk.Tk()
        app = __import__(f"{lab.key}_lab.gui", fromlist=["App"]).App(root)
        said, n, tried, points = [], 0, 0, set()
        say = app.say
        app.say = lambda s, error=False: (said.append(s) if error else None, say(s, error))
        for key in app.PAGES:
            app.show_page(key)
            root.update()
            page = app.page
            form = page.form_choice()
            kinds = list(page.maps[form[0]]) if form else []
            for kind in kinds or [None]:
                if kind is not None:
                    page.choose(kind)
                    root.update()
                fields = [k for k in page.vars if re.fullmatch(r"-?\d+(?:\.\d+)?(?:e-?\d+)?", str(page.vars[k].get()).strip()) and "." in str(page.vars[k].get())]
                for k in fields:
                    page.vars[k].set(str(page.vars[k].get()).replace(".", ","))
                n += len(fields)
                tried += 1
                before = len(said)
                app.start()
                t0 = time.time()
                while time.time() - t0 < 0.15:
                    root.update()
                points |= {f"{key}/{kind}: {ln.strip()[:120]}" for t in texts(root) for ln in t.split("\n") if shown(ln, "tr") != ln}
                app.stop(quiet=True)
                if len(said) > before:
                    said[-1] = f"{key}/{kind}: {said[-1]}"
        check(f"{lab.key}: {n} fields with a comma in {tried} experiments are read", not said and n >= tried // 2, said)
        check(f"{lab.key}: no decimal point on the screen in Turkish", not points, sorted(points)[:8])
        app.stop_flag.set()
print(f"\n{sum(results)}/{len(results)} passed")
sys.stdout.flush()
os._exit(0 if all(results) else 1)
