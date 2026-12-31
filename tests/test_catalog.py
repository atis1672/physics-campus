"""The catalogue (pls-6): every entry comes from a table of the program with the same values, names its source or says
that none is given, names its valid range or says that none is given, and "Use in experiment" sets the tab up with it;
search and groups; the user's own n, k files (Optics) are kept, listed, usable on the Thin film tab and removable."""
import os
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
os.environ["PHYSICS_CAMPUS_SETTINGS_DIR"] = tempfile.mkdtemp()
os.environ["PHYSICS_CAMPUS_LANG"] = "tr"

import numpy as np  # noqa: E402
import tkinter as tk  # noqa: E402
from tkinter import filedialog  # noqa: E402

from lab_common import catalog as C  # noqa: E402
from lab_common.decimals import shown  # noqa: E402
from lab_common.texts import COMMON  # noqa: E402

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(errors="replace")
results = []


def check(name, ok, info=""):
    results.append(bool(ok))
    print(("PASS " if ok else "FAIL ") + name + ("" if ok else f"  [{str(info)[:400]}]"), flush=True)


def no_dialog(*a, **k):
    raise AssertionError("a file dialog was opened")


filedialog.askopenfilename = filedialog.asksaveasfilename = no_dialog
check("catalogue: every text in Turkish and English", all(isinstance(v, tuple) and len(v) == 2 and all(v) for v in C.TEXTS.values()))

from optics_lab import materials as OM  # noqa: E402
from particle_lab import crystal as X  # noqa: E402
from particle_lab import matter as PM  # noqa: E402
from particle_lab import nuclear as N  # noqa: E402
from particle_lab.particles import P  # noqa: E402
from stat_lab import ising as SI  # noqa: E402

