"""Guided experiments: prepared experiments, at least one per tab, in the pattern goal, settings, what you will see, question, answer,
and where the model departs from reality. Turkish and English.

A laboratory lists them in its own guided.py; LabApp opens them from the Experiment menu (GuidedWindow) and sets the tab up
through the same path as an experiment file, so a guided experiment can only name fields that the tab really has.
Each one carries check(): numbers that the program computes for it, with the published or textbook value they should
agree with, so that the text the student reads is tested against the program (tests/test_guided.py).
The worksheets in docs/ are written from the same list (worksheet())."""
from __future__ import annotations

import tkinter as tk
from dataclasses import dataclass, field
from tkinter import ttk
from typing import Callable

PARTS = ("goal", "settings", "observe", "question", "answer", "limits")


@dataclass(frozen=True)
class Guided:
    key: str                                  # short name, also the anchor in the worksheets
    page: str                                 # tab
    form: str | None                          # experiment of the tab (kind or topic), None for a tab without such a list
    fields: dict                              # field -> value as an experiment file holds it; the rest keeps its default
    title: tuple
    goal: tuple
    settings: tuple
    observe: tuple
    question: tuple
    answer: tuple
    limits: tuple
    seed: int | None = None
    check: Callable[[], list] = field(default=lambda: [], compare=False)   # [(what, program value, expected, relative tolerance)]

    def text(self, part: str, lang: str) -> str:
        return getattr(self, part)[0 if lang == "tr" else 1]


def for_page(guided, page: str):
    return next((g for g in guided if g.page == page), None)


# --------------------------------------------------------------------------------------------------------- worksheets
HEAD = {"tr": ("Rehberli deneyler", "Öğrenci föyü", "Eğitmen notu", "Deneyi programda açmak için: ilgili sekmede Deney menüsü → Rehberli deney → Deneyi kur."),
        "en": ("Guided experiments", "Student sheet", "Instructor note", "To open an experiment in the program: on its tab, Experiment menu → Guided experiment → Set up the experiment.")}
NAMES = {"tr": {"goal": "Amaç", "settings": "Ayarlar", "observe": "Ne göreceksiniz", "question": "Soru", "answer": "Cevap", "limits": "Modelin sınırı"},
         "en": {"goal": "Goal", "settings": "Settings", "observe": "What you will see", "question": "Question", "answer": "Answer",
                "limits": "Where the model departs from reality"}}


def worksheet(labs, lang: str, version: str) -> str:
    """Markdown with both parts: the student sheet (no answers) and the instructor note (answers, limits) for every
    experiment of labs: [(name, guided list)]."""
    h, n = HEAD[lang], NAMES[lang]
    out = [f"# {h[0]} · Physics Campus {version}", "", h[3], "",
           ("Bu dosya programdaki deney listesinden üretilir (`python tools/make_worksheets.py`); elle değiştirmeyin. Lisans: CC BY 4.0."
            if lang == "tr" else "This file is written from the program's list of experiments (`python tools/make_worksheets.py`); do not edit it by hand. "
                                 "Licence: CC BY 4.0."), ""]
    for part_title, parts in ((h[1], ("goal", "settings", "observe", "question")), (h[2], ("answer", "limits"))):
        out += [f"## {part_title}", ""]
        for lab, guided in labs:
            out += [f"### {lab}", ""]
            for i, g in enumerate(guided, 1):
                out += [f"#### {i}. {g.text('title', lang)}", ""]
                for p in parts:
                    out += [f"**{n[p]}:** {g.text(p, lang)}", ""]
    return "\n".join(out).rstrip() + "\n"


# ------------------------------------------------------------------------------------------------------------ window
class GuidedWindow:
    """The sheet of one guided experiment beside the laboratory. Not modal: the laboratory stays usable while it is open."""

    def __init__(self, app, g: Guided):
        self.app, self.g, self.shown = app, g, False
        p, t = app.pal, app.t
        self.win = w = tk.Toplevel(app.root, bg=p["bg"])
        w.title(f"{t('guided').rstrip('…')} · {g.text('title', app.lang)}")
        w.transient(app.root)
        w.minsize(420, 320)
        w.geometry("560x560")
        bar = tk.Frame(w, bg=p["bg"])
        bar.pack(side="bottom", fill="x", padx=10, pady=(4, 10))
        self.btn_apply = ttk.Button(bar, text=t("gd_apply"), command=self.apply)
        self.btn_apply.pack(side="left")
        self.btn_answer = ttk.Button(bar, text=t("gd_show"), command=self.toggle)
        self.btn_answer.pack(side="left", padx=6)
        ttk.Button(bar, text=t("gd_close"), command=self.close).pack(side="right")
        self.choices = [x for x in app.GUIDED if x.page == g.page]      # a tab with more than one: choose here
        self.chooser = None
        if len(self.choices) > 1:
            top = tk.Frame(w, bg=p["bg"])
            top.pack(side="top", fill="x", padx=10, pady=(10, 0))
            self.chooser = ttk.Combobox(top, state="readonly", values=[x.text("title", app.lang) for x in self.choices])
            self.chooser.pack(fill="x")
            self.chooser.bind("<<ComboboxSelected>>", lambda _e: self.show(self.choices[self.chooser.current()]))
        self.box = tk.Text(w, bg=p["surface"], fg=p["ink"], wrap="word", padx=12, pady=10, bd=0, relief="flat", font="TkDefaultFont", cursor="arrow",
                           highlightbackground=p["line"], highlightthickness=1, width=1, height=1)
        self.box.pack(fill="both", expand=True, padx=10, pady=(10, 4))
        self.box.tag_configure("title", font=("TkDefaultFont", 12, "bold"), spacing3=6)
        self.box.tag_configure("head", font=("TkDefaultFont", 10, "bold"), foreground=p["accent"], spacing1=8)
        self.box.tag_configure("answer", foreground=p["ok"])
        w.bind("<Escape>", lambda _e: self.close())
        self.fill()

    def fill(self):
        g, lang, box = self.g, self.app.lang, self.box
        if self.chooser is not None and g in self.choices:
            self.chooser.current(self.choices.index(g))
        names = NAMES[lang]
        box.configure(state="normal")
        box.delete("1.0", "end")
        box.insert("end", g.text("title", lang) + "\n", "title")
        for part in ("goal", "settings", "observe", "question") + (("answer", "limits") if self.shown else ()):
            box.insert("end", names[part] + "\n", "head")
            box.insert("end", g.text(part, lang) + "\n", "answer" if part in ("answer", "limits") else ())
        box.configure(state="disabled")
        self.btn_answer.configure(text=self.app.t("gd_hide" if self.shown else "gd_show"))

    def toggle(self):
        self.shown = not self.shown
        self.fill()

    def apply(self):
        return self.app.apply_guided(self.g)

    def show(self, g: Guided):
        """The window is open already: show another experiment in it."""
        self.g, self.shown = g, False
        self.win.title(f"{self.app.t('guided').rstrip('…')} · {g.text('title', self.app.lang)}")
        self.fill()
        self.win.deiconify()
        self.win.lift()

    def alive(self) -> bool:
        try:
            return bool(self.win.winfo_exists())
        except tk.TclError:
            return False

    def close(self):
        try:
            self.win.destroy()
        except tk.TclError:
            pass
