"""Catalogue of the Plasma Physics Laboratory (lab_common/catalog.py): the exact results the tabs are checked against, each with
its source. Values marked calculated come from the program's own formulas."""
from __future__ import annotations

import math

from scipy import constants as K

from lab_common.catalog import Entry
from plasma_lab import orbits as O
from plasma_lab import pic as PIC
from plasma_lab import waves as WV

G_ORBIT = ("Yörüngeler: kesin sonuçlar", "Particle orbits: exact results")
G_WAVES = ("Dalgalar ve perdeleme: kesin sonuçlar", "Waves and shielding: exact results")
CHEN = "F.F. Chen, Introduction to Plasma Physics and Controlled Fusion, 3rd ed. (2016)"


def entries(text, lang) -> list:
    out = []
    qe, me = O.SPECIES["electron"]
    g = O.gyro(qe, me, 1000, 0.01)
    rows = [(("f_c = |q|B/(2πγm); elektron 1 keV, B = 0,01 T (MHz)", "f_c = |q|B/(2πγm); electron 1 keV, B = 0.01 T (MHz)"), f"{g['omega'] / (2 * math.pi) / 1e6:.3f}", True),
            (("Göreli olmayan f_c = eB/2πmₑ: 27,99 GHz/T", "Non-relativistic f_c = eB/2πmₑ: 27.99 GHz/T"), f"{K.e / (2 * math.pi * K.m_e) / 1e9:.4f}", True),
            (("Proton f_c = eB/2πm_p (MHz/T)", "Proton f_c = eB/2πm_p (MHz/T)"), f"{K.e / (2 * math.pi * K.m_p) / 1e6:.4f}", True)]
    out.append(Entry("orbit:gyro", G_ORBIT, text("k_gyro"), "f_c = 27.99 GHz/T", rows, f"{CHEN}, ch. 2; CODATA 2018",
                     ("düzgün alan, ışıma yok", "uniform field, no radiation"), ("orbit", "gyro", {"W": "1000", "B": "0.01", "pitch": "30"})))
    rows = [(("Sürüklenme v = E×B/B², yüke ve kütleye bağlı değil", "Drift v = E×B/B², independent of charge and mass"), "E/B", False),
            (("E = 10⁴ V/m, B = 0,1 T (m/s)", "E = 10⁴ V/m, B = 0.1 T (m/s)"), f"{1e4 / 0.1:.0f}", True)]
    out.append(Entry("orbit:exb", G_ORBIT, text("k_exb"), "v = E/B", rows, f"{CHEN}, ch. 2.2",
                     ("E < cB, düzgün alanlar", "E < cB, uniform fields"), ("orbit", "exb", {"E": "10000", "B": "0.1"})))
    qp, mp = O.SPECIES["proton"]
    rows = [(("v_∇B = mv⊥²/(2qB) · |∇B|/B; proton 1 keV, B = 0,1 T, L = 1 m (m/s)", "v_∇B = mv⊥²/(2qB) · |∇B|/B; proton 1 keV, B = 0.1 T, L = 1 m (m/s)"),
             f"{abs(O.gradb_drift(qp, mp, 1000, 0.1, 1.0)):.4g}", True),
            (("Geçerlik: r_L ≪ L (birinci mertebe)", "Valid for r_L ≪ L (first order)"), "r_L/L", False)]
    out.append(Entry("orbit:gradb", G_ORBIT, text("k_gradb"), "mv⊥²/(2qBL)", rows, f"{CHEN}, ch. 2.3",
                     ("v∥ = 0, doğrusal eğim", "v∥ = 0, linear gradient"), ("orbit", "gradb", {"W": "1000", "B": "0.1", "Lg": "1"})))
    rows = [(("Kayıp konisi sin²α = 1/R_m; R_m = 4 (°)", "Loss cone sin²α = 1/R_m; R_m = 4 (°)"), "30", True),
            (("B = B₀(1 + z²/L²): zıplama ω_b = v⊥₀/L, dönüş z = L cot α", "B = B₀(1 + z²/L²): bounce ω_b = v⊥₀/L, turning z = L cot α"), "", False)]
    out.append(Entry("orbit:mirror", G_ORBIT, text("k_mirror"), "sin²α = 1/R_m", rows, f"{CHEN}, ch. 2.3.3",
                     ("kılavuz merkez yaklaşımı, μ sabit", "guiding-centre picture, μ constant"), ("orbit", "mirror", {"Rm": "4", "pitch": "60"})))
    rows = [(("λ_D = √(ε₀kT/(2n₀e²)), n₀ = 10¹⁶ m⁻³, kT = 2 eV (μm)", "λ_D = √(ε₀kT/(2n₀e²)), n₀ = 10¹⁶ m⁻³, kT = 2 eV (μm)"), f"{WV.debye_length(1e16, 2) * 1e6:.3f}", True),
            (("Gouy–Chapman: tanh(ψ/4) = tanh(ψ₀/4)e^(−x/λ_D)", "Gouy–Chapman: tanh(ψ/4) = tanh(ψ₀/4)e^(−x/λ_D)"), "", False),
            (("Grahame: σ = √(8ε₀n₀kT) sinh(eφ₀/2kT)", "Grahame: σ = √(8ε₀n₀kT) sinh(eφ₀/2kT)"), f"{WV.grahame(5):.4f} (ψ₀ = 5)", True)]
    out.append(Entry("waves:debye", G_WAVES, text("k_debye"), "Gouy–Chapman", rows,
                     "G. Gouy, J. Phys. Theor. Appl. 9, 457 (1910); D.L. Chapman, Phil. Mag. 25, 475 (1913); D.C. Grahame, Chem. Rev. 41, 441 (1947)",
                     ("iki tür Boltzmann dağılımında, aynı sıcaklık, düz plaka", "both species in Boltzmann equilibrium, one temperature, a flat plate"),
                     ("waves", "debye", {"n0": "1e16", "T": "2", "phi0": "10"})))
    wp = WV.plasma_frequency(1e18)
    wc = K.e * 0.2 / K.m_e
    c = WV.cutoffs(wp, wc)
    rows = [(("f_p = 8,98 √n_e Hz; n_e = 10¹⁸ m⁻³ (GHz)", "f_p = 8.98 √n_e Hz; n_e = 10¹⁸ m⁻³ (GHz)"), f"{wp / (2 * math.pi) / 1e9:.4f}", True),
            (("B = 0,2 T: ω_L, ω_R, ω_UH (ω_p biriminde)", "B = 0.2 T: ω_L, ω_R, ω_UH (units of ω_p)"), f"{c['wL'] / wp:.4f}, {c['wR'] / wp:.4f}, {c['wUH'] / wp:.4f}", True),
            (("Appleton–Hartree formülü", "Appleton–Hartree formula"), "n² = 1 − X/(1 − …)", False)]
    out.append(Entry("waves:cold", G_WAVES, text("k_cold"), "Appleton–Hartree", rows, "T.H. Stix, Waves in Plasmas (1992), ch. 1–2; E.V. Appleton, J. Inst. Electr. Eng. 71, 642 (1932)",
                     ("soğuk elektronlar, iyonlar hareketsiz, çarpışma yok", "cold electrons, ions at rest, no collisions"), ("waves", "cold", {"ne": "1e18", "B": "0.2"})))
    rows = [(("Simetrik iki soğuk demet: γ_max = ω_p/(2√2), kv₀ = √(3/8) ω_p'de", "Two symmetric cold beams: γ_max = ω_p/(2√2) at kv₀ = √(3/8) ω_p"), f"{float(PIC.growth_exact(math.sqrt(3 / 8))):.5f}", True),
            (("Kararlılık sınırı kv₀ = ω_p", "Stability limit kv₀ = ω_p"), "1", False)]
    out.append(Entry("waves:twostream", G_WAVES, text("k_twostream"), "γ_max = 1/(2√2)", rows, "C.K. Birdsall, A.B. Langdon, Plasma Physics via Computer Simulation (1991), ch. 5; F.F. Chen (2016), ch. 6",
                     ("bir boyut, soğuk demetler, iyonlar hareketsiz", "one dimension, cold beams, ions at rest"), ("waves", "twostream", {"kappa": "0.6124"})))
    return out
