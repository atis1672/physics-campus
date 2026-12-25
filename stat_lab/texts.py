"""Texts of the Statistical Physics and Thermodynamics Laboratory window, Turkish and English."""
from __future__ import annotations

from lab_common.texts import COMMON

T = {
    **COMMON,
    "title": ("İstatistiksel Fizik ve Termodinamik Laboratuvarı", "Statistical Physics and Thermodynamics Laboratory"),
    "cmd_hint": ("örnek: Ising başlat · sıcaklık 2,3 · rastgele yürüyüş · boyut 3", "example: Ising start · temperature 2.3 · random walk · dimension 3"),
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
    # tab 2: random walk and diffusion
    "walk": ("Rastgele yürüyüş ve difüzyon", "Random walk and diffusion"),
    "walk_d": ("Yürüyücülerin yayılması, başlangıca dönüş ve difüzyon denklemi: Monte Carlo, sayısal çözüm ve kesin sonuçlar.",
               "How walkers spread, return to the start, and the diffusion equation: Monte Carlo, a numerical solution and exact results."),
    "k_walk": ("Yürüyücüler: ⟨r²⟩ ve D", "Walkers: ⟨r²⟩ and D"), "k_return": ("Başlangıca dönüş (Pólya)", "Return to the origin (Pólya)"),
    "k_diffusion": ("Difüzyon denklemi", "Diffusion equation"),
    "w_dim": ("Boyut d", "Dimension d"), "w_d1": ("1B", "1D"), "w_d2": ("2B", "2D"), "w_d3": ("3B", "3D"),
    "w_step": ("Adım", "Step"), "w_lattice": ("örgüde birim adım", "unit step on a lattice"), "w_gauss": ("Gauss adım (her bileşen σ = 1)", "Gaussian step (each component σ = 1)"),
    "w_steps": ("Adım sayısı n", "Number of steps n"), "w_walkers": ("Yürüyücü sayısı", "Number of walkers"),
    "w_bc": ("Uçlar", "Ends"), "w_absorbing": ("soğuran (u = 0)", "absorbing (u = 0)"), "w_reflecting": ("yansıtan (∂u/∂x = 0)", "reflecting (∂u/∂x = 0)"),
    "w_start": ("Başlangıç", "Start"), "w_peak": ("ortada dar tepe", "narrow peak in the middle"), "w_stepfn": ("sol yarı dolu (basamak)", "left half full (step)"),
    "w_D": ("Difüzyon katsayısı D", "Diffusion coefficient D"), "w_length": ("Uzunluk L", "Length L"), "w_points": ("Izgara noktası", "Grid points"),
    "w_tend": ("Son zaman t", "End time t"), "w_dt": ("Zaman adımı Δt", "Time step Δt"),
    "w_long": ("Bu ayarlarla hesap çok uzun sürer (yürüyücü × adım × d en çok {n:.3g} olabilir).",
               "These settings would take too long (walkers × steps × d can be at most {n:.3g})."),
    "w_many_steps": ("Zaman adımı çok küçük: en çok 2 milyon adım.", "The time step is too small: at most 2 million steps."),
    "i_note_walk": ("Hesap: yürüyücüler birbirinden bağımsız Monte Carlo; ⟨r²⟩'nin hatası r²'nin yürüyücüler arası yayılımı / √N, "
                    "⟨x⁴⟩/⟨x²⟩²'ninki 100 grupla jackknife. Gösterim: ilk yürüyücülerin yolları (1B'de x zamana karşı, 3B'de x–y izdüşümü), "
                    "sonunda bütün yürüyücülerin vardığı yerler gri.",
                    "Calculation: independent walkers, Monte Carlo; the error of ⟨r²⟩ is the spread of r² over the walkers / √N, that of "
                    "⟨x⁴⟩/⟨x²⟩² a jackknife over 100 groups. Picture: the paths of the first walkers (in 1D x against time, in 3D the x–y "
                    "projection), at the end where all walkers arrived in grey."),
    "i_msd": ("n = {n} adımdan sonra ⟨r²⟩ = {v:.5g} ± {dv:.3g}; kesin {x:.5g}", "After n = {n} steps ⟨r²⟩ = {v:.5g} ± {dv:.3g}; exact {x:.5g}"),
    "i_D": ("D = ⟨r²⟩/(2dn) = {v:.5f} ± {dv:.5f}; kesin {x:.5f} ({z:+.1f} σ; Einstein 1905, adım başına birim zaman)",
            "D = ⟨r²⟩/(2dn) = {v:.5f} ± {dv:.5f}; exact {x:.5f} ({z:+.1f} σ; Einstein 1905, one step per unit time)"),
    "i_kurt": ("Bir koordinatın ⟨x⁴⟩/⟨x²⟩² = {v:.4f} ± {dv:.4f}; kesin {x:.4f} (Gauss dağılımında 3: merkezi limit teoremi)",
               "⟨x⁴⟩/⟨x²⟩² of one coordinate = {v:.4f} ± {dv:.4f}; exact {x:.4f} (3 for a Gaussian: the central limit theorem)"),
    "i_note_return": ("Hesap: her yürüyücünün başlangıca ilk dönüş adımı, Monte Carlo (hata ikiterimli); kesin eğri u_2m'den yenileme "
                      "denklemiyle (Feller). Gösterim: sekiz örnek yol (3B'de x–y izdüşümü), daire başlangıç.",
                      "Calculation: the step of each walker's first return to the origin, Monte Carlo (binomial error); the exact curve "
                      "from u_2m through the renewal equation (Feller). Picture: eight sample paths (in 3D the x–y projection), the circle "
                      "is the origin."),
    "i_ret": ("{n} adım içinde dönenler: {v:.4f} ± {dv:.4f}; kesin {x:.4f} ({z:+.1f} σ)", "Returned within {n} steps: {v:.4f} ± {dv:.4f}; exact {x:.4f} ({z:+.1f} σ)"),
    "i_ret_limit": ("Sonsuz adımda dönme olasılığı (d = {d}): {x:.6f}", "Probability to return at all (d = {d}): {x:.6f}"),
    "i_polya": ("Pólya (1921): 1B ve 2B'de yürüyücü er geç döner, 3B'de yalnız %34'ü (Watson 1939: 0,340537).",
                "Pólya (1921): in 1D and 2D a walker comes back sooner or later, in 3D only 34 % do (Watson 1939: 0.340537)."),
    "i_note_diff": ("Hesap: ∂u/∂t = D ∂²u/∂x², Crank–Nicolson (ilk adım dört örtük Euler çeyrek adımı), uzay ve zamanda ikinci dereceden; "
                    "kesin çözüm görüntüler yöntemiyle. Gösterim: u(x, t), x yatay, zaman aşağı.",
                    "Calculation: ∂u/∂t = D ∂²u/∂x², Crank–Nicolson (the first step four implicit Euler quarter steps), second order in "
                    "space and time; the exact solution by the method of images. Picture: u(x, t), x across, time down."),
    "i_grid": ("Izgara h = {h:.4g}, Δt = {dt:.4g}, DΔt/h² = {r:.3g} (Crank–Nicolson her değerde kararlıdır)",
               "Grid h = {h:.4g}, Δt = {dt:.4g}, DΔt/h² = {r:.3g} (Crank–Nicolson is stable for every value)"),
    "i_err": ("Kesin çözümden L2 sapma: sonda {e:.3g}, en büyük {m:.3g}", "L2 deviation from the exact solution: {e:.3g} at the end, {m:.3g} at most"),
    "i_mass": ("∫u dx sonda {v:.6g}; kesin {x:.6g} (yansıtan uçlarda korunur, soğuranlarda azalır)",
               "∫u dx at the end {v:.6g}; exact {x:.6g} (kept with reflecting ends, lost through absorbing ones)"),
    "i_spread": ("Yayılma uzunluğu √(2Dt) = {s:.4g}", "Spreading length √(2Dt) = {s:.4g}"),
    "p_msd": ("Ortalama kare yer değiştirme", "Mean square displacement"), "p_end": ("x'in dağılımı, sonda", "Distribution of x at the end"),
    "p_kurt": ("x'in dağılımı Gauss'a yaklaşır", "The distribution of x approaches a Gaussian"),
    "p_ret": ("n adım içinde dönme olasılığı", "Probability of a return within n steps"),
    "p_first": ("İlk dönüş adımının dağılımı", "Distribution of the step of first return"), "p_first_y": ("adım başına olasılık", "probability per step"),
    "p_polya": ("Uzun yürüyüşte F(n)", "F(n) for long walks"),
    "p_profile": ("u(x) bu anda", "u(x) at this time"), "p_err": ("Kesin çözümden sapma", "Deviation from the exact solution"), "p_err_y": ("L2 sapma", "L2 deviation"),
    "p_mass": ("∫u dx", "∫u dx"), "p_mass_y": ("∫u dx", "∫u dx"),
    "step_ax": ("adım", "step"), "time_ax": ("t", "t"),
    "l_kesin": ("kesin", "exact"), "l_exact_msd": ("kesin ⟨r²⟩", "exact ⟨r²⟩"), "l_walkers": ("yürüyücüler", "walkers"),
    "l_walkers_d": ("yürüyücüler, {d}B", "walkers, {d}D"), "l_dexact": ("kesin, {d}B", "exact, {d}D"),
    "l_binomial": ("ikiterimli (kesin)", "binomial (exact)"), "l_gauss": ("Gauss (merkezi limit)", "Gaussian (central limit)"),
    "l_cn": ("Crank–Nicolson", "Crank–Nicolson"), "l_start": ("başlangıç", "start"),
    "l_walkers_bins": ("yürüyücüler (aralıklı)", "walkers (binned)"), "l_l2": ("L2", "L2"),
    "cap_walk": ("{d}B, {a}", "{d}D, {a}"), "cap_walkers": ("{m} yürüyücü", "{m} walkers"), "cap_step": ("adım {k}/{n}", "step {k}/{n}"),
    "cap_return": ("{d}B örgü, {m} yürüyücü", "{d}D lattice, {m} walkers"),
    "cap_diff": ("{b} uçlar", "{b} ends"), "cap_diff2": ("D = {D:g}, L = {L:g}", "D = {D:g}, L = {L:g}"), "cap_time": ("t = {t:.4g}", "t = {t:.4g}"),
    "a_lattice": ("örgü adımı", "lattice steps"), "a_gauss": ("Gauss adımı", "Gaussian steps"), "s_peak": ("tepe", "peak"), "s_step": ("basamak", "step"),
    "b_absorbing": ("soğuran", "absorbing"), "b_reflecting": ("yansıtan", "reflecting"),
    # tab 3: quantum distributions
    "qstat": ("Kuantum dağılımları", "Quantum distributions"),
    "qstat_d": ("Fermi, Bose ve klasik ideal gaz, tuzakta Bose–Einstein yoğuşması ve kara cisim ışıması: kesin hesaplar.",
                "The ideal Fermi, Bose and classical gases, Bose–Einstein condensation in a trap and black-body radiation: exact calculations."),
    "k_gas": ("İdeal kuantum gazı", "Ideal quantum gas"), "k_trap": ("Tuzakta Bose yoğuşması", "Bose condensation in a trap"),
    "k_blackbody": ("Kara cisim ışıması", "Black-body radiation"),
    "q_stat": ("İstatistik", "Statistics"), "q_fd": ("Fermi–Dirac", "Fermi–Dirac"), "q_be": ("Bose–Einstein", "Bose–Einstein"),
    "q_mb": ("Maxwell–Boltzmann", "Maxwell–Boltzmann"),
    "q_t": ("Sıcaklık T/T_F", "Temperature T/T_F"), "q_N": ("Atom sayısı N", "Number of atoms N"),
    "q_t_trap": ("Sıcaklık T/T_c", "Temperature T/T_c"), "q_TK": ("Sıcaklık T (K)", "Temperature T (K)"),
    "i_note_gas": ("Hesap: 3B kutuda ideal gaz, üçü de spinsiz ve aynı yoğunlukta; μ Fermi–Dirac ve Bose–Einstein integrallerinden, E, P ve C "
                   "aynı integrallerden (kesin). T ve enerji T_F biriminde (bozonlar T_c = {tc:.4f} T_F'de yoğuşur). Gösterim: eşit düzeyler; "
                   "on nokta bir parçacık, dolu düzey okla ve ⟨n⟩ ile biter; bozonlarda alttaki çubuk N₀/N; kesikli kırmızı çizgi μ.",
                   "Calculation: ideal gas in a 3D box, all three spinless at one density; μ from the Fermi–Dirac and Bose–Einstein integrals, "
                   "E, P and C from the same integrals (exact). T and energy in units of T_F (bosons condense at T_c = {tc:.4f} T_F). Picture: "
                   "equal levels; ten dots are one particle, a fuller level ends in an arrow and ⟨n⟩; for bosons the bottom bar is N₀/N; "
                   "dashed red line: μ."),
    "i_gas_mu": ("μ = {m:.5f} kT_F; μ/kT = {e:.5f}", "μ = {m:.5f} kT_F; μ/kT = {e:.5f}"),
    "i_gas_e": ("E/N = {e:.5f} kT_F = {k:.5f} kT; P/nkT = {p:.5f}", "E/N = {e:.5f} kT_F = {k:.5f} kT; P/nkT = {p:.5f}"),
    "i_gas_c": ("Isı sığası C/Nk = {c:.5f} (klasik gazda 3/2)", "Heat capacity C/Nk = {c:.5f} (3/2 for the classical gas)"),
    "i_sommerfeld": ("Sommerfeld açılımı (T ≪ T_F): μ/E_F ≈ {m:.5f}, C/Nk ≈ {c:.5f}", "Sommerfeld expansion (T ≪ T_F): μ/E_F ≈ {m:.5f}, C/Nk ≈ {c:.5f}"),
    "i_bec": ("Yoğuşan oran N₀/N = 1 − (T/T_c)^(3/2) = {n:.5f} (T_c = {tc:.4f} T_F); T_c'de C/Nk = 15ζ(5/2)/(4ζ(3/2)) = {c:.5f}",
              "Condensed fraction N₀/N = 1 − (T/T_c)^(3/2) = {n:.5f} (T_c = {tc:.4f} T_F); at T_c C/Nk = 15ζ(5/2)/(4ζ(3/2)) = {c:.5f}"),
    "i_classical": ("Klasik gazda nλ³ = {l:.4g}; nλ³ ≳ 1 olunca kuantum etkileri önemlidir", "For the classical gas nλ³ = {l:.4g}; quantum effects matter once nλ³ ≳ 1"),
    "i_note_trap": ("Hesap: izotropik harmonik tuzakta N bozon (ħω = 1); kanonik bölüşüm fonksiyonu özyinelemeyle kesin (Borrmann–Franke), "
                    "büyük kanonik toplam aynı ortalama N ile, ısı sığası ln Z'nin ikinci türevinden. Gösterim: bulutun sütun yoğunluğu "
                    "(yoğuşma dar tepe, ısıl atomlar geniş bulut).",
                    "Calculation: N bosons in an isotropic harmonic trap (ħω = 1); the canonical partition function exactly by the recursion "
                    "(Borrmann–Franke), the grand canonical sum at the same mean N, the heat capacity from the second derivative of ln Z. "
                    "Picture: the column density of the cloud (the condensate a narrow peak, the thermal atoms a wide cloud)."),
    "i_trap_tc": ("N = {n}: kT_c = ħω (N/ζ(3))^(1/3) = {tc:.4f} ħω (termodinamik limit)", "N = {n}: kT_c = ħω (N/ζ(3))^(1/3) = {tc:.4f} ħω (thermodynamic limit)"),
    "i_trap_n0": ("N₀/N: kanonik {c:.5f}, büyük kanonik {g:.5f}, limit 1 − t³ = {l:.5f}, sonlu N düzeltmesiyle {f:.5f}",
                  "N₀/N: canonical {c:.5f}, grand canonical {g:.5f}, limit 1 − t³ = {l:.5f}, with the finite-N correction {f:.5f}"),
    "i_trap_c": ("C/Nk: kanonik {c:.4f}, büyük kanonik {g:.4f}", "C/Nk: canonical {c:.4f}, grand canonical {g:.4f}"),
    "i_note_body": ("Hesap: Planck yasası (CODATA sabitleri), tepeler Lambert W ile kesin, toplam ışınım sayısal integralle σT⁴'e karşı. "
                    "Gösterim: disk cismin renginde, CIE 1931 renk eşleme fonksiyonlarının analitik uydurmasıyla (Wyman ve ark. 2013); parlaklık "
                    "yalnız çevresindeki halede.",
                    "Calculation: Planck's law (CODATA constants), the peaks exactly with Lambert W, the total exitance by numerical "
                    "integration against σT⁴. Picture: the disc in the colour of the body, with the analytic fit of the CIE 1931 colour "
                    "matching functions (Wyman et al. 2013); the brightness only in the halo around it."),
    "i_wien": ("Tepe dalgaboyu λ_max = {l:.2f} nm (sayısal tepe {n:.2f} nm); λ_max·T = {b:.6f} mm·K (Wien)",
               "Peak wavelength λ_max = {l:.2f} nm (numerical peak {n:.2f} nm); λ_max·T = {b:.6f} mm·K (Wien)"),
    "i_wien_nu": ("Frekansta tepe ν_max = {f:.2f} THz (c/ν_max = {l:.1f} nm: λ ve ν tayflarının tepeleri farklı yerdedir)",
                  "Peak in frequency ν_max = {f:.2f} THz (c/ν_max = {l:.1f} nm: the λ and ν spectra peak at different places)"),
    "i_sb": ("Toplam ışınım M = {m:.6g} W/m² (sayısal); σT⁴ = {s:.6g} W/m² (bağıl fark {r:.1e})",
             "Total exitance M = {m:.6g} W/m² (numerical); σT⁴ = {s:.6g} W/m² (relative difference {r:.1e})"),
    "i_photons": ("Foton yoğunluğu 2ζ(3)/π² (kT/ħc)³ = {n:.4g} m⁻³", "Photon density 2ζ(3)/π² (kT/ħc)³ = {n:.4g} m⁻³"),
    "p_occ": ("Ortalama doluluk ⟨n⟩", "Mean occupation ⟨n⟩"), "p_mu": ("Kimyasal potansiyel μ", "Chemical potential μ"),
    "p_cv": ("Isı sığası C/Nk", "Heat capacity C/Nk"), "p_n0": ("Yoğuşan oran N₀/N", "Condensed fraction N₀/N"),
    "p_ctrap": ("Isı sığası C/Nk", "Heat capacity C/Nk"), "p_levels": ("En alt düzeylerdeki atomlar", "Atoms in the lowest levels"),
    "p_blambda": ("Planck tayfı, dalgaboyu", "Planck spectrum, wavelength"), "p_bnu": ("Planck tayfı, frekans", "Planck spectrum, frequency"),
    "p_sb": ("Toplam ışınım ve sıcaklık", "Total exitance against temperature"),
    "q_level_ax": ("düzey (ħω)", "level (ħω)"), "q_frac_ax": ("atom oranı", "fraction of atoms"),
    "l_sommerfeld": ("Sommerfeld", "Sommerfeld"), "l_limit": ("limit", "limit"), "l_finite": ("sonlu N düzeltmesi", "finite-N correction"),
    "l_grand": ("büyük kanonik", "grand canonical"), "l_canonical": ("kanonik (kesin)", "canonical (exact)"), "l_numeric": ("sayısal", "numerical"),
    "l_TK": ("{T:.0f} K", "{T:.0f} K"),
    "cap_gas": ("{s} gazı", "{s} gas"), "cap_t": ("T = {t:.4g} T_F", "T = {t:.4g} T_F"), "cap_t_c": ("T = {t:.4g} T_c", "T = {t:.4g} T_c"),
    "cap_mu": ("μ = {m:.4g}", "μ = {m:.4g}"), "cap_trap": ("{n} bozon, tuzakta", "{n} bosons in a trap"), "cap_n0": ("N₀/N = {f:.3f}", "N₀/N = {f:.3f}"),
    "cap_body": ("kara cisim", "black body"), "cap_TK": ("T = {T:.0f} K", "T = {T:.0f} K"),
    "cap_chain": ("1B zincir, T = {t:.4g}, H = {h:.3g}", "1D chain, T = {t:.4g}, H = {h:.3g}"),
}

