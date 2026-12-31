"""Guided experiments: prepared experiments, at least one per tab, in the pattern goal, settings, what you will see, question, answer,
and where the model departs from reality. Turkish and English.

A laboratory lists them in its own guided.py; LabApp opens them from the Experiment menu (GuidedWindow) and sets the tab up
through the same path as an experiment file, so a guided experiment can only name fields that the tab really has.
Each one carries check(): numbers that the program computes for it, with the published or textbook value they should
agree with, so that the text the student reads is tested against the program (tests/test_guided.py).
The worksheets in docs/ are written from the same list (worksheet()).

Prediction first: the window asks for the student's prediction (predict) before it shows what they will see and the
question; the printed student sheet has a space for it, and what they will see is in the instructor note.
Data for each student (lab_common.student): variant(rng) draws the settings of one student from the ranges the
experiment allows, answers(fields) computes what that student should find with the program's own functions; the
instructor's answer key lists both for the whole class (lab_common.answer_key).

Three levels (university teaching, master's and doctoral work): the question is the guided part (undergraduate); deeper asks for a
derivation, the systematic errors and settings of the student's own (master's); research asks for a real calculation with the
student's own or published data, compared with a published value and its source (doctorate)."""
from __future__ import annotations

import tkinter as tk
from dataclasses import dataclass, field
from tkinter import ttk
from lab_common.decimals import shown
from lab_common.textsize import fnt
from typing import Callable

PARTS = ("goal", "settings", "observe", "question", "deeper", "research", "answer", "limits")
LEVELS = ("question", "deeper", "research")     # undergraduate, master's, doctorate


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
    predict: tuple = ("", "")                 # what the student writes down before seeing (Turkish, English)
    variant: Callable | None = field(default=None, compare=False)          # rng -> {field: value} of one student
    answers: Callable | None = field(default=None, compare=False)          # fields -> [((Turkish, English), value, unit)]
    deeper: tuple = ("", "")                  # master's level: derivation, systematic errors, own settings
    research: tuple = ("", "")                # doctoral level: own or published data, compared with a published value and its source

    def text(self, part: str, lang: str) -> str:
        return getattr(self, part)[0 if lang == "tr" else 1]


def for_page(guided, page: str):
    return next((g for g in guided if g.page == page), None)


def personal(g: Guided, student) -> tuple[dict, int | None]:
    """The fields and the seed of one student (lab_common.student.Student) in g, or of everybody when student is None: the
    experiment's own fields with the student's variant on top; a tab that draws random numbers gets the student's seed."""
    if student is None:
        return dict(g.fields), g.seed
    import numpy as np
    s = student.seed(g.key)
    fields = dict(g.fields)
    if g.variant is not None:
        fields.update({k: str(v) for k, v in g.variant(np.random.default_rng(s)).items()})
    return fields, (s if g.seed is not None else None)


def changed(g: Guided, fields: dict) -> dict:
    """The fields of a student that differ from the experiment's own (what the worksheet's numbers do not show)."""
    return {k: v for k, v in fields.items() if g.fields.get(k) != v}


def expected(g: Guided, fields: dict) -> list:
    """[(label, value, unit)] that a student with these fields should find; empty when the experiment has no answers()."""
    return list(g.answers(fields)) if g.answers is not None else []


def fmt(v) -> str:
    return f"{v:.4g}" if isinstance(v, float) else str(v)


# --------------------------------------------------------------------------------------------------------- worksheets
HEAD = {"tr": ("Rehberli deneyler", "Öğrenci föyü", "Eğitmen notu", "Deneyi programda açmak için: ilgili sekmede Deney menüsü → Rehberli deney → Deneyi kur.",
               "Önce tahmininizi yazın, sonra deneyi çalıştırın. Eğitmeniniz sınıf kodu verdiyse Deney → Öğrenci bilgisi'ne sınıf kodunu ve numaranızı girin: "
               "ayarlarınız ve rastgele tohumunuz size özel olur, föydeki sayılar örnek ayarlardır. Ölçümlerinizi Deney → Ölçüm tablosu'na yazın.",
               "Her deneyin öğrenciye özel ayarları ve beklenen sonuçları: eğitmen modunda Deney → Eğitmen: cevap anahtarı (sınıf kodu ve numara aralığı ile). Mod: Görünüm → Eğitmen modu."),
        "en": ("Guided experiments", "Student sheet", "Instructor note", "To open an experiment in the program: on its tab, Experiment menu → Guided experiment → Set up the experiment.",
               "Write your prediction first, then run the experiment. If your instructor gave you a class code, enter it and your number in Experiment → Student data: "
               "your settings and random seed become your own, and the numbers on this sheet are example settings. Write your measurements into Experiment → Measurement table.",
               "The settings and expected results of each student: in instructor mode, Experiment → Instructor: answer key (with the class code and a range of numbers). The mode: View → Instructor mode.")}
