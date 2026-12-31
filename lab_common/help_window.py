"""Help → Physics and mathematics (F1): the physical model, the equations, the main steps of the derivation, the numerical
method and its error, the limits and the sources of every tab and experiment, beside the list of commands and limits
and the use of the program (lab_common.help_program).

The texts are in each laboratory's own theory module (App.THEORY.TOPICS: page key -> (Turkish, English)), written with a
small markup: "# " title, "## " an experiment or a part (the list on the left and the jump from the open tab go by these),
"### " a paragraph heading, lines indented by four spaces are equations, and an indented line that starts with "⚠" is a deliberate
limit of the model, shown beside its equation. Equations follow the code of the laboratory."""
from __future__ import annotations

import tkinter as tk
from tkinter import ttk

from lab_common import theme
from lab_common.decimals import shown
from lab_common.help_program import SECTIONS as PROGRAM
from lab_common.textsize import fnt
from lab_common.words import own_words

TEXTS = {
    "hw_title": ("Yardım: fizik, matematik ve komutlar", "Help: physics, mathematics and commands"),
    "hw_search": ("Ara:", "Search:"),
    "hw_next": ("Sonraki (F3)", "Next (F3)"),
    "hw_hits": ("{i}/{n} eşleşme", "match {i} of {n}"),
    "hw_none": ("eşleşme yok", "no match"),
    "hw_commands": ("Komutlar ve sınırlar", "Commands and limits"),
    "hw_program": ("Programın kullanımı", "Using the program"),
    "hw_mic": ("mikrofon düğmesi", "the microphone button"),
    "hw_lang": ("Dil", "Language"),
    "hw_missing": ("Bu sekmenin altyapı metni henüz yazılmadı.", "The background of this tab is not written yet."),
    "hw_intro": ("Her sekmenin konusunda: model ve varsayımlar, denklemler (simgeler ve birimleriyle), türetmenin ana adımları, programın "
                 "sayısal yöntemi ve hatası, geçerlilik sınırı ve kaynaklar. Denklemler programın hesapladığıyla aynıdır. Soldan bir konu "
                 "seçin ya da arayın; F1 açık sekmenin konusunda açar.",
                 "For every tab: the model and its assumptions, the equations (with symbols and units), the main steps of the derivation, "
                 "the numerical method of the program and its error, the limits and the sources. The equations are the ones the program "
                 "computes. Pick a topic on the left or search; F1 opens at the topic of the open tab."),
}
# the six parts each experiment has, in this order (### headings); the tests check that none is missing
PARTS = {"tr": ("Model ve varsayımlar", "Denklemler", "Türetme", "Sayısal yöntem ve hata", "Geçerlilik sınırı", "Kaynaklar"),
         "en": ("Model and assumptions", "Equations", "Derivation", "Numerical method and error", "Limits of validity", "Sources")}


def tr(key, lang, **kw) -> str:
    s = TEXTS[key][0 if lang == "tr" else 1]
    return shown(s.format(**kw), lang) if kw else s


def plain(text: str, lang: str) -> str:
    """The text with every character beyond U+FFFF replaced: Tk 8.6 crashes (segmentation fault) when it searches a Text that holds
    one with nocase, as the search box does; the microphone of the commands is named in words."""
    return "".join(c if ord(c) <= 0xFFFF else tr("hw_mic", lang) if c == "\U0001F3A4" else "" for c in text)


def headings(text: str) -> list[str]:
    """The "## " headings of a topic, in order."""
    return [ln[3:].strip() for ln in text.splitlines() if ln.startswith("## ")]


def sections(text: str) -> dict:
    """"## " heading -> the text below it up to the next "## "."""
    out, cur = {}, None
    for ln in text.splitlines():
        if ln.startswith("## "):
            cur = ln[3:].strip()
            out[cur] = []
        elif cur is not None:
            out[cur].append(ln)
    return {k: "\n".join(v) for k, v in out.items()}


