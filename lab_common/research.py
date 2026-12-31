"""Research mode, shared by every laboratory: the same calculation as the window, run over a sweep of settings from an input
file, with repeats and seeds, written out ready for a paper.

An input file (JSON) names the laboratory, the tab and its experiment, the fields that stay fixed, one or two fields to sweep
and the number of repeats:

    {"lab": "stat", "page": "ising", "experiment": "lattice",
     "fields": {"sweeps": "4000", "algo": "wolff"},
     "sweep": {"field": "T", "start": 2.1, "stop": 2.45, "step": 0.025},
     "series": {"field": "L", "values": [8, 16, 32]},
     "repeats": 4, "seed": 1}

A tab without a list of experiments has "experiment": null. A tab offers research for an experiment by giving a Study
(quantities and a measure function that computes one point without the window). run() goes over the grid (series × sweep × repeats; seed of each point = seed + its index, so that any
point can be repeated alone), combine() joins the repeats (mean; error the larger of the repeats' standard error and the runs'
own errors joined, or the run's own error for a single repeat), complete() adds the sweep values the analysis needs, write() puts into a folder: the input file again (to repeat the study), results.csv (every repeat),
summary.csv (repeats joined), one SVG chart per quantity (vector, for a paper) and methods.md (what was computed, how, with
which program version, seeds and sources, in Turkish and English)."""
from __future__ import annotations

import csv
import json
import math
import platform
import time
from dataclasses import dataclass, field
from pathlib import Path
from typing import Callable

from lab_common.decimals import shown, shown_svg

FORMAT = 1


class ResearchError(ValueError):
    pass


@dataclass(frozen=True)
class Study:
    """What one experiment of a tab offers to research mode."""
    quantities: tuple                       # ((key, (Turkish label, English label), unit), ...)
    measure: Callable                       # (fields: dict[str, str], seed: int, stopped) -> {key: (value, error)}
    method: tuple | Callable = ("", "")     # one paragraph on the method (Turkish, English) for methods.md, or (fields) -> that pair,
                                            # so that the text names only what the study used (for example the algorithm)
    sources: tuple | Callable = ()          # references for methods.md, or (fields) -> them
    exact: Callable | None = None           # (fields, key) -> exact value for the chart and the table, or None
    analyse: Callable | None = None         # (spec, summary rows, lang) -> (lines, extra charts [(name, svg)]) after a study
    numeric: tuple = ()                     # fields that may be swept
    labels: dict = field(default_factory=dict)     # field -> (Turkish, English) short name for axes and the methods text
    defaults: dict = field(default_factory=dict)   # a sensible sweep for the window: {"field", "start", "stop", "step", "series", "values"}
    extra: Callable | None = None           # (spec) -> sweep values the analysis needs besides the grid (for example the exact T_c)
    compare: dict = field(default_factory=dict)    # quantity -> (Turkish, English) name of what `exact` gives, where it is not an exact value
                                                   # but a published formula or an approximation; it stands in the charts instead of "exact"
    fine: bool = True                       # draw `exact` on a fine grid; False: at the points of the study only (where it is slow)


def grid(spec: dict) -> list:
    """The values of the swept field: start, stop, step (stop included when it falls on the grid), or a list of values."""
    sw = spec.get("sweep") or {}
    if "values" in sw:
        vals = [float(v) for v in sw["values"]]
    else:
        try:
            a, b, s = float(sw["start"]), float(sw["stop"]), float(sw["step"])
        except (KeyError, TypeError, ValueError):
            raise ResearchError("sweep needs start, stop and step, or values") from None
        if s <= 0 or b < a:
            raise ResearchError("sweep: step must be positive and stop not below start")
        n = int(math.floor((b - a) / s + 1e-9)) + 1
        if n > 2000:
            raise ResearchError("sweep: more than 2000 points")
        vals = [round(a + i * s, 12) for i in range(n)]
    if not vals:
        raise ResearchError("sweep: no values")
    try:
        extra = [float(v) for v in sw.get("extra") or []]
    except (TypeError, ValueError):
        raise ResearchError("sweep: extra values must be numbers") from None
    if extra:
        vals = sorted(set(vals) | {round(v, 12) for v in extra})
    return vals


