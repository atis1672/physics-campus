"""The start screen of Physics Campus: one card per laboratory (campus.labs.LABS); a click opens that laboratory in its own
window and process. Language, theme and voice commands are set in Settings and apply to every laboratory."""
from __future__ import annotations

import tkinter as tk
from tkinter import ttk

from campus import labs
from campus.texts import text
from lab_common import settings, theme
from lab_common.icon import apply_app_icon, icon_png, set_taskbar_identity
from lab_common.textsize import fnt
from lab_common.version import __version__
from lab_common.widgets import icon_button
from lab_common.wrapfit import WrapFitter

CARD_W = 460                                   # width of a card, px at 100 %; the window grows with the number of cards in a row
WRAP = 420
COLS = 3 if len(labs.LABS) > 4 else len(labs.LABS)   # more than four laboratories: rows of three, so that names do not break mid-word
# On a small screen (GitHub's Windows has 1024 x 768, often at 125 %) the same window is built tighter, level by level, until it
# fits above the taskbar with its title bar: smaller pictures and type, less padding, cards as wide as the screen allows. No
# scrolling and no text left out.
#   outer pad x, y; logo px, subsample; title, tagline pt; card pad x, y; icon px, subsample; name, text pt; gap px
LEVELS = [(24, 18, 128, 2, 18, 9, 16, 10, 128, 2, 12, 9, 8),
          (14, 8, 48, 1, 15, 8, 10, 6, 48, 1, 11, 8, 6),
          (10, 6, 48, 1, 14, 8, 8, 4, 32, 1, 10, 8, 4)]


def room(root) -> tuple[int, int]:
    """Width and height a window may take on this screen: the screen less a frame, the taskbar (48 px) and a title bar that
    grows with the scaling (31 px at 100 %)."""
    f = float(root.tk.call("tk", "scaling")) * 72 / 96
    return root.winfo_screenwidth() - 16, root.winfo_screenheight() - 48 - round(31 * f)


