"""Commands of the Statistical Physics and Thermodynamics Laboratory, typed or spoken, in Turkish or English:
"Ising başlat", "sıcaklık 2,3", "tarama", "Wolff", "alan 0,1", "L 64", "rastgele yürüyüş", "boyut 3", "adım 1000",
"başlangıca dönüş", "difüzyon", "yansıtan", "sert diskler", "otto çevrimi", "hacim oranı 10"."""
from __future__ import annotations

from lab_common.words import ACTIONS, fold, match, numbers

# a word followed by a number sets a field: "sıcaklık 2,3", "temperature 2.3", "alan 0,1", "L 64"
NAMED = {"sicaklik": "T", "sicakligi": "T", "temperature": "T", "temp": "T", "t": "T", "alan": "H", "field": "H", "h": "H",
         "kenar": "L", "side": "L", "size": "L", "l": "L", "tarama sayisi": "sweeps", "sweeps": "sweeps",
         "boyut": "dim", "dimension": "dim", "adim": "steps", "adim sayisi": "steps", "steps": "steps", "yuruyucu": "walkers",
         "walkers": "walkers", "points": "points", "zaman": "tend", "time": "tend", "atom": "N", "atoms": "N", "kelvin": "TK", "theta": "theta", "θ": "theta", "debye sicakligi": "theta",
         "debye temperature": "theta", "gamma": "gamma", "aralik": "gap", "gap": "gap",
         "disk": "n", "disks": "n", "disk sayisi": "n", "alan kesri": "eta", "area fraction": "eta", "eta": "eta", "η": "eta",
         "carpisma": "per", "collisions": "per", "sicak": "th", "hot": "th", "soguk": "tc", "cold": "tc",
         "hacim orani": "ratio", "volume ratio": "ratio", "sikistirma orani": "ratio", "compression ratio": "ratio", "oran": "ratio", "ratio": "ratio"}
SETTINGS = ("page", "kind", "algo", "T", "H", "L", "sweeps", "dim", "step", "steps", "walkers", "bc", "start", "points", "tend", "qs", "N", "TK", "mat", "theta", "gamma", "gap",
            "n", "eta", "per", "init", "cyc", "gas", "tc", "th", "ratio")
PAGE_OF = {"lattice": "ising", "scan": "ising", "exact": "ising", "chain": "ising", "walk": "walk", "return": "walk", "diffusion": "walk",
           "gas": "qstat", "trap": "qstat", "blackbody": "qstat", "solid": "heat", "fit": "heat", "schottky": "heat",
           "disks": "ideal", "cycle": "ideal"}
