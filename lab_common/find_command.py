"""Finding a command by what is typed (the command palette). No Tk here, so that it is tested without a window.

Every entry carries its Turkish and its English name, so "ölçüm" and "measurement" find the same command whatever the language of the
window. Letters are compared without their marks and the Turkish i and ı as one. Each typed word has to be found: as a whole word, as
its beginning, inside it, or with a letter wrong."""
from __future__ import annotations

import difflib
from dataclasses import dataclass, field

from lab_common.words import fold, other_words

# other words people type, by the text key of the command
WORDS = {
    "f_new": "sıfırla varsayılan reset default clear", "f_open": "dosya yükle load file", "f_save": "sakla store", "f_report": "rapor markdown makale paper print yazdır",
    "f_picture": "ekran görüntüsü screenshot image", "f_animation": "video movie film gif", "f_data": "tablo excel csv table export", "run_word": "çalıştır hesapla run calculate go",
    "stop_word": "iptal kes cancel abort pause", "guided": "ders lesson exercise uygulama", "f_worksheet": "föy ödev sheet homework", "m_menu": "okuma uyarla uydur readings fit curve",
    "hs_menu": "karşılaştır eski compare past earlier runs", "rs_menu": "tarama sweep parametre scan paper", "st_menu": "sınıf numara class number", "key_menu": "instructor teacher öğretmen çözüm solution",
    "catalog_menu": "malzeme veri material data nuclide nüklit", "v_full": "f11 maximize büyük", "v_fit": "ortala center zoom", "glow": "ışıma ışın parlaması bloom", "spin": "dön rotate turn",
    "sound": "tık click counter", "h_theory": "formül denklem fizik matematik formula equation theory help f1", "h_commands": "sesli yazılı voice typed kullanım usage list",
    "h_cite": "kaynak doi reference bibtex", "th_dark": "gece night black siyah mod mode", "th_light": "gündüz day white beyaz mod mode", "ts_larger": "yazı font zoom", "ts_smaller": "yazı font zoom",
    "ts_normal": "yazı font", "f_close": "çık kapat exit quit",
}


@dataclass
class Entry:
    key: str                                  # its name in the list of what was used last
    kind: str                                 # command | tab | file | say (a sentence that the laboratory understands)
    names: tuple                              # Turkish, English
    path: tuple = ("", "")                    # where it stands, Turkish and English
    accel: str = ""
    words: str = ""
    run: object = None
    why_not: str = ""                         # the reason it cannot run now
    icon: str = ""
    _index: list = field(default_factory=list, repr=False)

    def index(self) -> list:
        """(word, weight): the names count most, then the other words, then the menu."""
        if not self._index:
            for text, weight in ((" ".join(self.names), 6), (self.words + " " + other_words(" ".join(self.names)), 4), (" ".join(self.path), 2)):
                self._index += [(w, weight) for w in fold(text).split()]
        return self._index


def score(query: str, e: Entry) -> float:
    """0: not found; the higher, the nearer."""
    said = fold(query).split()
    if not said:
        return 1.0
    total = 0.0
    for q in said:
        best = 0.0
        for w, weight in e.index():
            if w == q:
                s = 4.0
            elif w.startswith(q):
                s = 2.6 + len(q) / len(w)
            elif len(q) >= 3 and q in w:
                s = 1.5
            elif len(q) >= 4 and difflib.SequenceMatcher(None, q, w[:len(q) + 1]).ratio() >= 0.8:
                s = 1.0
            else:
                continue
            best = max(best, s * weight)
        if not best:
            return 0.0
        total += best
    whole = " ".join(said)
    for name in map(fold, e.names):
        total += 40 if name == whole else 12 if name.startswith(whole) else 5 if whole in name else 0
    return total / len(said)


def find(query: str, entries: list, used=()) -> list:
    """The entries that fit, the nearest first; with nothing typed all of them, what was used last first."""
    rank = {k: i for i, k in enumerate(used)}
    if not fold(query):
        first = sorted((e for e in entries if e.key in rank), key=lambda e: rank[e.key])
        return first + [e for e in entries if e.key not in rank]
    hits = [(near + (0.5 if e.key in rank else 0) - (0.4 if e.why_not else 0), -i, e) for i, e in enumerate(entries) if (near := score(query, e))]
    return [e for _s, _i, e in sorted(hits, key=lambda h: h[:2], reverse=True)]


def exact(query: str, e: Entry) -> bool:
    """The whole name of the entry was typed, or its beginning."""
    whole = fold(query)
    return bool(whole) and any(fold(n).startswith(whole) for n in e.names)