def complete(spec: dict, study: Study) -> dict:
    """The input file with the sweep values the study's analysis needs (Study.extra) written into sweep["extra"], unless the
    file already says which; so input.json shows every point that was run."""
    sw = spec.get("sweep") or {}
    if study.extra is not None and "extra" not in sw:
        try:
            extra = [float(v) for v in study.extra(spec)]
        except (KeyError, TypeError, ValueError):
            extra = []
        if extra:
            spec = {**spec, "sweep": {**sw, "extra": extra}}
    return spec


def series_values(spec: dict) -> list:
    se = spec.get("series")
    if not se:
        return [None]
    vals = list(se.get("values") or [])
    if not vals:
        raise ResearchError("series: no values")
    return vals


def check_spec(spec: dict, study: Study, fields: dict) -> None:
    """Refuse an input file that names fields the experiment does not have, or sweeps a field that cannot be swept."""
    for k in spec.get("fields", {}):
        if k not in fields:
            raise ResearchError(f"unknown field: {k}")
    for part in ("sweep", "series"):
        f = (spec.get(part) or {}).get("field")
        if part == "sweep" and not f:
            raise ResearchError("sweep: no field")
        if f and f not in study.numeric:
            raise ResearchError(f"{part}: {f} cannot be swept (it can: {', '.join(study.numeric)})")
    r = spec.get("repeats", 1)
    if not isinstance(r, int) or not 1 <= r <= 100:
        raise ResearchError("repeats: a whole number from 1 to 100")


def points(spec: dict) -> list:
    """(series value, sweep value, repeat, seed) of every point, in the order they are run."""
    out, seed0, reps = [], int(spec.get("seed", 1)), int(spec.get("repeats", 1))
    for s in series_values(spec):
        for x in grid(spec):
            for r in range(reps):
                out.append((s, x, r, seed0 + len(out)))
    return out


def run(spec: dict, study: Study, fields: dict, progress=None, stopped=lambda: False) -> list:
    """Every point of the study: a list of dicts with the swept values, repeat, seed and each quantity's value and error.
    fields: the experiment's fields as the window or the file has them (strings); the input file's fields go on top."""
    check_spec(spec, study, fields)
    base = {**fields, **{k: str(v) for k, v in spec.get("fields", {}).items()}}
    sw, se = spec["sweep"]["field"], (spec.get("series") or {}).get("field")
    pts = points(spec)
    rows = []
    for i, (s, x, r, seed) in enumerate(pts):
        if stopped():
            break
        f = dict(base)
        f[sw] = _num(x)
        if se:
            f[se] = _num(s)
        got = study.measure(f, seed, stopped)
        row = {"series": s, "x": x, "repeat": r, "seed": seed}
        for key, _lab, _u in study.quantities:
            v, e = got.get(key, (math.nan, math.nan))
            row[key], row[key + "_err"] = float(v), float(e)
        rows.append(row)
        if progress is not None:
            progress(i + 1, len(pts), row)
    return rows


def _num(v) -> str:
    if v is None:
        return ""
    v = float(v)
    return str(int(v)) if v == int(v) and abs(v) < 1e12 else f"{v:.12g}"


def combine(rows: list, study: Study) -> list:
    """The repeats of each point joined: the mean and its error. The error is the larger of the standard error of the repeats
    (their spread / √n) and the runs' own errors joined (√Σσᵢ² / n): with two or three repeats the spread alone is itself very
    uncertain, and a point whose repeats happen to agree would otherwise get far too small an error and too much weight in a
    fit. With one repeat the run's own error."""
    out, groups = [], {}
    for r in rows:
        groups.setdefault((r["series"], r["x"]), []).append(r)
    for (s, x), g in groups.items():
        row = {"series": s, "x": x, "n": len(g)}
        for key, _lab, _u in study.quantities:
            v = [q[key] for q in g if math.isfinite(q[key])]
            if not v:
                row[key], row[key + "_err"] = math.nan, math.nan
            elif len(v) == 1:
                row[key], row[key + "_err"] = v[0], g[0][key + "_err"]
            else:
                m = sum(v) / len(v)
                sd = math.sqrt(sum((a - m) ** 2 for a in v) / (len(v) - 1))
                own = [q[key + "_err"] for q in g if math.isfinite(q[key]) and math.isfinite(q[key + "_err"])]
                inner = math.sqrt(sum(e * e for e in own)) / len(own) if len(own) == len(v) else 0.0
                row[key], row[key + "_err"] = m, max(sd / math.sqrt(len(v)), inner)
        out.append(row)
    return out


