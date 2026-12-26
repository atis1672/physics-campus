"""Guided experiments of the Solid State Physics Laboratory (see lab_common.guided). The numbers in the texts are checked
against the program by check() in tests/test_guided.py."""
from __future__ import annotations

import math
from dataclasses import replace

from lab_common.guided import Guided
from solid_lab.guided_levels import DEEPER, RESEARCH


def _mono():
    import numpy as np

    from solid_lab import phonon as P
    ks = np.linspace(0, math.pi / 0.5, 101)
    top = float(P.dispersion(ks, 0.5, 10.0, [40.0]).max()) / (2 * math.pi)
    top2 = float(P.dispersion(ks, 0.5, 10.0, [80.0]).max()) / (2 * math.pi)
    return [("highest frequency, K = 10 N/m, M = 40 u, dynamical matrix", top, 3.9057, 1e-4),
            ("speed of sound a sqrt(K/M), a = 0.5 nm", P.sound_speed(0.5, 10.0, 40.0), 6135.0, 1e-4),
            ("highest frequency for M = 80 u", top2, 2.7617, 1e-4),
            ("speed of sound for M = 80 u", P.sound_speed(0.5, 10.0, 80.0), 4338.1, 1e-4)]


def _diatomic():
    import numpy as np

    from solid_lab import phonon as P
    a = 0.564
    d = P.dispersion([math.pi / a, 0.0], a, 15.0, [22.99, 35.45]) / (2 * math.pi)
    eq = P.dispersion([math.pi / a], a, 15.0, [30.0, 30.0]) / (2 * math.pi)
    return [("top of the acoustic branch at the zone edge", float(d[0, 0]), 3.5929, 1e-4),
            ("bottom of the optical branch at the zone edge", float(d[0, 1]), 4.4616, 1e-4),
            ("optical branch at k = 0", float(d[1, 1]), 5.7284, 1e-4),
            ("equal masses 30 u: no gap at the zone edge (to 1e-9 THz)", round(float(eq[0, 1] - eq[0, 0]), 9), 0.0, 0),
            ("equal masses: both branches meet at 3.9057 THz", float(np.mean(eq[0])), 3.9057, 1e-4)]


def _kp():
    from solid_lab import bands as B
    e = B.kp_edges(1.0, 0.2, 2.0)
    h = B.kp_edges(1.0, 0.2, 1.0)
    return [("bottom of the first band, V0 = 2 eV", e[0][0], 0.2427, 1e-3),
            ("first gap, V0 = 2 eV", e[1][0] - e[0][1], 0.5778, 1e-3),
            ("second gap, V0 = 2 eV", e[2][0] - e[1][1], 0.6412, 1e-3),
            ("nearly free estimate of the first gap, V0 = 2 eV", float(B.nfe_gap(1, 1.0, 0.2, 2.0)), 0.7484, 1e-3),
            ("first gap, V0 = 1 eV", h[1][0] - h[0][1], 0.3296, 1e-3),
            ("nearly free estimate of the first gap, V0 = 1 eV", float(B.nfe_gap(1, 1.0, 0.2, 1.0)), 0.3742, 1e-3)]


def _graphene():
    import numpy as np

    from solid_lab import bands as B
    k, d, ticks, K = B.graphene_path()
    q = 1e-4
    e = B.graphene_bands((K + np.array([q, 0]))[None, :])[0, 1]
    v = e / q * B.K.e * 1e-9 / B.K.hbar
    return [("energy at K (to 1e-9 eV)", round(float(abs(B.graphene_bands(K[None, :])[0, 1])), 9), 0.0, 0),
            ("upper band at Gamma, 3t", float(B.graphene_bands(np.zeros((1, 2)))[0, 1]), 8.4, 1e-9),
            ("Fermi velocity from the slope at K, t = 2.8 eV", float(v), 9.061e5, 1e-3),
            ("hbar v_F, 3 t a_cc / 2", B.fermi_velocity() * B.K.hbar / B.K.e * 1e9, 0.5964, 1e-3),
            ("Fermi velocity for t = 3 eV", B.fermi_velocity(3.0), 9.708e5, 1e-3)]


