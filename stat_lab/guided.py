"""Guided experiments of the Statistical Physics and Thermodynamics Laboratory (see lab_common.guided). The numbers in the
texts are checked against the program by check() in tests/test_guided.py."""
from __future__ import annotations

import math

import numpy as np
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


def _msd():
    from stat_lab import walk as W
    r = W.results(W.walk(2, 2000, 1000, "lattice", seed=1))
    return [("<r^2> after 1000 steps, 2D lattice, 2000 walkers, seed 1", r["msd"][0], 1004.7, 0.001),
            ("its error, the spread of r^2 / sqrt(2000)", r["msd"][1], 22.4, 0.01),
            ("D = <r^2>/(2dn), Monte Carlo", r["D"][0], 0.2512, 0.002),
            ("D = 1/(2d) for d = 2, exact", W.diffusion_constant(2), 0.25, 0),
            ("<x^4>/<x^2>^2 of one coordinate, exact for n = 1000, d = 2", float(W.kurtosis_exact(1000, 2)), 2.999, 0.001)]


def _polya():
    from stat_lab import walk as W
    f = W.returns(3, 20000, 1000, seed=1)
    return [("returned within 1000 steps, 3D lattice, 20000 walkers, seed 1", float((f > 0).mean()), 0.3353, 0.001),
            ("the same, exact (renewal equation)", float(W.returned_by(1000, 3)[0]), 0.3315, 0.001),
            ("Polya's limit in 3D (Watson)", W.POLYA_3D, 0.3405, 0.001),
            ("within 1000 steps, 2D, exact", float(W.returned_by(1000, 2)[0]), 0.678, 0.002),
            ("within 1000 steps, 1D, exact", float(W.returned_by(1000, 1)[0]), 0.975, 0.002),
            ("within 100000 steps, 2D, exact", float(W.returned_by(100000, 2)[0]), 0.780, 0.002)]


def _fermi():
    from stat_lab import qstat as Q
    g = Q.gas("fd", 0.1)
    hot = Q.gas("fd", 3.0)
    return [("mu/E_F of the ideal Fermi gas at T = 0.1 T_F", g["mu"], 0.99164, 1e-5),
            ("Sommerfeld: 1 - pi^2/12 t^2 - pi^4/80 t^4", float(Q.sommerfeld_mu(0.1)), 0.99165, 1e-5),
            ("C/Nk at T = 0.1 T_F", g["c"], 0.4772, 0.001),
            ("Sommerfeld's first term pi^2/2 t", float(Q.sommerfeld_c(0.1)), 0.4935, 0.001),
            ("P/nkT at T = 0.1 T_F (Fermi pressure)", g["p"], 4.162, 0.001),
            ("C/Nk at T = 3 T_F, near the classical 3/2", hot["c"], 1.481, 0.001)]


def _bec():
    from stat_lab import qstat as Q
    c, g = Q.trap_canonical(1000, 0.5), Q.trap_grand(1000, 0.5)
    return [("kT_c/hbar omega for N = 1000", Q.trap_tc(1000), 9.405, 0.001),
            ("N0/N, canonical (exact), N = 1000, T = 0.5 T_c", c["n0"], 0.8139, 0.001),
            ("N0/N, grand canonical", g["n0"], 0.8142, 0.001),
            ("N0/N, limit 1 - t^3", float(Q.trap_limit(0.5)), 0.875, 0),
            ("N0/N with the finite-N term 2.18 t^2 N^(-1/3)", float(Q.trap_limit(0.5, 1000)), 0.8204, 0.001),
            ("C/Nk at T_c in the limit, 12 zeta(4)/zeta(3)", float(Q.trap_limit_c(1.0)), 10.80, 0.001)]


def _planck():
    from stat_lab import qstat as Q
    return [("peak wavelength at 5772 K (nm)", Q.peak_lambda(5772) * 1e9, 502.04, 1e-4),
            ("peak wavelength at 3000 K (nm)", Q.peak_lambda(3000) * 1e9, 965.92, 1e-4),
            ("peak frequency at 5772 K (THz)", Q.peak_nu(5772) / 1e12, 339.33, 1e-4),
            ("total exitance at 5772 K, numerical (MW/m^2)", Q.exitance_numeric(5772) / 1e6, 62.94, 1e-3),
            ("sigma T^4 at 5772 K (MW/m^2)", Q.SIGMA * 5772 ** 4 / 1e6, 62.94, 1e-3)]


def _debye():
    from stat_lab import heat as H
    return [("Debye C of copper at 20 K (J/(mol K)), theta = 343 K", float(H.total(20, 343, 0)), 0.38529, 1e-4),
            ("the T^3 law (12 pi^4/5) R (T/theta)^3 at 20 K", H.DEBYE_LOW * H.R * (20 / 343) ** 3, 0.38535, 1e-4),
            ("electronic gamma T at 20 K, gamma = 0.695 mJ/(mol K^2)", 0.695e-3 * 20, 0.0139, 1e-9),
            ("Debye C at 300 K as a fraction of 3R", float(H.total(300, 343, 0)) / (3 * H.R), 0.9376, 1e-4),
            ("temperature where gamma T = beta T^3 (K)", (0.695e-3 / (H.DEBYE_LOW * H.R / 343 ** 3)) ** 0.5, 3.80, 2e-3),
            ("Einstein C at 20 K, theta_E = sqrt(3/5) 343 K (far below Debye)", float(H.total(20, H.einstein_match(343), 0, model="einstein")), 0.00749, 2e-3)]


def _cfit():
    from stat_lab import heat as H
    T, C, s = H.example_data()
    lo = H.low_fit(T, C, s, tmax=12)
    full = H.debye_fit(T, C, s, theta0=lo["theta"])
    wide = H.low_fit(T, C, s, tmax=40)
    return [("low-T fit to 12 K: gamma (mJ/(mol K^2)), example data, seed 1", lo["gamma"], 0.698, 0.002),
            ("low-T fit to 12 K: theta_D (K)", lo["theta"], 342.9, 0.001),
            ("its error (K)", lo["theta_err"], 0.60, 0.02),
            ("whole Debye curve: theta_D (K)", full["theta"], 343.2, 0.001),
            ("low-T fit to 40 K: chi^2/dof (the T^5 term shows)", wide["chi2"], 1.88, 0.01),
            ("low-T fit to 40 K: gamma", wide["gamma"], 0.707, 0.002)]


