"""Texts of the Statistical Physics and Thermodynamics Laboratory window, Turkish and English."""
from __future__ import annotations

from lab_common.texts import COMMON

T = {
    **COMMON,
    "title": ("İstatistiksel Fizik ve Termodinamik Laboratuvarı", "Statistical Physics and Thermodynamics Laboratory"),
    "cmd_hint": ("örnek: Ising başlat · sıcaklık 2,3 · tarama · Wolff", "example: Ising start · temperature 2.3 · scan · Wolff"),
    "ising": ("Ising modeli", "Ising model"),
    "ising_d": ("Kare örgüde mıknatıslanma ve faz geçişi: Monte Carlo ve kesin çözümler.",
                "Magnetisation and the phase transition on a square lattice: Monte Carlo and exact solutions."),
    "kind": ("Deney", "Experiment"),
    "k_lattice": ("Tek sıcaklıkta örgü", "Lattice at one temperature"), "k_scan": ("Sıcaklık taraması", "Temperature scan"),
    "k_exact": ("4×4 örgü: tam sayım", "4×4 lattice: every state"), "k_chain": ("1B zincir: aktarım matrisi", "1D chain: transfer matrix"),
    # fields
    "size_L": ("Örgü kenarı L (spin)", "Lattice side L (spins)"), "temp": ("Sıcaklık T (J/k_B)", "Temperature T (J/k_B)"),
    "field_h": ("Dış alan H (J)", "Outer field H (J)"), "algo": ("Yöntem", "Method"), "a_metropolis": ("Metropolis", "Metropolis"),
    "a_wolff": ("Wolff kümesi", "Wolff cluster"), "a_sw": ("Swendsen–Wang kümeleri", "Swendsen–Wang clusters"), "sweeps": ("Ölçülen tarama sayısı", "Measured sweeps"),
    "t_from": ("T aralığı (baş, son)", "T range (from, to)"), "t_to": ("T bitiş", "T to"), "t_steps": ("Sıcaklık sayısı", "Number of temperatures"),
    # warnings
    "i_wolff_field": ("Küme yöntemleri (Wolff, Swendsen–Wang) burada yalnız H = 0'da çalışır; alan için Metropolis seçin.",
                      "The cluster methods (Wolff, Swendsen–Wang) work here only at H = 0; choose Metropolis for a field."),
    "i_wolff_big": ("Wolff kümesi bu programda L ≤ 96 ile çalışır (saf Python).", "The Wolff cluster algorithm runs with L ≤ 96 in this program (pure Python)."),
    "i_long": ("Bu ayarlarla hesap çok uzun sürer (L² × tarama × sıcaklık sayısı en çok {n:.3g} olabilir).",
               "These settings would take too long (L² × sweeps × temperatures can be at most {n:.3g})."),
    "i_order": ("T aralığının sonu başından büyük olmalı.", "The end of the T range must be larger than its start."),
    # notes: what is a calculation, what is a picture
    "i_note_mc": ("Hesap: {a} Monte Carlo, J = 1, k_B = 1, kenarları dolanan L×L kare örgü; değerler bütün seriden, hatalar 20 "
                  "blokla jackknife ve özilinti süresinden. Gösterim: spinler (açık +1, koyu −1).",
                  "Calculation: {a} Monte Carlo, J = 1, k_B = 1, periodic L×L square lattice; values from the whole series, errors "
                  "from a jackknife over 20 blocks and the autocorrelation time. Picture: the spins (light +1, dark −1)."),
    "i_note_exact": ("Hesap: 4×4 örgünün 65 536 durumunun hepsi sayılır (kesin), yanında aynı örgüde Monte Carlo. Gösterim: Monte Carlo'nun son durumu.",
                     "Calculation: all 65 536 states of the 4×4 lattice are counted (exact), next to Monte Carlo on the same lattice. "
                     "Picture: the last state of the Monte Carlo."),
    "i_note_chain": ("Hesap: 1B Ising zincirinin aktarım matrisinin en büyük özdeğeri (sonsuz zincir, kesin). Gösterim: bu olasılıklarla "
                     "çekilmiş 24 zincir parçası (her satır bir zincir).",
                     "Calculation: the largest eigenvalue of the transfer matrix of the 1D Ising chain (infinite chain, exact). Picture: 24 "
                     "pieces of chain drawn with these probabilities (each row one chain)."),
    "i_tc": ("Kritik sıcaklık T_c = 2/ln(1+√2) = {tc:.6f} (Onsager 1944); T/T_c = {r:.4g}",
             "Critical temperature T_c = 2/ln(1+√2) = {tc:.6f} (Onsager 1944); T/T_c = {r:.4g}"),
    "i_e": ("Enerji/spin ⟨e⟩ = {v:.5f} ± {d:.5f}; sonsuz örgü (Onsager): {x:.5f}", "Energy per spin ⟨e⟩ = {v:.5f} ± {d:.5f}; infinite lattice (Onsager): {x:.5f}"),
    "i_m": ("Mıknatıslanma/spin ⟨|m|⟩ = {v:.5f} ± {d:.5f}; sonsuz örgü (Yang): {x:.5f}", "Magnetisation per spin ⟨|m|⟩ = {v:.5f} ± {d:.5f}; infinite lattice (Yang): {x:.5f}"),
    "i_c": ("Isı sığası/spin c = {v:.4f} ± {d:.4f}; sonsuz örgü (Onsager): {x:.4f}", "Heat capacity per spin c = {v:.4f} ± {d:.4f}; infinite lattice (Onsager): {x:.4f}"),
    "i_e_h": ("Enerji/spin ⟨e⟩ = {v:.5f} ± {d:.5f} (alan terimiyle)", "Energy per spin ⟨e⟩ = {v:.5f} ± {d:.5f} (with the field term)"),
    "i_m_h": ("Mıknatıslanma/spin ⟨|m|⟩ = {v:.5f} ± {d:.5f}; alanda kesin çözüm yoktur", "Magnetisation per spin ⟨|m|⟩ = {v:.5f} ± {d:.5f}; there is no exact solution in a field"),
    "i_c_h": ("Isı sığası/spin c = {v:.4f} ± {d:.4f}", "Heat capacity per spin c = {v:.4f} ± {d:.4f}"),
    "i_chi": ("Alınganlık/spin χ = {v:.4g} ± {d:.2g}; Binder kümülantı U₄ = {u:.4f} ± {du:.4f}", "Susceptibility per spin χ = {v:.4g} ± {d:.2g}; Binder cumulant U₄ = {u:.4f} ± {du:.4f}"),
    "i_tau": ("Özilinti süresi τ: e için {a:.3g}, |m| için {b:.3g} tarama; jackknife blokları {k} tarama.",
              "Autocorrelation time τ: {a:.3g} sweeps for e, {b:.3g} for |m|; jackknife blocks of {k} sweeps."),
    "i_warn_too_short": ("Uyarı: seri, özilinti süresinin 50 katından kısa; c, χ ve U₄ güvenilir değil. Tarama sayısını artırın ya da "
                         "T_c yakınında bir küme yöntemi (Wolff ya da Swendsen–Wang) seçin.",
                         "Warning: the series is shorter than 50 autocorrelation times; c, χ and U₄ cannot be trusted. Use more sweeps, "
                         "or a cluster method (Wolff or Swendsen–Wang) near T_c."),
    "i_warn_block_short": ("Uyarı: bloklar özilinti süresinin 5 katından kısa; c, χ ve U₄'ün hataları olduğundan küçük görünebilir. "
                           "Tarama sayısını artırın ya da bir küme yöntemi (Wolff ya da Swendsen–Wang) seçin.",
                           "Warning: the blocks are shorter than 5 autocorrelation times; the errors of c, χ and U₄ may look smaller "
                           "than they are. Use more sweeps, or a cluster method (Wolff or Swendsen–Wang)."),
    "i_warn_scan": ("Uyarı: {n} sıcaklıkta seri özilinti süresine göre kısa (en uzun τ = {t:.3g} tarama, T = {T:.3f}); oralarda c ve "
                    "χ güvenilir değil. Tarama sayısını artırın ya da bir küme yöntemi (Wolff ya da Swendsen–Wang) seçin.",
                    "Warning: at {n} temperatures the series is short for its autocorrelation time (longest τ = {t:.3g} sweeps at "
                    "T = {T:.3f}); c and χ cannot be trusted there. Use more sweeps, or a cluster method (Wolff or Swendsen–Wang)."),
    "i_finite": ("L = {L}: T_c yakınında sonlu örgünün değerleri sonsuz örgüden ayrılır (ilinti uzunluğu örgüyü aşar).",
                 "L = {L}: near T_c the values of a finite lattice differ from the infinite lattice (the correlation length exceeds the lattice)."),
    "i_scan_peak": ("c en büyük T = {t:.3f}; χ en büyük T = {u:.3f}; sonsuz örgüde T_c = {tc:.4f}. Sonlu L tepeyi kaydırır ve yayar.",
                    "c is largest at T = {t:.3f}; χ is largest at T = {u:.3f}; the infinite lattice has T_c = {tc:.4f}. A finite L shifts and widens the peak."),
    "i_scan_n": ("{n} sıcaklık, L = {L}, sıcaklık başına {s} tarama ({a}).", "{n} temperatures, L = {L}, {s} sweeps per temperature ({a})."),
    "i_exact_row": ("{q}: tam {x:.5f}, Monte Carlo {v:.5f} ± {d:.5f} ({z:+.1f} σ)", "{q}: exact {x:.5f}, Monte Carlo {v:.5f} ± {d:.5f} ({z:+.1f} σ)"),
    "q_e": ("⟨e⟩", "⟨e⟩"), "q_m": ("⟨|m|⟩", "⟨|m|⟩"), "q_c": ("c", "c"),
    "i_chain": ("T = {t:.4g}, H = {h:.4g}: m = {m:.5f}, e = {u:.5f}, c = {c:.5f}, χ = {x:.5g}", "T = {t:.4g}, H = {h:.4g}: m = {m:.5f}, e = {u:.5f}, c = {c:.5f}, χ = {x:.5g}"),
    "i_xi": ("H = 0'da ilinti uzunluğu ξ = −1/ln(tanh(1/T)) = {x:.4g} spin; sonlu her T'de sonludur: 1B zincirde faz geçişi yoktur.",
             "At H = 0 the correlation length is ξ = −1/ln(tanh(1/T)) = {x:.4g} spins; it is finite at every finite T: the 1D chain has no phase transition."),
    "i_running": ("tarama {k}/{n}", "sweep {k}/{n}"),
    "i_point": ("{k}/{n} sıcaklık bitti", "{k}/{n} temperatures done"),
    # plots
    "p_series": ("Tarama başına e ve |m|", "e and |m| per sweep"), "p_hist": ("m'nin dağılımı", "Distribution of m"),
    "p_mt": ("⟨|m|⟩ ve sıcaklık", "⟨|m|⟩ against temperature"), "p_et": ("⟨e⟩ ve sıcaklık", "⟨e⟩ against temperature"),
    "p_ct": ("Isı sığası c", "Heat capacity c"), "p_mh": ("Zincirde m ve alan H", "m against the field H in the chain"),
    "p_cchain": ("Zincirin ısı sığası", "Heat capacity of the chain"), "p_chichain": ("Zincirin alınganlığı (H = 0)", "Susceptibility of the chain (H = 0)"),
    "sweep_ax": ("tarama", "sweep"), "l_e": ("e", "e"), "l_m": ("|m|", "|m|"), "l_yang": ("Yang (sonsuz)", "Yang (infinite)"),
    "l_onsager": ("Onsager (sonsuz)", "Onsager (infinite)"), "l_mc": ("Monte Carlo", "Monte Carlo"), "l_exact": ("4×4 tam", "4×4 exact"),
    "l_this": ("bu T", "this T"), "l_half": ("T/2", "T/2"), "l_double": ("2T", "2T"),
    "cap_lattice": ("L = {L}, T = {t:.4g}, H = {h:.3g}", "L = {L}, T = {t:.4g}, H = {h:.3g}"), "cap_sweep": ("tarama {k}", "sweep {k}"),
    "cap_chain": ("1B zincir, T = {t:.4g}, H = {h:.3g}", "1D chain, T = {t:.4g}, H = {h:.3g}"),
}

