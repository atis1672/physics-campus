"""Event reading window of the Collisions and decays page (pls-7): the particles of the held event with what the detector
measured, a guess per particle, the answer on request, the invariant mass of the particles picked, the missing transverse
energy, and the event or the whole run as CSV. Not modal: the 3D view stays usable, and a click on a track selects it here."""
from __future__ import annotations

import tkinter as tk
from tkinter import ttk
from lab_common.textsize import fnt

import numpy as np

from particle_lab import readout as R
from particle_lab.particles import P

GUESSES = ("e", "μ", "π", "K", "p", "γ")
GUESS_KEY = {"e": "e-", "μ": "mu-", "π": "pi-", "K": "K-", "p": "p", "γ": "gamma"}


def _pm(v, e, d=3):
    return "–" if v is None else f"{v:.{d}g} ± {e:.2g}" if e else f"{v:.{d}g}"


class ReadoutWindow:
    def __init__(self, page):
        self.page, app = page, page.app
        self.app, t, p = app, app.t, app.pal
        self.guesses, self.revealed = {}, set()
        self.win = w = tk.Toplevel(app.root, bg=p["bg"])
        w.title(f"{t('ro_title')} · {app.NAME}")
        w.transient(app.root)
        app.root.update_idletasks()                       # over the form on the left: the middle of the 3D view stays in sight to click
        y = max(app.root.winfo_rooty() + app.px(30), 0)
        ww, wh = app.px(480), min(app.px(640), w.winfo_screenheight() - y - 60)
        w.geometry(f"{ww}x{wh}+{max(app.root.winfo_rootx(), 0)}+{y}")
        w.minsize(app.px(400), app.px(420))
        self.head = tk.Label(w, bg=p["bg"], fg=p["ink"], anchor="w", justify="left", font=fnt("TkDefaultFont", 10, "bold"))
        self.head.pack(fill="x", padx=10, pady=(10, 0))
        self.met = tk.Label(w, bg=p["bg"], fg=p["muted"], anchor="w", justify="left")
        self.met.pack(fill="x", padx=10)
        low = tk.Frame(w, bg=p["bg"])
        low.pack(side="bottom", fill="x", padx=10, pady=(4, 10))
        ttk.Button(low, text=t("ro_csv"), command=lambda: app.guard(self.save_event)).pack(side="left")
        ttk.Button(low, text=t("ro_csv_all"), command=lambda: app.guard(self.save_run)).pack(side="left", padx=6)
        ttk.Button(low, text=t("ro_close"), command=self.close).pack(side="right")
        self.note = tk.Label(w, text=t("ro_limit"), bg=p["bg"], fg=p["muted"], anchor="w", justify="left")
        self.note.pack(side="bottom", fill="x", padx=10, pady=(0, 2))
        self.mass = tk.Label(w, bg=p["bg"], fg=p["ink"], anchor="w", justify="left")
        self.mass.pack(side="bottom", fill="x", padx=10, pady=(4, 4))
        row = tk.Frame(w, bg=p["bg"])
        row.pack(side="bottom", fill="x", padx=10)
        tk.Label(row, text=t("ro_guess"), bg=p["bg"], fg=p["ink"]).pack(side="left")
        self.guess_var = tk.StringVar(master=w)
        self.guess_box = ttk.Combobox(row, textvariable=self.guess_var, values=(t("ro_unknown"),) + GUESSES, state="readonly", width=11)
        self.guess_box.pack(side="left", padx=6)
        self.btn_reveal = ttk.Button(row, text=t("ro_reveal"), command=self.reveal)
        self.btn_reveal.pack(side="left")
        ttk.Button(row, text=t("ro_reveal_all"), command=self.reveal_all).pack(side="left", padx=6)
        self.info = tk.Text(w, height=10, bg=p["surface"], fg=p["ink"], relief="flat", wrap="word", padx=8, pady=6, highlightthickness=1,
                            highlightbackground=p["line"], font="TkDefaultFont")
        self.info.tag_configure("answer", foreground=p["ok"])
        self.info.tag_configure("muted", foreground=p["muted"])
        self.info.pack(side="bottom", fill="x", padx=10, pady=(2, 4))
        mid = tk.Frame(w, bg=p["bg"])
        mid.pack(fill="both", expand=True, padx=10, pady=4)
        cols = ("n", "q", "pt", "layer", "guess")
        widths = (30, 55, 105, 140, 105)
        self.tree = ttk.Treeview(mid, columns=cols, show="headings", selectmode="extended", height=6)
        self.tree.tag_configure("soft", foreground=p["muted"])
        for c, width in zip(cols, widths):
            self.tree.heading(c, text=t("ro_col_" + c))
            self.tree.column(c, width=app.px(width), stretch=c == "layer", anchor="w")
        bar = ttk.Scrollbar(mid, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscrollcommand=bar.set)
        self.tree.pack(side="left", fill="both", expand=True)
        bar.pack(side="left", fill="y")
        from lab_common.wrapfit import WrapFitter                # re-wraps from an idle call, only when the width changes
        self.fitter = WrapFitter(w, grow=False)
        for lab in (self.head, self.met, self.mass, self.note):
            self.fitter.add(w, lambda width: max(width - self.app.px(30), 200), lab)
        self.tree.bind("<<TreeviewSelect>>", lambda _e: self.show())
        self.guess_box.bind("<<ComboboxSelected>>", lambda _e: self.set_guess())
        w.bind("<Escape>", lambda _e: self.close())
        w.protocol("WM_DELETE_WINDOW", self.close)
        self.fill()

    # ----------------------------------------------------------------------------------------------------- content
    def fill(self):
        """A new event: forget the guesses and answers."""
        pg, t = self.page, self.app.t
        ev = pg.event
        self.guesses, self.revealed = {}, set()
        self.tree.delete(*self.tree.get_children())
        self.head.configure(text=t("ro_head", n=ev["n"], proc=ev["proc"].label, b=ev["det"].b, seed=ev["seed"]))
        e, phi = ev["met"]
        self.met.configure(text=t("ro_met", e=e, s=R.RECOIL, phi=phi))
        for r in pg.readings:
            self.tree.insert("", "end", iid=str(r.index), values=self.row(r), tags=() if r.main else ("soft",))
        kids = self.tree.get_children()
        if kids:
            first = next((k for k in kids if pg.readings[int(k)].main), kids[0])
            self.tree.selection_set(first)
            self.tree.see(first)
        self.show()

    def row(self, r):
        t = self.app.t
        q = t("ro_tower") if r.charge is None else "–" if r.pt is None else f"{r.charge:+d}"   # a charge only with a track
        layer = t("ro_s_" + r.layer)
        return (r.index, q, _pm(r.pt, r.pt_err), layer, self.guess_text(r))

    def guess_text(self, r):
        t, g = self.app.t, self.guesses.get(r.index, "")
        if r.index not in self.revealed:
            return g
        true = R.NAME.get(r.truth, r.truth)
        if not g:
            return t("ro_was", name=true)
        return t("ro_right", name=true) if g == true else f"{g} {t('ro_wrong', name=true)}"

    def picked(self):
        return [self.page.readings[int(i)] for i in self.tree.selection()]

    def show(self):
        t, box, sel = self.app.t, self.info, self.picked()
        box.configure(state="normal")
        box.delete("1.0", "end")
        if sel:
            r = sel[0]
            box.insert("end", "\n".join(self.details(r)) + "\n")
            if r.index in self.revealed:
                e, px, py, pz = r.true_p4
                box.insert("end", t("ro_truth", name=P[r.truth].symbol, e=e, p=float(np.sqrt(px * px + py * py + pz * pz)),
                                    main=t("ro_truth_main" if r.main else "ro_truth_soft")), "answer")
            self.guess_var.set(self.guesses.get(r.index, t("ro_unknown")))
        nu = self.page.event.get("nu")
        if nu is not None and self.revealed:
            box.insert("end", "\n" + t("ro_nu", pt=float(np.hypot(nu[1], nu[2]))), "answer")
        box.configure(state="disabled")
        self.fit_info()
        self.page.highlight([r.index for r in sel])
        self.show_mass(sel)

    def fit_info(self):
        """Make the details box tall enough for all its lines (the list above gives up the room)."""
        box = self.info
        box.update_idletasks()
        try:
            got = box.count("1.0", "end", "displaylines")
            n = int(got[0] if isinstance(got, (tuple, list)) else got)
        except (tk.TclError, TypeError, ValueError, IndexError):
            return
        want = min(max(n, 10), 16)
        if int(box.cget("height")) != want:
            box.configure(height=want)

    def details(self, r):
        t = self.app.t
        out = []
        if r.layer == "forward":
            out.append(t("ro_d_forward", eta=r.eta))
            return out
        if r.charge is None:
            out.append(t("ro_d_notrack", eta=r.eta, phi=r.phi))
        else:
            out.append(t("ro_d_track", q=r.charge, pt=_pm(r.pt, r.pt_err, 4), p=_pm(r.p, r.p_err, 4), eta=r.eta, phi=r.phi))
            if r.beta is not None:
                out.append(t("ro_d_tof", b=_pm(r.beta, r.beta_err, 4)))
                m = r.mass
                out.append(t("ro_d_m", m=_pm(*m)) if m else t("ro_d_m2", m2=_pm(r.m2, r.m2_err)))
        if r.energy is not None:
            out.append(t("ro_d_e", em=_pm(r.e_ecal, r.e_err if r.layer == "ecal" else None), had=_pm(r.e_hcal, r.e_err if r.layer.startswith("hcal") else None)))
            if r.p:
                out.append(t("ro_d_ep", r=f"{r.energy / r.p:.2f}"))
        out.append(t("ro_d_layer", w=t("ro_" + r.layer)))
        v = R.verdict(r)
        names = ", ".join(dict.fromkeys(R.NAME[h] for h in r.tof_allows))
        out.append(t("ro_v_" + v, names=names))
        return out

    def show_mass(self, sel):
        t, ev = self.app.t, self.page.event
        if ev["proc"].mt:
            mu = next((r for r in self.page.readings if r.main and r.charge is not None), None)
            if mu is not None:
                e, phi = ev["met"]
                mt = float(np.sqrt(max(2 * mu.pt * e * (1 - np.cos(mu.phi - phi)), 0)))
                self.mass.configure(text=t("ro_mt", m=mt))
                return
        if len(sel) < 2:
            self.mass.configure(text=t("ro_mass_pick"))
            return
        keys = [GUESS_KEY.get(self.guesses.get(r.index, "")) for r in sel]
        m, s = R.invariant_mass(sel, keys)
        self.mass.configure(text=t("ro_mass", k=len(sel), m=m, e=s) + " " + t("ro_mass_how"))

    # ----------------------------------------------------------------------------------------------------- actions
    def set_guess(self, value=None):
        value = value if value is not None else self.guess_var.get()
        g = "" if value in ("", self.app.t("ro_unknown")) else value
        for r in self.picked():
            if g:
                self.guesses[r.index] = g
            else:
                self.guesses.pop(r.index, None)
            self.tree.item(str(r.index), values=self.row(r))
        self.show_mass(self.picked())

    def reveal(self):
        for r in self.picked():
            self.revealed.add(r.index)
            self.tree.item(str(r.index), values=self.row(r))
        self.show()

    def reveal_all(self):
        for r in self.page.readings:
            self.revealed.add(r.index)
            self.tree.item(str(r.index), values=self.row(r))
        self.show()

    def select(self, index):
        iid = str(index)
        if self.tree.exists(iid):
            self.tree.selection_set(iid)
            self.tree.see(iid)

    def save_event(self, path=None):
        pg = self.page
        ev = pg.event
        path = path or self.app._ask(".csv", f"{self.app.FILES}event_{ev['n']}")
        if not path:
            return None
        text = R.event_csv(pg.readings, ev["proc"], ev["det"], ev["seed"], ev["n"], ev["met"], self.guesses, self.revealed)
        with open(path, "w", newline="", encoding="utf-8") as fh:
            fh.write(text)
        self.app.say(self.app.t("ro_saved", f=path))
        return path

    def save_run(self, path=None):
        run = self.page.run
        path = path or self.app._ask(".csv", f"{self.app.FILES}events_{run.proc.key}")
        if not path:
            return None
        with open(path, "w", newline="", encoding="utf-8") as fh:
            fh.write(R.run_csv(run))
        self.app.say(self.app.t("ro_saved", f=path))
        return path

    def alive(self) -> bool:
        try:
            return bool(self.win.winfo_exists())
        except tk.TclError:
            return False

    def close(self):
        """Close; the page leaves the held event and goes on with the events."""
        try:
            self.win.destroy()
        except tk.TclError:
            pass
        if self.page.reader is self:
            self.page.reader = None
            if self.page.held:
                self.app.guard(self.page.toggle_hold)