def _schottky():
    from stat_lab import heat as H
    tp, cp = H.schottky_peak(10)
    tp2, cp2 = H.schottky_peak(10, 1, 2)
    return [("Schottky peak, gap 10 K, g0 = g1 = 1: temperature (K)", tp, 4.168, 1e-3),
            ("its height C/Nk", cp, 0.4392, 1e-3),
            ("C/Nk at 4 K", float(H.schottky(4, 10)), 0.4381, 1e-3),
            ("fraction in the upper level at 4 K", float(H.schottky_energy(4, 10)) / 10, 0.0759, 1e-3),
            ("entropy when hot, ln 2", math.log(2), 0.6931, 1e-4),
            ("peak with g1 = 2: temperature (K) and height", tp2, 3.767, 1e-3),
            ("height with g1 = 2", cp2, 0.7618, 1e-3)]


def _eos():
    from stat_lab import ideal as I
    r = I.disks(200, 0.2, per_disk=100, start="equal", seed=1)
    half = r["speeds"][len(r["speeds"]) // 2:].ravel()
    return [("hard disks, area fraction 0.2: Henderson Z", float(I.z_henderson(0.2)), 1.5703, 1e-4),
            ("virial series to eta^3", float(I.z_virial(0.2)), 1.5592, 1e-4),
            ("molecular dynamics, 200 disks, seed 1: Z from the collisions (statistical)", r["z_vir"][0], 1.5703, 0.03),
            ("Z from the walls (statistical)", r["z_wall"][0], 1.5703, 0.06),
            ("<v^4>/<v^2>^2 over the second half (2D Maxwell: 2)", float(np.mean(half ** 4) / np.mean(half ** 2) ** 2), 2.0, 0.08),
            ("collisions per disk and unit time against Enskog", r["nu"] / r["nu_enskog"], 1.0, 0.08),
            ("Henderson Z at area fraction 0.4", float(I.z_henderson(0.4)), 2.8333, 1e-4)]


def _otto():
    from stat_lab import ideal as I
    o = I.cycle("otto", "di", 300, 1500, 8)
    return [("Otto, diatomic, ratio 8: efficiency from the integrals", o["eff"], 0.564725, 1e-5),
            ("formula 1 - r^(1-gamma)", float(I.otto_efficiency(8, 1.4)), 0.564725, 1e-5),
            ("temperature after compression (K)", o["states"][1][2], 689.2, 1e-3),
            ("net work (J)", o["W"], 9517, 1e-3),
            ("ratio 10: efficiency", float(I.otto_efficiency(10, 1.4)), 0.601893, 1e-5),
            ("monatomic, ratio 8: efficiency", float(I.otto_efficiency(8, 5 / 3)), 0.75, 1e-6),
            ("Carnot limit 300-1500 K", o["carnot"], 0.8, 1e-9)]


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
           ("Ising modeli: 4×4 örgü: tam sayım; T = 2,27; 20000 tarama, tohum 1.", "Ising model: 4×4 lattice: every state; T = 2.27, 20000 sweeps, seed 1."),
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
           ("Kesin değerler yalnız bu küçük örgü içindir; sonsuz örgünün davranışı (mıknatıslanmanın T_c'de sürekli olarak sıfıra inmesi, ıraksayan c) ancak büyük L'de görülür.",
            "The exact values hold only for this small lattice; the behaviour of the infinite lattice (the magnetisation falling continuously to zero at T_c, a diverging c) shows only "
            "at large L."),
           seed=1, check=_exact),
    Guided("msd", "walk", "walk", {"dim": "2", "step": "lattice", "steps": "1000", "walkers": "2000"},
           ("Difüzyon nereden gelir? Yürüyücülerin yayılması", "Where does diffusion come from? How walkers spread"),
           ("Bağımsız rastgele adımlardan ⟨r²⟩ = 2dDt yasasını ve dağılımın Gauss biçimini Monte Carlo ile bulmak.",
            "Find the law ⟨r²⟩ = 2dDt and the Gaussian shape of the spread from independent random steps, by Monte Carlo."),
           ("Rastgele yürüyüş ve difüzyon: yürüyücüler; d = 2, örgüde birim adım, n = 1000, 2000 yürüyücü, tohum 1.",
            "Random walk and diffusion: walkers; d = 2, unit step on a lattice, n = 1000, 2000 walkers, seed 1."),
           ("⟨r²⟩ zamanla doğru gibi büyür; 1000 adımda ⟨r²⟩ ≈ 1005 ± 22, kesin değer n = 1000. D ≈ 0,251 ± 0,006, kesin 1/(2d) = 0,25. x'in "
            "dağılımı Gauss eğrisine oturur.",
            "⟨r²⟩ grows like a straight line in time; after 1000 steps ⟨r²⟩ ≈ 1005 ± 22, the exact value is n = 1000. D ≈ 0.251 ± 0.006, exact "
            "1/(2d) = 0.25. The distribution of x sits on the Gaussian curve."),
           ("Adım sayısını 4000 yapın. ⟨r²⟩, dağılımın genişliği ve D nasıl değişir? Sonra boyutu 3 yapın: D ne olur?",
            "Set the number of steps to 4000. How do ⟨r²⟩, the width of the distribution and D change? Then set the dimension to 3: what "
            "happens to D?"),
           ("⟨r²⟩ dört katına çıkar, genişlik yalnız iki katına (√n ile büyür): yürüyücü uzaklaşır ama yavaşlayarak. D değişmez; D bir "
            "malzeme sabiti gibi yürüyüşün özelliğidir. 3B'de adımlar üç eksene bölünür: ⟨r²⟩ yine n'dir, D = 1/6 olur.",
            "⟨r²⟩ grows four times, the width only twice (it grows as √n): the walker gets further away, but ever more slowly. D does not "
            "change; like a material constant it belongs to the walk. In 3D the steps are shared by three axes: ⟨r²⟩ is still n and D = 1/6."),
           ("Adımlar bağımsız ve eşit uzunlukta; gerçek bir parçacığın adımları kısa sürede ilintilidir ve yoğun ortamda parçacıklar "
            "birbirini iter. Uzun zamanda ⟨r²⟩ ∝ t yine geçerlidir.",
            "The steps are independent and of equal length; a real particle's steps are correlated over short times, and in a dense medium "
            "particles push each other. At long times ⟨r²⟩ ∝ t still holds."),
           seed=1, check=_msd),
    Guided("polya", "walk", "return", {"dim": "3", "steps": "1000", "walkers": "20000"},
           ("Sarhoş eve döner mi? Pólya'nın teoremi", "Does the drunkard get home? Pólya's theorem"),
           ("Bir yürüyücünün başlangıca dönme olasılığının boyuta nasıl bağlı olduğunu Monte Carlo ve kesin sonuçla görmek.",
            "See how the probability that a walker comes back to its start depends on the dimension, with Monte Carlo and the exact result."),
           ("Rastgele yürüyüş ve difüzyon: başlangıca dönüş; d = 3, n = 1000, 20000 yürüyücü, tohum 1.",
            "Random walk and diffusion: return to the origin; d = 3, n = 1000, 20000 walkers, seed 1."),
           ("1000 adım içinde yürüyücülerin 0,3353 ± 0,0033'ü döner; kesin değer 0,3315. Eğri hızla düzleşir: sonsuz adımda bile "
            "yalnız 0,3405 (Pólya, Watson).",
            "Within 1000 steps 0.3353 ± 0.0033 of the walkers come back; the exact value is 0.3315. The curve levels off quickly: even after "
            "infinitely many steps only 0.3405 (Pólya, Watson)."),
           ("Boyutu 2, sonra 1 yapıp başlatın. 1000 adımda kaç yürüyücü döner? Sağdaki grafikte 2B eğrisi 100 000 adımda nerededir?",
            "Set the dimension to 2, then 1, and start. How many walkers come back within 1000 steps? Where is the 2D curve at 100 000 "
            "steps in the right-hand graph?"),
           ("1B'de 0,975, 2B'de 0,678. 2B'de dönüş kesindir ama çok yavaş gelir: 100 000 adımda bile ancak 0,78 (1 − F ∝ 1/ln n). 3B'de "
            "yürüyücünün gidebileceği yer o kadar çoktur ki üçte ikisi hiç dönmez.",
            "0.975 in 1D, 0.678 in 2D. In 2D the return is certain but comes very slowly: even at 100 000 steps only 0.78 (1 − F ∝ 1/ln n). "
            "In 3D there are so many places to go that two walkers in three never come back."),
           ("Sonsuz, kusursuz basit kübik örgü ve eşit olasılıklı en yakın komşu adımları; gerçek örgüde kusurlar ve sınırlar vardır.",
            "An infinite, perfect simple cubic lattice and equally likely nearest-neighbour steps; a real lattice has defects and edges."),
           seed=1, check=_polya),
    Guided("fermi", "qstat", "gas", {"qs": "fd", "T": "0.1"},
           ("Metaldeki elektronlar neden ısınmaz? Fermi gazı", "Why do the electrons in a metal not warm up? The Fermi gas"),
           ("İdeal Fermi gazında kimyasal potansiyeli, enerjiyi ve ısı sığasını kesin integrallerle hesaplayıp Sommerfeld açılımıyla "
            "karşılaştırmak.",
            "Work out the chemical potential, energy and heat capacity of the ideal Fermi gas with exact integrals and compare them with the "
            "Sommerfeld expansion."),
           ("Kuantum dağılımları: ideal kuantum gazı; Fermi–Dirac, T = 0,1 T_F.", "Quantum distributions: ideal quantum gas; Fermi–Dirac, T = 0.1 T_F."),
           ("Düzeyler μ'nün altında dolu, üstünde boş; doluluk eğrisi yalnız ε ≈ μ civarında kT genişliğinde yumuşar. μ = 0,99164 kT_F, "
            "Sommerfeld 0,99165. C/Nk = 0,477: klasik 3/2'nin üçte biri bile değil; Sommerfeld'in ilk terimi π²T/(2T_F) = 0,4935. Basınç P/nkT "
            "= 4,16: sıfır sıcaklıkta bile kalan Fermi basıncı.",
            "The levels below μ are full and those above empty; the occupation softens only within kT around ε ≈ μ. μ = 0.99164 kT_F, "
            "Sommerfeld 0.99165. C/Nk = 0.477: not even a third of the classical 3/2; Sommerfeld's first term π²T/(2T_F) = 0.4935. The "
            "pressure P/nkT = 4.16: the Fermi pressure, left even at zero temperature."),
           ("Sıcaklığı 1, sonra 3 yapın. Doluluk eğrisi, μ ve C ne olur? Bir metalde T_F ≈ 50 000 K ise oda sıcaklığı kaç T_F'dir?",
            "Set the temperature to 1, then 3. What happens to the occupation curve, μ and C? If T_F ≈ 50 000 K in a metal, what is room "
            "temperature in units of T_F?"),
           ("T = T_F'de μ neredeyse sıfıra iner, 3 T_F'de −5,6 kT_F olur ve üç istatistik birbirine yaklaşır: C/Nk = 1,48, klasik değere yakın. "
            "Oda sıcaklığı 300/50 000 = 0,006 T_F'dir: yalnız μ'ye kT kadar yakın elektronlar ısınır, bu yüzden metallerin elektronik ısı "
            "sığası küçüktür ve T ile doğru orantılıdır.",
            "At T = T_F μ falls nearly to zero, at 3 T_F it is −5.6 kT_F and the three statistics come close: C/Nk = 1.48, near the classical "
            "value. Room temperature is 300/50 000 = 0.006 T_F: only electrons within kT of μ warm up, which is why the electronic heat "
            "capacity of metals is small and proportional to T."),
           ("Elektronlar etkileşmez ve kutu içinde serbesttir; gerçek metalde örgünün periyodik potansiyeli ve elektron–elektron etkileşmesi "
            "etkin kütleyi ve durum yoğunluğunu değiştirir.",
            "The electrons do not interact and are free in a box; in a real metal the periodic potential of the lattice and the "
            "electron–electron interaction change the effective mass and the density of states."),
           check=_fermi),
    Guided("bec", "qstat", "trap", {"N": "1000", "T": "0.5"},
           ("Bose–Einstein yoğuşması: bin atom ne kadar sonsuzdur?", "Bose–Einstein condensation: how infinite are a thousand atoms?"),
           ("Harmonik tuzakta N bozonun yoğuşan oranını kesin kanonik hesapla, büyük kanonik toplamla ve termodinamik limitle karşılaştırmak.",
            "Compare the condensed fraction of N bosons in a harmonic trap from the exact canonical calculation, the grand canonical sum and "
            "the thermodynamic limit."),
           ("Kuantum dağılımları: tuzakta Bose yoğuşması; N = 1000, T = 0,5 T_c.", "Quantum distributions: Bose condensation in a trap; N = 1000, T = 0.5 T_c."),
           ("Bulutun ortasında dar bir tepe: yoğuşma. kT_c = 9,405 ħω. N₀/N kanonik 0,8139, büyük kanonik 0,8142, limit 1 − t³ = 0,875; "
            "sonlu N terimi 2,18 t² N^(−1/3) ile 0,820. Yoğuşma limitten erken biter ve geçiş yumuşaktır.",
            "A narrow peak in the middle of the cloud: the condensate. kT_c = 9.405 ħω. N₀/N canonical 0.8139, grand canonical 0.8142, limit "
            "1 − t³ = 0.875; with the finite-N term 2.18 t² N^(−1/3) 0.820. The condensate ends earlier than in the limit and the transition "
            "is smooth."),
           ("Atom sayısını 100'e indirin, sonra 4000'e çıkarın. Kanonik eğri limite nasıl yaklaşır? T = 0,9'da kanonik ve büyük kanonik değerler "
            "neden ayrılır?",
            "Lower the number of atoms to 100, then raise it to 4000. How does the canonical curve approach the limit? Why do the canonical "
            "and grand canonical values part at T = 0.9?"),
           ("N = 100'de N₀/N = 0,742 (limitten 0,13 aşağıda); fark N^(−1/3) ile küçülür. T_c yakınında büyük kanonik toplam en alt düzeyde "
            "atom sayısının çok dalgalanmasına izin verir; sabit N'li gerçek tuzakta bu dalgalanma yoktur, kanonik hesap doğru olandır "
            "(N = 1000, T = 0,9: 0,080 ve 0,093).",
            "At N = 100 N₀/N = 0.742 (0.13 below the limit); the difference shrinks as N^(−1/3). Near T_c the grand canonical sum lets the number "
            "of atoms in the lowest level fluctuate strongly; a real trap with fixed N has no such fluctuation and the canonical result is the "
            "right one (N = 1000, T = 0.9: 0.080 and 0.093)."),
           ("Atomlar etkileşmez ve tuzak izotropiktir; gerçek yoğuşmada atomlar arası etkileşme T_c'yi birkaç yüzde kaydırır ve yoğuşmanın "
            "biçimini değiştirir; tuzaklar çoğu zaman eşyönsüzdür.",
            "The atoms do not interact and the trap is isotropic; in a real condensate the interaction between atoms shifts T_c by a few "
            "per cent and changes the shape of the condensate; traps are often anisotropic."),
           check=_bec),
    Guided("planck", "qstat", "blackbody", {"TK": "5772"},
           ("Güneş neden beyaz? Planck yasası", "Why is the Sun white? Planck's law"),
           ("Kara cisim tayfının tepesini (Wien) ve toplam ışınımı (Stefan–Boltzmann) Planck yasasından hesaplamak.",
            "Work out the peak of the black-body spectrum (Wien) and the total exitance (Stefan–Boltzmann) from Planck's law."),
           ("Kuantum dağılımları: kara cisim ışıması; T = 5772 K (Güneş'in yüzeyi).", "Quantum distributions: black-body radiation; T = 5772 K (the Sun's surface)."),
           ("Tepe 502,04 nm'de, görünür bölgenin ortasında; ama tayf bütün görünür bölgeyi kaplar ve renk neredeyse beyazdır. Frekans tayfının "
            "tepesi 339,3 THz'de (c/ν = 883 nm): tepenin yeri çizdiğiniz değişkene bağlıdır. Toplam ışınım 62,94 MW/m², σT⁴ ile aynı.",
            "The peak is at 502.04 nm, in the middle of the visible range; but the spectrum covers the whole visible range and the colour is "
            "nearly white. The frequency spectrum peaks at 339.3 THz (c/ν = 883 nm): where the peak lies depends on the variable you plot. "
            "The total exitance is 62.94 MW/m², the same as σT⁴."),
           ("Sıcaklığı 3000 K'e indirin (akkor lamba). Tepe ve renk ne olur? Toplam ışınım kaç kat azalır?",
            "Lower the temperature to 3000 K (an incandescent lamp). What happens to the peak and the colour? By how much does the total "
            "exitance fall?"),
           ("Tepe 965,9 nm'ye, kızılötesine kayar; görünür bölgede kırmızı ağır basar ve renk turuncuya döner: lambanın ışığının çoğu ısıdır. "
            "Toplam ışınım (5772/3000)⁴ ≈ 13,7 kat azalır.",
            "The peak moves to 965.9 nm, into the infrared; red dominates the visible range and the colour turns orange: most of the lamp's "
            "light is heat. The total exitance falls by (5772/3000)⁴ ≈ 13.7."),
           ("İdeal kara cisim; Güneş'in tayfında soğurma çizgileri vardır ve yüzey tek sıcaklıkta değildir; atmosfer de tayfı değiştirir. "
            "Rengin resmi ekranın renk aralığıyla sınırlıdır.",
            "An ideal black body; the Sun's spectrum has absorption lines and its surface is not at one temperature; the atmosphere changes "
            "the spectrum too. The colour picture is limited by the colour range of the screen."),
           check=_planck),
    Guided("debye", "heat", "solid", {"mat": "Cu", "theta": "343", "gamma": "0.695", "T": "20"},
           ("Soğukta katılar neden ısı tutmaz? Debye'nin T³ yasası", "Why do solids hold so little heat when cold? Debye's T³ law"),
           ("Bakırın ısı sığasını Debye ve Einstein modelleriyle hesaplamak, düşük sıcaklıkta T³ yasasını ve elektronların payını görmek.",
            "Work out the heat capacity of copper with the Debye and Einstein models and see the T³ law and the share of the electrons at low "
            "temperature."),
           ("Isı sığası: katı; bakır, θ_D = 343 K, γ = 0,695 mJ mol⁻¹ K⁻², T = 20 K.", "Heat capacity: solid; copper, θ_D = 343 K, γ = 0.695 mJ mol⁻¹ K⁻², T = 20 K."),
           ("20 K'de C = 0,3853 J mol⁻¹ K⁻¹, 3R'nin yalnız %1,5'i; T³ yasası 0,3853 ile aynısını verir. Elektronlar 0,0139 katar. Einstein "
            "modeli 0,0075 verir: 50 kat küçük, çünkü düşük frekanslı titreşimler onda yoktur.",
            "At 20 K C = 0.3853 J mol⁻¹ K⁻¹, only 1.5 % of 3R; the T³ law gives the same 0.3853. The electrons add 0.0139. The Einstein model "
            "gives 0.0075: fifty times smaller, because it has no low-frequency vibrations."),
           ("Sıcaklığı 300 K'e çıkarın, sonra 2 K'e indirin. C 3R'ye ne kadar yaklaşır? 2 K'de örgü mü, elektronlar mı ağır basar?",
            "Raise the temperature to 300 K, then lower it to 2 K. How close does C come to 3R? At 2 K, do the lattice or the electrons dominate?"),
           ("300 K'de C, 3R'nin %93,8'idir (Dulong–Petit). 2 K'de örgü βT³ = 0,000385, elektronlar γT = 0,00139 J mol⁻¹ K⁻¹ verir: "
            "3,8 K'in altında elektronlar ağır basar. Bu yüzden metallerde γ, C/T'nin T² ile çiziminin kesiminden ölçülür.",
            "At 300 K C is 93.8 % of 3R (Dulong–Petit). At 2 K the lattice gives βT³ = 0.000385 and the electrons γT = 0.00139 J mol⁻¹ K⁻¹: "
            "below 3.8 K the electrons dominate. This is why γ of a metal is read from the intercept of C/T plotted against T²."),
           ("Debye modeli tek bir θ_D ile bütün fonon tayfını yaklaştırır; gerçek bakırda θ_D sıcaklıkla birkaç yüzde değişir, yüksek "
            "sıcaklıkta ölçülen C_p, C_v'den büyüktür.",
            "The Debye model replaces the whole phonon spectrum by one θ_D; in real copper θ_D changes by a few per cent with temperature, "
            "and the measured C_p at high temperature is larger than C_v."),
           check=_debye),
    Guided("cfit", "heat", "fit", {"atoms": "1", "metal": "yes", "tfit": "12"},
           ("Ölçümden θ_D ve γ: uyarlama ve sistematik hata", "θ_D and γ from a measurement: fitting and systematic error"),
           ("Bir ısı sığası ölçümünden Debye sıcaklığını ve elektronik katsayıyı hatalarıyla bulmak; uyarlama aralığının sonucu nasıl "
            "değiştirdiğini görmek.",
            "Find the Debye temperature and the electronic coefficient with their errors from a heat-capacity measurement, and see how the "
            "fitting range changes the result."),
           ("Isı sığası: ölçüme uyarlama; dosya boş (programın örnek verisi, tohum 1), 1 atom, metal, düşük T sınırı 12 K.",
            "Heat capacity: fit to a measurement; no file (the program's example data, seed 1), 1 atom, metal, low-T limit 12 K."),
           ("12 K'e kadar 11 noktayla γ = 0,698 ± 0,007, θ_D = 342,9 ± 0,6 K; bütün eğri θ_D = 343,2 ± 0,3 K. Örneğin doğru değerleri "
            "343 K ve 0,695: ikisi de hataları içinde. Sapmalar ±2σ içinde dağılır.",
            "With 11 points up to 12 K γ = 0.698 ± 0.007, θ_D = 342.9 ± 0.6 K; the whole curve θ_D = 343.2 ± 0.3 K. The example's true values "
            "are 343 K and 0.695: both within their errors. The deviations scatter within ±2σ."),
           ("Düşük T sınırını 40 K yapın. γ, θ_D ve χ²/sd ne olur? Neden?",
            "Set the low-T limit to 40 K. What happens to γ, θ_D and χ²/dof? Why?"),
           ("χ²/sd 1,88'e çıkar, γ 0,707'ye kayar: 40 K'e kadar Debye eğrisi artık γ + βT² doğrusu değildir, T⁵ terimi doğruyu büker. "
            "Daha çok nokta istatistik hatayı küçültür ama modelin geçmediği yerde sistematik hata getirir.",
            "χ²/dof rises to 1.88 and γ moves to 0.707: up to 40 K the Debye curve is no longer the line γ + βT², the T⁵ term bends it. More "
            "points shrink the statistical error but bring a systematic one where the model does not hold."),
           ("Örnek veri programın yaptığı, ölçüm değil; gerçek ölçümde ayrıca çekirdek Schottky katkısı, safsızlık ve kalorimetre "
            "sistematiği olur.",
            "The example data are made by the program, not measured; a real measurement also has nuclear Schottky contributions, impurities "
            "and calorimeter systematics."),
           check=_cfit),
    Guided("schottky", "heat", "schottky", {"gap": "10", "g0": "1", "g1": "1", "T": "4"},
           ("İki düzey: Schottky tepesi", "Two levels: the Schottky peak"),
           ("İki enerji düzeyli bir sistemin ısı sığasının neden bir tepe yaptığını ve entropinin nereye gittiğini görmek.",
            "See why the heat capacity of a two-level system has a peak and where the entropy goes."),
           ("Isı sığası: iki düzey; Δ/k = 10 K, g₀ = g₁ = 1, T = 4 K.", "Heat capacity: two levels; Δ/k = 10 K, g₀ = g₁ = 1, T = 4 K."),
           ("Tepe T = 4,168 K'de (Δ/k'nin 0,417'si), C/Nk = 0,439. 4 K'de parçacıkların 0,076'sı üst düzeyde. Isındıkça iki düzey eşit dolar "
            "ve entropi ln 2 = 0,693'e gider.",
            "The peak is at T = 4.168 K (0.417 of Δ/k), C/Nk = 0.439. At 4 K 0.076 of the particles are in the upper level. As it warms the "
            "two levels fill equally and the entropy goes to ln 2 = 0.693."),
           ("Üst düzeyin katlılığını g₁ = 2 yapın. Tepe nereye kayar, yüksekliği ne olur, entropi nereye gider?",
            "Set the degeneracy of the upper level to g₁ = 2. Where does the peak move, what happens to its height, where does the entropy go?"),
           ("Tepe 3,767 K'e iner ve 0,762'ye yükselir; entropi ln 3 = 1,099'a gider. Sıcakta parçacıklar üç duruma eşit dağılır. Isı sığası "
            "sıcakta sıfıra düşer: sınırlı sayıda durum dolunca enerji artık soğurulmaz.",
            "The peak moves down to 3.767 K and up to 0.762; the entropy goes to ln 3 = 1.099. When hot the particles share three states "
            "equally. The heat capacity falls to zero when hot: once a limited number of states is full, no more energy is taken up."),
           ("Düzeyler birbirinden bağımsız; gerçek paramanyetik tuzlarda ve kusurlarda düzeyler arası etkileşme ve kristal alanı tepeyi "
            "genişletir.",
            "The levels are independent; in real paramagnetic salts and defects the interaction between them and the crystal field broaden "
            "the peak."),
           check=_schottky),
    Guided("eos", "ideal", "disks", {"n": "200", "eta": "0.2", "per": "100", "init": "equal"},
           ("Sert diskler: basınç ve Maxwell dağılımı", "Hard disks: pressure and the Maxwell distribution"),
           ("Disklerin kendi alanının basıncı ideal gaz yasasından nasıl ayırdığını ve hızların Maxwell dağılımına nasıl durulduğunu görmek.",
            "See how the disks' own area makes the pressure depart from the ideal gas law, and how the speeds relax to the Maxwell distribution."),
           ("İdeal gaz: sert disk gazı; N = 200, η = 0,2, disk başına 100 çarpışma, hızlar başta eşit.",
            "Ideal gas: hard-disk gas; N = 200, η = 0.2, 100 collisions per disk, speeds equal at the start."),
           ("Z = PA/NkT yaklaşık 1,57'dir (ideal gazda 1): diskler alanın bir kısmını kapladığı için daha sık çarpışırlar. Henderson'ın hal denklemi "
            "1,570, virial serisi 1,559 verir. Başta eşit olan hızlar disk başına birkaç çarpışmada Maxwell dağılımına gelir: ⟨v⁴⟩/⟨v²⟩² 1'den 2'ye çıkar.",
            "Z = PA/NkT is about 1.57 (1 for an ideal gas): the disks cover part of the area and so collide more often. Henderson's equation of state "
            "gives 1.570, the virial series 1.559. The speeds, all equal at the start, reach the Maxwell distribution within a few collisions per "
            "disk: ⟨v⁴⟩/⟨v²⟩² goes from 1 to 2."),
           ("η = 0,4 yapın. Z ne kadar büyür? Henderson ve virial serisinden hangisine yakın?",
            "Set η = 0.4. How much does Z grow? Is it closer to Henderson or to the virial series?"),
           ("Z yaklaşık 2,8'e çıkar; Henderson 2,83, η³'e kadar virial serisi 2,57 verir. Yoğunlukta serinin kesilmesi yetmez: yüksek terimler "
            "önem kazanır. Küçük kutuda duvar ve sonlu boyut etkisi de yüzde birkaçı bulur.",
            "Z rises to about 2.8; Henderson gives 2.83, the virial series to η³ 2.57. At this density the cut series is not enough: the higher "
            "terms matter. In the small box wall and finite-size effects also reach a few per cent."),
           ("Diskler iki boyutludur ve birbirini çekmez; gerçek gazda moleküller üç boyutludur ve uzaktan çekişir (van der Waals), bu yüzden "
            "basınç düşük sıcaklıkta ideal gazınkinden küçük de olabilir. Z'deki A, disk merkezlerinin ulaşabildiği alandır, (1 − σ)²; tüm kutuyla "
            "hesaplanan Z birkaç yüzde ile on yüzde arası farklı çıkar (N = 100, η = 0,3'te yaklaşık %12).",
            "The disks are two-dimensional and do not attract each other; in a real gas the molecules are three-dimensional and attract each other "
            "at a distance (van der Waals), so the pressure can also be below that of an ideal gas at low temperature. The A in Z is the area "
            "the centres of the disks can reach, (1 − σ)²; Z worked out with the whole box differs by a few to ten per cent (about 12 % at N = 100, η = 0.3)."),
           check=_eos),
    Guided("otto", "ideal", "cycle", {"cyc": "otto", "gas": "di", "tc": "300", "th": "1500", "ratio": "8"},
           ("Otto çevrimi: verim ve sıkıştırma oranı", "Otto cycle: efficiency and compression ratio"),
           ("Benzinli motorun ideal çevriminin veriminin yalnız sıkıştırma oranına bağlı olduğunu ve Carnot sınırının altında kaldığını görmek.",
            "See that the efficiency of the ideal cycle of a petrol engine depends only on the compression ratio and stays below the Carnot limit."),
           ("İdeal gaz: ısı makinesi çevrimi; Otto, iki atomlu gaz, T = 300 ve 1500 K, hacim oranı 8.",
            "Ideal gas: heat-engine cycle; Otto, diatomic gas, T = 300 and 1500 K, volume ratio 8."),
           ("Verim 0,5647: integrallerden bulunan değer 1 − r^(1−γ) formülüyle aynıdır. Sıkıştırma gazı 689 K'e ısıtır. Carnot sınırı 0,80'dir; "
            "Otto çevrimi ısıyı sabit sıcaklıkta almadığı için bu sınıra ulaşamaz.",
            "Efficiency 0.5647: the value from the integrals equals the formula 1 − r^(1−γ). Compression heats the gas to 689 K. The Carnot limit is "
            "0.80; the Otto cycle does not take in its heat at a constant temperature, so it cannot reach that limit."),
           ("Hacim oranını 10 yapın; sonra gazı tek atomlu yapın. Verim nasıl değişir? Sıcak T'yi değiştirmek verimi değiştirir mi?",
            "Set the volume ratio to 10; then make the gas monatomic. How does the efficiency change? Does changing the hot T change it?"),
           ("Oran 10'da verim 0,602 olur; tek atomlu gazda (γ = 5/3) oran 8'de 0,750. Sıcak T verimi değiştirmez, yalnız işi değiştirir: "
            "Otto veriminde sıcaklık yoktur.",
            "At ratio 10 the efficiency becomes 0.602; with a monatomic gas (γ = 5/3) at ratio 8 it is 0.750. The hot T does not change the "
            "efficiency, only the work: the Otto efficiency has no temperature in it."),
           ("Çevrim tersinir ve sürtünmesizdir, gaz ideal ve ısı sığası sabittir; gerçek benzinli motorda yanma, ısı kaybı ve vuruntu sınırı "
            "yüzünden verim yaklaşık 0,25–0,35'tir.",
            "The cycle is reversible and frictionless, the gas ideal with a constant heat capacity; in a real petrol engine combustion, heat "
            "losses and the knock limit bring the efficiency to about 0.25–0.35."),
           check=_otto),
)