HELP = ("""KOMUTLAR (yazın ya da 🎤 / Ctrl+Boşluk ile söyleyin)

  Ising başlat                 sıcaklık 2,3        tarama
  tam sayım                    zincir              Wolff, Swendsen Wang
  alan 0,1                     L 64                Metropolis
  rastgele yürüyüş             boyut 3             adım 1000, yürüyücü 5000, Gauss adım
  başlangıca dönüş (Pólya)     difüzyon            yansıtan, soğuran, basamak, tepe
  kuantum gazı, fermi, bose    tuzak, atom 1000    kara cisim, kelvin 3000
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
• Rastgele yürüyüş: adımlar bağımsız ve eşit uzunlukta, yürüyücüler birbirini görmez; gerçek parçacıkta adımlar ilintilidir
  (eylemsizlik), yoğun ortamda parçacıklar birbirini iter. ⟨r²⟩ = 2dDt uzun zamanda bu ilintilerden bağımsızdır.
• Difüzyon denklemi: D sabit, kaynak ve akış yok; sayısal çözüm ızgaraya bağlıdır, kesin çözümle karşılaştırılarak sınanır.
• Kuantum gazları: parçacıklar birbiriyle etkileşmez (ideal gaz); gerçek metallerde elektronlar etkileşir, gerçek yoğuşmada
  atomlar çarpışır. Tuzaktaki yoğuşma ideal izotropik tuzak içindir; deneylerde tuzak çoğu zaman eşyönsüzdür.
• Kara cisim: ideal soğurucu; gerçek yüzeylerin yayınırlığı 1'den küçüktür ve dalgaboyuna bağlıdır. Renk resmi yaklaşıktır.
""", """COMMANDS (type them, or say them with 🎤 / Ctrl+Space)

  Ising start                  temperature 2.3     scan
  every state                  chain               Wolff, Swendsen Wang
  field 0.1                    L 64                Metropolis
  random walk                  dimension 3         steps 1000, walkers 5000, Gaussian step
  return to the origin (Pólya) diffusion           reflecting, absorbing, step start, peak
  quantum gas, fermi, bose     trap, atoms 1000    black body, kelvin 3000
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
• Random walk: steps independent and of equal length, the walkers do not see each other; a real particle's steps are
  correlated (inertia), and in a dense medium particles push each other. ⟨r²⟩ = 2dDt at long times does not depend on these
  correlations.
• Diffusion equation: constant D, no sources and no flow; the numerical solution depends on the grid and is checked against
  the exact solution.
• Quantum gases: the particles do not interact (ideal gas); electrons in real metals interact and atoms in a real
  condensate collide. The condensation in a trap is for an ideal isotropic trap; experiments often use anisotropic ones.
• Black body: a perfect absorber; real surfaces have an emissivity below 1 that depends on the wavelength. The colour picture
  is approximate.
""")


def text(lang: str, key: str, **kw) -> str:
    s = T[key][0 if lang == "tr" else 1]
    return s.format(**kw) if kw else s