for lab, mod in (("particle", "particle_lab.gui"), ("optics", "optics_lab.gui"), ("stat", "stat_lab.gui"), ("quantum", "quantum_lab.gui"), ("solid", "solid_lab.gui"), ("plasma", "plasma_lab.gui")):
    App = __import__(mod, fromlist=["App"]).App
    root = tk.Tk()
    errors = []
    root.report_callback_exception = lambda *e: errors.append(repr(e[1]))
    app = App(root)
    root.update()
    for lang in ("tr", "en"):
        es = App.CATALOG.entries(app.t, lang)
        keys = [e.key for e in es]
        check(f"{lab} {lang}: entries have unique keys, a name, a group in both languages and values", len(keys) == len(set(keys))
              and all(e.name and len(e.group) == 2 and e.rows and all(len(r) == 3 for r in e.rows) for e in es))
        check(f"{lab} {lang}: a source is a text or 'not given', a range too", all((e.source is None or (isinstance(e.source, str) and e.source.strip()))
                                                                               and (e.valid is None or isinstance(e.valid, (str, tuple))) for e in es))
        missing = [e for e in es if e.source is None or e.valid is None]
        check(f"{lab} {lang}: what has no source or range says so in its details", all(C.tr("c_missing", lang) in C.details(e, lang) for e in missing),
              [e.name for e in missing if C.tr("c_missing", lang) not in C.details(e, lang)][:5])
        check(f"{lab} {lang}: every 'use in experiment' names a tab of this laboratory", all(e.use[0] in App.PAGES for e in es if e.use))
    es = app.catalog_entries()
    by = {e.key: e for e in es}
    if lab == "particle":
        check("particle: every material of the Through matter tab, with its density, X0 and I", all(
            f"mat:{k}" in by and shown(f"{m.rho:.5g} g/cm³", "tr") in C.details(by[f"mat:{k}"], "tr") and shown(f"{m.i_ev:.5g} eV", "tr") in C.details(by[f"mat:{k}"], "tr")
            for k, m in PM.MATERIALS.items() if k != "vacuum"))
        check("particle: every particle with its mass", all(f"part:{k}" in by and (shown(f"{p.mass:.10g} MeV/c²", "tr") if p.mass else "0") in C.details(by[f"part:{k}"], "tr") for k, p in P.items()))
        nucs = [e for e in es if e.key.startswith("nuc:")]
        check("particle: the nuclides of NUBASE2020 (thousands)", len(nucs) > 3000, len(nucs))
        u = by.get("nuc:U-238")
        check("particle: U-238 with its half-life and mass excess from the table", u is not None and "4,463 Gy" in C.details(u, "tr") and shown(f"{N.find('U-238').excess:.6g} MeV", "tr") in C.details(u, "tr"),
              C.details(u, "tr") if u else None)
        check("particle: the metals of the Crystal hit tab, with E_d and mass", all(f"metal:{k}" in by and f"{X.ED_DPA[k]} eV" in C.details(by[f"metal:{k}"], "tr") for k in X.METALS))
        check("particle: no material entry claims a source it does not have (particles have no stated range)", all(by[f"part:{k}"].valid is None for k in P))
        tries = [by["mat:pb"], by["part:alpha"], by["nuc:Co-60"], by["metal:Au"]]
    elif lab == "stat":
        sq = by["ising:square"]
        check("stat: the square lattice with T_c, Onsager's and Yang's papers, its range", shown(f"{SI.TC:.6f}", "tr") in C.details(sq, "tr") and "Onsager" in sq.source
              and "Yang" in sq.source and "H = 0" in C.details(sq, "tr"), C.details(sq, "tr"))
        check("stat: the 4x4 values are the program's count, marked as calculated", "65 536" in C.details(by["ising:4x4"], "tr")
              and all(calc for _, _, calc in by["ising:4x4"].rows[1:]))
        check("stat: the chain with Kramers and Wannier", "Kramers" in by["ising:chain"].source)
        tries = [sq, by["ising:4x4"], by["ising:chain"]]
    elif lab == "quantum":
        mo = by["bound:morse"]
        check("quantum: H₂ in the Morse entry with Huber and Herzberg, the measured D₀ next to the program's", "Herzberg" in mo.source
              and "4.4781" in C.details(mo, "en") and "4.4757" in C.details(mo, "en"), C.details(mo, "en"))
        check("quantum: the infinite well and the barrier are marked as calculated", all(calc for _, _, calc in by["bound:infinite"].rows)
              and by["tunnel:barrier"].rows[0][2])
        tries = [by["bound:infinite"], mo, by["tunnel:barrier"], by["tunnel:resonant"]]
    elif lab == "solid":
        gr = by["bands:graphene"]
        check("solid: graphene with Wallace and Castro Neto, the program's Fermi velocity next to the measured one", "Wallace" in gr.source
              and "9.061e+05" in C.details(gr, "en") and "1·10⁶" in C.details(gr, "en"), C.details(gr, "en"))
        tries = [by["phonon:mono"], by["phonon:diatomic"], by["bands:kp"], gr, by["bands:ssh"]]
    elif lab == "plasma":
        db = by["waves:debye"]
        check("plasma: Debye shielding with Gouy, Chapman and Grahame, the program's λ_D", "Grahame" in db.source and "Chapman" in db.source
              and "74.339" in C.details(db, "en"), C.details(db, "en"))
        tries = [by["orbit:gyro"], by["orbit:exb"], by["orbit:gradb"], by["orbit:mirror"], db, by["waves:cold"], by["waves:twostream"]]
    else:
        for k, m in OM.MATERIALS.items():
            e = by[f"mat:{k}"]
            want = np.atleast_1d(OM.principal(k, 0.6328))[0] if m.lo <= 0.6328 <= m.hi else None
            ok = (want is None or shown(f"{want:.5f}", "tr") in C.details(e, "tr")) and (m.source in e.source) and f"{m.lo * 1000:.0f} … {m.hi * 1000:.0f} nm" in C.details(e, "tr")
            check(f"optics: {k}: index at 632.8 nm, formula range and source as the program has them", ok, C.details(e, "tr"))
            check(f"optics: {k}: the index is marked as calculated", any(calc for _, _, calc in e.rows[:1]))
        check("optics: d_eff is said to be a typical value with no source", all("kaynak belirtilmemiş" in C.details(by[f"mat:{k}"], "tr") for k in OM.CRYSTALS))
        check("optics: every laser medium of the Laser tab", all(f"laser:{k}" in by and f"{d['lam'] * 1000:g} nm" in by[f"laser:{k}"].main for k, d in OM.LASERS.items()))
        check("optics: Ag and Au with the range of the measured table", all(f"metal:{k}" in by and f"{OM.TABLES[k].lam[0] * 1000:.0f}" in C.details(by[f"metal:{k}"], "tr") for k in ("Ag", "Au")))
        tries = [by["mat:BBO"], by["mat:MgF2"], by["laser:Ruby"], by["metal:Au"], by["fiber:SMF-28"], by["faraday:TGG"]]

    # ---------------------------------------------------------------- the window
    w = app.open_catalog()
    root.update()
    check(f"{lab}: Ctrl+Shift+K and the Laboratory menu open the catalogue, one window at a time", w.alive() and app.open_catalog() is w and bool(root.bind("<Control-Shift-K>"))
          and any(app.lab_menu.type(i) == "command" and app.lab_menu.entrycget(i, "label") == COMMON["catalog_menu"][0] for i in range(app.lab_menu.index("end") + 1)))
    check(f"{lab}: the catalogue shows every entry at first", len(w.tree.get_children()) == len(es))
    p = app.pal
    check(f"{lab}: the catalogue in the colours of the theme", root.winfo_rgb(w.win.cget("bg")) == root.winfo_rgb(p["bg"]) and root.winfo_rgb(w.info.cget("bg")) == root.winfo_rgb(p["surface"]))
    w.query.set({"particle": "U-238", "optics": "KTP", "stat": "Onsager", "quantum": "Airy", "solid": "Kronig", "plasma": "Grahame"}[lab])
    root.update()
    got = [w._by[i].name for i in w.tree.get_children()]
    check(f"{lab}: search", got and (("U-238" in got) if lab == "particle" else any("KTP" in g for g in got) if lab == "optics" else len(got) == 1), got[:5])
    if lab == "particle":
        w.query.set("U-")
        root.update()
        first = [w._by[i].name for i in w.tree.get_children()[:5]]
        check("particle: a name that starts with what was typed comes first (U- gives uranium, not Cu or μ⁻)", first and all(n.startswith("U-") for n in first), first)
    w.query.set("")
    groups = list(w.group.cget("values"))
    w.group.set(groups[1])
    w.fill()
    check(f"{lab}: a group shows only its entries", all(w._by[i].group[0] == groups[1] for i in w.tree.get_children()) and w.tree.get_children())
    w.group.set(groups[0])
    w.fill()
    for e in tries:
        w.select(e.key)
        msg = w.use()
        pg = app.page
        page, kind, fields = e.use
        ok = pg.key == page and (kind is None or pg.form_choice()[1] == kind) and all(pg.get(k) == v for k, v in fields.items()) and msg == C.tr("c_used", "tr", n=e.name, p=app.t(page))
        check(f"{lab}: use in experiment: {e.name} sets up the {page} tab", ok, (pg.key, pg.form_choice(), {k: pg.get(k) for k in fields}, msg))
    if lab == "optics":
        app.start()
        for _ in range(400):
            root.update()
            if app.worker is None or not app.worker.is_alive():
                break
            root.after(10)
        root.update()
        check("optics: the Thin film tab runs with a material set from the catalogue", app.failed is None and not errors, (app.failed, errors))
        # ------------------------------------------------------------ own material
        src = Path(tempfile.mkdtemp()) / "benim film.csv"
        src.write_text("nm,n,k\n400,2.10,0.01\n500,2.05,0.008\n600,2.02,0.006\n700,2.00,0.005\n800,1.99,0.004\n", encoding="utf-8")
        msg = w.add(str(src))
        root.update()
        own = [e for e in app.catalog_entries() if e.own]
        check("optics: own material: added, listed with its file range, marked as yours", own and own[0].name == "benim_film" and "400 … 800 nm" in C.details(own[0], "tr")
              and C.tr("c_own_note", "tr") in C.details(own[0], "tr") and msg == C.tr("c_added", "tr", n="benim_film"), (msg, [e.name for e in own]))
        check("optics: own material: a copy is kept in the settings folder", own and Path(own[0].own).is_file() and Path(own[0].own).parent == app.own_folder() and src.is_file())
        check("optics: own material: the Thin film tab knows it by name", abs(complex(OM.complex_index("benim_film", 0.6)[()] if np.ndim(OM.complex_index("benim_film", 0.6)) == 0 else OM.complex_index("benim_film", 0.6)) - (2.02 + 0.006j)) < 1e-9)
        w.select(own[0].key)
        w.use()
        check("optics: own material: use in experiment sets it as the substrate", app.page.key == "film" and app.page.get("back") == "benim_film")
        bad = src.with_name("bozuk.csv")
        bad.write_text("bu bir tablo değil\n", encoding="utf-8")
        before = sorted(app.own_folder().glob("*"))
        msg = w.add(str(bad))
        check("optics: own material: a file that is not an n, k table is refused and nothing is copied", sorted(app.own_folder().glob("*")) == before and msg and "bozuk" not in [e.name for e in app.catalog_entries()], msg)
        w.win.destroy()
        app.close()
        root = tk.Tk()
        app = App(root)
        root.update()
        check("optics: own material: still there when the laboratory opens again", any(e.name == "benim_film" for e in app.catalog_entries())
              and abs(complex(np.atleast_1d(OM.complex_index("benim_film", 0.5))[0]) - (2.05 + 0.008j)) < 1e-9)
        w = app.open_catalog()
        root.update()
        w.select("own:benim_film")
        msg = w.remove()
        check("optics: own material: taken off the list; the copy is deleted, the original stays", not any(e.own for e in app.catalog_entries()) and not list(app.own_folder().glob("benim_film*"))
              and src.is_file() and "benim_film" not in OM.TABLES and msg == C.tr("c_removed", "tr", n="benim_film"), msg)
    check(f"{lab}: no error in the window", not errors and app.failed is None, (errors, app.failed))
    app.close()