# ------------------------------------------------------------------------------------------------------------- output
COLOURS = ("#2563eb", "#d97706", "#16a34a", "#dc2626", "#7c3aed", "#0891b2", "#be185d", "#4d7c0f")


def _ticks(lo, hi, n=5):
    if not (math.isfinite(lo) and math.isfinite(hi)) or hi <= lo:
        hi = lo + 1
    raw = (hi - lo) / n
    step = 10 ** math.floor(math.log10(raw))
    for m in (1, 2, 2.5, 5, 10):
        if raw <= m * step:
            step *= m
            break
    first = math.ceil(lo / step - 1e-9) * step
    out, v = [], first
    while v <= hi + 1e-9 * step:
        out.append(round(v, 12))
        v += step
    return out


def svg_chart(title, xlabel, ylabel, lines, width=640, height=420) -> str:
    """A chart as SVG text: lines = [(label, xs, ys, errs or None, colour, dashed)]; points with error bars where errs."""
    xs = [x for _l, a, _b, _e, _c, _d in lines for x in a if math.isfinite(x)]
    ys = [y + (e or 0) * k for _l, _a, b, er, _c, _d in lines for y, e in zip(b, er or [0] * len(b)) for k in (-1, 1) if math.isfinite(y) and math.isfinite(e or 0)]
    if not xs or not ys:
        xs, ys = [0, 1], [0, 1]
    x0, x1, y0, y1 = min(xs), max(xs), min(ys), max(ys)
    if x1 == x0:
        x0, x1 = x0 - 1, x1 + 1
    pad = 0.06 * (y1 - y0 or 1)
    y0, y1 = y0 - pad, y1 + pad
    L, R, T, B = 74, 18, 40, 52
    W, H = width - L - R, height - T - B

    def X(v):
        return L + (v - x0) / (x1 - x0) * W

    def Y(v):
        return T + (1 - (v - y0) / (y1 - y0)) * H
    esc = (lambda s: str(s).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;"))
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" font-family="DejaVu Sans, Arial, sans-serif" font-size="12">',
           f'<rect width="{width}" height="{height}" fill="white"/>',
           f'<text x="{L}" y="24" font-size="14" font-weight="bold">{esc(title)}</text>']
    for v in _ticks(x0, x1):
        if x0 <= v <= x1:
            out.append(f'<line x1="{X(v):.1f}" y1="{T}" x2="{X(v):.1f}" y2="{T + H}" stroke="#e5e7eb"/>'
                       f'<text x="{X(v):.1f}" y="{T + H + 16}" text-anchor="middle">{v:g}</text>')
    for v in _ticks(y0, y1):
        if y0 <= v <= y1:
            out.append(f'<line x1="{L}" y1="{Y(v):.1f}" x2="{L + W}" y2="{Y(v):.1f}" stroke="#e5e7eb"/>'
                       f'<text x="{L - 6}" y="{Y(v) + 4:.1f}" text-anchor="end">{v:g}</text>')
    out.append(f'<rect x="{L}" y="{T}" width="{W}" height="{H}" fill="none" stroke="#6b7280"/>')
    out.append(f'<text x="{L + W}" y="{height - 12}" text-anchor="end">{esc(xlabel)}</text>')
    out.append(f'<text x="16" y="{T + H / 2:.1f}" text-anchor="middle" transform="rotate(-90 16 {T + H / 2:.1f})">{esc(ylabel)}</text>')
    # the legend goes into the corner that the data leaves most free
    labels = [ln[0] for ln in lines if ln[0]]
    lw = 12 + 7 * max((len(x) for x in labels), default=0)
    lh = 16 * len(labels) + 6
    allp = [(X(x), Y(y)) for _l, a, b, _e, _c, _d in lines for x, y in zip(a, b) if math.isfinite(x) and math.isfinite(y)]
    corners = {"tr": (L + W - lw, T), "tl": (L, T), "br": (L + W - lw, T + H - lh), "bl": (L, T + H - lh)}
    best = min(corners, key=lambda k: (sum(1 for px, py in allp if corners[k][0] - 4 <= px <= corners[k][0] + lw + 4
                                            and corners[k][1] - 4 <= py <= corners[k][1] + lh + 4), list(corners).index(k)))
    lx = L + W - 8 if best in ("tr", "br") else L + 8
    anchor = "end" if best in ("tr", "br") else "start"
    ly = corners[best][1] + 16
    for label, a, b, er, col, dashed in lines:
        pts = [(X(x), Y(y)) for x, y in zip(a, b) if math.isfinite(x) and math.isfinite(y)]
        if er is None:
            if len(pts) > 1:
                d = " ".join(f"{p:.1f},{q:.1f}" for p, q in pts)
                dash = ' stroke-dasharray="5.4"' if dashed else ""
                out.append(f'<polyline points="{d}" fill="none" stroke="{col}" stroke-width="1.6"{dash}/>')
        else:
            if len(pts) > 1:
                d = " ".join(f"{p:.1f},{q:.1f}" for p, q in pts)
                out.append(f'<polyline points="{d}" fill="none" stroke="{col}" stroke-width="0.8" stroke-opacity="0.6"/>')
            for x, y, e in zip(a, b, er):
                if math.isfinite(x) and math.isfinite(y):
                    if math.isfinite(e) and e > 0:
                        out.append(f'<line x1="{X(x):.1f}" y1="{Y(y - e):.1f}" x2="{X(x):.1f}" y2="{Y(y + e):.1f}" stroke="{col}"/>')
                    out.append(f'<circle cx="{X(x):.1f}" cy="{Y(y):.1f}" r="2.8" fill="{col}"/>')
        if label:
            out.append(f'<text x="{lx}" y="{ly}" text-anchor="{anchor}" fill="{col}">{esc(label)}</text>')
            ly += 16
    out.append("</svg>")
    return "\n".join(out)


