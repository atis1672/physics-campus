"""The catalogue of a laboratory: the data that the program already holds (materials, crystals, laser media, particles,
nuclides ...), searchable in one window, each entry with its values, its source and the range in which it is valid, and
a button that sets an experiment up with it.

Honesty rule: a source or a range is shown only where the code (or the reference that the code cites) really has it.
Where it does not, the entry says so ("not given"), so that nobody quotes a number with a source it never had. Values
that the program calculates (for example an index at 632.8 nm from a dispersion formula) are marked as calculated.
A laboratory lists its entries in its own catalog.py (entries(lang) -> list of Entry)."""
from __future__ import annotations

import re
import tkinter as tk
import tkinter.font as tkfont
from dataclasses import dataclass, field
from tkinter import ttk

from lab_common.decimals import shown
from lab_common.widgets import icon_button
from lab_common.words import other_words

TEXTS = {
    "c_title": ("Katalog", "Catalogue"),
    "c_search": ("Ara:", "Search:"),
    "c_group": ("Grup:", "Group:"),
    "c_all": ("Hepsi", "All"),
    "c_name": ("Ad", "Name"),
    "c_kind": ("Grup", "Group"),
    "c_main": ("Başlıca değer", "Main value"),
    "c_source": ("Kaynak", "Source"),
    "c_valid": ("Geçerli aralık", "Valid range"),
    "c_missing": ("belirtilmemiş (programda ya da kaynağında yok)", "not given (neither the program nor its source states it)"),
    "c_calc": ("hesap", "calculated"),
    "c_use": ("Deneyde kullan", "Use in experiment"),
    "c_no_use": ("Bu kayıt bir deneyde doğrudan kullanılmıyor.", "This entry is not used directly in an experiment."),
    "c_close": ("Kapat", "Close"),
    "c_count": ("{n} kayıt", "{n} entries"),
    "c_used": ("Katalogdan: {n} → {p} sekmesi kuruldu.", "From the catalogue: {n} → the {p} tab is set up."),
    "c_add": ("Kendi malzemeni ekle (n, k dosyası)…", "Add your own material (n, k file)…"),
    "c_remove": ("Listeden çıkar", "Take off the list"),
    "c_added": ("{n} eklendi; İnce film sekmesinde bu adla kullanılır.", "{n} was added; use it by this name on the Thin film tab."),
    "c_removed": ("{n} listeden çıkarıldı (özgün dosyanız yerinde).", "{n} was taken off the list (your original file is untouched)."),
    "c_own_note": ("Kendi malzemen: dosyanın bir kopyası Physics Campus ayar klasöründe tutulur.",
                   "Your own material: a copy of the file is kept in the Physics Campus settings folder."),
}


def tr(key, lang, **kw):
    return TEXTS[key][0 if lang == "tr" else 1].format(**kw)


@dataclass
class Entry:
    key: str                                 # unique within the laboratory
    group: tuple                             # (Turkish, English)
    name: str
    main: str = ""                           # one value for the list
    rows: list = field(default_factory=list)  # (label (tr, en), value, calculated?)
    source: str | None = None                # None: not given
    valid: tuple | str | None = None         # (tr, en) or plain text; None: not given
    use: tuple | None = None                 # (page, kind or None, {field: value})
    own: str | None = None                   # path of the copy of the user's own file

    def text(self, lang) -> str:
        """Everything a search looks in."""
        g = self.group[0 if lang == "tr" else 1]
        s = " ".join([self.key, self.name, g, self.main, self.source or ""] + [str(_l(v, lang)) for _, v, _ in self.rows])
        return f"{s} {other_words(s)}".lower()


def _l(x, lang):
    if x is None:
        return None
    return x[0 if lang == "tr" else 1] if isinstance(x, tuple) else x


def details(e: Entry, lang: str) -> str:
    """The text of the details box of an entry."""
    out = [e.name, ""]
    for label, value, calc in e.rows:
        out.append(f"{_l(label, lang)}: {_l(value, lang)}" + (f"  ({tr('c_calc', lang)})" if calc else ""))
    out += ["", f"{tr('c_source', lang)}: {e.source or tr('c_missing', lang)}", f"{tr('c_valid', lang)}: {_l(e.valid, lang) or tr('c_missing', lang)}"]
    if e.own:
        out += ["", tr("c_own_note", lang)]
    return shown("\n".join(out), lang)


def find(entries, text: str, group: str | None, lang: str) -> list:
    words = text.lower().split()
    plain = lambda s: re.sub(r"(?<=\d),(?=\d)", ".", s)  # noqa: E731    0,5 and 0.5 are the same search
    hits = [e for e in entries if (group is None or e.group[0 if lang == "tr" else 1] == group) and all(w in e.text(lang) or plain(w) in e.text(lang) for w in words)]
    q = text.strip().lower()
    return sorted(hits, key=lambda e: 0 if e.name.lower() == q else 1 if e.name.lower().startswith(q) else 2) if q else hits   # U-238, then U-..., then the rest


GROUP_CHARS = 24          # widest the group box gets, in characters


