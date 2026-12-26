"""Commands of the Plasma Physics Laboratory, typed or spoken, in Turkish or English: "yörüngeler", "manyetik ayna", "proton",
"enerji 1000", "alan 0,1", "E×B elektrik 10000", "Debye yoğunluk 1e16", "iki akım kv 0,6"."""
from __future__ import annotations

import re
from decimal import Decimal

from lab_common.words import ACTIONS, fold, match, numbers

NAMED = {"enerji": "W", "energy": "W", "alan": "B", "field": "B", "b": "B", "aci": "pitch", "angle": "pitch", "egim acisi": "pitch",
         "pitch angle": "pitch", "elektrik": "E", "electric": "E", "egim uzunlugu": "Lg", "gradient length": "Lg", "uzunluk": "L",
         "length": "L", "oran": "Rm", "ratio": "Rm", "mirror ratio": "Rm", "ayna orani": "Rm", "adim": "spp", "steps": "spp",
         "yogunluk": "n0", "density": "n0", "sicaklik": "T", "temperature": "T", "gerilim": "phi0", "potential": "phi0",
         "teta": "theta", "theta": "theta", "frekans": "wf", "frequency": "wf", "kv": "kappa", "parcacik": "np", "particles": "np",
         "hucre": "ng", "cells": "ng", "sure": "tend", "time": "tend"}
SETTINGS = ("page", "kind", "species", "W", "B", "pitch", "spp", "E", "Lg", "L", "Rm", "n0", "T", "phi0", "ne", "theta", "wf", "kappa",
            "np", "ng", "tend")
PAGE_OF = {"gyro": "orbit", "exb": "orbit", "gradb": "orbit", "mirror": "orbit", "debye": "waves", "cold": "waves", "twostream": "waves"}
WORDS = [
    ("yorungeler", "page", "orbit"), ("orbits", "page", "orbit"), ("particle orbits", "page", "orbit"), ("yorunge", "page", "orbit"),
    ("dalgalar", "page", "waves"), ("waves", "page", "waves"), ("perdeleme", "page", "waves"), ("shielding", "page", "waves"),
    ("donme", "kind", "gyro"), ("gyration", "kind", "gyro"), ("sarmal", "kind", "gyro"), ("helix", "kind", "gyro"), ("larmor", "kind", "gyro"),
    ("e x b", "kind", "exb"), ("exb", "kind", "exb"), ("e cross b", "kind", "exb"),
    ("grad b", "kind", "gradb"), ("gradb", "kind", "gradb"), ("gradyan suruklenmesi", "kind", "gradb"), ("gradient drift", "kind", "gradb"),
    ("manyetik ayna", "kind", "mirror"), ("magnetic mirror", "kind", "mirror"), ("manyetik sise", "kind", "mirror"), ("magnetic bottle", "kind", "mirror"),
    ("ayna", "kind", "mirror"), ("mirror", "kind", "mirror"),
    ("debye", "kind", "debye"), ("soguk plazma", "kind", "cold"), ("cold plasma", "kind", "cold"), ("appleton", "kind", "cold"),
    ("twostream", "kind", "twostream"), ("pic", "kind", "twostream"),
    ("elektron", "species", "electron"), ("electron", "species", "electron"), ("proton", "species", "proton"),
    ("doteron", "species", "deuteron"), ("deuteron", "species", "deuteron"), ("alfa", "species", "alpha"), ("alpha", "species", "alpha"),
] + ACTIONS
WORDS.sort(key=lambda w: -len(w[0]))
SHORT = {"dur", "run", "fit", "pic"}
INT = ("spp", "np", "ng")


def parse(text: str) -> list[tuple]:
    low = text.lower().replace("×", " x ").replace("∇", "grad ")
    for w in ("iki akım", "iki akim", "two-stream", "two stream"):     # "iki" and "two" would be read as the number 2
        low = low.replace(w, " twostream ")
    low = re.sub(r"(\d+(?:[.,]\d+)?)e([+-]?\d+)", lambda m: format(Decimal(m.group(1).replace(",", ".") + "e" + m.group(2)), "f"), low)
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
    if found.get("kind") == "cold" and "n0" in found:                 # the cold plasma calls its density ne
        found["ne"] = found.pop("n0")
    if found.get("kind") == "mirror" and "pitch" not in found and "theta" in found:
        found["pitch"] = found.pop("theta")
    if found.get("kind") == "cold" and "pitch" in found:
        found["theta"] = found.pop("pitch")
    for k in INT:
        if k in found:
            found[k] = int(round(found[k]))
    return [(k, found[k]) for k in SETTINGS if k in found] + actions


def vocabulary(lang: str) -> list[str]:
    """Words for the speech recogniser."""
    tr = ["başlat", "çalıştır", "durdur", "tekrar", "yakınlaş", "uzaklaş", "sığdır", "yavaş", "hızlan", "yardım", "yörüngeler", "dönme",
          "sarmal", "manyetik ayna", "manyetik şişe", "grad b", "dalgalar", "debye", "soğuk plazma", "iki akım", "elektron", "proton",
          "döteron", "alfa", "enerji", "alan", "açı", "elektrik", "oran", "uzunluk", "yoğunluk", "sıcaklık", "gerilim", "frekans", "hücre",
          "süre", "resim kaydet", "veri kaydet", "animasyon kaydet", "sıfır", "bir", "iki", "üç", "dört", "beş", "altı", "yedi", "sekiz",
          "dokuz", "on", "yirmi", "otuz", "kırk", "elli", "altmış", "yüz", "bin", "buçuk", "nokta", "virgül"]
    en = ["start", "run", "stop", "replay", "zoom in", "zoom out", "fit", "slower", "faster", "help", "orbits", "gyration", "helix",
          "magnetic mirror", "magnetic bottle", "grad b", "waves", "debye", "cold plasma", "two stream", "electron", "proton", "deuteron",
          "alpha", "energy", "field", "angle", "electric", "ratio", "length", "density", "temperature", "potential", "frequency", "cells",
          "time", "save picture", "save data", "save animation", "zero", "one", "two", "three", "four", "five", "six", "seven", "eight",
          "nine", "ten", "twenty", "thirty", "forty", "fifty", "sixty", "hundred", "thousand", "point"]
    return tr if lang == "tr" else en