_GUIDED = (
    Guided("mono", "phonon", "mono", {"K": "10", "M": "40", "a": "0.5"},
           ("Zincirde ses: dağınım bağıntısı", "Sound in a chain: the dispersion relation"),
           ("Tek atomlu zincirin dağınımını çıkarmak, ses hızını ve en yüksek frekansı bulmak.",
            "Get the dispersion of a monatomic chain, find the speed of sound and the highest frequency."),
           ("Fononlar: tek atomlu zincir; K = 10 N/m, M = 40 u, a = 0.5 nm.", "Phonons: monatomic chain; K = 10 N/m, M = 40 u, a = 0.5 nm."),
           ("Küçük k'de ν doğru gibi artar: eğimi ses hızıdır, a√(K/M) = 6135 m/s. Bölge kenarında (k = π/a) eğri düzleşir ve en yüksek "
            "frekans 3,9057 THz'dir; orada grup hızı sıfırdır, dalga durur.",
            "At small k, ν rises along a straight line: its slope is the speed of sound, a√(K/M) = 6135 m/s. At the zone edge (k = π/a) "
            "the curve flattens and the highest frequency is 3.9057 THz; there the group velocity is zero and the wave stands still."),
           ("Kütleyi iki katına, M = 80 u'ya çıkarın. Ses hızı ve en yüksek frekans ne olur?",
            "Double the mass to M = 80 u. What happens to the speed of sound and the highest frequency?"),
           ("İkisi de √2 kat küçülür: ses hızı 4338,1 m/s, en yüksek frekans 2,7617 THz. Ağır atomlu katılarda ses yavaştır ve fonon "
            "frekansları düşüktür; Debye sıcaklıkları da bu yüzden küçüktür (kurşun 105 K, elmas 2230 K).",
            "Both fall by √2: the speed of sound to 4338.1 m/s, the highest frequency to 2.7617 THz. Solids of heavy atoms have slow sound "
            "and low phonon frequencies; their Debye temperatures are small for the same reason (lead 105 K, diamond 2230 K)."),
           ("Tek boyut, yalnız en yakın komşu yayları ve küçük titreşimler; gerçek katıda üç boyut, enine dallar ve uzak komşular vardır, "
            "büyük titreşimlerde yaylar doğrusal değildir.",
            "One dimension, nearest-neighbour springs only, small vibrations; a real solid has three dimensions, transverse branches and "
            "further neighbours, and the springs are not linear for large vibrations."),
           check=_mono),
    Guided("diatomic", "phonon", "diatomic", {"M": "22.99", "M2": "35.45", "K": "15", "a": "0.564"},
           ("İki atomlu zincirde optik dal ve aralık", "The optical branch and the gap of a diatomic chain"),
           ("Kütleleri farklı iki atomlu zincirin iki dalını ve aralarındaki frekans aralığını bulmak.",
            "Find the two branches of a chain with two different masses and the frequency gap between them."),
           ("Fononlar: iki atomlu zincir; M₁ = 22.99 u (Na), M₂ = 35.45 u (Cl), K = 15 N/m, a = 0.564 nm.",
            "Phonons: diatomic chain; M₁ = 22.99 u (Na), M₂ = 35.45 u (Cl), K = 15 N/m, a = 0.564 nm."),
           ("İki dal var. Bölge kenarında akustik dal 3,5929 THz'de biter, optik dal 4,4616 THz'de başlar: arada hiçbir titreşimin olmadığı bir "
            "aralık vardır. Optik dal k = 0'da 5,7284 THz'dedir; orada iki atom birbirine karşı titreşir.",
            "There are two branches. At the zone edge the acoustic branch ends at 3.5929 THz and the optical starts at 4.4616 THz: a gap with "
            "no vibration at all lies between them. The optical branch is at 5.7284 THz at k = 0; there the two atoms swing against each other."),
           ("İki kütleyi de 30 u yapın. Aralık ne olur? Neden?", "Set both masses to 30 u. What happens to the gap? Why?"),
           ("Aralık kapanır: iki dal bölge kenarında 3,9057 THz'de buluşur. Kütleler eşitse hücre gerçekte iki kat küçüktür; iki atomlu "
            "anlatım tek atomlu zincirin dağınımını yarıya katlar. Aralık yalnız kütleler (ya da yaylar) farklı olunca açılır.",
            "The gap closes: the two branches meet at 3.9057 THz at the zone edge. With equal masses the real cell is half as long; the "
            "diatomic picture folds the dispersion of the monatomic chain in half. The gap opens only when the masses (or the springs) differ."),
           ("Tek yay sabiti seçilmiştir; gerçek NaCl'de kuvvetler iyonlar arası uzun erimli Coulomb etkileşmesini de içerir ve optik dal "
            "boyuna ve enine olarak ayrılır (LO–TO yarılması).",
            "One spring constant is chosen; in real NaCl the forces include the long-range Coulomb interaction between the ions, and the "
            "optical branch splits into longitudinal and transverse (the LO–TO splitting)."),
           check=_diatomic),
    Guided("kp", "bands", "kp", {"a": "1", "b": "0.2", "V0": "2", "m": "1"},
           ("Bant aralıkları nereden gelir? Kronig–Penney", "Where do band gaps come from? Kronig–Penney"),
           ("Kare engellerden oluşan periyodik potansiyelde izinli bantları ve aralıkları bulmak, neredeyse serbest elektron kestirimiyle "
            "karşılaştırmak.",
            "Find the allowed bands and the gaps in a periodic potential of square barriers, and compare with the nearly free electron estimate."),
           ("Elektron bantları: Kronig–Penney; a = 1 nm, b = 0.2 nm, V₀ = 2 eV, m = 1 mₑ.",
            "Electron bands: Kronig–Penney; a = 1 nm, b = 0.2 nm, V₀ = 2 eV, m = 1 mₑ."),
           ("İlk bant 0,2427 eV'ta başlar. Aralıklar 0,5778 ve 0,6412 eV'tur; düzlem dalgalar kesin köklerle aynı bantları verir. cos(ka) = f(E) "
            "grafiğinde |f| > 1 olan enerjilerde çözüm yoktur: aralıklar oralardır. Neredeyse serbest kestirim ilk aralık için 0,7484 eV verir.",
            "The first band starts at 0.2427 eV. The gaps are 0.5778 and 0.6412 eV; the plane waves give the same bands as the exact roots. "
            "In the cos(ka) = f(E) graph there is no solution where |f| > 1: those are the gaps. The nearly free estimate gives 0.7484 eV for "
            "the first gap."),
           ("Engeli V₀ = 1 eV'a indirin. İlk aralık ve kestirim ne olur?", "Lower the barrier to V₀ = 1 eV. What happens to the first gap and the estimate?"),
           ("İlk aralık 0,3296 eV'a iner, kestirim 0,3742 eV olur: potansiyel zayıfladıkça kestirim gerçeğe yaklaşır, çünkü 2|V_G| birinci "
            "mertebe bir sonuçtur. Aralık bölge kenarında açılır, orada Bragg yansıması iki duran dalga yaratır.",
            "The first gap falls to 0.3296 eV and the estimate to 0.3742 eV: as the potential gets weaker the estimate comes closer, because "
            "2|V_G| is a first-order result. The gap opens at the zone edge, where Bragg reflection makes two standing waves."),
           ("Tek elektron, bir boyut, kare engeller; gerçek bir kristalde potansiyel yumuşaktır ve elektronlar birbirini iter.",
            "One electron, one dimension, square barriers; in a real crystal the potential is smooth and the electrons repel each other."),
           check=_kp),
    Guided("graphene", "bands", "graphene", {"t": "2.8", "acc": "0.142"},
           ("Grafende Dirac konisi", "The Dirac cone of graphene"),
           ("Grafenin iki bandının K noktasında birleştiğini görmek ve Fermi hızını eğimden ölçmek.",
            "See the two bands of graphene meet at the K point, and measure the Fermi velocity from the slope."),
           ("Elektron bantları: grafen; t = 2.8 eV, a_CC = 0.142 nm.", "Electron bands: graphene; t = 2.8 eV, a_CC = 0.142 nm."),
           ("Bantlar Γ'da ±8,4 eV (±3t), M'de ±2,8 eV, K'da sıfırda birleşir. K çevresinde enerji |q| ile doğrusal artar: ħv_F = 0,5964 eV·nm, "
            "v_F = 9,061·10⁵ m/s, ışık hızının yaklaşık üç yüzde biri. Durum yoğunluğu sıfırın yakınında |E| ile doğrusaldır.",
            "The bands are at ±8.4 eV (±3t) at Γ, ±2.8 eV at M, and meet at zero at K. Around K the energy grows linearly with |q|: "
            "ħv_F = 0.5964 eV·nm, v_F = 9.061·10⁵ m/s, about one three-hundredth of the speed of light. The density of states near zero is "
            "linear in |E|."),
           ("t'yi 3 eV yapın. Fermi hızı ne olur? Ölçülen yaklaşık 10⁶ m/s'ye hangisi daha yakın?",
            "Set t to 3 eV. What happens to the Fermi velocity? Which is closer to the measured value of about 10⁶ m/s?"),
           ("v_F t ile orantılıdır: 9,708·10⁵ m/s olur ve ölçülene daha yakındır. Ölçülen v_F'ye elektronlar arası etkileşme de katkı yapar; "
            "t'nin seçimi bu yüzden kullanılan ölçüme bağlıdır.",
            "v_F is proportional to t: it becomes 9.708·10⁵ m/s and is closer to the measured value. The interaction between the electrons "
            "also adds to the measured v_F; the choice of t therefore depends on which measurement is used."),
           ("Yalnız en yakın komşu atlaması; ikinci komşular elektron–boşluk simetrisini bozar, tek katman ve alt tabaka yok; gerçek örnekte "
            "alt tabaka ve kusurlar K'daki konilere küçük aralıklar açabilir.",
            "Nearest-neighbour hopping only; second neighbours break the electron–hole symmetry, one layer and no substrate; in a real sample "
            "the substrate and defects can open small gaps at the cones."),
           check=_graphene),
)