NAMES = {"tr": {"goal": "Amaç", "settings": "Ayarlar", "predict": "Tahmininiz (deneyden önce)", "observe": "Ne göreceksiniz", "question": "Soru (1. düzey, lisans)",
                "deeper": "Derinleştirme (2. düzey, yüksek lisans)", "research": "Araştırma (3. düzey, doktora)", "answer": "Cevap (1. düzey)",
                "limits": "Modelin sınırı"},
         "en": {"goal": "Goal", "settings": "Settings", "predict": "Your prediction (before the experiment)", "observe": "What you will see", "question": "Question (level 1, undergraduate)",
                "deeper": "Going deeper (level 2, master's)", "research": "Research (level 3, doctorate)", "answer": "Answer (level 1)",
                "limits": "Where the model departs from reality"}}
LEVEL_NOTE = {"tr": "Üç düzey: soru rehberli kısımdır (lisans); derinleştirme türetme, sistematik hatalar ve kendi ayarlarınızı ister (yüksek lisans); "
                    "araştırma kendi verinizle ya da yayımlanmış veriyle gerçek bir hesap ister ve sonucu kaynağıyla birlikte yayımlanmış değerle "
                    "karşılaştırır (doktora). Eğitmen hangi düzeylerin yapılacağını söyler. Cevap anahtarı yalnız 1. düzey içindir; 2. ve 3. düzeyin "
                    "cevabı türetmenin ve karşılaştırmanın kendisidir.",
              "en": "Three levels: the question is the guided part (undergraduate); going deeper asks for a derivation, the systematic errors and settings of "
                    "your own (master's); research asks for a real calculation with your own or published data and compares the result, with its source, "
                    "with a published value (doctorate). Your instructor says which levels to do. The answers are for level 1 only; at levels 2 and 3 the "
                    "derivation and the comparison are the answer."}
BLANK = "\n\n" + "." * 90 + "\n\n" + "." * 90          # room to write the prediction on the printed sheet


def worksheet(labs, lang: str, version: str) -> str:
    """Markdown with both parts: the student sheet (no answers) and the instructor note (answers, limits) for every
    experiment of labs: [(name, guided list)]."""
    h, n = HEAD[lang], NAMES[lang]
    out = [f"# {h[0]} · Physics Campus {version}", "", h[3], "", h[4], "", LEVEL_NOTE[lang], "",
           ("Bu dosya programdaki deney listesinden üretilir (`python tools/make_worksheets.py`); elle değiştirmeyin. Lisans: CC BY 4.0."
            if lang == "tr" else "This file is written from the program's list of experiments (`python tools/make_worksheets.py`); do not edit it by hand. "
                                 "Licence: CC BY 4.0."), ""]
    for part_title, parts in ((h[1], ("goal", "settings", "predict") + LEVELS), (h[2], ("observe", "answer", "limits"))):
        out += [f"## {part_title}", ""]
        if part_title == h[2]:
            out += [h[5], ""]
        for lab, guided in labs:
            out += [f"### {lab}", ""]
            for i, g in enumerate(guided, 1):
                out += [f"#### {i}. {g.text('title', lang)}", ""]
                for p in parts:
                    out += [f"**{n[p]}:** {g.text(p, lang)}" + (BLANK if p == "predict" else ""), ""]
    return "\n".join(out).rstrip() + "\n"