class CatalogWindow:
    """Search box, group list, a table of entries and the details of the one picked; not modal."""

    @staticmethod
    def _wide_list(win, groups) -> str:
        """A combobox style whose drop-down list is wide enough for the longest group name (ttk -postoffset adds to its width)."""
        font = tkfont.nametofont("TkDefaultFont")
        box = font.measure("0") * (min(max(len(g) for g in groups), GROUP_CHARS) + 2)
        extra = max(0, max(font.measure(g) for g in groups) + font.measure("00") - box)
        name = f"Catalog{extra}.TCombobox"
        ttk.Style(win).configure(name, postoffset=(0, 0, extra, 0))
        return name

    def __init__(self, app):
        self.app, lang, p = app, app.lang, app.pal
        self.entries = app.catalog_entries()
        self.win = w = tk.Toplevel(app.root, bg=p["bg"])
        w.title(f"{tr('c_title', lang)} · {app.NAME}")
        w.transient(app.root)
        w.geometry(f"{app.px(860)}x{app.px(560)}")
        w.minsize(app.px(620), app.px(400))
        top = tk.Frame(w, bg=p["bg"])
        top.pack(fill="x", padx=10, pady=(10, 4))
        tk.Label(top, text=tr("c_search", lang), bg=p["bg"], fg=p["ink"]).pack(side="left")
        self.query = tk.StringVar(master=w)
        self.search = ttk.Entry(top, textvariable=self.query, width=24)
        self.search.pack(side="left", padx=6)
        tk.Label(top, text=tr("c_group", lang), bg=p["bg"], fg=p["ink"]).pack(side="left", padx=(12, 0))
        groups = [tr("c_all", lang)] + list(dict.fromkeys(e.group[0 if lang == "tr" else 1] for e in self.entries))
        # The box is at most GROUP_CHARS wide, so the row fits however long the group names get; its list opens wide enough for the longest.
        self.group = ttk.Combobox(top, values=groups, state="readonly", width=min(max(len(g) for g in groups), GROUP_CHARS) + 2,
                                  style=self._wide_list(w, groups))
        self.group.set(groups[0])
        self.group.pack(side="left", padx=6)
        self.count = tk.Label(top, bg=p["bg"], fg=p["muted"])
        self.count.pack(side="right")
        mid = tk.Frame(w, bg=p["bg"])
        mid.pack(fill="both", expand=True, padx=10)
        cols = ("name", "kind", "main", "source")
        self.tree = ttk.Treeview(mid, columns=cols, show="headings", selectmode="browse")
        for c, k, width in zip(cols, ("c_name", "c_kind", "c_main", "c_source"), (190, 140, 170, 300)):
            self.tree.heading(c, text=tr(k, lang))
            self.tree.column(c, width=app.px(width), stretch=c == "source")
        bar = ttk.Scrollbar(mid, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscrollcommand=bar.set)
        self.tree.pack(side="left", fill="both", expand=True)
        bar.pack(side="left", fill="y")
        self.info = tk.Text(w, height=10, bg=p["surface"], fg=p["ink"], relief="flat", wrap="word", padx=8, pady=6, highlightthickness=1,
                            highlightbackground=p["line"], font="TkDefaultFont")
        self.info.pack(fill="x", padx=10, pady=6)
        low = tk.Frame(w, bg=p["bg"])
        low.pack(fill="x", padx=10, pady=(0, 10))
        self.use_button = ttk.Button(low, text=tr("c_use", lang), command=self.use)
        self.use_button.pack(side="left")
        if app.OWN_MATERIALS:
            icon_button(low, "plus", self.add, text=tr("c_add", lang), style="TButton").pack(side="left", padx=6)
            self.remove_button = icon_button(low, "delete", self.remove, text=tr("c_remove", lang), style="TButton")
            self.remove_button.pack(side="left")
        ttk.Button(low, text=tr("c_close", lang), command=w.destroy).pack(side="right")
        self.query.trace_add("write", lambda *_: self.fill())
        self.group.bind("<<ComboboxSelected>>", lambda _e: self.fill())
        self.tree.bind("<<TreeviewSelect>>", lambda _e: self.show())
        self.tree.bind("<Double-1>", lambda _e: self.use())
        w.bind("<Escape>", lambda _e: w.destroy())
        self.fill()
        self.search.focus_set()

    def alive(self) -> bool:
        try:
            return bool(self.win.winfo_exists())
        except tk.TclError:
            return False

    def shown(self) -> list:
        g = self.group.get()
        return find(self.entries, self.query.get(), None if g == tr("c_all", self.app.lang) else g, self.app.lang)

    def fill(self):
        self.tree.delete(*self.tree.get_children())
        lang = self.app.lang
        rows = self.shown()
        self._by = {}
        for e in rows:
            iid = self.tree.insert("", "end", values=(e.name, e.group[0 if lang == "tr" else 1], shown(e.main, lang), e.source or tr("c_missing", lang)))
            self._by[iid] = e
        self.count.configure(text=tr("c_count", lang, n=len(rows)))
        kids = self.tree.get_children()
        if kids:
            self.tree.selection_set(kids[0])
        self.show()

    def picked(self) -> Entry | None:
        sel = self.tree.selection()
        return self._by.get(sel[0]) if sel else None

    def show(self):
        e = self.picked()
        self.info.configure(state="normal")
        self.info.delete("1.0", "end")
        if e is not None:
            self.info.insert("1.0", details(e, self.app.lang) + ("" if e.use else "\n\n" + tr("c_no_use", self.app.lang)))
        self.info.configure(state="disabled")
        self.use_button.state(["!disabled"] if e is not None and e.use else ["disabled"])
        if self.app.OWN_MATERIALS:
            self.remove_button.state(["!disabled"] if e is not None and e.own else ["disabled"])

    def select(self, key) -> bool:
        for iid, e in self._by.items():
            if e.key == key:
                self.tree.selection_set(iid)
                self.tree.see(iid)
                self.show()
                return True
        return False

    def use(self):
        e = self.picked()
        if e is None or not e.use:
            return None
        return self.app.use_entry(e)

    def add(self, path=None):
        msg = self.app.add_own_material(path)
        if msg:
            self.entries = self.app.catalog_entries()
            self.fill()
        return msg

    def remove(self):
        e = self.picked()
        if e is None or not e.own:
            return None
        msg = self.app.remove_own_material(e)
        self.entries = self.app.catalog_entries()
        self.fill()
        return msg