WORDS = [
    ("ising", "page", "ising"), ("mikinatis", "page", "ising"), ("miknatis", "page", "ising"), ("magnet", "page", "ising"),
    ("sicaklik taramasi", "kind", "scan"), ("temperature scan", "kind", "scan"), ("tarama", "kind", "scan"), ("scan", "kind", "scan"),
    ("tam sayim", "kind", "exact"), ("every state", "kind", "exact"), ("enumeration", "kind", "exact"), ("dort dort", "kind", "exact"),
    ("zincir", "kind", "chain"), ("chain", "kind", "chain"), ("aktarim matrisi", "kind", "chain"), ("transfer matrix", "kind", "chain"),
    ("tek sicaklik", "kind", "lattice"), ("one temperature", "kind", "lattice"), ("orgu", "kind", "lattice"), ("lattice", "kind", "lattice"),
    ("wolff", "algo", "wolff"), ("kume", "algo", "wolff"), ("cluster", "algo", "wolff"), ("metropolis", "algo", "metropolis"),
    ("swendsen", "algo", "sw"), ("swendsen wang", "algo", "sw"),
    ("rastgele yuruyus", "kind", "walk"), ("random walk", "kind", "walk"), ("yuruyus", "kind", "walk"), ("walk", "kind", "walk"),
    ("ortalama kare", "kind", "walk"), ("mean square", "kind", "walk"),
    ("baslangica donus", "kind", "return"), ("return to the origin", "kind", "return"), ("geri donus", "kind", "return"),
    ("donus", "kind", "return"), ("return", "kind", "return"), ("polya", "kind", "return"),
    ("difuzyon denklemi", "kind", "diffusion"), ("diffusion equation", "kind", "diffusion"), ("difuzyon", "kind", "diffusion"),
    ("diffusion", "kind", "diffusion"), ("crank nicolson", "kind", "diffusion"),
    ("gauss adim", "step", "gauss"), ("gaussian step", "step", "gauss"), ("gauss", "step", "gauss"), ("orgu adimi", "step", "lattice"),
    ("lattice step", "step", "lattice"),
    ("sogurucu", "bc", "absorbing"), ("soguran", "bc", "absorbing"), ("absorbing", "bc", "absorbing"),
    ("yansitan", "bc", "reflecting"), ("reflecting", "bc", "reflecting"),
    ("basamak", "start", "step"), ("step start", "start", "step"), ("tepe", "start", "peak"), ("peak", "start", "peak"),
    ("kuantum gazi", "kind", "gas"), ("quantum gas", "kind", "gas"), ("ideal kuantum", "kind", "gas"), ("kuantum dagilimlari", "kind", "gas"),
    ("quantum distributions", "kind", "gas"),
    ("fermi dirac", "qs", "fd"), ("fermi", "qs", "fd"), ("fermiyon", "qs", "fd"), ("fermion", "qs", "fd"),
    ("bose einstein", "qs", "be"), ("bozon", "qs", "be"), ("boson", "qs", "be"), ("maxwell boltzmann", "qs", "mb"), ("klasik", "qs", "mb"),
    ("classical", "qs", "mb"), ("bose", "qs", "be"),
    ("bose yogusmasi", "kind", "trap"), ("bose condensation", "kind", "trap"), ("yogusma", "kind", "trap"), ("condensate", "kind", "trap"),
    ("tuzak", "kind", "trap"), ("trap", "kind", "trap"),
    ("kara cisim", "kind", "blackbody"), ("black body", "kind", "blackbody"), ("blackbody", "kind", "blackbody"), ("planck", "kind", "blackbody"),
    ("isi sigasi", "kind", "solid"), ("heat capacity", "kind", "solid"), ("debye", "kind", "solid"), ("einstein", "kind", "solid"),
    ("dulong petit", "kind", "solid"), ("olcume uyarla", "kind", "fit"), ("uyarla", "kind", "fit"), ("olcume uydur", "kind", "fit"), ("uydur", "kind", "fit"), ("veri", "kind", "fit"),
    ("fit to a measurement", "kind", "fit"), ("data", "kind", "fit"), ("schottky", "kind", "schottky"), ("duzeyli", "kind", "schottky"), ("duzey", "kind", "schottky"),
    ("levels", "kind", "schottky"), ("level system", "kind", "schottky"),
    ("bakir", "mat", "Cu"), ("copper", "mat", "Cu"), ("gumus", "mat", "Ag"), ("silver", "mat", "Ag"), ("altin", "mat", "Au"), ("gold", "mat", "Au"),
    ("aluminyum", "mat", "Al"), ("aluminium", "mat", "Al"), ("aluminum", "mat", "Al"), ("kursun", "mat", "Pb"), ("lead", "mat", "Pb"),
    ("sodyum", "mat", "Na"), ("sodium", "mat", "Na"), ("demir", "mat", "Fe"), ("iron", "mat", "Fe"), ("silisyum", "mat", "Si"),
    ("silicon", "mat", "Si"), ("elmas", "mat", "C (elmas/diamond)"), ("diamond", "mat", "C (elmas/diamond)"),
    ("ideal gaz", "page", "ideal"), ("ideal gas", "page", "ideal"), ("sert disk", "kind", "disks"), ("hard disk", "kind", "disks"),
    ("sert diskler", "kind", "disks"), ("hard disks", "kind", "disks"), ("molekuler dinamik", "kind", "disks"), ("molecular dynamics", "kind", "disks"),
    ("disk gazi", "kind", "disks"), ("disk gas", "kind", "disks"),
    ("isi makinesi", "kind", "cycle"), ("heat engine", "kind", "cycle"), ("cevrim", "kind", "cycle"), ("cycle", "kind", "cycle"),
    ("carnot", "cyc", "carnot"), ("otto", "cyc", "otto"), ("diesel", "cyc", "diesel"), ("dizel", "cyc", "diesel"), ("stirling", "cyc", "stirling"),
    ("tek atomlu", "gas", "mono"), ("monatomic", "gas", "mono"), ("diatomik", "gas", "di"), ("diatomic", "gas", "di"), ("hava", "gas", "di"), ("air", "gas", "di"),
    ("esit hiz", "init", "equal"), ("equal speeds", "init", "equal"), ("maxwell hizlari", "init", "maxwell"), ("maxwell speeds", "init", "maxwell"),
] + ACTIONS
WORDS.sort(key=lambda w: -len(w[0]))
SHORT = {"dur", "run", "fit"}