# ------------------------------------------------------------------------------------------------------------ window
class GuidedWindow:
    """The sheet of one guided experiment beside the laboratory. Not modal: the laboratory stays usable while it is open.
    What the student will see and the question open only after the prediction is written down (app.predictions); with
    student data (app.student) the window shows the student's own settings and keeps the answer for the instructor."""

    def __init__(self, app, g: Guided):
        self.app, self.g, self.shown = app, g, False
        p, t = app.pal, app.t
        self.win = w = tk.Toplevel(app.root, bg=p["bg"])
        w.title(f"{t('guided').rstrip('…')} · {g.text('title', app.lang)}")
        w.transient(app.root)
        w.minsize(420, 360)
        w.geometry(f"{app.px(560)}x{app.px(600)}")
        bar = tk.Frame(w, bg=p["bg"])
        bar.pack(side="bottom", fill="x", padx=10, pady=(4, 10))
        self.btn_apply = ttk.Button(bar, text=t("gd_apply"), command=self.apply)
        self.btn_apply.pack(side="left")
        self.btn_answer = ttk.Button(bar, text=t("gd_show"), command=self.toggle)
        self.btn_answer.pack(side="left", padx=6)
        ttk.Button(bar, text=t("gd_close"), command=self.close).pack(side="right")
        # the prediction: a box and a button between the sheet and the buttons, until it is saved
        self.pred = tk.Frame(w, bg=p["bg"])
        self.pred_label = tk.Label(self.pred, bg=p["bg"], fg=p["ink"], anchor="w", justify="left", font=fnt("TkDefaultFont", 9, "bold"))
        self.pred_label.pack(fill="x")
        self.pred_box = tk.Text(self.pred, height=3, wrap="word", bg=p["surface"], fg=p["ink"], insertbackground=p["ink"], relief="flat", bd=0, padx=8, pady=4,
                                highlightbackground=p["line"], highlightcolor=p["accent"], highlightthickness=1, font="TkDefaultFont", width=1)
        self.pred_box.pack(fill="x", pady=(2, 4))
        row = tk.Frame(self.pred, bg=p["bg"])
        row.pack(fill="x")
        self.btn_predict = ttk.Button(row, text=t("gd_predict_save"), command=self.save_prediction)
        self.btn_predict.pack(side="left")
        self.pred_msg = tk.Label(row, text="", bg=p["bg"], fg=p["muted"], anchor="w")
        self.pred_msg.pack(side="left", padx=8, fill="x", expand=True)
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
        self.box.tag_configure("title", font=fnt("TkDefaultFont", 12, "bold"), spacing3=6)
        self.box.tag_configure("head", font=fnt("TkDefaultFont", 10, "bold"), foreground=p["accent"], spacing1=8)
        self.box.tag_configure("answer", foreground=p["ok"])
        self.box.tag_configure("muted", foreground=p["muted"])
        self.box.tag_configure("mine", foreground=p["ink"], font=fnt("TkDefaultFont", 9, "italic"))
        w.bind("<Escape>", lambda _e: self.close())
        self.fill()

    def predicted(self) -> bool:
        return not self.g.predict[0] or self.g.key in self.app.predictions

    def fill(self):
        g, lang, box, app = self.g, self.app.lang, self.box, self.app
        if self.chooser is not None and g in self.choices:
            self.chooser.current(self.choices.index(g))
        names = NAMES[lang]
        box.configure(state="normal")
        box.delete("1.0", "end")
        box.insert("end", g.text("title", lang) + "\n", "title")
        for part in ("goal", "settings"):
            box.insert("end", names[part] + "\n", "head")
            box.insert("end", g.text(part, lang) + "\n")
        student = app.student
        if student is not None:
            fields, seed = personal(g, student)
            pg = app.pages[g.page]
            mine = [f"{pg.label_of(k)} = {v}" for k, v in changed(g, fields).items()]
            if seed is not None:
                mine.append(f"{app.t('seed').rstrip(':')} {seed}")
            box.insert("end", app.t("gd_yours", s=student.label()) + "\n", "head")
            box.insert("end", (shown("; ".join(mine), lang) if mine else app.t("gd_same")) + "\n", "mine")
        done = self.predicted()
        if g.predict[0]:
            box.insert("end", names["predict"] + "\n", "head")
            if done:
                box.insert("end", app.predictions[g.key]["text"] + "\n", "mine")
            else:
                box.insert("end", g.text("predict", lang) + "\n")
        if done:
            parts = ("observe",) + LEVELS + (("answer", "limits") if self.shown else ())
            for part in parts:
                box.insert("end", names[part] + "\n", "head")
                box.insert("end", g.text(part, lang) + "\n", "answer" if part in ("answer", "limits") else ())
        else:
            box.insert("end", "\n" + app.t("gd_after_predict") + "\n", "muted")
        box.configure(state="disabled")
        if done:
            self.pred.pack_forget()
        else:
            self.pred_label.configure(text=app.t("gd_predict_here"))
            if not self.pred.winfo_manager():
                self.pred.pack(side="bottom", fill="x", padx=10, pady=(0, 4))
        if student is not None:
            self.shown = False
            self.btn_answer.configure(text=app.t("gd_answer_teacher"), state="disabled")
        else:
            self.btn_answer.configure(text=app.t("gd_hide" if self.shown else "gd_show"), state="normal" if done else "disabled")

    def save_prediction(self) -> bool:
        text = " ".join(self.pred_box.get("1.0", "end").split())
        if len(text) < 3:
            self.pred_msg.configure(text=self.app.t("gd_predict_empty"), fg=self.app.pal["err"])
            return False
        self.app.add_prediction(self.g.key, text[:2000])
        self.pred_box.delete("1.0", "end")
        self.pred_msg.configure(text="")
        self.fill()
        return True

    def toggle(self):
        if self.app.student is not None or not self.predicted():
            return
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