def _same(a, b) -> bool:
    return all(x == y or (math.isnan(x) and math.isnan(y)) for x, y in zip(a, b))


def write(folder, spec: dict, rows: list, study: Study, lang: str, meta: dict) -> dict:
    """Write the study into folder; returns {what: path}. meta: program, version, lab name, tab, experiment names (for the
    methods text) and labels of the swept fields: {"program", "version", "lab", "page", "experiment", "sweep_label", "series_label"}."""
    folder = Path(folder)
    folder.mkdir(parents=True, exist_ok=True)
    i = 0 if lang == "tr" else 1
    summary = combine(rows, study)
    sw, se = spec["sweep"]["field"], (spec.get("series") or {}).get("field")
    paths = {}
    p = folder / "input.json"
    p.write_text(json.dumps({**spec, "format": FORMAT}, ensure_ascii=False, indent=2), encoding="utf-8")
    paths["input"] = p
    keys = [k for k, _l, _u in study.quantities]
    head = ([se] if se else []) + [sw]
    for name, data, extra in (("results.csv", rows, ["repeat", "seed"]), ("summary.csv", summary, ["n"])):
        p = folder / name
        with open(p, "w", newline="", encoding="utf-8") as fh:
            fh.write(f"# {meta['program']} {meta['version']}: {', '.join(x for x in (meta['lab'], meta['page'], meta['experiment']) if x)}\n")
            w = csv.writer(fh)
            cols = head + extra + [c for k in keys for c in (k, k + "_err")] + ([k + "_exact" for k in keys] if study.exact else [])
            w.writerow(cols)
            for r in data:
                f = {sw: _num(r["x"]), **({se: _num(r["series"])} if se else {})}
                ex = [study.exact({**spec.get("fields", {}), **f}, k) for k in keys] if study.exact else []
                w.writerow(([_num(r["series"])] if se else []) + [_num(r["x"])] + [r[e] for e in extra]
                           + [f"{r[c]:.8g}" for k in keys for c in (k, k + "_err")] + [("" if v is None else f"{v:.8g}") for v in ex])
        paths[name.split(".")[0]] = p
    series = sorted({r["series"] for r in summary}, key=lambda v: (v is None, v))
    for n, (key, label, unit) in enumerate(study.quantities):
        if not any(math.isfinite(r[key]) for r in summary):              # a quantity this setting does not have (the range of a photon)
            continue
        lines = []
        for j, s in enumerate(series):
            g = sorted((r for r in summary if r["series"] == s), key=lambda r: r["x"])
            col = COLOURS[j % len(COLOURS)]
            name = f"{meta.get('series_label', se)} = {_num(s)}" if se else ""
            lines.append((name, [r["x"] for r in g], [r[key] for r in g], [r[key + "_err"] for r in g], col, False))
        if study.exact:
            xs = sorted({r["x"] for r in summary})
            fine = [xs[0] + (xs[-1] - xs[0]) * q / 200 for q in range(201)] if len(xs) > 1 and study.fine else xs
            name = study.compare.get(key, ("kesin", "exact"))[i]
            curves = [[study.exact({**spec.get("fields", {}), **({se: _num(s)} if se else {}), sw: _num(x)}, key) for x in fine] for s in series]
            curves = [[math.nan if v is None else v for v in ys] for ys in curves]
            if all(_same(ys, curves[0]) for ys in curves):               # one line, unless it depends on the series: then one in each colour
                curves = curves[:1]
            for j, ys in enumerate(curves):
                if any(math.isfinite(v) for v in ys):
                    lines.append((name if j == 0 else "", fine, ys, None, "#111827" if len(curves) == 1 else COLOURS[j % len(COLOURS)], True))
        svg = svg_chart(label[i], meta.get("sweep_label", sw), f"{label[i]}" + (f" ({unit})" if unit else ""), lines)
        p = folder / f"chart_{n + 1}_{key}.svg"
        p.write_text(shown_svg(svg, lang), encoding="utf-8")
        paths[f"chart_{key}"] = p
    lines_out = []
    if study.analyse is not None:
        lines_out, charts = study.analyse(spec, summary, lang)
        for name, svg in charts:
            p = folder / name
            p.write_text(shown_svg(svg, lang), encoding="utf-8")
            paths[name] = p
    p = folder / "methods.md"
    p.write_text(methods(spec, study, lang, meta, len(rows), lines_out), encoding="utf-8")
    paths["methods"] = p
    return paths


