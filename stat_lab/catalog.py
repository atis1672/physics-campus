"""Catalogue of the Statistical Physics and Thermodynamics Laboratory (lab_common/catalog.py): the exact results the tabs are
checked against, each with its source. Values marked calculated come from the program's own formulas."""
from __future__ import annotations

import math

from lab_common.catalog import Entry
from stat_lab import ising as I
from stat_lab import heat as H
from stat_lab import qstat as Q
from stat_lab import walk as W

G_ISING = ("Ising modeli: kesin sonuçlar", "Ising model: exact results")
G_WALK = ("Rastgele yürüyüş ve difüzyon: kesin sonuçlar", "Random walk and diffusion: exact results")
G_QSTAT = ("Kuantum dağılımları: kesin sonuçlar", "Quantum distributions: exact results")
G_HEAT = ("Isı sığası: kesin sonuçlar", "Heat capacity: exact results")
G_IDEAL = ("İdeal gaz ve sert diskler", "Ideal gas and hard disks")


def entries(text, lang) -> list:
    rows = [(("T_c = 2/ln(1+√2)", "T_c = 2/ln(1+√2)"), f"{I.TC:.6f} J/k_B", True),
            (("Enerji/spin, T_c'de: −√2", "Energy per spin at T_c: −√2"), f"{float(I.onsager_energy(I.TC + 1e-9)):.6f}", True),
            (("Üsler β, γ, ν, α", "Exponents β, γ, ν, α"), "1/8, 7/4, 1, 0 (log)", False),
            (("Mıknatıslanma, T = 2: Yang", "Magnetisation at T = 2: Yang"), f"{float(I.yang_magnetisation(2.0)):.6f}", True),
            (("Isı sığası, T = 2: Onsager", "Heat capacity at T = 2: Onsager"), f"{float(I.onsager_heat(2.0)):.6f}", True)]
    out = [Entry("ising:square", G_ISING, text("ising") + " 2B" if lang == "tr" else text("ising") + " 2D", f"T_c = {I.TC:.5f}", rows,
                 "L. Onsager, Phys. Rev. 65, 117 (1944); C.N. Yang, Phys. Rev. 85, 808 (1952); exponents: R.J. Baxter, Exactly Solved Models (1982)",
                 ("sonsuz kare örgü, en yakın komşular, H = 0", "infinite square lattice, nearest neighbours, H = 0"), ("ising", "lattice", {"T": "2.269"}))]
    ex = I.enumerate_lattice(4, [2.0, I.TC])
    rows = [(("Durum sayısı", "Number of states"), "65 536", False),
            (("⟨e⟩, ⟨|m|⟩, c: T = 2", "⟨e⟩, ⟨|m|⟩, c at T = 2"), ", ".join(f"{v:.5f}" for v in ex[0][:3]), True),
            (("⟨e⟩, ⟨|m|⟩, c: T = T_c", "⟨e⟩, ⟨|m|⟩, c at T = T_c"), ", ".join(f"{v:.5f}" for v in ex[1][:3]), True)]
    out.append(Entry("ising:4x4", G_ISING, "4×4", "65 536", rows, "every state counted by the program",
                     ("kenarları dolanan 4×4 örgü", "periodic 4×4 lattice"), ("ising", "exact", {"T": "2"})))
    c = I.chain(1.0)
    rows = [(("m(T = 1, H = 0)", "m(T = 1, H = 0)"), "0", True), (("e(T = 1) = −tanh(1)", "e(T = 1) = −tanh(1)"), f"{float(c['u']):.6f}", True),
            (("χ(T = 1) = e²/1", "χ(T = 1) = e²/1"), f"{float(c['chi']):.5f}", True)]
    out.append(Entry("ising:chain", G_ISING, "1B zincir" if lang == "tr" else "1D chain", "T_c = 0", rows,
                     "H.A. Kramers, G.H. Wannier, Phys. Rev. 60, 252 (1941); E. Ising, Z. Phys. 31, 253 (1925)",
                     ("sonsuz zincir, en yakın komşular", "infinite chain, nearest neighbours"), ("ising", "chain", {"T": "1"})))
    rows = [(("⟨r²⟩, örgüde n adım", "⟨r²⟩ after n lattice steps"), "n", False),
            (("D = 1/(2d): 1B, 2B, 3B", "D = 1/(2d): 1D, 2D, 3D"), "0.5, 0.25, 0.1667", True),
            (("⟨x⁴⟩/⟨x²⟩², 1B, n = 100: 3 − 2/n", "⟨x⁴⟩/⟨x²⟩², 1D, n = 100: 3 − 2/n"), f"{float(W.kurtosis_exact(100, 1)):.4f}", True)]
    out.append(Entry("walk:msd", G_WALK, "⟨r²⟩ = 2dDt", "D = 1/(2d)", rows, "A. Einstein, Ann. Phys. 17, 549 (1905); W. Feller, An Introduction to Probability Theory, vol. 1 (1968)",
                     ("bağımsız adımlar, adım başına birim zaman", "independent steps, one step per unit time"), ("walk", "walk", {"dim": "2"})))
    f1, f2, f3 = (float(W.returned_by(1000, d)[0]) for d in (1, 2, 3))
    rows = [(("Dönme olasılığı, sonsuz adım: 1B, 2B", "Probability of return, infinitely many steps: 1D, 2D"), "1, 1", False),
            (("Dönme olasılığı, 3B (Watson integrali)", "Probability of return, 3D (Watson's integral)"), f"{W.POLYA_3D:.6f}", False),
            (("1000 adım içinde: 1B, 2B, 3B", "Within 1000 steps: 1D, 2D, 3D"), f"{f1:.4f}, {f2:.4f}, {f3:.4f}", True)]
    out.append(Entry("walk:polya", G_WALK, "Pólya", f"{W.POLYA_3D:.4f}", rows,
                     "G. Pólya, Math. Ann. 84, 149 (1921); G.N. Watson, Q. J. Math. 10, 266 (1939); renewal equation: W. Feller (1968), ch. XIII",
                     ("basit kübik örgü, en yakın komşu adımları", "simple cubic lattice, nearest-neighbour steps"), ("walk", "return", {"dim": "3"})))
    rows = [(("Tepeden: Gauss dağılımı, varyansı", "From a peak: a Gaussian, its variance"), "σ₀² + 2Dt", False),
            (("Sonsuz çizgide basamaktan", "From a step on an infinite line"), "½ erfc(x/√(4Dt))", False),
            (("Crank–Nicolson hata derecesi", "Order of the Crank–Nicolson error"), "2", False)]
    out.append(Entry("walk:diffusion", G_WALK, "∂u/∂t = D∂²u/∂x²", "h², Δt²", rows,
                     "J. Crank, The Mathematics of Diffusion (1975); J. Crank, P. Nicolson, Proc. Camb. Phil. Soc. 43, 50 (1947)",
                     ("sabit D, kaynak yok; uçlarda görüntüler yöntemi", "constant D, no sources; the ends by the method of images"), ("walk", "diffusion", {"bc": "absorbing"})))
    rows = [(("Fermi gazı, T = 0: E/N = 3E_F/5, P = 2nE_F/5", "Fermi gas at T = 0: E/N = 3E_F/5, P = 2nE_F/5"), "0.6, 0.4", False),
            (("C/Nk, T ≪ T_F: π²T/(2T_F)", "C/Nk for T ≪ T_F: π²T/(2T_F)"), f"{math.pi ** 2 / 2:.5f} T/T_F", False),
            (("Bose gazı: kT_c = 2πħ²/m (n/ζ(3/2))^(2/3); T_c/T_F, aynı yoğunluk, spinsiz", "Bose gas: kT_c = 2πħ²/m (n/ζ(3/2))^(2/3); T_c/T_F, one density, spinless"), f"{Q.TC_OVER_TF:.5f}", True),
            (("C/Nk, T_c'de: 15ζ(5/2)/(4ζ(3/2))", "C/Nk at T_c: 15ζ(5/2)/(4ζ(3/2))"), f"{Q.C_TC:.5f}", False),
            (("μ/E_F, T = 0,1 T_F (kesin integral)", "μ/E_F at T = 0.1 T_F (exact integral)"), f"{Q.gas('fd', 0.1)['mu']:.6f}", True)]
    out.append(Entry("qstat:gas", G_QSTAT, "Fermi, Bose", f"T_c = {Q.TC_OVER_TF:.4f} T_F", rows,
                     "K. Huang, Statistical Mechanics (1987), ch. 8, 11, 12; R.K. Pathria, P.D. Beale, Statistical Mechanics (2011), ch. 7, 8; "
                     "A. Sommerfeld, Z. Phys. 47, 1 (1928)",
                     ("3B kutuda ideal gaz, etkileşme yok", "ideal gas in a 3D box, no interaction"), ("qstat", "gas", {"qs": "fd", "T": "0.1"})))
    rows = [(("kT_c = ħω (N/ζ(3))^(1/3), N = 1000", "kT_c = ħω (N/ζ(3))^(1/3), N = 1000"), f"{Q.trap_tc(1000):.4f} ħω", True),
            (("N₀/N, limit", "N₀/N, limit"), "1 − (T/T_c)³", False),
            (("Sonlu N terimi: 3ζ(2)/(2ζ(3)^(2/3)) t² N^(−1/3)", "Finite-N term: 3ζ(2)/(2ζ(3)^(2/3)) t² N^(−1/3)"), f"{Q.TRAP_SHIFT:.4f} t² N^(−1/3)", True),
            (("C/Nk, T_c'de: 12ζ(4)/ζ(3); sıçrama 9ζ(3)/ζ(2)", "C/Nk at T_c: 12ζ(4)/ζ(3); jump 9ζ(3)/ζ(2)"), f"{12 * Q.Z4 / Q.Z3:.4f}; {9 * Q.Z3 / Q.Z2:.4f}", True),
            (("N₀/N, N = 1000, T = 0,5 T_c, kanonik", "N₀/N, N = 1000, T = 0.5 T_c, canonical"), f"{Q.trap_canonical(1000, 0.5)['n0']:.5f}", True)]
    out.append(Entry("qstat:trap", G_QSTAT, "BEC", f"{Q.TRAP_SHIFT:.4f}", rows,
                     "S. Grossmann, M. Holthaus, Phys. Lett. A 208, 188 (1995); W. Ketterle, N.J. van Druten, Phys. Rev. A 54, 656 (1996); "
                     "P. Borrmann, G. Franke, J. Chem. Phys. 98, 2484 (1993)",
                     ("izotropik harmonik tuzakta ideal bozonlar", "ideal bosons in an isotropic harmonic trap"), ("qstat", "trap", {"N": "1000", "T": "0.5"})))
    rows = [(("σ = 2π⁵k⁴/(15h³c²)", "σ = 2π⁵k⁴/(15h³c²)"), f"{Q.SIGMA:.6e} W m⁻² K⁻⁴", True),
            (("Wien: λ_max T = hc/(x k), x = 4,965114", "Wien: λ_max T = hc/(x k), x = 4.965114"), f"{Q.peak_lambda(1.0) * 1e3:.7f} mm·K", True),
            (("ν_max/T = x k/h, x = 2,821439", "ν_max/T = x k/h, x = 2.821439"), f"{Q.peak_nu(1.0) / 1e9:.5f} GHz/K", True),
            (("Foton yoğunluğu, 1 K", "Photon density at 1 K"), f"{Q.photon_density(1.0):.5e} m⁻³", True)]
    out.append(Entry("qstat:planck", G_QSTAT, "Planck", f"σ = {Q.SIGMA:.4e}", rows,
                     "M. Planck, Ann. Phys. 4, 553 (1901); CODATA 2018: E. Tiesinga et al., Rev. Mod. Phys. 93, 025010 (2021)",
                     ("ideal kara cisim", "ideal black body"), ("qstat", "blackbody", {"TK": "5772"})))
    rows = [(("Düşük T: C = (12π⁴/5) R (T/θ_D)³", "Low T: C = (12π⁴/5) R (T/θ_D)³"), f"{H.DEBYE_LOW:.4f} R (T/θ_D)³", True),
            (("Yüksek T: C → 3R [1 − (θ_D/T)²/20]", "High T: C → 3R [1 − (θ_D/T)²/20]"), f"3R = {3 * H.R:.4f} J mol⁻¹ K⁻¹", True),
            (("Bakır, Debye, T = 20 K (θ_D = 343 K)", "Copper, Debye, T = 20 K (θ_D = 343 K)"), f"{float(H.total(20, 343, 0)):.5f} J mol⁻¹ K⁻¹", True),
            (("θ_D ve γ: Cu, Al, Pb", "θ_D and γ: Cu, Al, Pb"), "343 K, 0.695; 428 K, 1.35; 105 K, 2.98 (mJ mol⁻¹ K⁻²)", False)]
    out.append(Entry("heat:debye", G_HEAT, "Debye", f"{H.DEBYE_LOW:.3f}", rows,
                     "P. Debye, Ann. Phys. 39, 789 (1912); C. Kittel, Introduction to Solid State Physics, 8th ed. (2005), ch. 5 table 1 and ch. 6 table 2",
                     ("tek θ_D, harmonik örgü, mol atom başına", "one θ_D, harmonic lattice, per mole of atoms"), ("heat", "solid", {"mat": "Cu", "T": "20"})))
    tp, cp = H.schottky_peak(1.0)
    rows = [(("Tepe, g₀ = g₁: T/(Δ/k), x tanh(x/2) = 2'den", "Peak, g₀ = g₁: T/(Δ/k), from x tanh(x/2) = 2"), f"{tp:.5f}", True),
            (("Tepe yüksekliği C/Nk", "Peak height C/Nk"), f"{cp:.5f}", True),
            (("Sıcakta entropi S/Nk", "Entropy when hot S/Nk"), "ln(1 + g₁/g₀)", False)]
    out.append(Entry("heat:schottky", G_HEAT, "Schottky", f"{tp:.4f} Δ/k", rows,
                     "W. Schottky, Phys. Z. 23, 448 (1922); E.S.R. Gopal, Specific Heats at Low Temperatures (1966)",
                     ("bağımsız iki düzey", "independent two levels"), ("heat", "schottky", {"gap": "10"})))
    from stat_lab import ideal as G
    rows = [(("İkinci ve üçüncü virial katsayısı: Z = 1 + 2η + 4(4/3 − √3/π)η²", "Second and third virial coefficients: Z = 1 + 2η + 4(4/3 − √3/π)η²"),
             f"{G.VIRIAL[2]:.5f}", True),
            (("Dördüncü katsayı (sayısal, Clisby ve McCoy)", "Fourth coefficient (numerical, Clisby and McCoy)"), f"{G.VIRIAL[3]:.5f}", False),
            (("Henderson: Z = (1 + η²/8)/(1 − η)², η = 0,2", "Henderson: Z = (1 + η²/8)/(1 − η)², η = 0.2"), f"{float(G.z_henderson(0.2)):.5f} (yaklaşık / approximate)", False),
            (("2B Maxwell: ⟨v⁴⟩/⟨v²⟩²", "2D Maxwell: ⟨v⁴⟩/⟨v²⟩²"), "2", True)]
    out.append(Entry("ideal:disks", G_IDEAL, "Sert disk", f"{G.VIRIAL[2]:.4f}", rows,
                     "D. Henderson, Mol. Phys. 30, 971 (1975); N. Clisby, B.M. McCoy, J. Stat. Phys. 122, 15 (2006); B.J. Alder, T.E. Wainwright, J. Chem. Phys. 31, 459 (1959)",
                     ("iki boyut, çekim yok, sonsuz sistem", "two dimensions, no attraction, infinite system"), ("ideal", "disks", {"eta": "0.2"})))
    rows = [(("Carnot: 1 − T_c/T_h (300 K, 1500 K)", "Carnot: 1 − T_c/T_h (300 K, 1500 K)"), "0.80000", True),
            (("Otto: 1 − r^(1−γ), r = 8, γ = 7/5", "Otto: 1 − r^(1−γ), r = 8, γ = 7/5"), f"{float(G.otto_efficiency(8, 1.4)):.6f}", True),
            (("Diesel: 1 − r^(1−γ)(r_c^γ − 1)/(γ(r_c − 1))", "Diesel: 1 − r^(1−γ)(r_c^γ − 1)/(γ(r_c − 1))"), "r = 8, r_c = 2.176: " + f"{float(G.diesel_efficiency(8, 1500 / (300 * 8 ** 0.4), 1.4)):.6f}", True),
            (("Stirling, ideal rejeneratörle", "Stirling with an ideal regenerator"), "= Carnot", True)]
    out.append(Entry("ideal:cycles", G_IDEAL, "Carnot, Otto", "0.5647", rows,
                     "H.B. Callen, Thermodynamics, 2nd ed. (1985), ch. 4; Y.A. Çengel, M.A. Boles, Thermodynamics, 8th ed. (2015), ch. 9",
                     ("tersinir, 1 mol ideal gaz, sabit ısı sığası", "reversible, 1 mol of ideal gas, constant heat capacity"), ("ideal", "cycle", {"cyc": "otto"})))
    return out