# ---------------------------------------------------------------- 125 %: the buttons of the catalogue fit, dark theme
from lab_common.settings import write_settings  # noqa: E402
write_settings(theme="dark")
for lab, mod in (("particle", "particle_lab.gui"), ("optics", "optics_lab.gui"), ("stat", "stat_lab.gui"), ("quantum", "quantum_lab.gui"), ("solid", "solid_lab.gui"), ("plasma", "plasma_lab.gui")):
    App = __import__(mod, fromlist=["App"]).App
    for lang in ("tr", "en"):
        os.environ["PHYSICS_CAMPUS_LANG"] = lang
        root = tk.Tk()
        root.tk.call("tk", "scaling", 1.6667)
        app = App(root)
        app.set_language(lang)
        root.update()
        w = app.open_catalog()
        root.update()
        low = w.use_button.master
        need = sum(b.winfo_reqwidth() + 12 for b in low.winfo_children())
        check(f"{lab} {lang} 125 %: the buttons of the catalogue fit its window, with a tenth to spare", need <= 0.9 * w.win.winfo_width(), (need, w.win.winfo_width()))
        top = w.search.master
        need = sum(b.winfo_reqwidth() + 12 for b in top.winfo_children())
        check(f"{lab} {lang} 125 %: search, group and count fit, with a tenth of the window to spare (fonts differ between systems)",
              need <= 0.9 * w.win.winfo_width(), (need, w.win.winfo_width()))
        import tkinter.font as tkfont
        from tkinter import ttk
        longest = max(tkfont.nametofont("TkDefaultFont").measure(g) for g in w.group.cget("values"))
        extra = ttk.Style(w.win).lookup(w.group.cget("style"), "postoffset")
        extra = int(str(extra).split()[2]) if extra else 0
        check(f"{lab} {lang} 125 %: the group list opens wide enough for the longest group name", w.group.winfo_width() + extra >= longest,
              (w.group.winfo_width(), extra, longest))
        check(f"{lab} {lang}: dark catalogue", root.winfo_rgb(w.win.cget("bg")) == root.winfo_rgb(app.pal["bg"]))
        app.close()

print(f"\n{sum(results)}/{len(results)} passed")
sys.exit(0 if all(results) else 1)
