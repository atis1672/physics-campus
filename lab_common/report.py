"""The experiment report of a laboratory window (File → Export → Report): one Markdown file with what a reader of a paper,
a thesis or homework needs to repeat the run: program and version, the tab and every setting, the random seed, the
results as the window shows them, the data sources of the tab, the safety limit of the tab and the text to cite.

Only what the window really holds is written: a tab that was not run says so, a tab without random numbers says so,
and the sources are the ones the laboratory lists for that tab (LabApp.SOURCES), nothing guessed."""
from __future__ import annotations

import platform
import re
import sys
from datetime import datetime
from pathlib import Path

from lab_common.decimals import shown

ROOT = Path(__file__).resolve().parents[1]          # the source folder, or the folder of the installed program
REPO = "https://github.com/atis1672/physics-campus"

TEXTS = {
    "r_title": ("{lab} · {page}: deney raporu", "{lab} · {page}: experiment report"),
    "r_program": ("Program", "Program"),
    "r_date": ("Tarih", "Date"),
    "r_local": ("yerel saat", "local time"),
    "r_file": ("Deney dosyası", "Experiment file"),
    "r_unsaved": ("kaydedilmedi", "not saved"),
    "r_settings": ("Ayarlar", "Settings"),
    "r_field": ("Alan", "Field"),
    "r_value": ("Değer", "Value"),
    "r_seed": ("Rastgele tohum", "Random seed"),
    "r_seed_last": ("Son çalıştırmanın tohumu: {s}. Aynı tohum ve aynı ayarlar aynı sonucu verir.",
                    "Seed of the last run: {s}. The same seed and the same settings give the same result."),
    "r_seed_typed": ("Girilen tohum: {s} (bu ayarlarla henüz çalıştırılmadı).", "Seed typed in: {s} (not run with these settings yet)."),
    "r_seed_auto": ("Her başlatışta yeni tohum seçili; henüz çalıştırılmadı.", "A new seed at every start is ticked; not run yet."),
    "r_seed_none": ("Bu sekme rastgele sayı kullanmıyor; sonuç her seferinde aynıdır.", "This tab draws no random numbers; the result is the same every time."),
    "r_results": ("Sonuçlar", "Results"),
    "r_results_note": ("Pencerenin bilgi kutusunda gösterildiği gibi. Sayılar ve grafiklerin verisi: Dosya → Dışa aktar → Veri (CSV).",
                       "As the information box of the window shows them. Numbers and the data of the graphs: File → Export → Data (CSV)."),
    "r_no_results": ("Bu ayarlarla henüz çalıştırılmadı.", "Not run with these settings yet."),
    "r_sources": ("Veri ve yöntem kaynakları", "Data and method sources"),
    "r_no_sources": ("Bu sekme kaynak gerektiren bir veri tablosu kullanmıyor; kapalı formüllerle hesaplıyor.",
                     "This tab uses no data table that needs a source; it calculates with closed formulas."),
    "r_limits": ("Sınırlar", "Limits"),
    "r_student": ("Öğrenci", "Student"),
    "r_student_text": ("sınıf {c}, numara {n} (ayarlar ve tohum bu ikisinden; ad saklanmaz)", "class {c}, number {n} (settings and seed come from these two; no name is kept)"),
    "r_predict": ("Tahmin (sonuç görülmeden önce yazıldı)", "Prediction (written before the result was shown)"),
    "r_predict_at": ("{t}, {a}", "{t}, {a}"),
    "r_measure": ("Ölçümler", "Measurements"),
    "r_measure_note": ("Öğrencinin ölçüm tablosu; aynı x'teki {r} okuma {n} noktada ortalandı. σ: girilen okuma belirsizliği ile s/√n'nin karesel toplamı.",
                       "The student's measurement table; {r} readings averaged into {n} points at the same x. σ: the typed reading uncertainty and s/√n added in quadrature."),
    "r_n": ("okuma", "readings"),
    "r_fit": ("Uyarlama", "Fit"),
    "r_fit_none": ("Uyarlama yapılamadı: {e}", "No fit could be made: {e}"),
    "r_cite": ("Atıf", "How to cite"),
    "r_cite_note": ("Ayrıntılı atıf bilgisi: CITATION.cff.", "Full citation metadata: CITATION.cff."),
}


def tr(key: str, lang: str, **kw) -> str:
    s = TEXTS[key][0 if lang == "tr" else 1]
    return shown(s.format(**kw), lang) if kw else s


def citation_meta(root: Path = ROOT) -> dict:
    """Authors, title, version, date and DOI from CITATION.cff; what is not there is left out."""
    try:
        text = (root / "CITATION.cff").read_text(encoding="utf-8")
    except OSError:
        text = ""
    authors = re.findall(r'family-names:\s*"([^"]+)"\s*\n\s*given-names:\s*"([^"]+)"', text)
    one = lambda k: (re.search(rf'^{k}:\s*"?([^"\n]+)"?\s*$', text, re.M) or [None, None])[1]  # noqa: E731
    return {"authors": authors or [("Onen", "Serdar"), ("Genc", "Emre")], "title": one("title") or "Physics Campus", "version": one("version"),
            "date": one("date-released"), "doi": one("doi"), "url": one("repository-code") or REPO}