HELP = ("""KOMUTLAR (yazın ya da 🎤 / Ctrl+Boşluk ile söyleyin)

  Ising başlat                 sıcaklık 2,3        tarama
  tam sayım                    zincir              Wolff, Swendsen Wang
  alan 0,1                     L 64                Metropolis
  durdur, tekrar, yavaş, hızlı, yakınlaş, uzaklaş, sığdır
  resim kaydet, animasyon kaydet, veri kaydet, rapor kaydet, yeni deney

BİRİMLER: sıcaklık J/k_B, alan J biriminde (J = 1, k_B = 1). Demir için J/k_B kabaca birkaç yüz kelvindir; sayılar
boyutsuzdur ve maddeden maddeye değişen J ile ölçeklenir.

NE GERÇEK, NE YALINLAŞTIRILMIŞ?
• Ising modeli: yalnız en yakın komşular, spin yalnız +1 ya da −1; gerçek mıknatısta spin her yöne dönebilir (Heisenberg),
  komşuluk uzaktır ve örgü kusurludur.
• Monte Carlo: denge örneklemesi kesindir ama sonlu örgüde ve sonlu sürede; T_c yakınında ilinti uzunluğu örgüyü aşar ve
  ortalamalar yavaş yakınsar. Değerler bütün seriden, hatalar bloklarla jackknife ve özilinti süresinden; seri kısaysa
  program uyarır (T_c yakınında küme yöntemleri önerilir).
• Kesin sonuçlar: Onsager (enerji, ısı sığası, T_c) ve Yang (mıknatıslanma) sonsuz kare örgü ve H = 0 içindir.
• 1B zincir: aktarım matrisi kesindir; sonlu sıcaklıkta faz geçişi yoktur.
""", """COMMANDS (type them, or say them with 🎤 / Ctrl+Space)

  Ising start                  temperature 2.3     scan
  every state                  chain               Wolff, Swendsen Wang
  field 0.1                    L 64                Metropolis
  stop, replay, slower, faster, zoom in, zoom out, fit
  save picture, save animation, save data, save report, new experiment

UNITS: temperature in J/k_B, field in J (J = 1, k_B = 1). For iron J/k_B is roughly a few hundred kelvin; the numbers are
dimensionless and scale with J, which differs from material to material.

WHAT IS REAL AND WHAT IS SIMPLIFIED?
• Ising model: nearest neighbours only, a spin is only +1 or −1; in a real magnet a spin can point anywhere (Heisenberg),
  couplings reach further and the lattice has defects.
• Monte Carlo: the equilibrium sampling is exact, but on a finite lattice and for a finite time; near T_c the correlation
  length exceeds the lattice and averages converge slowly. Values come from the whole series, errors from a jackknife over
  blocks and the autocorrelation time; the program warns when the series is short (cluster methods are recommended near T_c).
• Exact results: Onsager (energy, heat capacity, T_c) and Yang (magnetisation) are for the infinite square lattice at H = 0.
• 1D chain: the transfer matrix is exact; there is no phase transition at a finite temperature.
""")


def text(lang: str, key: str, **kw) -> str:
    s = T[key][0 if lang == "tr" else 1]
    return s.format(**kw) if kw else s