PREDICT = {
    "mono": ("Kütle iki katına çıkınca zincirde ses hızı ne olur: yarıya mı iner, biraz mı azalır?",
             "When the mass is doubled, what happens to the speed of sound in the chain: does it halve, or drop a little?"),
    "diatomic": ("İki kütle eşit olunca iki dal arasındaki frekans aralığı ne olur?", "When the two masses are equal, what happens to the frequency gap between the two branches?"),
    "kp": ("Engel yüksekliği yarıya inince ilk bant aralığı da yarıya mı iner?", "When the barrier height is halved, does the first band gap halve too?"),
    "graphene": ("Grafende iki bant bir noktada birleşir mi, yoksa aralarında bir aralık mı kalır?", "Do the two bands of graphene meet at a point, or does a gap stay between them?"),
}


def _pick(rng, values):
    return values[int(rng.integers(len(values)))]


def _v_mono(rng):
    return {"M": _pick(rng, ("20", "40", "60", "80", "100"))}


def _a_mono(f):
    from solid_lab import phonon as P
    K, M, a = float(f["K"]), float(f["M"]), float(f["a"])
    return [(("En yüksek frekans", "Highest frequency"), 2 * P.omega_scale(K, M) / (2 * math.pi), "THz"),
            (("Ses hızı", "Speed of sound"), P.sound_speed(a, K, M), "m/s")]