def citation(version: str, root: Path = ROOT) -> str:
    """One line in the usual author (year) title (version) [Software] form."""
    m = citation_meta(root)
    names = [f"{fam}, {giv[0]}." for fam, giv in m["authors"]]
    who = ", ".join(names[:-1]) + (", & " if len(names) > 2 else " & ") + names[-1] if len(names) > 1 else names[0]
    year = (m["date"] or "")[:4] or "n.d."
    tail = f"https://doi.org/{m['doi']}" if m["doi"] else m["url"]
    return f"{who} ({year}). *{m['title']}* (version {m['version'] or version}) [Software]. {tail}"


def _cell(s) -> str:
    return str(s).replace("|", "\\|").replace("\n", " ").strip()


def report(app) -> str:
    """The report of the tab that app (a LabApp) shows, in the language of the window."""
    from lab_common.version import __version__
    lang, pg, t = app.lang, app.page, app.t
    page_name = t(pg.key)
    out = [f"# {tr('r_title', lang, lab=app.NAME, page=page_name)}", ""]
    now = datetime.now().astimezone()
    out += [f"- **{tr('r_program', lang)}:** Physics Campus {__version__}, {app.NAME} (Python {platform.python_version()}, {platform.system()} {platform.release()})",
            f"- **{tr('r_date', lang)}:** {now:%Y-%m-%d %H:%M} ({tr('r_local', lang)}, UTC{now:%z})",
            f"- **{tr('r_file', lang)}:** {Path(app.current_file).name if app.current_file else tr('r_unsaved', lang)}"]
    if getattr(app, "student", None) is not None:
        out.append(f"- **{tr('r_student', lang)}:** {tr('r_student_text', lang, c=app.student.code, n=app.student.number)}")
    out.append("")
    out += [f"## {tr('r_settings', lang)}", "", f"| {tr('r_field', lang)} | {tr('r_value', lang)} |", "|---|---|"]
    for name in pg.vars:
        out.append(f"| {_cell(pg.label_of(name))} | {shown(_cell(pg.vars[name].get()), lang)} |")
    out.append("")
    out += [f"## {tr('r_seed', lang)}", ""]
    if not (app.USES_SEED and pg.uses_seed()):
        out.append(tr("r_seed_none", lang))
    elif app.has_result() and app.last_seed is not None:
        out.append(tr("r_seed_last", lang, s=app.last_seed))
    elif app.seed_auto.get():
        out.append(tr("r_seed_auto", lang))
    else:
        out.append(tr("r_seed_typed", lang, s=app.seed_var.get().strip()))
    out += ["", f"## {tr('r_results', lang)}", ""]
    text = app.info_text().strip()
    if app.has_result() and text:
        out += [tr("r_results_note", lang), "", "```text", shown(text, lang), "```"]
    else:
        out.append(tr("r_no_results", lang))
    extra = pg.report_extra() if hasattr(pg, "report_extra") else []        # a tab's own notes, such as the detector model of event reading
    if extra:
        out += [""] + [shown(s, lang) for s in extra]
    out += measured(app, lang)
    out += ["", f"## {tr('r_sources', lang)}", ""]
    sources = app.SOURCES.get(pg.key, ())
    out += [f"- {s}" for s in sources] if sources else [tr("r_no_sources", lang)]
    limit = pg.safety_text()
    if limit:
        out += ["", f"## {tr('r_limits', lang)}", "", limit]
    out += ["", f"## {tr('r_cite', lang)}", "", citation(__version__), "", tr("r_cite_note", lang), ""]
    return "\n".join(out)


def measured(app, lang) -> list[str]:
    """The predictions written in this tab's guided experiments and the student's measurement table with its fit."""
    from lab_common import measure as M
    out = []
    preds = [(g, app.predictions[g.key]) for g in app.GUIDED if g.page == app.page.key and g.key in getattr(app, "predictions", {})]
    if preds:
        out += ["", f"## {tr('r_predict', lang)}", ""]
        for g, p in preds:
            out += [f"- **{_cell(g.text('title', lang))}** ({p.get('at', '')}): {_cell(p['text'])}"]
    table = getattr(app, "tables", {}).get(app.page.key)
    if table is None or not table.rows:
        return out
    pts = M.points(table.rows)
    out += ["", f"## {tr('r_measure', lang)}", "", tr("r_measure_note", lang, r=len(table.rows), n=len(pts)), "",
            f"| {_cell(table.x_name)} | {_cell(table.y_name)} | σ | {tr('r_n', lang)} |", "|---|---|---|---|"]
    for q in pts:
        out.append(shown(f"| {q.x:.6g} | {q.y:.6g} | {'' if q.s is None else f'{q.s:.3g}'} | {q.n} |", lang))
    out += ["", f"### {tr('r_fit', lang)}", ""]
    try:
        f = M.fit(pts, table.model)
    except M.MeasureError as exc:
        out.append(tr("r_fit_none", lang, e=app.t(exc.key, **exc.kw)))
        return out
    out += ["```text"] + M.summary(f, lang) + ["```"]
    return out


def write(app, path) -> None:
    text = report(app)
    p = Path(path)
    tmp = p.with_name(p.name + ".tmp")
    tmp.write_text(text, encoding="utf-8", newline="\n")
    tmp.replace(p)


if __name__ == "__main__":                     # print the citation line
    from lab_common.version import __version__
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(errors="replace")
    print(citation(__version__))
