"""Catalogue of the Solid State Physics Laboratory (lab_common/catalog.py): the exact results the tabs are checked against,
each with its source. Values marked calculated come from the program's own formulas."""
from __future__ import annotations

import math

from lab_common.catalog import Entry
from solid_lab import bands as B
from solid_lab import phonon as P

G_PHONON = ("Fononlar: kesin sonuçlar", "Phonons: exact results")
G_BANDS = ("Elektron bantları: kesin sonuçlar", "Electron bands: exact results")


def entries(text, lang) -> list:
    out = []
    rows = [(("ω = 2√(K/M)|sin(ka/2)|; K = 10 N/m, M = 40 u: en yüksek ν (THz)", "ω = 2√(K/M)|sin(ka/2)|; K = 10 N/m, M = 40 u: highest ν (THz)"),
             f"{2 * P.omega_scale(10, 40) / (2 * math.pi):.5f}", True),
            (("Ses hızı a√(K/M), a = 0,5 nm (m/s)", "Speed of sound a√(K/M), a = 0.5 nm (m/s)"), f"{P.sound_speed(0.5, 10, 40):.1f}", True),
            (("Durum yoğunluğu (2/π)/√(ν_max² − ν²)", "Density of states (2/π)/√(ν_max² − ν²)"), "∫ = 1", False)]
    out.append(Entry("phonon:mono", G_PHONON, text("k_mono"), "2√(K/M)|sin(ka/2)|", rows,
                     "N.W. Ashcroft, N.D. Mermin, Solid State Physics (1976), ch. 22; C. Kittel, Introduction to Solid State Physics, 8th ed. (2005), ch. 4",
                     ("bir boyut, en yakın komşu yayları, küçük titreşimler", "one dimension, nearest-neighbour springs, small vibrations"),
                     ("phonon", "mono", {"K": "10", "M": "40", "a": "0.5"})))
    f = (lambda x: math.sqrt(x) * 1e-12 / (2 * math.pi))  # noqa: E731
    rows = [(("Akustik dalın tepesi √(2K/M₂)/2π, optik dalın dibi √(2K/M₁)/2π (THz); M₁ = 22,99, M₂ = 35,45 u, K = 15 N/m",
              "Top of the acoustic branch √(2K/M₂)/2π, bottom of the optical √(2K/M₁)/2π (THz); M₁ = 22.99, M₂ = 35.45 u, K = 15 N/m"),
             f"{f(2 * 15 / (35.45 * P.U)):.4f}, {f(2 * 15 / (22.99 * P.U)):.4f}", True),
            (("Optik dal k = 0'da √(2K(1/M₁ + 1/M₂))/2π (THz)", "Optical branch at k = 0: √(2K(1/M₁ + 1/M₂))/2π (THz)"),
             f"{f(2 * 15 * (1 / (22.99 * P.U) + 1 / (35.45 * P.U))):.4f}", True)]
    out.append(Entry("phonon:diatomic", G_PHONON, text("k_diatomic"), "Na–Cl kütleleri / masses", rows,
                     "N.W. Ashcroft, N.D. Mermin, Solid State Physics (1976), ch. 22; atomic masses: CIAAW",
                     ("bir boyut, tek yay sabiti; kütleler Na ve Cl'nin, yay seçilmiş", "one dimension, one spring constant; the masses of Na and Cl, the spring chosen"),
                     ("phonon", "diatomic", {"M": "22.99", "M2": "35.45", "K": "15", "a": "0.564"})))
    e = B.kp_edges(1.0, 0.2, 2.0)
    rows = [(("a = 1 nm, b = 0,2 nm, V₀ = 2 eV, elektron: ilk üç izinli bant (eV)", "a = 1 nm, b = 0.2 nm, V₀ = 2 eV, electron: first three allowed bands (eV)"),
             "; ".join(f"{lo:.4f}–{hi:.4f}" for lo, hi in e[:3]), True),
            (("Koşul: cos(ka) = cos(αw)cosh(βb) + (β² − α²)/(2αβ) sin(αw) sinh(βb)", "Condition: cos(ka) = cos(αw)cosh(βb) + (β² − α²)/(2αβ) sin(αw) sinh(βb)"), "w = a − b", False)]
    out.append(Entry("bands:kp", G_BANDS, "Kronig–Penney", f"E₁ = {e[0][0]:.4f} eV", rows,
                     "R. de L. Kronig, W.G. Penney, Proc. R. Soc. A 130, 499 (1931)",
                     ("bir boyut, tek elektron, kare engeller", "one dimension, one electron, square barriers"),
                     ("bands", "kp", {"a": "1", "b": "0.2", "V0": "2"})))
    rows = [(("Γ'da ±3t, M'de ±t, K'da 0 (t = 2,8 eV)", "±3t at Γ, ±t at M, 0 at K (t = 2.8 eV)"), "±8.4, ±2.8, 0 eV", True),
            (("Fermi hızı 3t·a_CC/(2ħ), a_CC = 0,142 nm (m/s)", "Fermi velocity 3t·a_CC/(2ħ), a_CC = 0.142 nm (m/s)"), f"{B.fermi_velocity():.4g}", True),
            (("Ölçülen v_F (ARPES, yaklaşık)", "Measured v_F (ARPES, about)"), "1·10⁶ m/s", False)]
    out.append(Entry("bands:graphene", G_BANDS, text("k_graphene"), "v_F = 9.06·10⁵ m/s", rows,
                     "P.R. Wallace, Phys. Rev. 71, 622 (1947); A.H. Castro Neto et al., Rev. Mod. Phys. 81, 109 (2009)",
                     ("en yakın komşu sıkı bağ, spin yok, tek katman", "nearest-neighbour tight binding, no spin, one layer"),
                     ("bands", "graphene", {"t": "2.8", "acc": "0.142"})))
    rows = [(("Bantlar ±√(t₁² + t₂² + 2t₁t₂cos ka); aralık 2|t₁ − t₂|", "Bands ±√(t₁² + t₂² + 2t₁t₂cos ka); gap 2|t₁ − t₂|"), "1 (t₁ = 0.5, t₂ = 1)", True),
            (("t₁ < t₂: açık zincirin uçlarında E ≈ 0 durumları", "t₁ < t₂: states at E ≈ 0 at the ends of an open chain"), "2", False)]
    out.append(Entry("bands:ssh", G_BANDS, "SSH", "2|t₁ − t₂|", rows, "W.P. Su, J.R. Schrieffer, A.J. Heeger, Phys. Rev. Lett. 42, 1698 (1979)",
                     ("bir boyut, en yakın komşu atlamaları", "one dimension, nearest-neighbour hoppings"), ("bands", "ssh", {"t1": "0.5", "t2": "1"})))
    return out