def methods(spec, study, lang, meta, n_rows, analysis) -> str:
    """A methods paragraph a paper can start from, with everything needed to repeat the study."""
    import numpy
    import scipy
    tr = lang == "tr"
    sw, se = spec["sweep"], spec.get("series") or {}
    vals = grid(spec)
    used = meta.get("fields") or spec.get("fields", {})
    method = study.method(used) if callable(study.method) else study.method
    sources = study.sources(used) if callable(study.sources) else study.sources
    lines = [f"# {'Yöntem' if tr else 'Methods'}: {', '.join(x for x in (meta['lab'], meta['page'], meta['experiment']) if x)}", "",
             method[0 if tr else 1], ""]
    if tr:
        lines = [shown(s, lang) for s in lines]
        lines += [*(shown(s, lang) for s in [
                      f"- Taranan alan: {meta.get('sweep_label', sw['field'])}, {len(vals)} değer, {vals[0]:g} … {vals[-1]:g}"
                  + (f" (çözümleme için ek: {', '.join(f'{float(v):.6g}' for v in sw['extra'])})" if sw.get("extra") else ""),
                  *([f"- Seri: {meta.get('series_label', se['field'])} = {', '.join(_num(v) for v in se['values'])}"] if se else [])]),
                  f"- Sabit alanlar: {json.dumps(spec.get('fields', {}), ensure_ascii=False)}",
                  f"- Tekrar: {spec.get('repeats', 1)}; tohum {spec.get('seed', 1)} ile başlar, her nokta bir artar (results.csv'de her noktanın tohumu)",
                  f"- Hata: tekrarların ortalamasının standart hatası ile koşuların kendi hatalarının birleşiminden (√Σσᵢ²/n) büyük olanı "
                  f"(tek tekrarda hesabın kendi hatası); {n_rows} nokta"]
    else:
        lines += [f"- Swept field: {meta.get('sweep_label', sw['field'])}, {len(vals)} values, {vals[0]:g} … {vals[-1]:g}"
                  + (f" (added for the analysis: {', '.join(f'{float(v):.6g}' for v in sw['extra'])})" if sw.get("extra") else ""),
                  *([f"- Series: {meta.get('series_label', se['field'])} = {', '.join(_num(v) for v in se['values'])}"] if se else []),
                  f"- Fixed fields: {json.dumps(spec.get('fields', {}), ensure_ascii=False)}",
                  f"- Repeats: {spec.get('repeats', 1)}; the seed starts at {spec.get('seed', 1)} and grows by one for each point (results.csv gives each point's seed)",
                  f"- Errors: the larger of the standard error of the mean of the repeats and the runs' own errors joined (√Σσᵢ²/n) "
                  f"(with one repeat the run's own error); {n_rows} points"]
    if analysis:
        lines += ["", "## " + ("Çözümleme" if tr else "Analysis"), ""] + [shown(f"- {a}", lang) for a in analysis]
    lines += ["", "## " + ("Program" if tr else "Software"), "",
              f"- {meta['program']} {meta['version']}, Python {platform.python_version()}, NumPy {numpy.__version__}, SciPy {scipy.__version__}",
              f"- {'Tarih' if tr else 'Date'}: {time.strftime('%Y-%m-%d')}",
              f"- {'Aynı çalışmayı yeniden yapmak için' if tr else 'To repeat the study'}: input.json"]
    if sources:
        lines += ["", "## " + ("Kaynaklar" if tr else "References"), ""] + [f"- {s}" for s in sources]
    return "\n".join(lines) + "\n"


