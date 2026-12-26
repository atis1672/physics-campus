"""Catalogue of the Quantum Physics Laboratory (lab_common/catalog.py): the exact results the tabs are checked against, each
with its source. Values marked calculated come from the program's own formulas."""
from __future__ import annotations

import math

from lab_common.catalog import Entry
from quantum_lab import schro as S

G_BOUND = ("Bağlı durumlar: kesin sonuçlar", "Bound states: exact results")
G_TUNNEL = ("Tünelleme: kesin sonuçlar", "Tunnelling: exact results")
H2 = {"D": 4.7446, "alpha": 19.449, "m": 918.58}


def entries(text, lang) -> list:
    out = []
    e = S.exact_levels("infinite", {"L": 1.0}, 3)
    rows = [(("Eₙ = n²π²ħ²/(2mL²), elektron, L = 1 nm: E₁, E₂, E₃ (eV)", "Eₙ = n²π²ħ²/(2mL²), electron, L = 1 nm: E₁, E₂, E₃ (eV)"),
             ", ".join(f"{v:.6f}" for v in e), True),
            (("ħ²/(2mₑ) (eV·nm²)", "ħ²/(2mₑ) (eV·nm²)"), f"{S.C0:.10f}", True)]
    out.append(Entry("bound:infinite", G_BOUND, text("k_infinite"), f"E₁ = {e[0]:.5f} eV", rows,
                     "D.J. Griffiths, D.F. Schroeter, Introduction to Quantum Mechanics, 3rd ed. (2018), §2.2; CODATA 2018",
                     ("bir boyut, sonsuz yüksek duvarlar", "one dimension, infinitely high walls"), ("bound", "infinite", {"a": "1"})))
    f = S.finite_well_levels(1.0, 2.0, 1.0, 4)
    rows = [(("a = 1 nm, V₀ = 2 eV, elektron: bağlı düzeyler (eV)", "a = 1 nm, V₀ = 2 eV, electron: bound levels (eV)"),
             ", ".join(f"{v:.6f}" for v in f[:3]), True),
            (("Bağlı düzey sayısı ⌈2z₀/π⌉, z₀ = (a/2)√(2mV₀)/ħ", "Number of bound levels ⌈2z₀/π⌉, z₀ = (a/2)√(2mV₀)/ħ"), "3", True)]
    out.append(Entry("bound:finite", G_BOUND, text("k_finite"), f"E₀ = {f[0]:.5f} eV", rows,
                     "D.J. Griffiths, D.F. Schroeter, Introduction to Quantum Mechanics, 3rd ed. (2018), §2.6",
                     ("bir boyut, keskin duvarlar", "one dimension, sharp walls"), ("bound", "finite", {"a": "1", "V0": "2"})))
    rows = [(("Eₙ = ħω(n + ½); düzey aralığı ħω", "Eₙ = ħω(n + ½); level spacing ħω"), "0.25, 0.75, 1.25 (ħω = 0.5 eV)", True),
            (("⟨x⟩(t), (ψ₀+ψ₁)/√2: genlik √(ħ/2mω)", "⟨x⟩(t), (ψ₀+ψ₁)/√2: amplitude √(ħ/2mω)"), f"{math.sqrt(S.C0 / 0.5 / 2):.5f} nm", True)]
    out.append(Entry("bound:harmonic", G_BOUND, text("k_harmonic"), "ħω(n + ½)", rows,
                     "D.J. Griffiths, D.F. Schroeter, Introduction to Quantum Mechanics, 3rd ed. (2018), §2.3",
                     ("V = ½mω²x², bütün x", "V = ½mω²x², all x"), ("bound", "harmonic", {"hw": "0.5"})))
    m = S.exact_levels("morse", H2, 20)
    nb = int(sum(1 for v in m if v == v))
    rows = [(("H₂: D_e = 4,7446 eV, ω_e = 4401,21 cm⁻¹ (ölçülmüş)", "H₂: D_e = 4.7446 eV, ω_e = 4401.21 cm⁻¹ (measured)"), "α = 19.449 nm⁻¹", True),
            (("Morse: E₀, E₁, E₂ (eV)", "Morse: E₀, E₁, E₂ (eV)"), ", ".join(f"{v:.5f}" for v in m[:3]), True),
            (("Morse: D₀ = D_e − E₀; ölçülen D₀ = 4,4781 eV", "Morse: D₀ = D_e − E₀; measured D₀ = 4.4781 eV"), f"{4.7446 - m[0]:.4f} eV", True),
            (("Bağlı düzey sayısı: Morse; ölçülen (v = 0…14)", "Number of bound levels: Morse; measured (v = 0…14)"), f"{nb}; 15", False)]
    out.append(Entry("bound:morse", G_BOUND, "Morse H₂", f"D₀ = {4.7446 - m[0]:.4f} eV", rows,
                     "P.M. Morse, Phys. Rev. 34, 57 (1929); K.P. Huber, G. Herzberg, Constants of Diatomic Molecules (1979)",
                     ("dönmeyen molekül, bir boyut", "molecule not rotating, one dimension"), ("bound", "morse", {"V0": "4.7446", "alpha": "19.449", "m": "918.58"})))
    from scipy.special import ai_zeros
    z = -ai_zeros(3)[0]
    rows = [(("Airy fonksiyonunun ilk üç sıfırı |aₙ|", "First three zeros of Airy's function |aₙ|"), ", ".join(f"{v:.5f}" for v in z), True),
            (("Eₙ = (ħ²F²/2m)^(1/3)|aₙ|, F = 1 eV/nm, elektron (eV)", "Eₙ = (ħ²F²/2m)^(1/3)|aₙ|, F = 1 eV/nm, electron (eV)"),
             ", ".join(f"{v:.5f}" for v in S.exact_levels("linear", {"F": 1.0}, 3)), True)]
    out.append(Entry("bound:linear", G_BOUND, text("k_linear"), f"Airy: |a₁| = {z[0]:.5f}", rows,
                     "M. Abramowitz, I.A. Stegun, Handbook of Mathematical Functions (1964), §10.4",
                     ("x < 0'da sonsuz duvar, x > 0'da V = Fx", "infinite wall for x < 0, V = Fx for x > 0"), ("bound", "linear", {"F": "1"})))
    t1 = float(S.barrier_exact([0.5], 1.0, 0.5)[0])
    t2 = float(S.barrier_exact([1.0], 1.0, 0.5)[0])
    rows = [(("E < V₀: T = [1 + V₀² sinh²(κa)/(4E(V₀−E))]⁻¹; V₀ = 1 eV, a = 0,5 nm, E = 0,5 eV", "E < V₀: T = [1 + V₀² sinh²(κa)/(4E(V₀−E))]⁻¹; V₀ = 1 eV, a = 0.5 nm, E = 0.5 eV"),
             f"{t1:.6f}", True),
            (("E = V₀: T = [1 + mV₀a²/(2ħ²)]⁻¹", "E = V₀: T = [1 + mV₀a²/(2ħ²)]⁻¹"), f"{t2:.6f}", True)]
    out.append(Entry("tunnel:barrier", G_TUNNEL, text("k_barrier"), f"T = {t1:.4f}", rows,
                     "E. Merzbacher, Quantum Mechanics, 3rd ed. (1998), §6.4; D.J. Griffiths, D.F. Schroeter (2018), problem 2.33",
                     ("bir boyut, keskin kenarlı engel, her yerde aynı kütle", "one dimension, sharp-edged barrier, the same mass everywhere"),
                     ("tunnel", "barrier", {"V0": "1", "a": "0.5", "E": "0.5"})))
    b, p = S.regions_double(0.3, 2.0, 5.0)
    import numpy as np
    g = np.linspace(1e-4, 0.45, 9000)
    res = S.resonances(g, S.transmission(g, b, p, 0.067)[0], 0.5)
    rows = [(("GaAs/AlGaAs benzeri: V₀ = 0,3 eV, engeller 2 nm, kuyu 5 nm, m = 0,067 mₑ: ilk rezonans (eV)",
              "GaAs/AlGaAs-like: V₀ = 0.3 eV, barriers 2 nm, well 5 nm, m = 0.067 mₑ: first resonance (eV)"), f"{res[0]:.4f}" if res else "—", True),
            (("Simetrik çift engelde rezonansta T", "T at a resonance of a symmetric double barrier"), "1", False)]
    out.append(Entry("tunnel:resonant", G_TUNNEL, text("k_resonant"), f"E_r = {res[0]:.4f} eV" if res else "", rows,
                     "R. Tsu, L. Esaki, Appl. Phys. Lett. 22, 562 (1973); I. Vurgaftman et al., J. Appl. Phys. 89, 5815 (2001): m* of GaAs",
                     ("bir boyut, engelde de aynı etkin kütle, gerilim yok", "one dimension, the same effective mass in the barriers, no voltage"),
                     ("tunnel", "resonant", {"V0": "0.3", "a": "2", "w": "5", "m": "0.067"})))
    return out
