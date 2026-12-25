"""Guided experiments of the Statistical Physics and Thermodynamics Laboratory (see lab_common.guided). The numbers in the
texts are checked against the program by check() in tests/test_guided.py."""
from __future__ import annotations

from dataclasses import replace

from lab_common.guided import Guided
from stat_lab.guided_levels import DEEPER, RESEARCH


def _order():
    from stat_lab import ising as I
    cold = I.run(48, 2.0, 1000, seed=1)[0].results()
    hot = I.run(48, 2.6, 1000, seed=1)[0].results()
    return [("T_c = 2/ln(1+sqrt 2)", I.TC, 2.269, 0.001),
            ("<|m|> at T = 2, L = 48, Monte Carlo; Yang gives 0.9113", cold["m"][0], 0.9113, 0.01),
            ("Yang's spontaneous magnetisation at T = 2", float(I.yang_magnetisation(2.0)), 0.9113, 0.001),
            ("<e> at T = 2, Monte Carlo; Onsager gives -1.7456", cold["e"][0], -1.7456, 0.005),
            ("<|m|> at T = 2.6, L = 48 (small, not zero: finite lattice)", hot["m"][0], 0.10, 0.5)]


def _exact():
    from stat_lab import ising as I
    ex = I.enumerate_lattice(4, [2.27])[0]
    r = I.run(4, 2.27, 20000, seed=1)[0].results()
    return [("<e> of the 4x4 lattice at T = 2.27, every state counted", ex[0], -1.5650, 0.001),
            ("<|m|> of the 4x4 lattice at T = 2.27, every state counted", ex[1], 0.8436, 0.001),
            ("<e> of the 4x4 lattice, Monte Carlo (20 000 sweeps)", r["e"][0], -1.5650, 0.01),
            ("<|m|> of the 4x4 lattice, Monte Carlo", r["m"][0], 0.8436, 0.01),
            ("<|m|> of the infinite lattice at 2.27 (above T_c: 0)", float(I.yang_magnetisation(2.27)), 0.0, 0)]


_GUIDED = (
    Guided("order", "ising", "lattice", {"L": "48", "T": "2", "H": "0", "algo": "metropolis", "sweeps": "1000"},
           ("Faz geçişi: mıknatıslanma nerede kaybolur?", "Phase transition: where does the magnetisation go?"),
           ("Kare örgüde Ising modelinin kendiliğinden mıknatıslanmasını ve onun kritik sıcaklıkta kayboluşunu görmek.",
            "See the spontaneous magnetisation of the Ising model on a square lattice and how it goes away at the critical temperature."),
           ("Ising modeli: tek sıcaklıkta örgü; L = 48, T = 2, H = 0, Metropolis, 1000 tarama, tohum 1.",
            "Ising model: lattice at one temperature; L = 48, T = 2, H = 0, Metropolis, 1000 sweeps, seed 1."),
           ("Örgü neredeyse tek renk, içinde küçük adacıklar. ⟨|m|⟩ ≈ 0,912; Yang'ın sonsuz örgü değeri 0,9113. ⟨e⟩ ≈ −1,746, Onsager −1,7456.",
            "The lattice is nearly one colour with small islands. ⟨|m|⟩ ≈ 0.912; Yang's value for the infinite lattice is 0.9113. ⟨e⟩ ≈ −1.746, "
            "Onsager −1.7456."),
           ("Sıcaklığı 2,6 yapıp başlatın, sonra 2,27 yapın. ⟨|m|⟩, resim ve ısı sığası c nasıl değişir?",
            "Set the temperature to 2.6 and start, then set it to 2.27. How do ⟨|m|⟩, the picture and the heat capacity c change?"),
           ("2,6'da ⟨|m|⟩ ≈ 0,1'e düşer, iki renk karışık küçük bölgeler yapar; sonsuz örgüde T_c = 2,269'un üstünde m = 0'dır, 48×48 örgüde "
            "kalan küçük değer sonlu boyuttan gelir. 2,27'de her boyda bölge vardır, seri çok dalgalanır ve c en büyük değerine yakındır: "
            "ilinti uzunluğu örgüyü aşar.",
            "At 2.6 ⟨|m|⟩ falls to about 0.1 and the two colours form small mixed regions; on the infinite lattice m = 0 above T_c = 2.269, the "
            "small value left on the 48×48 lattice comes from its finite size. At 2.27 there are regions of every size, the series fluctuates "
            "strongly and c is near its largest value: the correlation length exceeds the lattice."),
           ("En yakın komşular ve ±1 spinler; gerçek mıknatısta spin her yöne dönebilir, örgü kusurludur ve manyetik dipol etkileşmesi vardır.",
            "Nearest neighbours and ±1 spins; in a real magnet a spin can point anywhere, the lattice has defects and there is the magnetic "
            "dipole interaction."),
           seed=1, check=_order),
    Guided("exact4", "ising", "exact", {"T": "2.27", "sweeps": "20000"},
           ("Monte Carlo doğru mu? 4×4 örgüde tam sayım", "Is the Monte Carlo right? Every state of the 4×4 lattice"),
           ("Monte Carlo ortalamalarını, bütün durumları sayılan küçük bir örgünün kesin değerleriyle hatası içinde karşılaştırmak.",
            "Compare Monte Carlo averages, within their errors, with the exact values of a small lattice whose states are all counted."),
           ("Ising modeli: 4×4 örgü: tam sayım; T = 2.27, 20000 tarama, tohum 1.", "Ising model: 4×4 lattice: every state; T = 2.27, 20000 sweeps, seed 1."),
           ("Tam sayım ⟨e⟩ = −1,5650 ve ⟨|m|⟩ = 0,8436 verir; Monte Carlo bunları birkaç binde bir içinde, birkaç σ içinde bulur.",
            "Counting every state gives ⟨e⟩ = −1.5650 and ⟨|m|⟩ = 0.8436; the Monte Carlo finds them within a few parts in a thousand, within a "
            "few σ."),
           ("Tarama sayısını 2000'e indirin. Hata çubukları ne olur? Sonsuz örgüde 2,27'de m = 0 iken 4×4 örgü neden 0,84 verir?",
            "Lower the number of sweeps to 2000. What happens to the error bars? Why does the 4×4 lattice give 0.84 when the infinite lattice "
            "has m = 0 at 2.27?"),
           ("Hatalar yaklaşık √10 ≈ 3 kat büyür (hata 1/√N ile gider). 4×4 örgüde ilinti uzunluğu örgüden büyüktür; bütün örgü birlikte döner ve "
            "|m| büyük kalır. Sonlu örgüde gerçek bir faz geçişi yoktur, eğriler yumuşaktır.",
            "The errors grow by about √10 ≈ 3 (the error goes as 1/√N). On the 4×4 lattice the correlation length is larger than the lattice; "
            "the whole lattice turns together and |m| stays large. A finite lattice has no real phase transition; its curves are smooth."),
           ("Kesin değerler yalnız bu küçük örgü içindir; sonsuz örgünün davranışı (T_c'de sıçrama, ıraksayan c) ancak büyük L'de görülür.",
            "The exact values hold only for this small lattice; the behaviour of the infinite lattice (the jump at T_c, a diverging c) shows only "
            "at large L."),
           seed=1, check=_exact),
)