def parse(text: str) -> list[tuple]:
    low = text.lower().replace("iki-atomlu", "diatomik").replace("iki atomlu", "diatomik")   # "iki" would be read as the number 2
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
    if "kind" not in found:                                  # a cycle or a disk setting alone chooses its experiment
        if "cyc" in found or "ratio" in found or "gas" in found:
            found["kind"] = "cycle"
        elif "eta" in found or "init" in found:
            found["kind"] = "disks"
    for k in ("L", "sweeps", "steps", "walkers", "points", "N", "n"):
        if k in found:
            found[k] = int(round(found[k]))
    if "dim" in found:
        d = int(round(found["dim"]))
        if d in (1, 2, 3):
            found["dim"] = str(d)
        else:
            del found["dim"]
    return [(k, found[k]) for k in SETTINGS if k in found] + actions


def vocabulary(lang: str) -> list[str]:
    """Words for the speech recogniser."""
    tr = ["başlat", "çalıştır", "durdur", "tekrar", "yakınlaş", "uzaklaş", "sığdır", "yavaş", "hızlan", "yardım", "ising", "mıknatıs", "tarama",
          "sıcaklık taraması", "tam sayım", "zincir", "aktarım matrisi", "örgü", "tek sıcaklık", "wolff", "küme", "metropolis", "sıcaklık", "alan",
          "rastgele yürüyüş", "başlangıca dönüş", "difüzyon", "boyut", "adım", "yürüyücü", "yansıtan", "soğuran", "basamak", "tepe", "gauss",
          "kuantum gazı", "fermi", "bose", "klasik", "tuzak", "yoğuşma", "kara cisim", "atom", "kelvin",
          "ısı sığası", "debye", "einstein", "uyarlama", "schottky", "iki düzey", "bakır", "alüminyum", "kurşun",
          "ideal gaz", "sert diskler", "alan kesri", "çarpışma", "çevrim", "carnot", "otto", "diesel", "stirling", "hacim oranı", "sıcak", "soğuk",
          "tek atomlu", "iki atomlu",
          "resim kaydet", "veri kaydet", "animasyon kaydet", "sıfır", "bir", "iki", "üç", "dört", "beş", "altı", "yedi", "sekiz", "dokuz", "on",
          "yirmi", "otuz", "kırk", "elli", "altmış", "yetmiş", "seksen", "doksan", "yüz", "bin", "buçuk", "nokta", "virgül"]
    en = ["start", "run", "stop", "replay", "zoom in", "zoom out", "fit", "slower", "faster", "help", "ising", "magnet", "scan", "temperature scan",
          "every state", "chain", "transfer matrix", "lattice", "one temperature", "wolff", "cluster", "metropolis", "temperature", "field",
          "random walk", "return", "diffusion", "dimension", "steps", "walkers", "reflecting", "absorbing", "step start", "peak", "gaussian",
          "quantum gas", "fermi", "bose", "classical", "trap", "condensate", "black body", "atoms", "kelvin",
          "heat capacity", "debye", "einstein", "fit", "schottky", "two levels", "copper", "aluminium", "lead",
          "ideal gas", "hard disks", "area fraction", "collisions", "cycle", "carnot", "otto", "diesel", "stirling", "volume ratio", "hot", "cold",
          "monatomic", "diatomic",
          "save picture", "save data", "save animation", "zero", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine", "ten",
          "twenty", "thirty", "forty", "fifty", "sixty", "seventy", "eighty", "ninety", "hundred", "thousand", "point"]
    return tr if lang == "tr" else en
