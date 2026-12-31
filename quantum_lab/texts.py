"""Texts of the Quantum Physics Laboratory window, Turkish and English."""
from __future__ import annotations

from lab_common.decimals import shown
from lab_common.texts import COMMON

T = {
    **COMMON,
    "title": ("Kuantum Fiziği Laboratuvarı", "Quantum Physics Laboratory"),
    "cmd_hint": ("örnek: harmonik başlat · çift kuyu · tünelleme · enerji 0,4 · dalga paketi",
                 "example: harmonic start · double well · tunnelling · energy 0.4 · wave packet"),
    "kind": ("Deney", "Experiment"),
    # tab 1: bound states
    "bound": ("Bağlı durumlar", "Bound states"),
    "bound_d": ("Bir boyutta Schrödinger denklemi: altı potansiyelin enerji düzeyleri ve dalga fonksiyonları, kesin sonuçlarla.",
                "The Schrödinger equation in one dimension: energy levels and wave functions of six potentials, against exact results."),
    "k_infinite": ("Sonsuz kuyu", "Infinite well"), "k_finite": ("Sonlu kare kuyu", "Finite square well"),
    "k_harmonic": ("Harmonik salınıcı", "Harmonic oscillator"), "k_double": ("Çift kuyu", "Double well"),
    "k_morse": ("Morse salınıcısı (H₂)", "Morse oscillator (H₂)"), "k_linear": ("Doğrusal potansiyel (duvar + alan)", "Linear potential (wall + field)"),
    "b_L": ("Genişlik L (nm)", "Width L (nm)"), "b_a": ("Genişlik a (nm)", "Width a (nm)"), "b_V0": ("Derinlik V₀ (eV)", "Depth V₀ (eV)"),
    "b_hw": ("ħω (eV)", "ħω (eV)"), "b_V0d": ("Engel V₀ (eV)", "Barrier V₀ (eV)"), "b_b": ("Minimumlar ±b (nm)", "Minima at ±b (nm)"),
    "b_D": ("Derinlik D (eV)", "Depth D (eV)"), "b_alpha": ("α (1/nm)", "α (1/nm)"), "b_F": ("Eğim F (eV/nm)", "Slope F (eV/nm)"),
    "b_m": ("Kütle m (mₑ)", "Mass m (mₑ)"),
    "b_pair_finite": ("a (nm), V₀ (eV)", "a (nm), V₀ (eV)"), "b_pair_double": ("V₀ (eV), b (nm)", "V₀ (eV), b (nm)"),
    "b_pair_morse": ("D (eV), α (1/nm)", "D (eV), α (1/nm)"),
    "cap_infinite": ("Sonsuz kuyu", "Infinite well"), "cap_finite": ("Sonlu kare kuyu", "Finite square well"),
    "cap_harmonic": ("Harmonik salınıcı", "Harmonic oscillator"), "cap_double": ("Çift kuyu V₀((x/b)² − 1)²", "Double well V₀((x/b)² − 1)²"),
    "cap_morse": ("Morse: D(1 − e^(−αx))²", "Morse: D(1 − e^(−αx))²"), "cap_linear": ("Duvar ve V = Fx", "Wall and V = Fx"),
    "cap_levels": ("{n} düzey, ψₙ kendi düzeyinde", "{n} levels, ψₙ drawn on its level"),
    "cap_super": ("beyaz: |(ψ₀+ψ₁)/√2|², t = {t:.3g} fs, ⟨x⟩ = {x:.4g} nm", "white: |(ψ₀+ψ₁)/√2|², t = {t:.3g} fs, ⟨x⟩ = {x:.4g} nm"),
    "p_levels": ("Enerji düzeyleri", "Energy levels"), "p_psi": ("Dalga fonksiyonları ψₙ(x)", "Wave functions ψₙ(x)"),
    "p_xt": ("⟨x⟩(t), (ψ₀+ψ₁)/√2", "⟨x⟩(t), (ψ₀+ψ₁)/√2"),
    "l_numeric": ("sayısal", "numerical"), "l_exact": ("kesin", "exact"), "l_formula": ("kapalı biçim", "closed form"),
    "l_cn": ("Crank–Nicolson", "Crank–Nicolson"),
    "i_note_bound": ("Hesap: −(ħ²/2m)ψ″ + Vψ = Eψ, sonlu farklar (iki ızgara, Richardson); ⟨x⟩(t) ayrıca Crank–Nicolson ile. "
                     "Gösterim: potansiyel, düzeyler, düzeyinde ψₙ, beyaz |Ψ(x, t)|².",
                     "Calculation: −(ħ²/2m)ψ″ + Vψ = Eψ, finite differences (two grids, Richardson); ⟨x⟩(t) also by Crank–Nicolson. "
                     "Picture: the potential, the levels, ψₙ on its level, |Ψ(x, t)|² in white."),
    "i_levels": ("Eₙ (eV): {v}", "Eₙ (eV): {v}"),
    "i_exact_infinite": ("Kesin n²π²ħ²/(2mL²); en büyük bağıl fark {r:.1e}", "Exact n²π²ħ²/(2mL²); largest relative difference {r:.1e}"),
    "i_exact_finite": ("Kesin: k·tan(ka/2) = κ ve −k·cot(ka/2) = κ kökleri; en büyük bağıl fark {r:.1e}",
                       "Exact: roots of k·tan(ka/2) = κ and −k·cot(ka/2) = κ; largest relative difference {r:.1e}"),
    "i_exact_harmonic": ("Kesin ħω(n + ½); en büyük bağıl fark {r:.1e}", "Exact ħω(n + ½); largest relative difference {r:.1e}"),
    "i_exact_morse": ("Kesin ħω(n+½) − [ħω(n+½)]²/(4D); en büyük bağıl fark {r:.1e}", "Exact ħω(n+½) − [ħω(n+½)]²/(4D); largest relative difference {r:.1e}"),
    "i_exact_linear": ("Kesin (ħ²F²/2m)^(1/3)·|aₙ| (Airy sıfırları); en büyük bağıl fark {r:.1e}",
                       "Exact (ħ²F²/2m)^(1/3)·|aₙ| (zeros of Airy); largest relative difference {r:.1e}"),
    "i_exact_double": ("Çift kuyunun kapalı çözümü yoktur; testler başka bir yöntemle (atış) sınar.",
                       "The double well has no closed solution; the tests check it by another method (shooting)."),
    "i_finite": ("{n} bağlı düzey (z₀ = {z:.3g}: ⌈2z₀/π⌉); ψ₀ dışarıda 1/κ = {d:.3g} nm ile söner",
                 "{n} bound levels (z₀ = {z:.3g}: ⌈2z₀/π⌉); outside, ψ₀ decays over 1/κ = {d:.3g} nm"),
    "i_harmonic": ("Aralık ħω = {w:.4g} eV, sıfır nokta enerjisi ħω/2; salınıcı uzunluğu √(ħ/mω) = {l:.4g} nm",
                   "Spacing ħω = {w:.4g} eV, zero-point energy ħω/2; oscillator length √(ħ/mω) = {l:.4g} nm"),
    "i_double": ("Tünel yarılması ΔE = E₁ − E₀ = {d:.4g} eV; parçacık bir kuyudan ötekine h/(2ΔE) = {s:.4g} fs'de geçer",
                 "Tunnel splitting ΔE = E₁ − E₀ = {d:.4g} eV; the particle moves from one well to the other in h/(2ΔE) = {s:.4g} fs"),
    "i_morse": ("ħω = {w:.4g} eV ({c:.0f} cm⁻¹); {n} bağlı düzey; ayrışma enerjisi D − E₀ = {d:.4g} eV",
                "ħω = {w:.4g} eV ({c:.0f} cm⁻¹); {n} bound levels; dissociation energy D − E₀ = {d:.4g} eV"),
    "i_linear": ("Uzunluk ölçeği (ħ²/2mF)^(1/3) = {l:.4g} nm; Eₙ, F^(2/3) ile büyür", "Length scale (ħ²/2mF)^(1/3) = {l:.4g} nm; Eₙ grows as F^(2/3)"),
    "i_infinite": ("E₁/E₀ = {r:.6g} (kesin 4): düzeyler n² ile büyür", "E₁/E₀ = {r:.6g} (exact 4): the levels grow as n²"),
    "i_super": ("(ψ₀+ψ₁)/√2: dönem h/(E₁−E₀) = {T:.4g} fs, ⟨x⟩ genliği {a:.3g} nm; Crank–Nicolson farkı {d:.1e} nm, norm {n:.0e}",
                "(ψ₀+ψ₁)/√2: period h/(E₁−E₀) = {T:.4g} fs, ⟨x⟩ amplitude {a:.3g} nm; Crank–Nicolson differs by {d:.1e} nm, norm {n:.0e}"),
    "i_one_level": ("Tek bağlı düzey var: üst üste binme için kuyuyu derinleştirin ya da genişletin.",
                    "There is only one bound level: make the well deeper or wider for a superposition."),
    # tab 2: tunnelling
    "tunnel": ("Tünelleme", "Tunnelling"),
    "tunnel_d": ("Engelden geçiş: aktarım matrisi, rezonanslı tünelleme ve zaman içinde bir dalga paketi.",
                 "Through a barrier: transfer matrices, resonant tunnelling and a wave packet in time."),
    "k_barrier": ("Dikdörtgen engel", "Rectangular barrier"),
    "k_resonant": ("Çift engel (rezonans)", "Double barrier (resonance)"), "k_packet": ("Dalga paketi", "Wave packet"),
    "t_pair_b": ("Engel V₀ (eV), a (nm)", "Barrier V₀ (eV), a (nm)"), "t_pair_d": ("V₀ (eV), a, kuyu w (nm)", "V₀ (eV), a, well w (nm)"),
    "t_pair_p": ("E₀ (eV), σ (nm)", "E₀ (eV), σ (nm)"),
    "t_E": ("Enerji E (eV)", "Energy E (eV)"), "t_V0": ("Engel V₀ (eV)", "Barrier V₀ (eV)"), "t_a": ("Engel genişliği a (nm)", "Barrier width a (nm)"),
    "t_w": ("Kuyu genişliği w (nm)", "Well width w (nm)"), "t_E0": ("Paket enerjisi E₀ (eV)", "Packet energy E₀ (eV)"),
    "t_sigma": ("Paket genişliği σ (nm)", "Packet width σ (nm)"),
    "t_too_long": ("Bu ayarlarla hesap çok uzun sürer: E₀'ı büyütün ya da σ'yı küçültün.", "These settings would take too long: raise E₀ or make σ smaller."),
    "t_too_coarse": ("Izgara bu enerjiye göre kaba: E₀'ı küçültün.", "The grid is too coarse for this energy: lower E₀."),
    "cap_barrier": ("Dikdörtgen engel: Re ψ(x)e^(−iEt/ħ) ve |ψ|", "Rectangular barrier: Re ψ(x)e^(−iEt/ħ) and |ψ|"),
    "cap_resonant": ("Çift engel: Re ψ(x)e^(−iEt/ħ) ve |ψ|", "Double barrier: Re ψ(x)e^(−iEt/ħ) and |ψ|"),
    "cap_T": ("T = {T:.5g}", "T = {T:.5g}"), "cap_packet": ("Gauss dalga paketi, |ψ(x, t)|²", "Gaussian wave packet, |ψ(x, t)|²"),
    "cap_time": ("t = {t:.4g} fs", "t = {t:.4g} fs"), "cap_lr": ("solda {l:.4f}, sağda {r:.4f}", "left {l:.4f}, right {r:.4f}"),
    "p_TE": ("Geçiş olasılığı T(E)", "Transmission T(E)"), "p_Ta": ("T ve engel genişliği a", "T against the barrier width a"),
    "p_dens": ("|ψ(x)|², gelen dalga 1", "|ψ(x)|², incoming wave 1"), "p_zoom": ("İlk rezonans: Breit–Wigner", "First resonance: Breit–Wigner"),
    "p_dens2": ("|ψ(x)|²: rezonansta ve E'de", "|ψ(x)|²: at the resonance and at E"), "p_lr": ("Soldaki ve sağdaki olasılık", "Probability left and right"),
    "p_spec": ("Paketin enerjileri ve T(E)", "Energies of the packet and T(E)"), "p_final": ("Son anda |ψ|²", "|ψ|² at the end"),
    "l_tm": ("aktarım matrisi", "transfer matrix"), "l_thick": ("kalın engel: 16E(V₀−E)/V₀²·e^(−2κa)", "thick barrier: 16E(V₀−E)/V₀²·e^(−2κa)"),
    "l_bw": ("Breit–Wigner", "Breit–Wigner"), "l_atres": ("rezonansta", "at the resonance"), "l_atE": ("E'de", "at E"),
    "l_left": ("solda (yansıyan)", "left (reflected)"), "l_right": ("sağda (geçen)", "right (transmitted)"),
    "l_expected": ("∫T(E)|φ(E)|²", "∫T(E)|φ(E)|²"), "l_weight": ("|φ(E)|² (tepe 1)", "|φ(E)|² (peak 1)"),
    "i_note_barrier": ("Hesap: parça parça sabit potansiyelde aktarım matrisi, kapalı formülle karşılaştırılır. "
                       "Gösterim: E'deki durağan dalganın gerçel kısmı ve zarfı |ψ|.",
                       "Calculation: transfer matrices for a piecewise constant potential, compared with the closed formula. "
                       "Picture: the real part of the stationary wave at E and its envelope |ψ|."),
    "i_T": ("T(E) = {T:.6g}; kapalı formül {x:.6g} (fark {d:.0e})", "T(E) = {T:.6g}; closed formula {x:.6g} (difference {d:.0e})"),
    "i_RT": ("R = {r:.6g}; R + T − 1 = {s:.0e} (olasılık akımı korunur)", "R = {r:.6g}; R + T − 1 = {s:.0e} (the probability current is conserved)"),
    "i_kappa": ("Engelin içinde κ = {k:.4g} nm⁻¹, 1/κ = {d:.3g} nm; 2κa = {x:.3g}", "Inside the barrier κ = {k:.4g} nm⁻¹, 1/κ = {d:.3g} nm; 2κa = {x:.3g}"),
    "i_above": ("E > V₀: engel üstünden geçiş; k′a/π = {n:.3g} tam sayı olunca T = 1", "E > V₀: passing over the barrier; T = 1 when k′a/π = {n:.3g} is a whole number"),
    "i_unit_E": ("E = {e:.4g} eV için de Broglie dalga boyu λ = {l:.4g} nm", "de Broglie wavelength at E = {e:.4g} eV: λ = {l:.4g} nm"),
    "i_note_double": ("Hesap: beş bölgede aktarım matrisi; rezonanslar T'nin tepeleri, genişlik yarı yükseklikten. "
                      "Gösterim: E'deki durağan dalga.",
                      "Calculation: transfer matrices over five regions; the resonances are the peaks of T, the width at half height. "
                      "Picture: the stationary wave at E."),
    "i_res": ("Rezonanslar (eV): {e}; ilkinde T = {t:.6f}", "Resonances (eV): {e}; T = {t:.6f} at the first"),
    "i_well": ("Duvarları kalın kuyunun düzeyleri (eV): {e}", "Levels of the well with thick walls (eV): {e}"),
    "i_gamma": ("Γ = {g:.4g} meV, ömür ħ/Γ = {tau:.4g} fs; ±4Γ içinde Breit–Wigner'dan en büyük sapma {b:.1e}",
                "Γ = {g:.4g} meV, lifetime ħ/Γ = {tau:.4g} fs; largest departure from Breit–Wigner within ±4Γ {b:.1e}"),
    "i_nores": ("V₀'ın 1,5 katına kadar T > 0,5 olan rezonans yok.", "No resonance with T > 0.5 up to 1.5 V₀."),
    "i_TE": ("E = {e:.4g} eV'ta T = {T:.5g}", "At E = {e:.4g} eV, T = {T:.5g}"),
    "i_note_packet": ("Hesap: Crank–Nicolson (birim dönüşümlü, Δt²), ızgaranın uçlarında ψ = 0; beklenen geçiş T(E)'nin paketin "
                      "enerjileriyle ortalaması. Gösterim: |ψ(x, t)|².",
                      "Calculation: Crank–Nicolson (unitary, Δt²), ψ = 0 at the ends of the grid; the expected transmission is T(E) "
                      "averaged over the packet's energies. Picture: |ψ(x, t)|²."),
    "i_trans": ("Geçen olasılık {c:.5f}; ∫T|φ|² = {e:.5f} (fark {d:+.1e})", "Transmitted probability {c:.5f}; ∫T|φ|² = {e:.5f} (difference {d:+.1e})"),
    "i_norm": ("Norm değişimi |∫|ψ|² − 1| = {n:.1e}", "Change of the norm |∫|ψ|² − 1| = {n:.1e}"),
    "i_vg": ("Grup hızı {v:.3g} nm/fs; {s} adım, Δt = {dt:.3g} fs; {g} nokta, h = {h:.3g} nm",
             "Group velocity {v:.3g} nm/fs; {s} steps, Δt = {dt:.3g} fs; {g} points, h = {h:.3g} nm"),
}