class StartWindow:
    def __init__(self, root, popen=None):
        self.root = root
        self.popen = popen                     # tests replace the process start
        self.lang = settings.shared_language()
        self.cards: dict = {}
        self.images: dict = {}
        self.level = 0
        apply_app_icon(root, "physics-campus")
        root.minsize(560, 340)
        root.bind("<<TextSize>>", lambda e: self.build_to_fit() if e.widget is root else None, add="+")      # Ctrl++ / Ctrl+-
        self.fitter = WrapFitter(root)          # wraps the texts to their real width without a resize loop (see lab_common.wrapfit)
        self.build_to_fit()

    def build_to_fit(self):
        """Build at the first level of LEVELS whose window fits this screen (room)."""
        self.level = 0
        fit = self.fitter
        while True:
            self.build()
            # measured as built, before the fitter re-wraps the texts to a window that the screen may already have cut
            if fit.pending not in (None, "hold"):
                self.root.after_cancel(fit.pending)
            fit.pending = "hold"
            self.root.update_idletasks()
            rw, rh = room(self.root)
            ok = self.root.winfo_reqwidth() <= rw and self.root.winfo_reqheight() <= rh
            fit.pending = None
            if ok or self.level == len(LEVELS) - 1:
                fit.reset()
                return
            self.level += 1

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
        opx, opy, logo_px, logo_sub, title_pt, tag_pt, cpx, cpy, icon_px, icon_sub, name_pt, text_pt, gap = LEVELS[self.level]
        self.style = dict(cpx=cpx, cpy=cpy, icon_px=icon_px, icon_sub=icon_sub, name_pt=name_pt, text_pt=text_pt, gap=gap)
        # wrap length of a card's text: fixed on a large screen; on a small one three cards side by side inside the window
        self.wrap = WRAP if not self.level else max(160, (room(root)[0] - 2 * opx - (COLS - 1) * gap) // COLS - 2 * cpx - 12)
        line_w = CARD_W * COLS if not self.level else room(root)[0] - 2 * opx
        self.outer = outer = tk.Frame(root, bg=p["bg"], padx=opx, pady=opy)
        outer.pack(fill="both", expand=True)

        head = tk.Frame(outer, bg=p["bg"])
        head.pack(fill="x")
        logo = self._image("physics-campus", logo_px, logo_sub)
        if logo is not None:
            tk.Label(head, image=logo, bg=p["bg"]).pack(side="left", padx=(0, 12))
        words = tk.Frame(head, bg=p["bg"])
        words.pack(side="left", fill="x", expand=True)
        tk.Label(words, text=self.t("title"), bg=p["bg"], fg=p["ink"], font=fnt(theme.FONT, title_pt, "bold"), anchor="w").pack(anchor="w")
        self.tagline = tk.Label(words, text=self.t("tagline"), bg=p["bg"], fg=p["muted"], font=fnt(theme.FONT, tag_pt), justify="left", anchor="w",
                                wraplength=(line_w - 120) if not self.level else line_w - 200 - logo_px // logo_sub)
        self.tagline.pack(anchor="w", pady=(2, 0))
        self.settings_btn = icon_button(head, "gear", self.open_settings, text=self.t("settings"), tip=self.t("settings_tip"))
        self.settings_btn.pack(side="right", anchor="n")

        row = tk.Frame(outer, bg=p["bg"])
        row.pack(fill="both", expand=True, pady=(12 if not self.level else gap, 6 if not self.level else gap))
        self.cards = {}
        for i, lab in enumerate(labs.LABS):
            row.columnconfigure(i % COLS, weight=1, uniform="card")
            row.rowconfigure(i // COLS, weight=1)
            self.cards[lab.key] = self._card(row, lab, i % COLS, i // COLS)


        foot = tk.Frame(outer, bg=p["bg"])
        foot.pack(fill="x")
        self.status = tk.Label(foot, text="", bg=p["bg"], fg=p["muted"], font=fnt(theme.FONT, tag_pt), anchor="w")
        self.status.pack(fill="x")
        self.limits = tk.Label(foot, text=self.t("limits"), bg=p["bg"], fg=p["muted"], font=fnt(theme.FONT, 8), justify="left", anchor="w",
                               wraplength=line_w - 40 - (0 if not self.level else 80))
        self.limits.pack(side="left", fill="x", expand=True)
        tk.Label(foot, text=self.t("version", v=__version__), bg=p["bg"], fg=p["muted"], font=fnt(theme.FONT, 8)).pack(side="right")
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
        st, small = self.style, self.level > 0
        card = tk.Frame(parent, bg=p["surface"], highlightbackground=p["line"], highlightthickness=1, padx=st["cpx"], pady=st["cpy"], cursor="hand2")
        card.grid(row=line, column=col, sticky="nsew", padx=(0 if col == 0 else st["gap"], 0), pady=(0 if line == 0 else st["gap"], 0))
        top = tk.Frame(card, bg=p["surface"])
        top.pack(fill="x")
        img = self._image(lab.icon, st["icon_px"], st["icon_sub"])
        side = st["icon_px"] // st["icon_sub"]
        icon = tk.Label(top, image=img, bg=p["surface"]) if img is not None else tk.Frame(top, bg=lab.accent, width=side, height=side)
        icon.pack(side="left", padx=(0, 12 if not small else 8))
        name = tk.Label(top, text=lab.name[0 if self.lang == "tr" else 1], bg=p["surface"], fg=p["ink"], font=fnt(theme.FONT, st["name_pt"], "bold"),
                        justify="left", anchor="w", wraplength=self.wrap - side - 12)
        name.pack(side="left", fill="x", expand=True)
        tk.Frame(card, bg=lab.accent, height=3).pack(fill="x", pady=(8, 6) if not small else (4, 3))
        desc = tk.Label(card, text=lab.desc[0 if self.lang == "tr" else 1], bg=p["surface"], fg=p["muted"], font=fnt(theme.FONT, st["text_pt"]),
                        justify="left", anchor="w", wraplength=self.wrap)
        desc.pack(fill="x", anchor="w")
        btn = icon_button(card, "next", lambda k=lab.key: self.open_lab(k), text=self.t("open"), role="accent", style="OnCard.Tool.TButton")
        btn._icon_side = "right"                                  # "Open >": the arrow after the word, also after a change of theme
        btn.configure(compound="right")
        btn.pack(anchor="e", side="bottom", pady=(6, 0) if not small else (2, 0))
        for w in (card, top, icon, name, desc):
            w.bind("<Button-1>", lambda _e, k=lab.key: self.open_lab(k))
        # the whole card is the button: its frame answers the pointer and the keyboard (Tab, then Enter or Space)
        look = lambda on: card.configure(highlightbackground=p["accent" if on else "line"])  # noqa: E731
        card.bind("<Enter>", lambda _e: look(True))

        def left(e):
            """Going onto a word of the card also leaves its frame: only a pointer that is no longer over the card does count.
            (Not e.detail, which only the newest Python versions have.)"""
            at = card.winfo_containing(e.x_root, e.y_root)
            look((at is not None and (str(at) + ".").startswith(str(card) + ".")) or card.focus_get() is btn)

        card.bind("<Leave>", left)
        btn.bind("<FocusIn>", lambda _e: look(True))
        btn.bind("<FocusOut>", lambda _e: look(False))
        btn.bind("<Return>", lambda _e: (btn.invoke(), "break")[1])
        card._parts = {"icon": icon, "name": name, "desc": desc, "button": btn}

        # wrap the words to the card's real width (any scaling, any window size), from an idle call and only when it changes
        inner = 2 * st["cpx"] + 2
        self.fitter.add(card, lambda w: max(w - inner, 120), desc)
        self.fitter.add(card, lambda w: max(w - inner - icon.winfo_reqwidth() - (12 if not small else 8), 100), name)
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
        self.build_to_fit()


def main():
    import sys
    if sys.platform.startswith("win"):
        try:
            import ctypes
            ctypes.windll.shcore.SetProcessDpiAwareness(1)      # sharp text at 125 % and 150 %, as in the laboratories
        except Exception:
            pass
    set_taskbar_identity()
    root = tk.Tk()
    StartWindow(root)
    root.mainloop()
