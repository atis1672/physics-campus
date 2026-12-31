"""File → FLUKA (optional): write a FLUKA input file for the experiment of the tab, and open FLUKA's text results (_tab.lis,
_sum.lis) beside the laboratory. Physics Campus neither includes nor runs FLUKA (lab_common.fluka)."""
from __future__ import annotations

import math
import tkinter as tk
from pathlib import Path
from tkinter import filedialog, ttk

from lab_common import fluka as F
from lab_common.decimals import shown
from lab_common import theme
from lab_common.textsize import fnt

TEXTS = {
    "fk_menu": ("FLUKA (isteğe bağlı)", "FLUKA (optional)"),
    "fk_write": ("Bu sekmeden FLUKA girdisi yaz…", "Write a FLUKA input from this tab…"),
    "fk_read": ("FLUKA sonuçlarını aç…", "Open FLUKA results…"),
    "fk_title": ("FLUKA köprüsü", "FLUKA bridge"),
    "fk_intro": ("FLUKA bu programın parçası değildir ve burada çalıştırılmaz. Herkes onu sahibinden (fluka.cern, CERN; ya da fluka.eu, INFN) kendi "
                 "lisansıyla alır, kendi bilgisayarında çalıştırır (Windows'ta WSL ile), sonuçlarını burada açar. Bir karşılaştırmayı "
                 "yayımlamadan önce kullandığınız FLUKA'nın lisansını okuyun.",
                 "FLUKA is not part of this program and is not run here. Each user gets it from its owners (fluka.cern, CERN; or fluka.eu, "
                 "INFN) under their licence, runs it on their own computer (on Windows through WSL) and opens the results here. Read the "
                 "licence of the FLUKA you use before publishing a comparison."),
    "fk_no_setup": ("Bu sekme için FLUKA girdisi yazılmıyor (yalnız Maddeden geçiş sekmesi).", "No FLUKA input is written for this tab (the Matter tab only)."),
    "fk_written": ("Yazıldı: {f}", "Written: {f}"),
    "fk_opened": ("{f}: {n} dedektör", "{f}: {n} detectors"),
    "fk_sum": ("{f}: {n} toplam yanıt", "{f}: {n} total responses"),
    "fk_unknown": ("{f}: FLUKA _tab.lis ya da _sum.lis düzeni tanınmadı.", "{f}: no FLUKA _tab.lis or _sum.lis layout found."),
    "fk_detector": ("Dedektör", "Detector"),
    "fk_block": ("Blok", "Block"),
    "fk_csv": ("CSV kaydet…", "Save CSV…"),
    "fk_files": ("FLUKA sonuçları", "FLUKA results"),
    "fk_inp": ("FLUKA girdisi", "FLUKA input"),
    "fk_close": ("Kapat", "Close"),
    "fk_plot": ("{d}: sonuç ve enerji", "{d}: result against energy"),
    "fk_result": ("sonuç", "result"),
    "fk_primaries": ("Koşulan birincil: {n:g}", "Primaries run: {n:g}"),
    "fk_total": ("{d}: {v:.6g} ± {e:.3g} % ({u})", "{d}: {v:.6g} ± {e:.3g} % ({u})"),
    "fk_perpr": ("   ×alan = {v:.6g} parçacık/birincil", "   ×area = {v:.6g} particles/primary"),
    "fk_zeros": ("{n} sıfır ya da eksi kanal logaritmik eksende çizilmedi.", "{n} zero or negative channels are not drawn on the logarithmic axis."),
    "fk_rows": ("{d}, {b}: {n} satır, ∫ sonuç dE = {s:.6g}", "{d}, {b}: {n} rows, ∫ result dE = {s:.6g}"),
}


def block_name(title, lang) -> str:
    """The reader's block titles ("integrated", "block 2") in the language of the window."""
    if lang != "tr" or not title:
        return title or "-"
    return "tümleşik" if title == "integrated" else title.replace("block", "blok")


def tr(key, lang, **kw) -> str:
    s = TEXTS[key][0 if lang == "tr" else 1]
    return shown(s.format(**kw), lang) if kw else s


