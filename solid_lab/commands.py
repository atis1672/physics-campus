"""Commands of the Solid State Physics Laboratory, typed or spoken, in Turkish or English: "fononlar", "iki atomlu zincir",
"yay 10", "kütle 40", "dalga sayısı 0,5", "Kronig Penney engel 2", "grafen atlama 2,8", "SSH hücre 20"."""
from __future__ import annotations

from lab_common.words import ACTIONS, fold, match, numbers

NAMED = {"yay": "K", "spring": "K", "k": "K", "kutle": "M", "mass": "M", "m": "M", "dalga sayisi": "kf", "wavevector": "kf",
         "atom": "n", "atoms": "n", "kip": "j", "mode": "j", "donem": "a", "period": "a", "a": "a", "engel": "V0", "barrier": "V0",
         "yukseklik": "V0", "height": "V0", "engel genisligi": "b", "barrier width": "b", "atlama": "t", "hopping": "t",
         "hucre": "cells", "cells": "cells", "t1": "t1", "t2": "t2"}
SETTINGS = ("page", "kind", "branch", "K", "M", "M2", "a", "kf", "n", "j", "b", "V0", "m", "t", "acc", "t1", "t2", "cells")
PAGE_OF = {"mono": "phonon", "diatomic": "phonon", "finite": "phonon", "kp": "bands", "graphene": "bands", "ssh": "bands"}
WORDS = [
    ("fononlar", "page", "phonon"), ("phonons", "page", "phonon"), ("fonon", "page", "phonon"), ("phonon", "page", "phonon"),
    ("orgu titresimleri", "page", "phonon"), ("lattice vibrations", "page", "phonon"),
    ("tek atomlu zincir", "kind", "mono"), ("monatomic chain", "kind", "mono"), ("tek atomlu", "kind", "mono"), ("monatomic", "kind", "mono"),
    ("diatomik zincir", "kind", "diatomic"), ("diatomic chain", "kind", "diatomic"), ("diatomik", "kind", "diatomic"), ("diatomic", "kind", "diatomic"),
    ("sonlu zincir", "kind", "finite"), ("finite chain", "kind", "finite"), ("normal kipler", "kind", "finite"), ("normal modes", "kind", "finite"),
    ("optik dal", "branch", "optical"), ("optical branch", "branch", "optical"), ("optik", "branch", "optical"), ("optical", "branch", "optical"),
    ("akustik dal", "branch", "acoustic"), ("acoustic branch", "branch", "acoustic"), ("akustik", "branch", "acoustic"), ("acoustic", "branch", "acoustic"),
    ("elektron bantlari", "page", "bands"), ("electron bands", "page", "bands"), ("bantlar", "page", "bands"), ("bands", "page", "bands"),
    ("kronig penney", "kind", "kp"), ("kronig", "kind", "kp"), ("grafen", "kind", "graphene"), ("graphene", "kind", "graphene"),
    ("ssh zinciri", "kind", "ssh"), ("ssh chain", "kind", "ssh"), ("ssh", "kind", "ssh"), ("su schrieffer heeger", "kind", "ssh"),
] + ACTIONS
WORDS.sort(key=lambda w: -len(w[0]))
SHORT = {"dur", "run", "fit"}


def parse(text: str) -> list[tuple]:
    low = text.lower().replace("t₁", " t1 ").replace("t₂", " t2 ")
    low = low.replace("iki atomlu", "diatomik").replace("iki-atomlu", "diatomik")   # "iki" would be read as the number 2
    toks = numbers(fold(low.replace(":", " ").replace("=", " ")).split())
    found: dict[str, object] = {}
    actions: list[tuple] = []
    rest, i = [], 0
    while i < len(toks):
        w = toks[i]
        two = f"{w} {toks[i + 1]}" if i + 2 < len(toks) and isinstance(toks[i + 1], str) else None
        if two in NAMED and isinstance(toks[i + 2], float):
            found[NAMED[two]] = toks[i + 2]
            i += 3
            continue
        if isinstance(w, str) and w in NAMED and i + 1 < len(toks) and isinstance(toks[i + 1], float):
            found[NAMED[w]] = toks[i + 1]
            i += 2
            continue
        rest.append(w)
        i += 1
    match(rest, WORDS, {}, SHORT, SETTINGS, found, actions)
    for k in ("n", "j", "cells"):
        if k in found:
            found[k] = int(round(found[k]))
    return [(k, found[k]) for k in SETTINGS if k in found] + actions


def vocabulary(lang: str) -> list[str]:
    """Words for the speech recogniser."""
    tr = ["başlat", "çalıştır", "durdur", "tekrar", "yakınlaş", "uzaklaş", "sığdır", "yavaş", "hızlan", "yardım", "fononlar", "tek atomlu zincir",
          "iki atomlu zincir", "sonlu zincir", "optik", "akustik", "bantlar", "kronig penney", "grafen", "ssh zinciri", "yay", "kütle",
          "dalga sayısı", "kip", "atom", "engel", "atlama", "hücre", "resim kaydet", "veri kaydet", "animasyon kaydet", "sıfır", "bir", "iki",
          "üç", "dört", "beş", "altı", "yedi", "sekiz", "dokuz", "on", "yirmi", "otuz", "kırk", "elli", "yüz", "bin", "buçuk", "nokta", "virgül"]
    en = ["start", "run", "stop", "replay", "zoom in", "zoom out", "fit", "slower", "faster", "help", "phonons", "monatomic chain", "diatomic chain",
          "finite chain", "optical", "acoustic", "bands", "kronig penney", "graphene", "ssh chain", "spring", "mass", "wavevector", "mode", "atoms",
          "barrier", "hopping", "cells", "save picture", "save data", "save animation", "zero", "one", "two", "three", "four", "five", "six", "seven",
          "eight", "nine", "ten", "twenty", "thirty", "forty", "fifty", "hundred", "thousand", "point"]
    return tr if lang == "tr" else en
