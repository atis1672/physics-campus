"""The instructor's answer key (Experiment → Instructor: answer key): for one class code and a list of student numbers, every
guided experiment of the laboratory with each student's own settings, random seed and the results that the program's
own functions give for those settings. Markdown, in the language of the window; no names, only the numbers."""
from __future__ import annotations

from datetime import datetime
from pathlib import Path

from lab_common.guided import changed, expected, fmt, personal
from lab_common.decimals import shown
from lab_common.student import Student

TEXTS = {
    "k_title": ("Cevap anahtarı · {lab} · sınıf {c}", "Answer key · {lab} · class {c}"),
    "k_intro": ("Physics Campus {v} ile {d} tarihinde yazıldı. Öğrenciler Deney → Öğrenci bilgisi'ne sınıf kodunu ({c}) ve numaralarını girince bu ayarları ve "
                "tohumları alır. Ad saklanmaz; yalnız numaralar. Beklenen değerler programın kendi hesabıdır; öğrencinin ölçümü okuma ve uyarlama "
                "belirsizliği kadar farklı olabilir.",
                "Written by Physics Campus {v} on {d}. Students get these settings and seeds when they enter the class code ({c}) and their number in "
                "Experiment → Student data. No names are kept, only the numbers. The expected values are the program's own calculation; a student's "
                "measurement may differ by its reading and fitting uncertainty."),
    "k_no": ("No", "No"),
    "k_settings": ("Öğrenciye özel ayarlar", "Settings of the student"),
    "k_seed": ("Tohum", "Seed"),
    "k_same": ("föydeki gibi", "as on the sheet"),
    "k_none": ("Bu deneyin öğrenciye özel ayarı yok; herkes föydeki ayarları kullanır.", "This experiment has no settings of its own per student; everybody uses the sheet's settings."),
    "k_random": ("Herkes aynı ayarlarla, kendi tohumuyla çalışır: olaylar ve histogramlar farklı, beklenen fizik değerleri aynıdır.",
                 "Everybody works with the same settings and an own seed: the events and histograms differ, the expected physical values are the same."),
}


def tr(key, lang, **kw) -> str:
    return TEXTS[key][0 if lang == "tr" else 1].format(**kw)


def _cell(s) -> str:
    return str(s).replace("|", "\\|").replace("\n", " ").strip()


def build(app, code: str, numbers: list[str]) -> str:
    """The key for the laboratory window app (a LabApp); only while instructor mode is on, whoever asks for it."""
    from lab_common import instructor
    if not instructor.on():
        raise instructor.InstructorError("in_off")
    from lab_common.version import __version__
    lang = app.lang
    out = [f"# {tr('k_title', lang, lab=app.NAME, c=code)}", "", tr("k_intro", lang, v=__version__, d=f"{datetime.now():%Y-%m-%d}", c=code), ""]
    students = [Student.make(code, n) for n in numbers]
    for i, g in enumerate(app.GUIDED, 1):
        pg = app.pages[g.page]
        out += [f"## {i}. {g.text('title', lang)}", ""]
        if g.variant is None and g.seed is None and g.answers is None:
            out += [tr("k_none", lang), ""]
            continue
        if g.variant is None and g.seed is not None:
            out += [tr("k_random", lang), ""]
        rows = []
        heads = None
        for st in students:
            fields, seed = personal(g, st)
            exp = expected(g, fields)
            if heads is None:
                heads = [f"{lab[0 if lang == 'tr' else 1]}" + (f" ({unit})" if unit else "") for lab, _v, unit in exp]
            mine = "; ".join(f"{pg.label_of(k)} = {v}" for k, v in changed(g, fields).items()) or tr("k_same", lang)
            rows.append([st.number, shown(mine, lang)] + ([str(seed)] if seed is not None else []) + [shown(fmt(v), lang) for _lab, v, _u in exp])
        cols = [tr("k_no", lang), tr("k_settings", lang)] + ([tr("k_seed", lang)] if g.seed is not None else []) + (heads or [])
        out += ["| " + " | ".join(_cell(c) for c in cols) + " |", "|" + "---|" * len(cols)]
        out += ["| " + " | ".join(_cell(c) for c in r) + " |" for r in rows]
        out.append("")
    return "\n".join(out).rstrip() + "\n"


def write(app, code: str, numbers: list[str], path) -> None:
    p = Path(path)
    tmp = p.with_name(p.name + ".tmp")
    tmp.write_text(build(app, code, numbers), encoding="utf-8", newline="\n")
    tmp.replace(p)
