"""The two gamma-spectrum experiments of the decays page (particle_lab.gui_decay): a spectrum of a source measured with a
NaI(Tl) or an HPGe detector (Monte Carlo, particle_lab.gammaspec), and your own measured gamma spectrum from a file with
its peaks fitted. Functions take the page as their first argument."""
from __future__ import annotations

from pathlib import Path

import numpy as np

from lab_common.measure import rounded
from lab_common.page import C1, C2, C3, C4
from particle_lab import gammaspec as G

IEEE_NAI = 1.2e-3                       # IEEE Std 325: full-energy peak efficiency of a 3"x3" NaI(Tl), 1332 keV, 25 cm
DISPLAY = 1200                          # most points drawn in a spectrum


def form_gspec(pg):
    f, p, t = pg.field, pg.pair, pg.t
    f("gsource", "dk_gsource", "Cs-137", {k: k for k in G.SOURCES})
    f("detector", "dk_det", "nai", {k: c.name[0 if pg.app.lang == "tr" else 1] for k, c in G.CRYSTALS.items()})
    p("dk_dist", ("distance", 10), ("activity", 37))
    f("live", "dk_live", 600)
    f("yscale", "dk_yscale", "log", {"log": t("dk_log"), "lin": t("dk_lin")})


def form_gown(pg):
    f, p, t = pg.field, pg.pair, pg.t
    pg.wide("gfile", "dk_file_g", "")
    pg.button("dk_pick", lambda: pick(pg))
    f("detector", "dk_det", "nai", {k: c.name[0 if pg.app.lang == "tr" else 1] for k, c in G.CRYSTALS.items()})
    p("dk_cal", ("cal_a", 0), ("cal_b", 1))
    pg.wide("peaks", "dk_peaks", "")
    f("yscale", "dk_yscale", "log", {"log": t("dk_log"), "lin": t("dk_lin")})


def pick(pg):
    from tkinter import filedialog
    path = filedialog.askopenfilename(parent=pg.app.root, filetypes=[("CSV, TXT", "*.csv *.txt *.dat *.tsv *.spe"), ("*", "*.*")])
    if path:
        pg.put("gfile", path)
        pg.app.guard(pg.compute)


def _display(edges, counts):
    """Rebin a long spectrum for drawing: at most DISPLAY points, counts per original channel kept as an average."""
    x = 0.5 * (edges[1:] + edges[:-1])
    k = max(1, int(np.ceil(len(x) / DISPLAY)))
    n = len(x) // k * k
    return x[:n].reshape(-1, k).mean(1), counts[:n].reshape(-1, k).mean(1)


def _spectrum_plot(pg, title, edges, counts, marks, log):
    x, y = _display(edges, counts)
    pg.app.plots[0].show(title, [("line", x, np.maximum(y, 0.5) if log else y, C1, "")], "E (keV)", "", logy=log, marks=marks,
                         ylim=(0.5, max(float(y.max()) * 2, 2.0)) if log else None)


def _zoom_plot(pg, edges, counts, fit, title):
    x = 0.5 * (edges[1:] + edges[:-1])
    c, w = fit["centroid"], fit["fwhm"]
    m = (x > c - 2.5 * w) & (x < c + 2.5 * w)
    s = w / 2.3548
    step = float(edges[1] - edges[0])
    xs = x[m]
    amp = fit["area"] * step / (s * np.sqrt(2 * np.pi))
    ys = counts[m].astype(float)
    base = np.interp(xs, [xs[0], xs[-1]], [np.mean(ys[:3]), np.mean(ys[-3:])])
    model = base + amp * np.exp(-0.5 * ((xs - c) / s) ** 2)
    pg.app.plots[1].show(title, [("points", xs, ys, C1, pg.t("dp_meas"), np.sqrt(np.maximum(ys, 1))), ("line", xs, model, C3, pg.t("dp_gauss"))], "E (keV)", "")