def read_spec(path) -> dict:
    try:
        spec = json.loads(Path(path).read_text(encoding="utf-8"))
    except (OSError, ValueError) as exc:
        raise ResearchError(f"input file: {exc}") from None
    for k in ("lab", "page", "experiment", "sweep"):
        if k not in spec:
            raise ResearchError(f"input file: no {k}")
    return spec


def meta_for(program, version, lab_name, page_name, experiment_name, study, spec, lang, fields=None) -> dict:
    """fields: the experiment's fields the study ran with (the window's or the defaults, the input file's on top), so that the
    methods text names what was used."""
    i = 0 if lang == "tr" else 1
    sw, se = spec["sweep"]["field"], (spec.get("series") or {}).get("field")
    used = {**(fields or {}), **{k: str(v) for k, v in spec.get("fields", {}).items()}}
    return {"program": program, "version": version, "lab": lab_name, "page": page_name, "experiment": experiment_name,
            "sweep_label": study.labels.get(sw, (sw, sw))[i], "series_label": study.labels.get(se, (se, se))[i] if se else "",
            "fields": used}


def cli(lab_key, studies, default_fields, names, argv, log=print) -> int:
    """launch_<lab>_lab.py --research input.json [--out folder] [--lang tr|en]: the study without the window. names(lang, page,
    experiment) -> (lab name, page name, experiment name). The output goes to --out, or to a folder next to the input file."""
    from lab_common.version import __version__

    def arg(name, default=None):
        return argv[argv.index(name) + 1] if name in argv and argv.index(name) + 1 < len(argv) else default
    path = arg("--research")
    lang = arg("--lang", "en")
    if not path:
        log("--research needs an input file")
        return 2
    try:
        spec = read_spec(path)
        if spec["lab"] in (lab_key,) and (spec["page"], spec["experiment"]) in studies:
            spec = complete(spec, studies[(spec["page"], spec["experiment"])])
        if spec["lab"] != lab_key:
            raise ResearchError(f"this input file is for the laboratory '{spec['lab']}', not '{lab_key}'")
        key = (spec["page"], spec["experiment"])
        if key not in studies:
            raise ResearchError(f"no research mode for {key[0]} / {key[1] or '-'}; there is: {', '.join('/'.join(x for x in k if x) for k in studies)}")
        study = studies[key]
        out = Path(arg("--out") or Path(path).with_name(Path(path).stem + "_results"))
        n = len(points(spec))
        log(f"{n} points -> {out}")
        rows = run(spec, study, dict(default_fields.get(key, {})),
                   progress=lambda k, total, row: log(f"  {k}/{total}: {spec['sweep']['field']} = {_num(row['x'])}" + (f", series {_num(row['series'])}" if row["series"] is not None else "")))
        lab, page, exp = names(lang, *key)
        paths = write(out, spec, rows, study, lang, meta_for("Physics Campus", __version__, lab, page, exp, study, spec, lang,
                                                             dict(default_fields.get(key, {}))))
    except (ResearchError, ValueError, OSError) as exc:
        log(f"research mode: {exc}")
        return 1
    for k, p in paths.items():
        log(f"written: {p}")
    return 0
