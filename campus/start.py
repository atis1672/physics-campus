"""The start screen of Physics Campus: one card per laboratory (campus.labs.LABS); a click opens that laboratory in its own
window and process. Language, theme and voice commands are set in Settings and apply to every laboratory."""
from __future__ import annotations

import tkinter as tk
from tkinter import ttk

from campus import labs
from campus.texts import text
from lab_common import settings, theme
from lab_common.icon import apply_app_icon, icon_png
from lab_common.version import __version__
from lab_common.wrapfit import WrapFitter

CARD_W = 460                                   # width of a card, px at 100 %; the window grows with the number of cards in a row
WRAP = 420
COLS = 3 if len(labs.LABS) > 4 else len(labs.LABS)   # more than four laboratories: rows of three, so that names do not break mid-word


class StartWindow:
    def __init__(self, root, popen=None):
        self.root = root
        self.popen = popen                     # tests replace the process start
        self.lang = settings.shared_language()
        self.cards: dict = {}
        self.images: dict = {}
        apply_app_icon(root, "physics-campus")
        root.minsize(560, 340)
        self.fitter = WrapFitter(root)          # wraps the texts to their real width without a resize loop (see lab_common.wrapfit)
        self.build()

    def t(self, key, **kw):
        return text(key, self.lang, **kw)

    def build(self):
        root = self.root
        if getattr(self, "outer", None) is not None:       # only this window's own content: an open Settings window stays
            self.outer.destroy()
        self.pal = p = theme.palette()
        theme.apply_ttk(root, p)
        root.configure(bg=p["bg"])
        root.title(self.t("title"))
        self.fitter.reset()
        self.outer = outer = tk.Frame(root, bg=p["bg"], padx=24, pady=18)
        outer.pack(fill="both", expand=True)

        head = tk.Frame(outer, bg=p["bg"])
        head.pack(fill="x")
        logo = self._image("physics-campus", 128, 2)
        if logo is not None:
            tk.Label(head, image=logo, bg=p["bg"]).pack(side="left", padx=(0, 12))
        words = tk.Frame(head, bg=p["bg"])
        words.pack(side="left", fill="x", expand=True)
        tk.Label(words, text=self.t("title"), bg=p["bg"], fg=p["ink"], font=(theme.FONT, 18, "bold"), anchor="w").pack(anchor="w")
        self.tagline = tk.Label(words, text=self.t("tagline"), bg=p["bg"], fg=p["muted"], font=(theme.FONT, 9), justify="left", anchor="w",
                                wraplength=CARD_W * COLS - 120)
        self.tagline.pack(anchor="w", pady=(2, 0))
        self.settings_btn = ttk.Button(head, text=self.t("settings"), command=self.open_settings)
        self.settings_btn.pack(side="right", anchor="n")

        row = tk.Frame(outer, bg=p["bg"])
        row.pack(fill="both", expand=True, pady=(12, 6))
        self.cards = {}
        for i, lab in enumerate(labs.LABS):
            row.columnconfigure(i % COLS, weight=1, uniform="card")
            row.rowconfigure(i // COLS, weight=1)
            self.cards[lab.key] = self._card(row, lab, i % COLS, i // COLS)


        foot = tk.Frame(outer, bg=p["bg"])
        foot.pack(fill="x")
        self.status = tk.Label(foot, text="", bg=p["bg"], fg=p["muted"], font=(theme.FONT, 9), anchor="w")
        self.status.pack(fill="x")
        self.limits = tk.Label(foot, text=self.t("limits"), bg=p["bg"], fg=p["muted"], font=(theme.FONT, 8), justify="left", anchor="w",
                               wraplength=CARD_W * COLS - 40)
        self.limits.pack(side="left", fill="x", expand=True)
        tk.Label(foot, text=self.t("version", v=__version__), bg=p["bg"], fg=p["muted"], font=(theme.FONT, 8)).pack(side="right")
        self.fitter.add(outer, lambda w: max(w - self.settings_btn.winfo_reqwidth() - 120, 200), self.tagline)
        self.fitter.add(outer, lambda w: max(w - 120, 200), self.limits)

    def _image(self, name, size, sub=1):
        key = (name, size, sub)
        if key not in self.images:
            try:
                img = tk.PhotoImage(file=str(icon_png(name, size)))
                self.images[key] = img.subsample(sub) if sub > 1 else img
            except Exception:
                self.images[key] = None
        return self.images[key]

    def _card(self, parent, lab, col, line=0):
        p = self.pal
        card = tk.Frame(parent, bg=p["surface"], highlightbackground=p["line"], highlightthickness=1, padx=16, pady=10, cursor="hand2")
        card.grid(row=line, column=col, sticky="nsew", padx=(0 if col == 0 else 8, 0), pady=(0 if line == 0 else 8, 0))
        top = tk.Frame(card, bg=p["surface"])
        top.pack(fill="x")
        img = self._image(lab.icon, 128, 2)
        icon = tk.Label(top, image=img, bg=p["surface"]) if img is not None else tk.Frame(top, bg=lab.accent, width=64, height=64)
        icon.pack(side="left", padx=(0, 12))
        name = tk.Label(top, text=lab.name[0 if self.lang == "tr" else 1], bg=p["surface"], fg=p["ink"], font=(theme.FONT, 12, "bold"),
                        justify="left", anchor="w", wraplength=WRAP - 76)
        name.pack(side="left", fill="x", expand=True)
        tk.Frame(card, bg=lab.accent, height=3).pack(fill="x", pady=(8, 6))
        desc = tk.Label(card, text=lab.desc[0 if self.lang == "tr" else 1], bg=p["surface"], fg=p["muted"], font=(theme.FONT, 9),
                        justify="left", anchor="w", wraplength=WRAP)
        desc.pack(fill="x", anchor="w")
        btn = ttk.Button(card, text=self.t("open"), style="Accent.TButton", command=lambda k=lab.key: self.open_lab(k))
        btn.pack(anchor="e", side="bottom", pady=(6, 0))
        for w in (card, top, icon, name, desc):
            w.bind("<Button-1>", lambda _e, k=lab.key: self.open_lab(k))
        card._parts = {"icon": icon, "name": name, "desc": desc, "button": btn}

        # wrap the words to the card's real width (any scaling, any window size), from an idle call and only when it changes
        self.fitter.add(card, lambda w: max(w - 34, 120), desc)
        self.fitter.add(card, lambda w: max(w - 34 - icon.winfo_reqwidth() - 12, 100), name)
        return card

    def open_lab(self, key):
        lab = labs.by_key(key)
        n = lab.name[0 if self.lang == "tr" else 1]
        try:
            labs.open_lab(key, popen=self.popen) if self.popen else labs.open_lab(key)
            self.status.configure(text=self.t("opened", n=n), fg=self.pal["muted"])
        except Exception as exc:
            self.status.configure(text=self.t("open_failed", n=n, e=exc), fg=self.pal["err"])

    def open_settings(self):
        from campus.settings_window import SettingsWindow
        return SettingsWindow(self)

    def changed(self):
        """After Settings: the new language and theme in this window."""
        self.lang = settings.shared_language()
        self.build()


def main():
    import sys
    if sys.platform.startswith("win"):
        try:
            import ctypes
            ctypes.windll.shcore.SetProcessDpiAwareness(1)      # sharp text at 125 % and 150 %, as in the laboratories
        except Exception:
            pass
    root = tk.Tk()
    StartWindow(root)
    root.mainloop()