def do_gspec(pg):
    t, n = pg.t, pg.num
    src, key = pg.get("gsource"), pg.get("detector")
    if src not in G.SOURCES:
        raise ValueError(t("dk_bad_source", s=src))
    cr = G.CRYSTALS[key]
    d = n("distance", "dk_dist", 0.1, 1000)
    act = n("activity", "dk_dist", 0.001, 1e5) * 1000
    live = n("live", "dk_live", 1, 1e6)
    rng = np.random.default_rng(pg.app.take_seed())
    sp = G.simulate(src, key, d, rng, act, live, cap=300_000)
    edges, counts = sp.edges, sp.counts
    lang = 0 if pg.app.lang == "tr" else 1
    pg.lines_ = [t("dk_s_head", s=src, d=cr.name[lang], x=d, w=sp.weight, n=f"{int(round(act * live)):,}".replace(",", " "))]
    if sp.scale > 1:
        pg.lines_.append(t("dk_s_scaled", n=f"{sp.decays:,}".replace(",", " "), k=sp.scale))
    marks, fits = [], []
    for line, inten in sorted(G.LINES[src].items()):
        try:
            r = G.fit_line(cr, edges, counts, line)
        except ValueError:
            pg.lines_.append(t("dk_s_nopeak", e=line))
            continue
        eff = r["area"] / (act * live * inten)
        deff = r["d_area"] / (act * live * inten)
        fits.append((line, r, eff))
        pg.lines_.append(t("dk_s_peak", e=line, c=rounded(r["centroid"], r["d_centroid"]), f=rounded(r["fwhm"], r["d_fwhm"]), m=float(G.fwhm(cr, line)),
                           a=rounded(r["area"], r["d_area"]), p=rounded(1000 * eff, 1000 * deff)))
    main = max(G.LINES[src], key=lambda e: G.LINES[src][e] if e != 511.0 else 0)
    ce, bs = float(G.compton_edge(main)), float(G.backscatter(main))
    pg.lines_.append(t("dk_s_edge", e=main, c=ce, b=bs))
    marks += [(ce, "#94a3b8", t("dk_m_edge"))]
    for line in G.LINES[src]:
        if line > 2 * G.ME:
            pg.lines_.append(t("dk_s_escape", e=line, s=line - G.ME, d=line - 2 * G.ME))
            marks.append((line - G.ME, "#94a3b8", f"{line:.0f}−511"))     # single escape of this line
    low = min(G.LINES[src])
    for name, edge, kx, _om, _ks in cr.kx:
        if low > edge and low < 200:
            pg.lines_.append(t("dk_s_xesc", e=low, x=kx, n=name, r=low - kx))
    if src in ("Co-60", "Na-22"):
        total = 1173.228 + 1332.492 if src == "Co-60" else 1274.537 + 511.0
        try:
            r = G.peak_fit(edges, counts, total, max(1.3 * float(G.fwhm(cr, total)), 6 * float(edges[1] - edges[0])), near=0.5 * float(G.fwhm(cr, total)))
            if r["area"] < 3 * r["d_area"]:
                raise ValueError("not significant")
            pg.lines_.append(t("dk_s_sum", e=total, a=rounded(r["area"], r["d_area"])))
        except ValueError:
            pg.lines_.append(t("dk_s_nosum", e=total))
        marks.append((total, C4, t("dk_m_sum")))
    if src == "Co-60" and abs(d - 25) < 0.01:
        e1332 = next((eff for line, _r, eff in fits if line == 1332.492), None)
        if e1332 is not None:
            pg.lines_.append(t("dk_s_ieee", m=e1332, s=IEEE_NAI, r=e1332 / IEEE_NAI) if key == "nai" else t("dk_s_rel", m=e1332, r=100 * e1332 / IEEE_NAI))
    pg.lines_.append(t("dk_note_gspec"))
    _spectrum_plot(pg, t("dp_gspec", s=src, d="NaI" if key == "nai" else "HPGe"), edges, counts, marks, pg.get("yscale") == "log")
    if fits:
        line, r, _eff = max(fits, key=lambda q: q[1]["area"])
        _zoom_plot(pg, edges, counts, r, t("dp_zoom", e=line))
    else:
        pg.app.plots[1].show(t("dp_zoom", e=main))
    ee = np.linspace(20, 2900, 200)                  # the last tick (2000) stays inside the plot
    pg.app.plots[2].show(t("dp_fwhm"), [("line", ee, G.fwhm(G.NAI, ee), C2, "NaI"), ("line", ee, G.fwhm(G.HPGE, ee), C1, "HPGe"),
                                        ("points", [q[1]["centroid"] for q in fits], [q[1]["fwhm"] for q in fits], C3, t("dp_meas"), [q[1]["d_fwhm"] for q in fits])],
                         "E (keV)", "FWHM (keV)", logy=True, ylim=(0.3, 3000.0))     # room above the curves for the legend
    x = 0.5 * (edges[1:] + edges[:-1])
    pg.rows = ["E_keV", "counts"], np.column_stack([x, counts]).tolist(), f"{src}, {cr.name[1]}, {d:g} cm, {act:g} Bq, {live:g} s"
    pg.mode = "gspec"