HELP = ("""KOMUTLAR (Ctrl+K kutusuna yazın ya da 🎤 / Ctrl+Boşluk ile söyleyin)

  bağlı durumlar               sonsuz kuyu           sonlu kuyu, derinlik 2, genişlik 1
  harmonik, ħω 0,5             çift kuyu             morse, doğrusal
  kütle 0,067                  tünelleme, engel      enerji 0,5, yükseklik 1
  çift engel, rezonans         dalga paketi          sigma 3
  durdur, tekrar, yavaş, hızlı, yakınlaş, uzaklaş, sığdır
  resim kaydet, animasyon kaydet, veri kaydet, rapor kaydet, yeni deney

BİRİMLER: x nm, E eV, kütle elektron kütlesi mₑ cinsinden; ħ²/(2mₑ) = 0,0380998 eV·nm² (CODATA 2018). Yarı iletkende
etkin kütle girilebilir (GaAs: 0,067).

NE GERÇEK, NE YALINLAŞTIRILMIŞ?
• Bir boyut, tek parçacık, zamandan bağımsız potansiyel; spin ve göreli etkiler yok.
• Bağlı durumlar: sonlu farklar sonsuz uzunlukta potansiyeli sonlu bir pencerede çözer (uçlarda ψ = 0). Pencere, en üst
  düzeyin söndüğü yerin çok ötesindedir; sayısal sonuç kesin formüllerle ve bir atış yöntemiyle sınanır.
• Morse salınıcısı H₂ için: D ve ħω ölçülmüş değerlerden (Huber ve Herzberg 1979); gerçek molekülde dönme ve iki boyut vardır.
• Tünelleme: potansiyel parça parça sabittir; gerçek bir yarı iletken yapıda (GaAs/AlGaAs) etkin kütle engelde başkadır,
  sınırlar keskin değildir ve elektronlar saçılır; uygulanan gerilim potansiyeli eğer.
• Dalga paketi: ızgaranın uçlarında duvar vardır; paket o duvarlara varmadan hesap biter.
""", """COMMANDS (type them in the Ctrl+K box, or say them with 🎤 / Ctrl+Space)

  bound states                 infinite well         finite well, depth 2, width 1
  harmonic, ħω 0.5             double well           morse, linear
  mass 0.067                   tunnelling, barrier   energy 0.5, height 1
  double barrier, resonance    wave packet           sigma 3
  stop, replay, slower, faster, zoom in, zoom out, fit
  save picture, save animation, save data, save report, new experiment

UNITS: x in nm, E in eV, the mass in electron masses mₑ; ħ²/(2mₑ) = 0.0380998 eV·nm² (CODATA 2018). An effective mass can be
entered for a semiconductor (GaAs: 0.067).

WHAT IS REAL AND WHAT IS SIMPLIFIED?
• One dimension, one particle, a potential that does not change in time; no spin and no relativity.
• Bound states: finite differences solve a potential of infinite extent in a finite window (ψ = 0 at its ends). The window
  reaches far beyond where the highest level has died away; the numbers are checked against exact formulas and a shooting method.
• The Morse oscillator is for H₂: D and ħω from measured values (Huber and Herzberg 1979); a real molecule also rotates and is
  not one-dimensional.
• Tunnelling: the potential is piecewise constant; in a real semiconductor structure (GaAs/AlGaAs) the effective mass differs in
  the barrier, the interfaces are not sharp and the electrons scatter; an applied voltage tilts the potential.
• Wave packet: the grid has walls at its ends; the calculation ends before the packet reaches them.
""")

