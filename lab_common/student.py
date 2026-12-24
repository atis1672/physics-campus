"""Data for each student: a class code (set by the instructor, e.g. FIZ501-2027) and a student number give every student
their own settings in the guided experiments and their own random seed, so that two students do not get the same
numbers; the instructor writes the answer key of the whole class from the same two things.

No names are asked for or stored: only the class code and the number, which the student types in (Experiment →
Student data). The class code is remembered between sessions; the number is not, so that a shared computer does not
hand one student's data to the next."""
from __future__ import annotations

import hashlib
import re
import unicodedata
from dataclasses import dataclass

CODE_MAX = 40
NUMBER_MAX = 12
MAX_CLASS = 500                                # students in one answer key
_CODE = re.compile(r"^[0-9A-Za-zÇĞİÖŞÜçğıöşü._\- ]+$")


def _same_code(code: str) -> str:
    """The class code as it enters the seed: upper and lower case are the same, and so are the four Turkish letters I ı İ i
    (FIZ501, FİZ501, fiz501 and fız501 are one class; Python's casefold alone would keep three of them apart)."""
    s = unicodedata.normalize("NFC", code)
    return s.replace("\u0130", "i").replace("\u0131", "i").casefold()


class StudentError(ValueError):
    """key: a text of lab_common.texts (with its values)."""

    def __init__(self, key: str, **kw):
        super().__init__(key)
        self.key, self.kw = key, kw


def clean_code(s: str) -> str:
    s = " ".join(str(s).split())
    if not s:
        raise StudentError("st_no_code")
    if len(s) > CODE_MAX or not _CODE.match(s):
        raise StudentError("st_bad_code", n=CODE_MAX)
    return s


def clean_number(s: str) -> str:
    s = str(s).strip()
    if not s:
        raise StudentError("st_no_number")
    if len(s) > NUMBER_MAX or not s.isdigit() or not s.isascii():
        raise StudentError("st_bad_number", n=NUMBER_MAX)
    return s


@dataclass(frozen=True)
class Student:
    code: str
    number: str

    @classmethod
    def make(cls, code: str, number: str) -> "Student":
        return cls(clean_code(code), clean_number(number))

    def seed(self, key: str) -> int:
        """The seed of this student in the experiment key: the same on every computer and in the instructor's key. The class
        code is compared without regard to case (Turkish I ı İ i included) and spaces at the ends; leading zeros of the number count (07 is not 7)."""
        text = f"physics-campus|{_same_code(self.code)}|{self.number}|{key}"
        return int(hashlib.sha256(text.encode("utf-8")).hexdigest()[:8], 16)

    def label(self) -> str:
        return f"{self.code} · {self.number}"


def parse_numbers(s: str) -> list[str]:
    """Student numbers for an answer key: "1-30", "1001-1012, 1020" or a list separated by commas, spaces or lines. Ranges keep
    the width of their first number (01-12 gives 01 … 12)."""
    out: list[str] = []
    for part in re.split(r"[,;\s]+", str(s).strip()):
        if not part:
            continue
        m = re.fullmatch(r"(\d+)-(\d+)", part)
        if m:
            a, b = m.group(1), m.group(2)
            if int(b) < int(a):
                raise StudentError("st_bad_range", r=part)
            if int(b) - int(a) + 1 + len(out) > MAX_CLASS:
                raise StudentError("st_too_many", n=MAX_CLASS)
            width = len(a) if a.startswith("0") else 0
            out += [str(i).zfill(width) for i in range(int(a), int(b) + 1)]
        else:
            out.append(clean_number(part))
        if len(out) > MAX_CLASS:
            raise StudentError("st_too_many", n=MAX_CLASS)
    for n in out:
        clean_number(n)
    if not out:
        raise StudentError("st_no_number")
    seen, uniq = set(), []
    for n in out:
        if n not in seen:
            seen.add(n)
            uniq.append(n)
    return uniq
