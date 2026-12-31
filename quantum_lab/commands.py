"""Commands of the Quantum Physics Laboratory, typed or spoken, in Turkish or English: "harmonik başlat", "çift kuyu",
"sonlu kuyu derinlik 2", "kütle 0,067", "tünelleme", "enerji 0,4", "çift engel", "dalga paketi sigma 5"."""
from __future__ import annotations

from lab_common.words import ACTIONS, fold, match, numbers

# a word followed by a number sets a field
NAMED = {"genislik": "a", "width": "a", "a": "a", "derinlik": "V0", "depth": "V0", "yukseklik": "V0", "height": "V0", "v0": "V0",
         "hw": "hw", "hbar omega": "hw", "omega": "hw", "kutle": "m", "mass": "m", "m": "m", "b": "b", "alfa": "alpha", "alpha": "alpha",
         "egim": "F", "slope": "F", "kuvvet": "F", "force": "F", "f": "F", "enerji": "E", "energy": "E", "e": "E",
         "sigma": "sigma", "kuyu genisligi": "w", "well width": "w", "w": "w"}
SETTINGS = ("page", "kind", "a", "V0", "hw", "b", "alpha", "F", "m", "E", "w", "sigma")
PAGE_OF = {"infinite": "bound", "finite": "bound", "harmonic": "bound", "double": "bound", "morse": "bound", "linear": "bound",
           "barrier": "tunnel", "resonant": "tunnel", "packet": "tunnel"}
WORDS = [
    ("bagli durumlar", "page", "bound"), ("bound states", "page", "bound"), ("bound state", "page", "bound"),
    ("sonsuz kuyu", "kind", "infinite"), ("infinite well", "kind", "infinite"), ("kutudaki parcacik", "kind", "infinite"),
    ("particle in a box", "kind", "infinite"), ("kutu", "kind", "infinite"), ("box", "kind", "infinite"),
    ("sonlu kuyu", "kind", "finite"), ("finite well", "kind", "finite"), ("kare kuyu", "kind", "finite"), ("square well", "kind", "finite"),
    ("harmonik salinici", "kind", "harmonic"), ("harmonic oscillator", "kind", "harmonic"), ("harmonik", "kind", "harmonic"),
    ("harmonic", "kind", "harmonic"), ("salinici", "kind", "harmonic"), ("osilator", "kind", "harmonic"), ("oscillator", "kind", "harmonic"),
    ("cift kuyu", "kind", "double"), ("double well", "kind", "double"), ("iki kuyu", "kind", "double"),
    ("morse", "kind", "morse"), ("hidrojen molekulu", "kind", "morse"), ("hydrogen molecule", "kind", "morse"),
    ("dogrusal potansiyel", "kind", "linear"), ("linear potential", "kind", "linear"), ("dogrusal", "kind", "linear"), ("linear", "kind", "linear"),
    ("ucgen kuyu", "kind", "linear"), ("triangular well", "kind", "linear"),
    ("tunelleme", "page", "tunnel"), ("tunnelling", "page", "tunnel"), ("tunneling", "page", "tunnel"), ("tunel", "page", "tunnel"),
    ("tunnel", "page", "tunnel"),
    ("dikdortgen engel", "kind", "barrier"), ("rectangular barrier", "kind", "barrier"), ("engel", "kind", "barrier"), ("barrier", "kind", "barrier"),
    ("cift engel", "kind", "resonant"), ("double barrier", "kind", "resonant"), ("rezonansli tunelleme", "kind", "resonant"),
    ("resonant tunnelling", "kind", "resonant"), ("resonant tunneling", "kind", "resonant"), ("rezonans", "kind", "resonant"),
    ("resonance", "kind", "resonant"),
    ("dalga paketi", "kind", "packet"), ("wave packet", "kind", "packet"), ("paket", "kind", "packet"), ("packet", "kind", "packet"),
] + ACTIONS
WORDS.sort(key=lambda w: -len(w[0]))
SHORT = {"dur", "run", "fit"}


def parse(text: str) -> list[tuple]:
    low = text.lower().replace("ħω", " hw ").replace("ħ ω", " hw ").replace("σ", " sigma ").replace("α", " alpha ").replace("v₀", " v0 ")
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
    return [(k, found[k]) for k in SETTINGS if k in found] + actions


def vocabulary(lang: str) -> list[str]:
    """Words for the speech recogniser."""
    tr = ["başlat", "çalıştır", "durdur", "tekrar", "yakınlaş", "uzaklaş", "sığdır", "yavaş", "hızlan", "yardım", "bağlı durumlar", "sonsuz kuyu",
          "kutu", "sonlu kuyu", "kare kuyu", "harmonik", "salınıcı", "osilatör", "çift kuyu", "morse", "doğrusal", "üçgen kuyu", "tünelleme", "engel",
          "çift engel", "rezonans", "dalga paketi", "paket", "genişlik", "derinlik", "yükseklik", "kütle", "enerji", "eğim", "sigma", "alfa",
          "kuyu genişliği", "resim kaydet", "veri kaydet", "animasyon kaydet", "sıfır", "bir", "iki", "üç", "dört", "beş", "altı", "yedi",
          "sekiz", "dokuz", "on", "yirmi", "otuz", "kırk", "elli", "yüz", "bin", "buçuk", "nokta", "virgül"]
    en = ["start", "run", "stop", "replay", "zoom in", "zoom out", "fit", "slower", "faster", "help", "bound states", "infinite well", "box",
          "finite well", "square well", "harmonic", "oscillator", "double well", "morse", "linear", "triangular well", "tunnelling", "barrier",
          "double barrier", "resonance", "wave packet", "packet", "width", "depth", "height", "mass", "energy", "slope", "sigma", "alpha",
          "well width", "save picture", "save data", "save animation", "zero", "one", "two", "three", "four", "five", "six", "seven", "eight",
          "nine", "ten", "twenty", "thirty", "forty", "fifty", "hundred", "thousand", "point"]
    return tr if lang == "tr" else en