PREDICT = {
    "order": ("Sıcaklık 2'den 2,6'ya çıkınca mıknatıslanma ne olur: biraz mı azalır, birden mi düşer? Örgünün resmi nasıl değişir?",
              "When the temperature goes from 2 to 2.6, what happens to the magnetisation: does it drop a little, or suddenly? How does the "
              "picture of the lattice change?"),
    "exact4": ("Monte Carlo sonucu tam sayımdan ne kadar uzak olur? Tarama sayısını 10 kat azaltınca hata kaç kat büyür?",
               "How far will the Monte Carlo result be from the exact count? When the number of sweeps is ten times smaller, by how much does "
               "the error grow?"),
    "msd": ("Adım sayısı dört katına çıkınca yürüyücüler başlangıçtan ortalama ne kadar uzaklaşır: dört kat mı, iki kat mı?",
            "When the number of steps is four times larger, how much further do the walkers get from the start on average: four times, or "
            "twice?"),
    "polya": ("3B örgüde başlayan bir yürüyücü er geç başlangıç noktasına döner mi? 1B ve 2B'de?",
              "Does a walker that starts on a 3D lattice come back to its start sooner or later? In 1D and 2D?"),
    "fermi": ("Sıcaklık 0,1 T_F iken Fermi gazının ısı sığası klasik değer 3/2'ye göre büyük mü, küçük mü olur? Neden?",
              "At a temperature of 0.1 T_F, is the heat capacity of the Fermi gas larger or smaller than the classical value 3/2? Why?"),
    "bec": ("1000 atomluk tuzakta, sonsuz sistemin 1 − (T/T_c)³ formülüne göre yoğuşan oran daha mı büyük, daha mı küçük olur?",
            "In a trap with 1000 atoms, is the condensed fraction larger or smaller than the formula 1 − (T/T_c)³ of the infinite system?"),
    "planck": ("Güneş'in tayfının tepesi hangi renkte? 3000 K'deki bir lambanın ışıması kaç kat zayıftır?",
               "In which colour does the Sun's spectrum peak? How many times weaker does a lamp at 3000 K radiate?"),
    "debye": ("20 K'de bakırın ısı sığası Dulong–Petit değeri 3R'nin yaklaşık yüzde kaçıdır: yarısı mı, onda biri mi, daha mı az?",
              "At 20 K, what fraction of the Dulong–Petit value 3R is the heat capacity of copper: half, a tenth, or less?"),
    "cfit": ("Düşük T uyarlamasına daha yüksek sıcaklıkları da katarsanız θ_D'nin hatası küçülür mü? Sonuç doğruya yaklaşır mı?",
             "If you add higher temperatures to the low-T fit, does the error of θ_D shrink? Does the result come closer to the true value?"),
    "schottky": ("İki düzeyli bir sistemi ısıttıkça ısı sığası sürekli artar mı, bir tepe yapıp azalır mı?",
                 "As you warm a two-level system, does its heat capacity keep growing, or does it peak and fall?"),
    "eos": ("Disklerin alanı toplam alanın beşte biri olunca basınç ideal gaz yasasının verdiğinden büyük mü, küçük mü olur? Ne kadar?",
            "When the disks cover a fifth of the area, is the pressure larger or smaller than the ideal gas law gives? By how much?"),
    "otto": ("Sıkıştırma oranı 8 olan bir Otto çevrimi 300 ile 1500 K arasındaki Carnot veriminin ne kadarına ulaşır?",
             "How much of the Carnot efficiency between 300 and 1500 K does an Otto cycle with a compression ratio of 8 reach?"),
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


def _v_msd(rng):
    return {"dim": _pick(rng, ("1", "2", "3")), "steps": _pick(rng, ("500", "1000", "2000", "4000"))}


def _a_msd(f):
    from stat_lab import walk as W
    d, n = int(f["dim"]), int(f["steps"])
    return [(("⟨r²⟩, kesin", "⟨r²⟩, exact"), float(W.msd_exact(n, d)), ""), (("D = 1/(2d)", "D = 1/(2d)"), W.diffusion_constant(d), ""),
            (("Dağılımın genişliği √(⟨r²⟩/d), bir koordinat", "Width of the distribution √(⟨r²⟩/d), one coordinate"), float((n / d) ** 0.5), ""),
            (("⟨x⁴⟩/⟨x²⟩², kesin", "⟨x⁴⟩/⟨x²⟩², exact"), float(W.kurtosis_exact(n, d)), "")]


def _v_polya(rng):
    return {"dim": _pick(rng, ("1", "2", "3")), "steps": _pick(rng, ("100", "500", "1000", "2000"))}


def _a_polya(f):
    from stat_lab import walk as W
    d, n = int(f["dim"]), int(f["steps"])
    return [(("n adım içinde dönme olasılığı, kesin", "Probability of a return within n steps, exact"), float(W.returned_by(n, d)[0]), ""),
            (("Sonsuz adımda dönme olasılığı", "Probability of a return at all"), W.RETURN_LIMIT[d], "")]


def _v_fermi(rng):
    return {"qs": "fd", "T": _pick(rng, ("0.05", "0.08", "0.1", "0.15", "0.2"))}


def _a_fermi(f):
    from stat_lab import qstat as Q
    t = float(f["T"])
    g = Q.gas("fd", t)
    return [(("μ/E_F, kesin", "μ/E_F, exact"), g["mu"], ""), (("μ/E_F, Sommerfeld", "μ/E_F, Sommerfeld"), float(Q.sommerfeld_mu(t)), ""),
            (("C/Nk, kesin", "C/Nk, exact"), g["c"], ""), (("C/Nk, π²t/2", "C/Nk, π²t/2"), float(Q.sommerfeld_c(t)), "")]


def _v_bec(rng):
    return {"N": _pick(rng, ("200", "500", "1000", "2000")), "T": _pick(rng, ("0.3", "0.5", "0.7"))}


def _a_bec(f):
    from stat_lab import qstat as Q
    n, t = int(f["N"]), float(f["T"])
    return [(("kT_c/ħω", "kT_c/ħω"), Q.trap_tc(n), ""), (("N₀/N, kanonik", "N₀/N, canonical"), Q.trap_canonical(n, t)["n0"], ""),
            (("N₀/N, limit", "N₀/N, limit"), float(Q.trap_limit(t)), ""), (("N₀/N, sonlu N terimiyle", "N₀/N, with the finite-N term"), float(Q.trap_limit(t, n)), "")]


def _v_planck(rng):
    return {"TK": _pick(rng, ("1500", "2700", "3500", "6500", "10000"))}


def _a_planck(f):
    from stat_lab import qstat as Q
    T = float(f["TK"])
    return [(("Tepe dalga boyu", "Peak wavelength"), Q.peak_lambda(T) * 1e9, "nm"), (("Tepe frekansı", "Peak frequency"), Q.peak_nu(T) / 1e12, "THz"),
            (("Toplam ışınım σT⁴", "Total exitance σT⁴"), Q.SIGMA * T ** 4, "W/m²")]


def _v_debye(rng):
    m = _pick(rng, ("Cu", "Al", "Pb", "Ag"))
    return {"mat": m, "T": _pick(rng, ("5", "10", "20", "50"))}


def _a_debye(f):
    from stat_lab import heat as H
    th, g = H.MATERIALS[f["mat"]]
    T = float(f["T"])
    return [(("Debye C", "Debye C"), float(H.total(T, th, 0)), "J mol⁻¹ K⁻¹"), (("βT³", "βT³"), H.DEBYE_LOW * H.R * (T / th) ** 3, "J mol⁻¹ K⁻¹"),
            (("γT", "γT"), (g or 0) * 1e-3 * T, "J mol⁻¹ K⁻¹"), (("θ_D", "θ_D"), th, "K")]


def _v_cfit(rng):
    return {"tfit": _pick(rng, ("8", "10", "12", "15", "20"))}


def _a_cfit(f):
    from stat_lab import heat as H
    T, C, s = H.example_data()
    lo = H.low_fit(T, C, s, tmax=float(f["tfit"]))
    return [(("γ, düşük T uyarlaması", "γ, low-T fit"), lo["gamma"], "mJ mol⁻¹ K⁻²"), (("θ_D, düşük T uyarlaması", "θ_D, low-T fit"), lo["theta"], "K"),
            (("θ_D hatası", "error of θ_D"), lo["theta_err"], "K")]


def _v_schottky(rng):
    return {"gap": _pick(rng, ("2", "5", "10", "20")), "g0": "1", "g1": _pick(rng, ("1", "2", "3"))}


def _a_schottky(f):
    from stat_lab import heat as H
    gap, g1 = float(f["gap"]), int(f["g1"])
    tp, cp = H.schottky_peak(gap, 1, g1)
    return [(("Tepe sıcaklığı", "Peak temperature"), tp, "K"), (("Tepe yüksekliği C/Nk", "Peak height C/Nk"), cp, ""),
            (("Sıcakta entropi ln(1 + g₁)", "Entropy when hot ln(1 + g₁)"), math.log(1 + g1), "")]


def _v_eos(rng):
    return {"eta": _pick(rng, ("0.1", "0.15", "0.2", "0.25", "0.3"))}


def _a_eos(f):
    from stat_lab import ideal as I
    e = float(f["eta"])
    return [(("Henderson Z", "Henderson Z"), float(I.z_henderson(e)), ""), (("Virial serisi Z (η³'e kadar)", "Virial series Z (to η³)"), float(I.z_virial(e)), ""),
            (("Enskog çarpışma sıklığı (N = 200)", "Enskog collision rate (N = 200)"), float(I.collision_rate(e, 200)), "")]


def _v_otto(rng):
    return {"ratio": _pick(rng, ("6", "7", "8", "9", "10", "12"))}


def _a_otto(f):
    from stat_lab import ideal as I
    r = float(f["ratio"])
    return [(("Verim 1 − r^(1−γ)", "Efficiency 1 − r^(1−γ)"), float(I.otto_efficiency(r, 1.4)), ""),
            (("Sıkıştırmadan sonra T", "T after compression"), 300 * r ** 0.4, "K")]


VARIANT = {"order": _v_order, "exact4": _v_exact4, "msd": _v_msd, "polya": _v_polya, "fermi": _v_fermi, "bec": _v_bec, "planck": _v_planck,
           "debye": _v_debye, "cfit": _v_cfit, "schottky": _v_schottky, "eos": _v_eos, "otto": _v_otto}
ANSWERS = {"order": _a_order, "exact4": _a_exact4, "msd": _a_msd, "polya": _a_polya, "fermi": _a_fermi, "bec": _a_bec, "planck": _a_planck,
           "debye": _a_debye, "cfit": _a_cfit, "schottky": _a_schottky, "eos": _a_eos, "otto": _a_otto}

GUIDED = tuple(replace(g, predict=PREDICT[g.key], variant=VARIANT.get(g.key), answers=ANSWERS.get(g.key), deeper=DEEPER[g.key], research=RESEARCH[g.key])
               for g in _GUIDED)