class FlukaWindow:
    """Not modal; one at a time. write(path) and load(path) take a path so that tests need no file dialog."""

    def __init__(self, app):
        self.app = app
        self.lang = app.lang
        p = app.pal
        self.win = w = tk.Toplevel(app.root, bg=p["bg"])
        w.title(tr("fk_title", self.lang))
        w.transient(app.root)
        w.minsize(520, 420)
        w.geometry(f"{app.px(720)}x{app.px(600)}")
        self.dets, self.sum = [], None
        top = tk.Frame(w, bg=p["bg"], padx=12, pady=10)
        top.pack(fill="both", expand=True)
        self.intro = tk.Label(top, text=tr("fk_intro", self.lang) + " " + F.READER_STATUS[0 if self.lang == "tr" else 1], bg=p["bg"], fg=p["muted"],
                              justify="left", anchor="w", font=fnt(theme.FONT, 9), wraplength=app.px(680))
        self.intro.pack(fill="x")
        row = tk.Frame(top, bg=p["bg"])
        row.pack(fill="x", pady=(8, 4))
        self.write_btn = ttk.Button(row, text=tr("fk_write", self.lang), command=lambda: self.app.guard(self.write))
        self.write_btn.pack(side="left")
        ttk.Button(row, text=tr("fk_read", self.lang), command=lambda: self.app.guard(self.load)).pack(side="left", padx=(6, 0))
        self.csv_btn = ttk.Button(row, text=tr("fk_csv", self.lang), command=lambda: self.app.guard(self.save_csv), state="disabled")
        self.csv_btn.pack(side="left", padx=(6, 0))
        if not hasattr(app.page, "fluka_setup"):
            self.write_btn.configure(state="disabled")
        pick = tk.Frame(top, bg=p["bg"])
        pick.pack(fill="x", pady=(4, 4))
        tk.Label(pick, text=tr("fk_detector", self.lang), bg=p["bg"], fg=p["ink"]).pack(side="left")
        self.det_var = tk.StringVar(master=w)
        self.det_box = ttk.Combobox(pick, textvariable=self.det_var, state="readonly", width=24)
        self.det_box.pack(side="left", padx=(6, 12))
        self.det_box.bind("<<ComboboxSelected>>", lambda _e: self.show())
        tk.Label(pick, text=tr("fk_block", self.lang), bg=p["bg"], fg=p["ink"]).pack(side="left")
        self.block_var = tk.StringVar(master=w)
        self.block_box = ttk.Combobox(pick, textvariable=self.block_var, state="readonly", width=22)
        self.block_box.pack(side="left", padx=(6, 0))
        self.block_box.bind("<<ComboboxSelected>>", lambda _e: self.show())
        from lab_common.view3d import Plot
        self.plot = Plot(top, p)
        self.plot.pack(fill="both", expand=True, pady=(4, 4))
        self.text = tk.Text(top, height=6, bg=p["surface"], fg=p["ink"], relief="flat", wrap="word", font=fnt(theme.FONT, 9), highlightthickness=0)
        self.text.pack(fill="x")
        self.skipped = 0
        self.zeros = tk.Label(top, text="", bg=p["bg"], fg=p["muted"], anchor="w", font=fnt(theme.FONT, 9))
        self.zeros.pack(fill="x", pady=(4, 0))
        self.status = tk.Label(top, text="", bg=p["bg"], fg=p["muted"], anchor="w", font=fnt(theme.FONT, 9))
        self.status.pack(fill="x", pady=(4, 0))
        w.protocol("WM_DELETE_WINDOW", self.close)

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

    def say(self, s):
        self.status.configure(text=s)

    # ------------------------------------------------------------------------------------------------ writing
    def write(self, path=None):
        pg = self.app.page
        if not hasattr(pg, "fluka_setup"):
            self.say(tr("fk_no_setup", self.lang))
            return None
        try:
            text = F.write_inp(pg.fluka_setup())
        except (F.FlukaError, ValueError) as err:
            self.say(str(err))
            return None
        path = path or filedialog.asksaveasfilename(parent=self.win, defaultextension=".inp", initialfile=f"{self.app.FILES}{pg.key}.inp",
                                                    filetypes=[(tr("fk_inp", self.lang), "*.inp")])
        if not path:
            return None
        Path(path).write_text(text, encoding="ascii", errors="replace", newline="\n")
        self.say(tr("fk_written", self.lang, f=Path(path).name))
        return path

    # ------------------------------------------------------------------------------------------------ reading
    def load(self, path=None):
        path = path or filedialog.askopenfilename(parent=self.win, filetypes=[(tr("fk_files", self.lang), "*.lis"), ("*", "*")])
        if not path:
            return None
        data = Path(path).read_bytes()[:20_000_000].decode("utf-8", errors="replace")
        got = F.read_any(data)
        name = Path(path).name
        self.text.delete("1.0", "end")
        if got["kind"] == "tab":
            self.dets, self.sum = got["tab"], None
            self.det_box.configure(values=[f"{d.number}: {d.name}" for d in self.dets])
            self.det_box.current(0)
            self.fill_blocks()
            for d in self.dets:
                for b in d.blocks:
                    self.text.insert("end", tr("fk_rows", self.lang, d=d.name, b=block_name(b.title, self.lang), n=len(b.rows), s=F.integral(b)) + "\n")
                for wmsg in d.warnings:
                    self.text.insert("end", "⚠ " + wmsg + "\n")
            self.csv_btn.configure(state="normal")
            self.say(tr("fk_opened", self.lang, f=name, n=len(self.dets)))
            self.show()
        elif got["kind"] == "sum":
            self.zeros.configure(text="")
            self.dets, self.sum = [], got["sum"]
            self.det_box.configure(values=[])
            self.block_box.configure(values=[])
            if self.sum["primaries"]:
                self.text.insert("end", tr("fk_primaries", self.lang, n=self.sum["primaries"]) + "\n")
            for t in self.sum["totals"]:
                self.text.insert("end", tr("fk_total", self.lang, d=t.name, v=t.value, e=t.error_pct, u=t.unit) + "\n")
                if t.per_primary is not None:
                    self.text.insert("end", tr("fk_perpr", self.lang, v=t.per_primary) + "\n")
            self.csv_btn.configure(state="disabled")
            self.plot.show(tr("fk_title", self.lang), [])
            self.say(tr("fk_sum", self.lang, f=name, n=len(self.sum["totals"])))
        else:
            self.say(tr("fk_unknown", self.lang, f=name))
        return got

    def fill_blocks(self):
        d = self.current()
        if d is None:
            return
        self.block_box.configure(values=[block_name(b.title, self.lang) if b.title else str(i + 1) for i, b in enumerate(d.blocks)])
        if d.blocks:
            self.block_box.current(0)

    def current(self):
        i = self.det_box.current()
        return self.dets[i] if 0 <= i < len(self.dets) else None

    def show(self):
        d = self.current()
        if d is None or not d.blocks:
            return
        if self.block_box.cget("values") and len(self.block_box.cget("values")) != len(d.blocks):
            self.fill_blocks()
        j = max(0, self.block_box.current())
        b = d.blocks[min(j, len(d.blocks) - 1)]
        rows = [r for r in b.rows if len(r) >= 3]
        if not rows:
            return
        mid = [math.sqrt(r[0] * r[1]) if r[0] > 0 and r[1] > 0 else 0.5 * (r[0] + r[1]) for r in rows]
        val = [r[2] for r in rows]
        err = [abs(r[2]) * r[3] / 100 if len(r) > 3 else 0.0 for r in rows]
        logx = all(m > 0 for m in mid) and max(mid) / max(min(mid), 1e-300) > 50
        pos = [v for v in val if v > 0]
        logy = len(pos) >= 2 and max(pos) / min(pos) > 50        # real spectra have empty channels: they are left out, and counted
        self.skipped = 0
        if logy:
            keep = [i for i, v in enumerate(val) if v > 0]
            self.skipped = len(val) - len(keep)
            mid, val, err = [mid[i] for i in keep], [val[i] for i in keep], [err[i] for i in keep]
        self.zeros.configure(text=tr("fk_zeros", self.lang, n=self.skipped) if self.skipped else "")
        self.plot.show(tr("fk_plot", self.lang, d=d.name), [("points", mid, val, "#3b82f6", tr("fk_result", self.lang), err)], "E (GeV)", tr("fk_result", self.lang),
                       logx=logx, logy=logy)

    def save_csv(self, path=None):
        if not self.dets:
            return None
        path = path or filedialog.asksaveasfilename(parent=self.win, defaultextension=".csv", initialfile="fluka_results.csv", filetypes=[("CSV", "*.csv")])
        if not path:
            return None
        Path(path).write_text(F.to_csv(self.dets), encoding="utf-8", newline="\n")
        self.say(tr("fk_written", self.lang, f=Path(path).name))
        return path
