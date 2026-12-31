"""Numbers as they are written in the language of the program: a decimal comma in Turkish (and in Russian), a point in English.

Only what is read on the screen or in a report goes through here. Data files (CSV, JSON, .inp), values that go into commands or code
and the program's own calculations keep the point; entry fields accept both."""
from __future__ import annotations

import re

COMMA = ("tr", "ru")                       # the languages that write 0,5

# not a decimal number: a path or a file name, a web address or DOI, the number after one of these names (a version, a section of a book)
_WHOLE = re.compile(r"""(?:[A-Za-z]:[\\/]|(?<![\w.])~?/)[^\n"'“”»]*?\.[A-Za-z]\w{1,5}\b      # C:\\data 0.5\\run 2.csv, /home/x/0.5.json
    | \b(?:https?://|www\.|doi\.org/|arXiv:|doi:\s?)\S+                                       # addresses
    | (?<![\d.,])10\.\d{4,}/\S+                                                               # a DOI
    | \b[\w-]*\d\.\d[\w.-]*\.[A-Za-z]\w{1,5}\b                                                # run_0.5.csv
    | (?:§\s?|\b(?:NuFIT|Python|NumPy|SciPy|Pillow|xraylib|FLUKA|EPDL|CC\sBY(?:-SA)?|sürüm|Sürüm|version|Version|bölüm|Bölüm|tablo|Tablo
        |Table|problem|Krane|denklem|Denklem|ch\.|eq\.|глава|раздел|таблица|версия)\s)\d+(?:\.\d+)+(?:[–-]\d+(?:\.\d+)+)?""", re.X)
_NUMBER = r"\d+\.\d+"
_DECIMAL = re.compile(rf"(?<![A-Za-z0-9_.,§#])(?<![0-9A-Za-z][−-])({_NUMBER})(?![.\d]*\.\d)(?!\w*\.[A-Za-z]\w)")
_RANGE_END = re.compile(rf"(?<=\d[−–-])({_NUMBER})(?![.\d]*\.\d)")
_ONE = rf"[+−±-]?(?:{_NUMBER}|\d+)(?:e[+-]?\d+)?"
_LIST = re.compile(rf"(?<![\w.,]){_ONE}(?:,\s?{_ONE}(?![\w.]*\.\d))+(?![\d.]*\d)")


def _lang(lang: str | None) -> str:
    if lang is not None:
        return lang
    from lab_common.settings import shared_language
    return shared_language()


def _list(m) -> str:
    """0.5, 1.0, 2 -> 0.5; 1.0; 2 (with commas inside the numbers a comma between them could not be read)."""
    s = m.group()
    return re.sub(r",\s?", "; ", s) if re.search(_NUMBER, s) else s


def shown(text, lang: str | None = None) -> str:
    """text as it is shown in lang (None: the language of the program). Doing it twice changes nothing more."""
    text = str(text)
    if "." not in text:
        return text
    if _lang(lang) not in COMMA:
        return text
    kept: list[str] = []

    def keep(m):
        kept.append(m.group())
        return f"\x00{len(kept) - 1}\x00"

    out = _WHOLE.sub(keep, text)
    out = _LIST.sub(_list, out)
    out = _DECIMAL.sub(lambda m: m.group(1).replace(".", ","), out)
    out = _RANGE_END.sub(lambda m: m.group(1).replace(".", ","), out)
    return re.sub("\x00(\\d+)\x00", lambda m: kept[int(m.group(1))], out)


def typed_list(text: str, lang: str | None = None) -> list[str]:
    """The numbers of a typed list, written with points: "0,5; 1", "0.5, 1", "0,5 1" and "1,2,3" are lists. A single comma ("1,5") is one
    number in a language with a decimal comma and two numbers in English."""
    text = str(text).strip()
    comma = _lang(lang) in COMMA
    if ";" in text:
        parts = text.split(";")
    elif re.search(r"\s", text):
        parts = [p for x in re.split(r",?\s+", text) for p in (x.split(",") if not comma or "." in text or x.count(",") > 1 else [x])]
    elif comma and "." not in text and text.count(",") == 1:
        parts = [text]
    else:
        parts = text.split(",")
    return [p.strip().replace(",", ".") for p in parts if p.strip()]


def shown_svg(svg: str, lang: str | None = None) -> str:
    """The words of an SVG drawing as they are shown in lang; the coordinates stay as they are."""
    return re.sub(r"(<text\b[^>]*>)([^<]*)(?=</text>)", lambda m: m.group(1) + shown(m.group(2), lang), svg)


def pen(img):
    """PIL's drawing tool for a picture whose texts are shown in the language of the program."""
    from PIL import ImageDraw
    d = ImageDraw.Draw(img)
    plain = d.text
    d.text = lambda xy, text, *a, **k: plain(xy, shown(text), *a, **k)
    return d