PREDICT = {
    "order": ("Sıcaklık 2'den 2,6'ya çıkınca mıknatıslanma ne olur: biraz mı azalır, birden mi düşer? Örgünün resmi nasıl değişir?",
              "When the temperature goes from 2 to 2.6, what happens to the magnetisation: does it drop a little, or suddenly? How does the "
              "picture of the lattice change?"),
    "exact4": ("Monte Carlo sonucu tam sayımdan ne kadar uzak olur? Tarama sayısını 10 kat azaltınca hata kaç kat büyür?",
               "How far will the Monte Carlo result be from the exact count? When the number of sweeps is ten times smaller, by how much does "
               "the error grow?"),
}


def _pick(rng, values):
    return values[int(rng.integers(len(values)))]


def _v_order(rng):
    return {"T": _pick(rng, ("1.8", "1.9", "2", "2.1", "2.15"))}


def _a_order(f):
    from stat_lab import ising as I
    T = float(f["T"])
    return [(("Yang mıknatıslanması, bu T", "Yang's magnetisation at this T"), float(I.yang_magnetisation(T)), ""),
            (("Onsager enerjisi/spin, bu T", "Onsager energy per spin at this T"), float(I.onsager_energy(T)), ""),
            (("Onsager ısı sığası/spin, bu T", "Onsager heat capacity per spin at this T"), float(I.onsager_heat(T)), ""),
            (("T_c", "T_c"), I.TC, "J/k_B")]


def _v_exact4(rng):
    return {"T": _pick(rng, ("1.5", "2", "2.27", "2.5", "3"))}


def _a_exact4(f):
    from stat_lab import ising as I
    e, m, c, _x = I.enumerate_lattice(4, [float(f["T"])])[0]
    return [(("⟨e⟩, tam sayım", "⟨e⟩, every state"), float(e), ""), (("⟨|m|⟩, tam sayım", "⟨|m|⟩, every state"), float(m), ""),
            (("c, tam sayım", "c, every state"), float(c), "")]


VARIANT = {"order": _v_order, "exact4": _v_exact4}
ANSWERS = {"order": _a_order, "exact4": _a_exact4}

GUIDED = tuple(replace(g, predict=PREDICT[g.key], variant=VARIANT.get(g.key), answers=ANSWERS.get(g.key), deeper=DEEPER[g.key], research=RESEARCH[g.key])
               for g in _GUIDED)