def _v_diatomic(rng):
    return {"M2": _pick(rng, ("30", "35.45", "40", "60", "80"))}


def _a_diatomic(f):
    from solid_lab import phonon as P
    K, m1, m2 = float(f["K"]), float(f["M"]), float(f["M2"])
    g = (lambda x: math.sqrt(x) * 1e-12 / (2 * math.pi))  # noqa: E731
    return [(("Akustik dalın tepesi", "Top of the acoustic branch"), g(2 * K / (max(m1, m2) * P.U)), "THz"),
            (("Optik dalın dibi", "Bottom of the optical branch"), g(2 * K / (min(m1, m2) * P.U)), "THz")]


def _v_kp(rng):
    return {"V0": _pick(rng, ("0.5", "1", "1.5", "2", "3"))}


def _a_kp(f):
    from solid_lab import bands as B
    a, b, v0, m = float(f["a"]), float(f["b"]), float(f["V0"]), float(f.get("m", 1))
    e = B.kp_edges(a, b, v0, m)
    return [(("İlk aralık", "First gap"), e[1][0] - e[0][1], "eV"), (("2|V_G|", "2|V_G|"), float(B.nfe_gap(1, a, b, v0)), "eV")]


def _v_graphene(rng):
    return {"t": _pick(rng, ("2.5", "2.7", "2.8", "3", "3.1"))}


def _a_graphene(f):
    from solid_lab import bands as B
    return [(("Fermi hızı", "Fermi velocity"), B.fermi_velocity(float(f["t"]), float(f["acc"])), "m/s")]


VARIANT = {"mono": _v_mono, "diatomic": _v_diatomic, "kp": _v_kp, "graphene": _v_graphene}
ANSWERS = {"mono": _a_mono, "diatomic": _a_diatomic, "kp": _a_kp, "graphene": _a_graphene}

GUIDED = tuple(replace(g, predict=PREDICT[g.key], variant=VARIANT.get(g.key), answers=ANSWERS.get(g.key), deeper=DEEPER[g.key], research=RESEARCH[g.key])
               for g in _GUIDED)