class HelpWindow:
    """One per laboratory window. show(key, section) opens a topic; search(q) marks the matches; tests call both."""

    def __init__(self, app, key: str | None = None, section: str | None = None):
        self.app, self.lang = app, app.lang
        self.pal = p = app.pal
        self.win = w = tk.Toplevel(app.root, bg=p["bg"])
        w.transient(app.root)
        w.minsize(640, 420)
        w.geometry(f"{min(app.px(1040), w.winfo_screenwidth() - 24)}x{min(app.px(600), w.winfo_screenheight() - 90)}")    # never wider than a small screen
        top = tk.Frame(w, bg=p["bg"], padx=10, pady=8)
        top.pack(fill="x")
        self.lbl_search = tk.Label(top, bg=p["bg"], fg=p["ink"], font=fnt(theme.FONT, 9, "bold"))
        self.lbl_search.pack(side="left")
        self.q = tk.StringVar(master=w)
        self.entry = ttk.Entry(top, textvariable=self.q, width=28)
        self.entry.pack(side="left", padx=(6, 6))
        self.next_btn = ttk.Button(top, command=self.next_hit)
        self.next_btn.pack(side="left")
        self.hits_lbl = tk.Label(top, text="", bg=p["bg"], fg=p["muted"], font=fnt(theme.FONT, 9))
        self.hits_lbl.pack(side="left", padx=(8, 0))
        self.lang_box = ttk.Combobox(top, values=["Türkçe", "English"], state="readonly", width=9)
        self.lang_box.current(0 if self.lang == "tr" else 1)
        self.lang_box.pack(side="right")
        self.lang_box.bind("<<ComboboxSelected>>", lambda _e: self.set_lang("tr" if self.lang_box.current() == 0 else "en"))
        self.lbl_lang = tk.Label(top, bg=p["bg"], fg=p["muted"], font=fnt(theme.FONT, 9))
        self.lbl_lang.pack(side="right", padx=(0, 6))
        body = tk.PanedWindow(w, orient="horizontal", bg=p["line"], sashwidth=4, bd=0)
        body.pack(fill="both", expand=True, padx=10, pady=(0, 10))
        # Both panes have a pointer of their own: without one a pane shows that of the PanedWindow, which on Windows stays the
        # resize arrow after the pointer has left the divider.
        left = tk.Frame(body, bg=p["bg"], cursor="arrow")
        self.tree = ttk.Treeview(left, show="tree", selectmode="browse")
        sb0 = ttk.Scrollbar(left, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscrollcommand=sb0.set)
        sb0.pack(side="right", fill="y")
        self.tree.pack(fill="both", expand=True)
        self.tree.bind("<<TreeviewSelect>>", lambda _e: self.picked())
        right = tk.Frame(body, bg=p["surface"], cursor="arrow")
        self.text = tk.Text(right, bg=p["surface"], fg=p["ink"], relief="flat", wrap="word", padx=14, pady=10, highlightthickness=0,
                            font=fnt(theme.FONT, 10), spacing1=1, spacing3=2, insertwidth=0)
        sb = ttk.Scrollbar(right, orient="vertical", command=self.text.yview)
        self.text.configure(yscrollcommand=sb.set)
        sb.pack(side="right", fill="y")
        self.text.pack(fill="both", expand=True)
        body.add(left, minsize=app.px(180), width=app.px(260))
        body.add(right, minsize=app.px(360))
        self.style()
        self.q.trace_add("write", lambda *_: self.search(self.q.get()))
        w.bind("<F3>", lambda _e: self.next_hit())
        self.entry.bind("<Return>", lambda _e: self.next_hit())
        w.bind("<Escape>", lambda _e: self.close())
        w.protocol("WM_DELETE_WINDOW", self.close)
        self.key, self.hit, self.hit_list, self._busy = None, -1, [], False
        self.set_lang(self.lang, key or "_commands", section)

    # ------------------------------------------------------------------------------------------------ texts
    def name(self, key: str) -> str:
        old = self.app.lang
        self.app.lang = self.lang
        try:
            return self.app.text(key)
        finally:
            self.app.lang = old

    def topics(self) -> list[str]:
        return ["_commands", "_program"] + list(self.app.PAGES)

    def topic_text(self, key: str) -> str:
        i = 0 if self.lang == "tr" else 1
        if key == "_commands":
            return "# " + tr("hw_commands", self.lang) + "\n\n" + plain(self.app.HELP[i], self.lang)
        if key == "_program":                                  # shared by all laboratories (lab_common.help_program)
            return "# " + tr("hw_program", self.lang) + "\n\n" + plain("\n".join(s[i].strip() + "\n" for s in PROGRAM), self.lang)
        body = getattr(self.app.THEORY, "TOPICS", {}).get(key) if self.app.THEORY else None
        if not body:
            return "# " + self.name(key) + "\n\n" + tr("hw_missing", self.lang)
        return plain(body[i], self.lang)

    def style(self):
        p, t = self.pal, self.text
        dark = theme.effective() == "dark"
        t.tag_configure("h1", font=fnt(theme.FONT, 14, "bold"), foreground=p["accent"] if dark else p["accent_dk"], spacing1=4, spacing3=8)
        t.tag_configure("h2", font=fnt(theme.FONT, 12, "bold"), foreground=p["ink"], spacing1=14, spacing3=4)
        t.tag_configure("h3", font=fnt(theme.FONT, 10, "bold"), foreground=p["accent"] if dark else p["accent_dk"], spacing1=8, spacing3=2)
        t.tag_configure("eq", font=("DejaVu Sans Mono" if not theme.FONT.startswith("Segoe") else "Cambria Math", 10), background=p["hover"],
                        lmargin1=28, lmargin2=28, rmargin=12, spacing1=2, spacing3=2)
        t.tag_configure("lim", font=fnt(theme.FONT, 9, "italic"), foreground=p["ink"], background=p["amber_bg"], lmargin1=28, lmargin2=44, rmargin=12,
                        spacing1=1, spacing3=3)
        t.tag_configure("intro", foreground=p["muted"], font=fnt(theme.FONT, 9))
        t.tag_configure("pre", font=fnt("TkFixedFont", 9), wrap="word")
        t.tag_configure("hit", background=p["amber_bg"], foreground=p["ink"])
        t.tag_configure("cur", background="#F5C542", foreground="#000000")
        t.tag_raise("hit")
        t.tag_raise("cur")

    def set_lang(self, lang, key=None, section=None):
        self.lang = lang
        self.win.title(tr("hw_title", lang))
        self.lbl_search.configure(text=tr("hw_search", lang))
        self.next_btn.configure(text=tr("hw_next", lang))
        self.lbl_lang.configure(text=tr("hw_lang", lang))
        self._busy = True
        self.tree.delete(*self.tree.get_children())
        for k in self.topics():
            label = tr("hw_commands", lang) if k == "_commands" else tr("hw_program", lang) if k == "_program" else self.name(k)
            self.tree.insert("", "end", iid=k, text=label, open=False)
            if k != "_commands":
                for j, h in enumerate(headings(self.topic_text(k))):
                    self.tree.insert(k, "end", iid=f"{k}\t{j}", text=h)
        self._busy = False
        self.show(key or self.key or "_commands", section)

    def show(self, key: str, section: str | None = None):
        if key not in self.topics():
            key = "_commands"
        self.key = key
        t = self.text
        t.configure(state="normal")
        t.delete("1.0", "end")
        if key == "_commands":                                 # the list of commands keeps its own lines and columns
            t.insert("end", tr("hw_intro", self.lang) + "\n\n", "intro")
            t.insert("end", tr("hw_commands", self.lang) + "\n", "h1")
            t.insert("end", plain(self.app.HELP[0 if self.lang == "tr" else 1], self.lang), "pre")
            t.configure(state="disabled")
            self.after_show(key, section)
            return
        para = []

        def flush():
            if para:
                t.insert("end", " ".join(para) + "\n")
                para.clear()
        for ln in self.topic_text(key).splitlines():
            if ln.strip() and not ln.startswith(("#", "    ")):    # lines of one paragraph are joined: the window wraps them
                para.append(ln.strip())
                continue
            flush()
            if ln.startswith("### "):
                t.insert("end", ln[4:] + "\n", "h3")
            elif ln.startswith("## "):
                t.insert("end", ln[3:] + "\n", "h2")
            elif ln.startswith("# "):
                t.insert("end", ln[2:] + "\n", "h1")
            elif ln.startswith("    ⚠"):
                t.insert("end", ln[4:] + "\n", "lim")
            elif ln.startswith("    "):
                t.insert("end", ln[4:] + "\n", "eq")
            else:
                t.insert("end", ln + "\n")
        flush()
        t.configure(state="disabled")
        self.after_show(key, section)

    def after_show(self, key, section):
        t = self.text
        self._busy = True
        try:
            self.tree.item(key, open=True)
            j = headings(self.topic_text(key)).index(section) if section and section in headings(self.topic_text(key)) else None
            iid = f"{key}\t{j}" if j is not None else key
            self.tree.selection_set(iid)
            self.tree.see(iid)
        finally:
            self._busy = False
        if section:
            self.goto(section)
        else:
            t.yview_moveto(0)
        self.search(self.q.get())

    def goto(self, heading: str) -> bool:
        ranges = self.text.tag_ranges("h2")
        for a, b in zip(ranges[0::2], ranges[1::2]):
            if self.text.get(a, b).strip() == heading:
                self.text.yview(a)
                return True
        return False

    def picked(self):
        if self._busy:
            return
        sel = self.tree.selection()
        if not sel:
            return
        iid = sel[0]
        if "\t" in iid:
            key, j = iid.split("\t")
            h = headings(self.topic_text(key))[int(j)]
            if key != self.key:
                self.show(key, h)
            else:
                self.goto(h)
        elif iid != self.key:
            self.show(iid)

    # ------------------------------------------------------------------------------------------------ search
    def search(self, q: str) -> int:
        t = self.text
        t.tag_remove("hit", "1.0", "end")
        t.tag_remove("cur", "1.0", "end")
        self.hit_list, self.hit = [], -1
        q = plain(q, self.lang).strip()
        if self.lang == "tr":
            q = shown(own_words(q), "tr")                      # polarizasyon and 0.5 find kutuplanma and 0,5
        self._qlen = len(q)
        if len(q) < 2:
            self.hits_lbl.configure(text="")
            return 0
        pos = "1.0"
        while True:
            pos = t.search(q, pos, stopindex="end", nocase=True)
            if not pos:
                break
            end = f"{pos}+{len(q)}c"
            t.tag_add("hit", pos, end)
            self.hit_list.append(pos)
            pos = end
        if not self.hit_list:
            for k in list(self.app.PAGES) + ["_program", "_commands"]:   # not on this page: the first topic that has it, physics first
                if k != self.key and q.lower() in self.topic_text(k).lower():
                    self.show(k)
                    return len(self.hit_list)
            self.hits_lbl.configure(text=tr("hw_none", self.lang))
            return 0
        self.next_hit()
        return len(self.hit_list)

    def next_hit(self):
        if not self.hit_list:
            return
        self.hit = (self.hit + 1) % len(self.hit_list)
        t, pos = self.text, self.hit_list[self.hit]
        t.tag_remove("cur", "1.0", "end")
        t.tag_add("cur", pos, f"{pos}+{self._qlen}c")
        t.see(pos)
        self.hits_lbl.configure(text=tr("hw_hits", self.lang, i=self.hit + 1, n=len(self.hit_list)))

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