# the fields that stand behind one name in the experiment files, each with a row, a name and a unit of its own in the form
T.update({
    "t_pair_b.1": ("Engel yüksekliği V₀ (eV)", "Barrier height V₀ (eV)"), "t_pair_b.2": ("Engel genişliği a (nm)", "Barrier width a (nm)"),
    "t_pair_d.1": ("Engel yüksekliği V₀ (eV)", "Barrier height V₀ (eV)"), "t_pair_d.2": ("Engel genişliği a (nm)", "Barrier width a (nm)"),
    "t_pair_d.3": ("Kuyu genişliği w (nm)", "Well width w (nm)"),
    "t_pair_p.1": ("Ortalama enerji E₀ (eV)", "Mean energy E₀ (eV)"), "t_pair_p.2": ("Paket genişliği σ (nm)", "Packet width σ (nm)"),
    "b_pair_finite.1": ("Genişlik a (nm)", "Width a (nm)"), "b_pair_finite.2": ("Derinlik V₀ (eV)", "Depth V₀ (eV)"),
    "b_pair_double.1": ("Engel V₀ (eV)", "Barrier V₀ (eV)"), "b_pair_double.2": ("Çukurların yeri ±b (nm)", "Place of the wells ±b (nm)"),
    "b_pair_morse.1": ("Derinlik D (eV)", "Depth D (eV)"), "b_pair_morse.2": ("Diklik α (1/nm)", "Steepness α (1/nm)"),
})

# what a field means, shown under the mouse beside its unit and the values it takes
T.update({
    "b_m.tip": ("elektron kütlesi birimiyle; yarı iletkende etkin kütle (GaAs: 0,067)", "in electron masses; the effective mass in a semiconductor (GaAs: 0.067)"),
    "t_pair_p.2.tip": ("geniş paket daha dar enerji dağılımı demektir", "a wide packet means a narrow spread of energies"),
})


def text(lang: str, key: str, **kw) -> str:
    s = T[key][0 if lang == "tr" else 1]
    return shown(s.format(**kw), lang) if kw else s