def do_gown(pg):
    t = pg.t
    path = pg.get("gfile").strip()
    if not path:
        pg.lines_ = [t("dk_gown_none")]
        for pl in pg.app.plots:
            pl.show("")
        pg.rows = None
        pg.mode = "gspec"
        return
    try:
        edges, counts, calibrated = G.read_gamma(path)
    except (OSError, ValueError) as exc:
        raise ValueError(t("dk_own_bad", f=Path(path).name, e=exc)) from None
    a, b = pg.num("cal_a", "dk_cal", -1e5, 1e5), pg.num("cal_b", "dk_cal", 1e-6, 1e4)
    if not calibrated:
        edges = a + b * edges
    cr = G.CRYSTALS[pg.get("detector")]
    pg.lines_ = [t("dk_gown_read", f=Path(path).name, n=len(counts), c=f"{counts.sum():.0f}", a=edges[0], b=edges[-1],
                   k=t("dk_gown_cal") if calibrated else t("dk_gown_lin", a=a, b=b))]
    typed = [s for s in pg.get("peaks").replace(";", " ").replace(",", " ").split() if s]
    try:
        want = [float(s) for s in typed]
    except ValueError:
        raise ValueError(t("dk_bad_peaks", s=pg.get("peaks"))) from None
    auto = not want
    if auto:
        want = G.find_peaks(edges, counts, n_max=8, crystal=cr)
    fits = []
    for e in sorted(want):
        w = float(G.fwhm(cr, e))
        try:
            r = G.peak_fit(edges, counts, e, max(1.5 * w, 6 * float(edges[1] - edges[0])), near=(0.8 * w if auto else 1.5 * w))
        except ValueError:
            if not auto:
                pg.lines_.append(t("dk_s_nopeak", e=e))
            continue
        if auto and (r["area"] < 5 * r["d_area"] or not (0.4 * w < r["fwhm"] < 3 * w)):
            continue
        fits.append((e, r))
        pg.lines_.append(t("dk_gown_peak", c=rounded(r["centroid"], r["d_centroid"]), f=rounded(r["fwhm"], r["d_fwhm"]), a=rounded(r["area"], r["d_area"]),
                           q=r["chi2"], n=r["dof"]))
        near = min(((abs(r["centroid"] - L), L, s) for s in G.LINES for L in G.LINES[s]), default=None)
        if near and near[0] < max(2 * r["d_centroid"], 0.3 * w):
            pg.lines_.append(t("dk_gown_id", s=near[2], e=near[1]))
    if not fits:
        pg.lines_.append(t("dk_gown_nofit"))
    pg.lines_.append(t("dk_note_gown"))
    marks = [(r["centroid"], "#94a3b8", f"{r['centroid']:.1f}") for _e, r in fits]
    _spectrum_plot(pg, t("dp_gown", f=Path(path).name), edges, counts, marks, pg.get("yscale") == "log")
    if fits:
        _e, r = max(fits, key=lambda q: q[1]["area"])
        _zoom_plot(pg, edges, counts, r, t("dp_zoom", e=round(r["centroid"], 1)))
    else:
        pg.app.plots[1].show(t("dp_zoom", e="–"))
    ee = np.linspace(max(20.0, float(edges[0]) + 1), max(float(edges[-1]), 100.0), 200)
    pg.app.plots[2].show(t("dp_fwhm"), [("line", ee, G.fwhm(cr, ee), C2, cr.name[0 if pg.app.lang == "tr" else 1]),
                                        ("points", [r["centroid"] for _e, r in fits], [r["fwhm"] for _e, r in fits], C3, t("dp_meas"), [r["d_fwhm"] for _e, r in fits])],
                         "E (keV)", "FWHM (keV)", logy=True)
    x = 0.5 * (edges[1:] + edges[:-1])
    pg.rows = ["E_keV", "counts"], np.column_stack([x, counts]).tolist(), Path(path).name
    pg.mode = "gspec"
