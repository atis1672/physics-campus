"""The controls of instructor mode, the same in Settings of the start screen and in View → Instructor mode of a laboratory."""
from __future__ import annotations

import tkinter as tk
from tkinter import ttk

from lab_common import instructor as I
from lab_common.decimals import shown
from lab_common.settings import shared_language
from lab_common.texts import COMMON


def t(key: str, **kw) -> str:
    s = COMMON[key][0 if shared_language() == "tr" else 1]
    return shown(s.format(**kw)) if kw else s


class InstructorBox(ttk.Frame):
    """``changed()`` is called after the mode was switched."""

    def __init__(self, master, changed=lambda: None, width: int = 380):
        super().__init__(master)
        self.changed, self.width = changed, width
        self.pin, self.new = tk.StringVar(master=self), tk.StringVar(master=self)
        self.build()

    def build(self, said: str = "", bad: bool = False):
        for w in self.winfo_children():
            w.destroy()
        on = I.on()
        ttk.Label(self, text=t("in_is_on" if on else "in_is_off"), wraplength=self.width, justify="left").grid(row=0, column=0, columnspan=3, sticky="w", pady=(0, 6))
        if on:
            ttk.Button(self, text=t("in_turn_off"), command=self.off).grid(row=1, column=0, columnspan=3, sticky="w")
            ttk.Label(self, text=t("in_new_pin")).grid(row=2, column=0, sticky="w", pady=(8, 0))
            e = ttk.Entry(self, textvariable=self.new, show="•", width=12)
            e.grid(row=2, column=1, sticky="w", padx=6, pady=(8, 0))
            e.bind("<Return>", lambda _e: self.keep())
            ttk.Button(self, text=t("in_keep_pin"), command=self.keep).grid(row=2, column=2, sticky="w", pady=(8, 0))
        else:
            if I.has_pin():
                ttk.Label(self, text=t("in_pin")).grid(row=1, column=0, sticky="w")
                self.entry = e = ttk.Entry(self, textvariable=self.pin, show="•", width=12)
                e.grid(row=1, column=1, sticky="w", padx=6)
                e.bind("<Return>", lambda _e: (self.on(), "break")[1])
            ttk.Button(self, text=t("in_turn_on"), command=self.on).grid(row=1, column=2 if I.has_pin() else 0, sticky="w")
        from lab_common import theme
        self.said = tk.Label(self, text=said, bg=theme.palette()["bg"], fg=theme.palette()["err" if bad else "muted"], wraplength=self.width, justify="left")
        if said:
            self.said.grid(row=3, column=0, columnspan=3, sticky="w", pady=(4, 0))
        ttk.Label(self, text=t("in_note"), style="Muted.TLabel", wraplength=self.width, justify="left").grid(row=4, column=0, columnspan=3, sticky="w", pady=(6, 0))

    def on(self):
        try:
            I.turn_on(self.pin.get())
        except I.InstructorError as exc:
            self.pin.set("")
            self.build(t(exc.key, **exc.kw), bad=True)
            if hasattr(self, "entry"):
                self.entry.focus_set()
            return
        self.pin.set("")
        self.build()
        self.changed()

    def off(self):
        I.turn_off()
        self.build()
        self.changed()

    def keep(self):
        """The new PIN (an empty box takes the PIN away)."""
        try:
            I.set_pin(self.new.get())
        except I.InstructorError as exc:
            self.build(t(exc.key, **exc.kw), bad=True)
            return
        said = t("in_pin_set") if self.new.get() else t("in_pin_none")
        self.new.set("")
        self.build(said)
