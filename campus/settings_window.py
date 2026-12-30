"""Settings of Physics Campus: language, theme and voice commands (engine, model download). Stored in lab_common.settings
(language, theme) and lab_common.voice.models (voice.json); every laboratory reads them when it opens."""
from __future__ import annotations

import queue
import threading
import sys
import tkinter as tk
from tkinter import ttk

from campus.texts import text
from lab_common import settings, textsize, theme
from lab_common.instructor_box import InstructorBox
from lab_common.textsize import fnt
from lab_common.voice import models as VM


class SettingsWindow:
    def __init__(self, start):
        self.start = start
        self.q: queue.Queue = queue.Queue()
        self.cancel_flag = threading.Event()
        self.loading = False
        self.win = w = tk.Toplevel(start.root)
        w.transient(start.root)
        w.resizable(False, False)
        self.build()
        w.after(100, self.poll)

    def t(self, key, **kw):
        return text(key, settings.shared_language(), **kw)

    def build(self):
        w, p = self.win, theme.palette()
        for c in w.winfo_children():
            c.destroy()
        w.title(self.t("s_title"))
        w.configure(bg=p["bg"])
        f = ttk.Frame(w, padding=16)
        f.pack(fill="both", expand=True)
        f.columnconfigure(0, pad=12)
        r = 0
        ttk.Label(f, text=self.t("s_lang"), font=fnt(theme.FONT, 9, "bold")).grid(row=r, column=0, sticky="w", pady=4)
        self.lang_var = tk.StringVar(value=settings.shared_language())
        box = ttk.Frame(f)
        box.grid(row=r, column=1, sticky="w")
        for code, label in (("tr", "Türkçe"), ("en", "English")):
            ttk.Radiobutton(box, text=label, value=code, variable=self.lang_var, command=self.set_language).pack(side="left", padx=(0, 10))
        r += 1
        ttk.Label(f, text=self.t("s_theme"), font=fnt(theme.FONT, 9, "bold")).grid(row=r, column=0, sticky="w", pady=4)
        self.theme_var = tk.StringVar(value=theme.get_mode())
        box = ttk.Frame(f)
        box.grid(row=r, column=1, sticky="w")
        for code in settings.THEMES:
            ttk.Radiobutton(box, text=self.t(code), value=code, variable=self.theme_var, command=self.set_theme).pack(side="left", padx=(0, 10))
        r += 1
        ttk.Label(f, text=self.t("s_text"), font=fnt(theme.FONT, 9, "bold")).grid(row=r, column=0, sticky="w", pady=4)
        self.text_var = tk.IntVar(value=textsize.step())
        box = ttk.Frame(f)
        box.grid(row=r, column=1, sticky="w")
        for step in textsize.STEPS:
            ttk.Radiobutton(box, text=self.t(f"s_text{step}"), value=step, variable=self.text_var, command=self.set_text).pack(side="left", padx=(0, 10))
        r += 1
        tk.Frame(f, bg=theme.palette()["line"], height=1).grid(row=r, column=0, columnspan=2, sticky="ew", pady=8)
        r += 1
        ttk.Label(f, text=self.t("s_instructor"), font=fnt(theme.FONT, 9, "bold")).grid(row=r, column=0, sticky="nw", pady=4)
        self.instructor = InstructorBox(f, width=round(340 * float(w.tk.call("tk", "scaling")) / 1.3333))
        self.instructor.grid(row=r, column=1, sticky="w", pady=4)
        r += 1
        tk.Frame(f, bg=theme.palette()["line"], height=1).grid(row=r, column=0, columnspan=2, sticky="ew", pady=8)
        r += 1
        ttk.Label(f, text=self.t("s_voice"), font=fnt(theme.FONT, 9, "bold")).grid(row=r, column=0, sticky="nw", pady=4)
        if getattr(sys, "frozen", False):                  # the installed program is built without the voice packages
            self.voice_status = ttk.Label(f, text=self.t("v_frozen"), style="Muted.TLabel", wraplength=300, justify="left")
            self.voice_status.grid(row=r, column=1, sticky="w", pady=4)
            r += 1
            ttk.Button(f, text=self.t("close"), command=self.close).grid(row=r, column=1, sticky="e", pady=(10, 0))
            return
        s = VM.load_settings()
        self.engine_var = tk.StringVar(value=s["engine"])
        box = ttk.Frame(f)
        box.grid(row=r, column=1, sticky="w")
        for code in VM.ENGINES:
            ttk.Radiobutton(box, text=self.t("v_" + code), value=code, variable=self.engine_var, command=self.set_voice).pack(anchor="w")
        r += 1
        ttk.Label(f, text=self.t("s_size")).grid(row=r, column=0, sticky="w", pady=4)
        self.size_var = tk.StringVar(value=s["whisper_size"])
        self.size_box = ttk.Combobox(f, values=VM.WHISPER_SIZES, textvariable=self.size_var, state="readonly", width=10)
        self.size_box.grid(row=r, column=1, sticky="w")
        self.size_box.bind("<<ComboboxSelected>>", lambda _e: self.set_voice())
        r += 1
        self.download_btn = ttk.Button(f, command=self.download)
        self.download_btn.grid(row=r, column=1, sticky="w", pady=(6, 2))
        r += 1
        self.bar = ttk.Progressbar(f, length=300, mode="determinate")
        self.bar.grid(row=r, column=0, columnspan=2, sticky="ew", pady=2)
        r += 1
        self.voice_status = ttk.Label(f, text="", style="Muted.TLabel", wraplength=380, justify="left")
        self.voice_status.grid(row=r, column=0, columnspan=2, sticky="w", pady=(2, 6))
        r += 1
        ttk.Label(f, text=self.t("s_note"), style="Muted.TLabel", wraplength=380, justify="left").grid(row=r, column=0, columnspan=2, sticky="w")
        r += 1
        ttk.Button(f, text=self.t("close"), command=self.close).grid(row=r, column=1, sticky="e", pady=(10, 0))
        self.show_voice()

    # -------------------------------------------------------------- language and theme
    def set_language(self):
        settings.save_language(self.lang_var.get())
        self.start.changed()
        self.build()

    def set_theme(self):
        theme.set_mode(self.theme_var.get())
        self.start.changed()
        theme.apply_ttk(self.win, theme.palette())
        self.build()
        theme.set_titlebar_dark(self.win)

    def set_text(self):
        textsize.set_step(self.win, self.text_var.get())         # the start screen and every text of this window follow by themselves

    # -------------------------------------------------------------- voice
    def set_voice(self):
        s = VM.load_settings()
        s["engine"], s["whisper_size"] = self.engine_var.get(), self.size_var.get()
        try:
            VM.save_settings(**{k: s[k] for k in ("engine", "whisper_size")})
        except Exception as exc:
            self.voice_status.configure(text=str(exc))
        self.show_voice()

    def show_voice(self):
        eng, lang, size = self.engine_var.get(), settings.shared_language(), self.size_var.get()
        self.size_box.configure(state="readonly" if eng == "whisper" else "disabled")
        if eng == "off":
            self.download_btn.configure(text=self.t("s_download_plain"), state="disabled")
            self.voice_status.configure(text=self.t("v_off_note"))
            return
        ready = VM.model_ready(eng, lang, size)
        miss = VM.libs_missing(eng)
        self.download_btn.configure(text=self.t("s_cancel") if self.loading else self.t("s_download", mb=VM.model_mb(eng, lang, size)),
                                    state="normal" if self.loading or not ready else "disabled")
        lines = [self.t("v_ready", d=VM.model_dir(eng, lang, size)) if ready else self.t("v_none")]
        if miss:
            lines.append(self.t("v_libs", p=", ".join(miss)))
        self.voice_status.configure(text="\n".join(lines))

    def download(self):
        if self.loading:
            self.cancel_flag.set()
            return
        eng, lang, size = self.engine_var.get(), settings.shared_language(), self.size_var.get()
        self.loading, self.cancel_flag = True, threading.Event()
        flag = self.cancel_flag

        def run():
            try:
                VM.download(eng, lang, size, progress=lambda a, b: self.q.put(("progress", (a, b))), cancel=flag.is_set)
                self.q.put(("done", None))
            except Exception as exc:
                self.q.put(("failed", exc))
        threading.Thread(target=run, daemon=True).start()
        self.show_voice()

    def poll(self):
        try:
            while True:
                kind, data = self.q.get_nowait()
                if kind == "progress":
                    a, b = data
                    self.bar.configure(maximum=max(b, 1), value=a)
                    self.voice_status.configure(text=self.t("v_loading", a=a / 1e6, b=b / 1e6))
                else:
                    self.loading = False
                    self.show_voice()
                    self.voice_status.configure(text=self.t("v_done") if kind == "done" else self.t("v_failed", e=data))
        except queue.Empty:
            pass
        try:
            if self.win.winfo_exists():
                self.win.after(150, self.poll)
        except tk.TclError:
            pass

    def close(self):
        self.cancel_flag.set()
        self.win.destroy()
