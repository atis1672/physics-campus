"""Texts of the Statistical Physics and Thermodynamics Laboratory window, Turkish and English."""
from __future__ import annotations

from lab_common.decimals import shown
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
    "w_step": ("Adım", "Step"), "w_lattice": ("örgüde birim adım", "unit step on a lattice"), "w_gauss": ("Gauss adım (her bileşen σ = 1)", "Gaussian step (σ = 1 per axis)"),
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
    "i_kurt": ("Bir koordinatın ⟨x⁴⟩/⟨x²⟩² = {v:.4f} ± {dv:.4f}; kesin {x:.4f} (Gauss dağılımında 3: merkezî limit teoremi)",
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
    "l_binomial": ("ikiterimli (kesin)", "binomial (exact)"), "l_gauss": ("Gauss (merkezî limit)", "Gaussian (central limit)"),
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
                    "Gösterim: disk cismin renginde, CIE 1931 renk eşleme fonksiyonlarına uyarlanmış analitik formülle (Wyman ve ark. 2013); parlaklık "
                    "yalnız çevresindeki halede.",
                    "Calculation: Planck's law (CODATA constants), the peaks exactly with Lambert W, the total exitance by numerical "
                    "integration against σT⁴. Picture: the disc in the colour of the body, with the analytic fit of the CIE 1931 colour "
                    "matching functions (Wyman et al. 2013); the brightness only in the halo around it."),
    "i_wien": ("Tepe dalga boyu λ_max = {l:.2f} nm (sayısal tepe {n:.2f} nm); λ_max·T = {b:.6f} mm·K (Wien)",
               "Peak wavelength λ_max = {l:.2f} nm (numerical peak {n:.2f} nm); λ_max·T = {b:.6f} mm·K (Wien)"),
    "i_wien_nu": ("Frekansta tepe ν_max = {f:.2f} THz (c/ν_max = {l:.1f} nm: λ ve ν tayflarının tepeleri farklı yerdedir)",
                  "Peak in frequency ν_max = {f:.2f} THz (c/ν_max = {l:.1f} nm: the λ and ν spectra peak at different places)"),
    "i_sb": ("Toplam ışınım M = {m:.6g} W/m² (sayısal); σT⁴ = {s:.6g} W/m² (bağıl fark {r:.1e})",
             "Total exitance M = {m:.6g} W/m² (numerical); σT⁴ = {s:.6g} W/m² (relative difference {r:.1e})"),
    "i_photons": ("Foton yoğunluğu 2ζ(3)/π² (kT/ħc)³ = {n:.4g} m⁻³", "Photon density 2ζ(3)/π² (kT/ħc)³ = {n:.4g} m⁻³"),
    "p_occ": ("Ortalama doluluk ⟨n⟩", "Mean occupation ⟨n⟩"), "p_mu": ("Kimyasal potansiyel μ", "Chemical potential μ"),
    "p_cv": ("Isı sığası C/Nk", "Heat capacity C/Nk"), "p_n0": ("Yoğuşan oran N₀/N", "Condensed fraction N₀/N"),
    "p_ctrap": ("Isı sığası C/Nk", "Heat capacity C/Nk"), "p_levels": ("En alt düzeylerdeki atomlar", "Atoms in the lowest levels"),
    "p_blambda": ("Planck tayfı, dalga boyu", "Planck spectrum, wavelength"), "p_bnu": ("Planck tayfı, frekans", "Planck spectrum, frequency"),
    "p_sb": ("Toplam ışınım ve sıcaklık", "Total exitance against T"),
    "q_level_ax": ("düzey (ħω)", "level (ħω)"), "q_frac_ax": ("atom oranı", "fraction of atoms"),
    "l_sommerfeld": ("Sommerfeld", "Sommerfeld"), "l_limit": ("limit", "limit"), "l_finite": ("sonlu N düzeltmesi", "finite-N correction"),
    "l_grand": ("büyük kanonik", "grand canonical"), "l_canonical": ("kanonik (kesin)", "canonical (exact)"), "l_numeric": ("sayısal", "numerical"),
    "l_TK": ("{T:.0f} K", "{T:.0f} K"),
    "cap_gas": ("{s} gazı", "{s} gas"), "cap_t": ("T = {t:.4g} T_F", "T = {t:.4g} T_F"), "cap_t_c": ("T = {t:.4g} T_c", "T = {t:.4g} T_c"),
    "cap_mu": ("μ = {m:.4g}", "μ = {m:.4g}"), "cap_trap": ("{n} bozon, tuzakta", "{n} bosons in a trap"), "cap_n0": ("N₀/N = {f:.3f}", "N₀/N = {f:.3f}"),
    "cap_body": ("kara cisim", "black body"), "cap_TK": ("T = {T:.0f} K", "T = {T:.0f} K"),
    # tab 4: heat capacity
    "heat": ("Isı sığası", "Heat capacity"),
    "heat_d": ("Katıların ısı sığası (Debye, Einstein, elektronlar), kendi ölçümünüze eğri uyarlama ve iki düzeyli sistemin Schottky tepesi.",
               "The heat capacity of solids (Debye, Einstein, electrons), a fit to your own measurement and the Schottky peak of a two-level system."),
    "k_solid": ("Katı: Debye ve Einstein", "Solid: Debye and Einstein"), "k_fit": ("Ölçüme uyarlama", "Fit to a measurement"),
    "k_schottky": ("İki düzey: Schottky", "Two levels: Schottky"),
    "h_mat": ("Malzeme", "Material"), "h_own": ("kendi değerlerim", "my own values"), "h_theta": ("Debye θ_D (K)", "Debye θ_D (K)"),
    "h_gamma": ("γ (mJ mol⁻¹ K⁻²)", "γ (mJ mol⁻¹ K⁻²)"), "h_T": ("T (K)", "T (K)"),
    "h_file": ('Veri dosyası (T, C, hata)',
               'Data file (T, C, error)'),
    "h_pick": ("Dosya seç…", "Choose a file…"), "h_atoms": ("Formüldeki atom sayısı", "Atoms per formula unit"),
    "h_metal": ("Metal (γT terimi)", "Metal (γT term)"), "h_yes": ("evet", "yes"), "h_no": ("hayır", "no"),
    "h_tfit": ('Düşük T sınırı (K)',
               'Low-T limit (K)'),
    "h_err_file": ("Dosya açılamadı: {f}", "The file cannot be opened: {f}"),
    "h_err_rows": ("Dosyada 3'ten az sayı satırı var (T, C ve isteğe bağlı hata sütunları gerekir).",
                   "The file has fewer than 3 rows of numbers (columns T, C and an optional error are needed)."),
    "h_err_low": ("Düşük T uyarlaması için sınırın altında en az 3 nokta gerekir: sınırı yükseltin.",
                  "The low-T fit needs at least 3 points below the limit: raise the limit."),
    "h_err_beta": ("T³ terimi negatif çıktı: düşük T sınırını düşürün.", "The T³ term came out negative: lower the low-T limit."),
    "h_err_sigma": ("Hata sütununda 0 ya da negatif değerler var; geriye 3'ten az satır kaldı. Hataları düzeltin ya da sütunu silin.",
                    "The error column has values of 0 or below, and fewer than 3 rows are left. Correct the errors or remove the column."),
    "h_err_fit": ("Debye eğrisi verilere uyarlanamadı.", "The Debye curve could not be fitted to the data."),
    "h_gap": ("Düzey aralığı Δ/k (K)", "Level spacing Δ/k (K)"), "h_deg": ("Katlılık g₀, g₁", "Degeneracy g₀, g₁"),
    "i_note_solid": ('Hesap: mol atom başına C; Debye modeli kesin integralle, Einstein θ_E = √(3/5) θ_D ile, metalde γT. Gösterim: atomlar yerleri çevresinde titreşir (genlik Einstein ⟨u²⟩ ∝ coth(θ_E/2T) ile, büyütülmüş).',
                     'Calculation: C per mole of atoms; the Debye model by its exact integral, Einstein with θ_E = √(3/5) θ_D, in a metal γT. Picture: the atoms vibrate about their sites (amplitude from the Einstein ⟨u²⟩ ∝ coth(θ_E/2T), enlarged).'),
    "i_solid_c": ('T = {T:g} K: Debye C = {d:.5g} J mol⁻¹ K⁻¹ = {f:.4f}·3R; Einstein {e:.5g}',
                  'T = {T:g} K: Debye C = {d:.5g} J mol⁻¹ K⁻¹ = {f:.4f}·3R; Einstein {e:.5g}'),
    "i_solid_low": ('Düşük T: C = βT³, β = (12π⁴/5)R/θ_D³ = {b:.5g} mJ mol⁻¹ K⁻⁴; βT³ = {x:.5g}',
                    'Low T: C = βT³, β = (12π⁴/5)R/θ_D³ = {b:.5g} mJ mol⁻¹ K⁻⁴; βT³ = {x:.5g}'),
    "i_solid_el": ('Elektronlar: γT = {c:.5g} (γ = {g:g}); γT = βT³ olduğu sıcaklık √(γ/β) = {x:.3g} K',
                   'Electrons: γT = {c:.5g} (γ = {g:g}); γT = βT³ at √(γ/β) = {x:.3g} K'),
    "i_solid_src": ('θ_D, γ: C. Kittel (2005), 5. ve 6. bölüm tabloları.',
                    'θ_D, γ: C. Kittel (2005), tables of ch. 5 and 6.'),
    "i_solid_own": ("θ_D ve γ sizin değerleriniz.", "θ_D and γ are your own values."),
    "i_solid_sc": ("{m}: γ normal hâl değeri; T_c = {tc:g} K altında süperiletken, orada C başkadır.",
                   "{m}: γ is the normal-state value; below T_c = {tc:g} K it is a superconductor and C differs."),
    "i_note_fit": ("Hesap: düşük T'de C/T = γ + βT², bütün eğriye Debye + γT (curve_fit); γ mJ mol⁻¹ K⁻²; hata kovaryanstan (χ²/sd > 1 ise büyütülür). Gösterim: θ_D/2'de örgü.",
                   'Calculation: C/T = γ + βT² at low T, Debye + γT on the whole curve (curve_fit); γ in mJ mol⁻¹ K⁻²; errors from the covariance (widened if χ²/dof > 1). Picture: lattice at θ_D/2.'),
    "i_fit_src": ("Veri: {f}", "Data: {f}"),
    "i_fit_dropped": ("Hatası 0 ya da negatif olan {n} satır uyarlamaya alınmadı.", "{n} row(s) with an error of 0 or below were left out of the fit."),
    "i_fit_nolow": ("Düşük T doğrusu uyarlanamadı: {why}", "No low-T line: {why}"),
    "i_fit_example": ('Veri: programın örneği, ölçüm değil (θ_D = 343 K, γ = 0,695, %1 gürültü)',
                      "Data: the program's example, not a measurement (θ_D = 343 K, γ = 0.695, 1 % noise)"),
    "i_fit_low": ('T ≤ {tm:g} K ({n}): γ = {g:.4f} ± {dg:.4f}, θ_D = {th:.1f} ± {dth:.1f} K, χ²/sd {c:.2f}',
                  'T ≤ {tm:g} K ({n}): γ = {g:.4f} ± {dg:.4f}, θ_D = {th:.1f} ± {dth:.1f} K, χ²/dof {c:.2f}'),
    "i_fit_full": ('Bütün eğri ({n}): θ_D = {th:.1f} ± {dth:.1f} K, γ = {g:.4f} ± {dg:.4f}, χ²/sd {c:.2f}',
                   'Whole curve ({n}): θ_D = {th:.1f} ± {dth:.1f} K, γ = {g:.4f} ± {dg:.4f}, χ²/dof {c:.2f}'),
    "i_fit_full_ins": ("Bütün eğri ({n}, yalıtkan): θ_D = {th:.1f} ± {dth:.1f} K, χ²/sd {c:.2f}",
                       "Whole curve ({n}, insulator): θ_D = {th:.1f} ± {dth:.1f} K, χ²/dof {c:.2f}"),
    "i_note_schottky": ("Hesap: Δ aralıklı, g₀ ve g₁ katlı iki düzey; C, düzey nüfusları ve entropi kapalı biçimde, tepe sayısal en büyükle. "
                        "Gösterim: 40 parçacık iki düzeye ortalama nüfuslarına göre dağıtılır.",
                        "Calculation: two levels with spacing Δ and degeneracies g₀ and g₁; C, the level populations and the entropy in closed "
                        "form, the peak by numerical maximisation. Picture: 40 particles shared between the levels by their mean populations."),
    "i_sch_peak": ("Schottky tepesi T = {tp:.4g} K'de ({r:.4f} Δ/k), C/Nk = {c:.4f}", "Schottky peak at T = {tp:.4g} K ({r:.4f} of Δ/k), C/Nk = {c:.4f}"),
    "i_sch_now": ("T = {T:g} K: C/Nk = {c:.5f}, üst düzeyde {f:.4f}", "T = {T:g} K: C/Nk = {c:.5f}, {f:.4f} in the upper level"),
    "i_sch_s": ("Entropi S/Nk = {s:.5f}; soğukta ln g₀ = {a:.5f}, sıcakta ln(g₀ + g₁) = {b:.5f}, artış ln(1 + g₁/g₀) = {d:.5f}",
                "Entropy S/Nk = {s:.5f}; cold ln g₀ = {a:.5f}, hot ln(g₀ + g₁) = {b:.5f}, rise ln(1 + g₁/g₀) = {d:.5f}"),
    "p_heat": ("Isı sığası C(T)", "Heat capacity C(T)"), "p_hct": ("Düşük T: C/T ve T²", "Low T: C/T against T²"),
    "p_loglog": ("Isı sığası, log–log", "Heat capacity, log–log"), "p_fitc": ("Veri ve uyarlama", "Data and fit"),
    "p_ctfit": ("C/T ve T²: uyarlama", "C/T against T²: low-T fit"), "p_resid": ("Uyarlamadan sapma", "Deviation from the fit"),
    "p_schottky": ("Schottky ısı sığası", "Schottky heat capacity"), "p_pop": ("Düzey nüfusları", "Level populations"),
    "p_entropy": ("Entropi", "Entropy"),
    "l_debye": ("Debye", "Debye"), "l_einstein": ("Einstein (θ_E = {te:.0f} K)", "Einstein (θ_E = {te:.0f} K)"), "l_dulong": ("3R (Dulong–Petit)", "3R (Dulong–Petit)"),
    "l_total": ("Debye + γT", "Debye + γT"), "l_debye_g": ("Debye + γT, kesin", "Debye + γT, exact"), "l_lowlaw": ("γ + βT²", "γ + βT²"),
    "l_t3": ("βT³", "βT³"), "l_electron": ("γT", "γT"), "l_fitcurve": ("Debye + γT uyarlaması", "Debye + γT fit"), "l_data": ("veri", "data"),
    "l_lowfit": ("düşük T uyarlaması", "low-T fit"), "l_schottky": ("iki düzey", "two levels"),
    "l_peak": ("tepe", "peak"), "l_lower": ("alt düzey", "lower level"), "l_upper": ("üst düzey", "upper level"), "l_shot": ("ln(g₀ + g₁)", "ln(g₀ + g₁)"), "l_scold": ("ln g₀", "ln g₀"),
    "q_resid_ax": ("(veri − uyarlama)/σ", "(data − fit)/σ"), "q_resid_rel": ("(veri − uyarlama)/(%1 · uyarlama)", "(data − fit)/(1 % · fit)"),
    "q_pop_ax": ("nüfus oranı", "fraction"),
    "cap_solid": ("katı, θ_D = {th:g} K", "solid, θ_D = {th:g} K"), "cap_T": ("T = {T:.3g} K", "T = {T:.3g} K"), "cap_fit": ("uyarlama", "fit"),
    "cap_theta_fit": ("θ_D = {th:.1f} K", "θ_D = {th:.1f} K"), "cap_schottky": ("iki düzey, Δ = {d:g} K", "two levels, Δ = {d:g} K"),
    "cap_up": ("üstte {f:.3f}", "{f:.3f} above"),
    # ---- tab 5: ideal gas
    "ideal": ("İdeal gaz", "Ideal gas"),
    "ideal_d": ("Sert disklerden oluşan gaz (olaya dayalı kesin moleküler dinamik: basınç, hal denklemi, Maxwell dağılımı) ve ideal gaz çevrimleri.",
                "A gas of hard disks (exact event-driven molecular dynamics: pressure, equation of state, the Maxwell distribution) and ideal-gas cycles."),
    "k_disks": ("Sert disk gazı", "Hard-disk gas"), "k_cycle": ("Isı makinesi çevrimi", "Heat-engine cycle"),
    "g_n": ("Disk sayısı N", "Number of disks N"), "g_eta": ("Alan kesri η", "Area fraction η"), "g_per": ("Disk başına çarpışma", "Collisions per disk"),
    "g_init": ("Başlangıç hızları", "Starting speeds"), "g_equal": ("hepsi eşit", "all equal"), "g_maxwell": ("Maxwell", "Maxwell"),
    "g_cyc": ("Çevrim", "Cycle"), "g_gas": ("Gaz", "Gas"), "g_mono": ("tek atomlu (γ = 5/3)", "monatomic (γ = 5/3)"), "g_di": ("iki atomlu (γ = 7/5)", "diatomic (γ = 7/5)"),
    "g_tc": ("Soğuk T (K)", "Cold T (K)"), "g_th": ("Sıcak T (K)", "Hot T (K)"), "g_ratio": ("Hacim oranı V_max/V_min", "Volume ratio V_max/V_min"),
    "cy_carnot": ("Carnot", "Carnot"), "cy_otto": ("Otto", "Otto"), "cy_diesel": ("Diesel", "Diesel"), "cy_stirling": ("Stirling", "Stirling"),
    "leg_isotherm": ("eşsıcaklık", "isotherm"), "leg_adiabat": ("adyabatik", "adiabat"), "leg_isochore": ("sabit hacim", "isochore"), "leg_isobar": ("sabit basınç", "isobar"),
    "g_long": ("Çok uzun: N × disk başına çarpışma en çok {n} olabilir.", "Too long: N × collisions per disk can be at most {n}."),
    "g_dense": ("Bu kadar yoğun gaz ızgaraya yerleştirilemiyor: η'yı düşürün ya da N'yi değiştirin.", "A gas this dense cannot be placed on the starting grid: lower η or change N."),
    "g_err_t": ("Sıcak T soğuk T'den büyük olmalı.", "The hot T must be above the cold T."),
    "g_err_carnot": ("Bu sıcaklıklarda Carnot çevrimi için hacim oranı {a:.4g} değerinden büyük olmalı (iki adyabat tek başına bu oranı ister).",
                     "For a Carnot cycle at these temperatures the volume ratio must be above {a:.4g} (the two adiabats alone take that much)."),
    "g_err_hot": ("Sıcak T, sıkıştırmadan sonraki sıcaklıktan ({t2:.4g} K) büyük olmalı.", "The hot T must be above the temperature after compression ({t2:.4g} K)."),
    "g_err_cutoff": ("Bu hacim oranında sıcak T çok yüksek: sabit basınçta ısıtma V_max'ı aşar.", "The hot T is too high for this volume ratio: heating at constant pressure would pass V_max."),
    "i_note_disks": ("Hesap: sert diskler, olaya dayalı kesin moleküler dinamik (zaman adımı yok); basınç duvardan ve çarpışmalardan (virial), ikinci yarının 10 bloğundan. Gösterim: diskler hıza göre renkli.", "Calculation: hard disks, exact event-driven molecular dynamics (no time step); pressure from the walls and from the collisions (virial), over 10 blocks of the second half. Picture: disks coloured by speed."),
    "i_disks_run": ("N = {n}, η = {e:g}, σ = {s:.4g}; {c} çarpışma, {w} duvar vuruşu", "N = {n}, η = {e:g}, σ = {s:.4g}; {c} collisions, {w} wall hits"),
    "i_disks_z": ("Z = PA/NkT: duvar {zw:.3f} ± {dzw:.3f}, virial {zv:.3f} ± {dzv:.3f}; Henderson {zh:.3f}, virial serisi {zs:.3f}", "Z = PA/NkT: walls {zw:.3f} ± {dzw:.3f}, virial {zv:.3f} ± {dzv:.3f}; Henderson {zh:.3f}, virial series {zs:.3f}"),
    "i_disks_nu": ("Disk başına çarpışma sıklığı {nu:.4g}; Enskog {ne:.4g}", "Collision rate per disk {nu:.4g}; Enskog {ne:.4g}"),
    "i_disks_kurt": ("⟨v⁴⟩/⟨v²⟩²: başta {k0:.2f}, ikinci yarıda {k:.3f} (Maxwell 2)", "⟨v⁴⟩/⟨v²⟩²: {k0:.2f} at the start, {k:.3f} in the second half (Maxwell 2)"),
    "i_note_cycle": ("Hesap: 1 mol ideal gaz; her bacakta W = ∫P dV sayısal (Simpson), Q = ΔU + W, verim W/Q_giren, kapalı formülle karşılaştırılır. "
                     "Gösterim: piston, gazın rengi sıcaklıkla.",
                     "Calculation: 1 mol of ideal gas; on each leg W = ∫P dV numerically (Simpson), Q = ΔU + W, efficiency W/Q_in, compared with the "
                     "closed formula. Picture: the piston, the gas coloured by temperature."),
    "i_cyc_states": ("Durumlar {s}", "States {s}"),
    "i_cyc_work": ("W = {w:.5g} J, Q_giren = {q:.5g} J; verim {e:.6f} (formül {x:.6f}); Carnot sınırı {c:.4f}",
                   "W = {w:.5g} J, Q_in = {q:.5g} J; efficiency {e:.6f} (formula {x:.6f}); Carnot limit {c:.4f}"),
    "i_cyc_regen": ("İdeal rejeneratörle (sabit hacim ısıları makinenin içinde kalır) verim {e:.6f}; Carnot {c:.6f}",
                    "With an ideal regenerator (the heat of the isochores stays inside the engine) {e:.6f}; Carnot {c:.6f}"),
    "i_cyc_entropy": ("Çevrim boyunca ΔS = {s:.2e} J/K; Σ∫dQ/T = {c:.2e} J/K (tersinir: 0)", "Around the cycle ΔS = {s:.2e} J/K; Σ∫dQ/T = {c:.2e} J/K (reversible: 0)"),
    "p_speed": ("Hız dağılımı (ikinci yarı)", "Speed distribution (second half)"), "p_kurt4": ("Maxwell dağılımına yaklaşma", "Approach to Maxwell"),
    "p_eos": ("Hal denklemi", "Equation of state"), "p_pv": ("P–V çizimi", "P–V diagram"), "p_ts": ("T–S çizimi", "T–S diagram"),
    "p_eff": ("Verim ve hacim oranı", "Efficiency against volume ratio"),
    "l_md": ("moleküler dinamik", "molecular dynamics"), "l_maxwell": ("Maxwell (2B)", "Maxwell (2D)"), "l_mb2": ("Maxwell: 2", "Maxwell: 2"),
    "l_equal": ("eşit hızlar: 1", "equal speeds: 1"), "l_henderson": ("Henderson", "Henderson"), "l_virial": ("virial serisi", "virial series"),
    "l_idealgas": ("ideal gaz", "ideal gas"), "l_zwall": ("duvar", "walls"), "l_zvir": ("virial", "virial"), "l_now": ("şimdi", "now"),
    "l_carnot_bound": ("Carnot sınırı", "Carnot limit"), "l_this_cycle": ("bu çevrim", "this cycle"),
    "q_coll_ax": ("disk başına çarpışma", "collisions per disk"), "q_ratio_ax": ("hacim oranı", "volume ratio"),
    "cap_disks": ("{n} disk, η = {e:g}", "{n} disks, η = {e:g}"), "cap_coll": ("disk başına {c:.1f} çarpışma", "{c:.1f} collisions per disk"),
    "cap_state": ("T = {T:.0f} K, V = {V:.3g} L", "T = {T:.0f} K, V = {V:.3g} L"),
    "cap_chain": ("1B zincir, T = {t:.4g}, H = {h:.3g}", "1D chain, T = {t:.4g}, H = {h:.3g}"),
}

HELP = ("""KOMUTLAR (Ctrl+K kutusuna yazın ya da 🎤 / Ctrl+Boşluk ile söyleyin)

  Ising başlat                 sıcaklık 2,3        tarama
  tam sayım                    zincir              Wolff, Swendsen Wang
  alan 0,1                     L 64                Metropolis
  rastgele yürüyüş             boyut 3             adım 1000, yürüyücü 5000, Gauss adım
  başlangıca dönüş (Pólya)     difüzyon            yansıtan, soğuran, basamak, tepe
  kuantum gazı, fermi, bose    tuzak, atom 1000    kara cisim, kelvin 3000
  ısı sığası, debye, bakır      veri, uyarlama       schottky, iki düzey
  sert diskler, alan kesri 0,3  çevrim, otto, diesel carnot, stirling, hacim oranı 10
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
• Isı sığası: Debye modeli tek bir θ_D ile bütün fonon tayfını yaklaştırır; gerçek katılarda θ_D sıcaklıkla değişir ve
  yüksek sıcaklıkta ısıl genleşme ve anharmoniklik C'yi 3R'nin üstüne çıkarabilir (C_p ile C_v farkı). Al ve Pb'nin γ'sı normal
  hâl içindir; T_c altında (Al 1,14 K, Pb 7,19 K) süperiletken hâlde elektronların katkısı γT değildir.
• Sert diskler: iki boyutlu, çekim yok, yalnız esnek çarpışma; gerçek gazda moleküller birbirini uzaktan çeker (van der Waals)
  ve üç boyutludur. Kutu küçüktür ve duvarlıdır; yüksek yoğunlukta sonlu boyut ve duvar etkileri yüzde birkaçı bulur.
  Z = PA/NkT'deki A, disk merkezlerinin ulaşabildiği alandır, (1 − σ)²; tüm kutuyla hesaplanan Z başka çıkar (N = 100,
  η = 0,3'te yaklaşık %12). Bu seçim duvar ve virial basıncını birbirine eşit yapar.
• Çevrimler: tersinir, sürtünmesiz, 1 mol ideal gaz, sabit ısı sığası; gerçek motorda yanma, ısı kaybı ve hızlı süreçler verimi
  düşürür.
• Kara cisim: ideal soğurucu; gerçek yüzeylerin yayıcılığı 1'den küçüktür ve dalga boyuna bağlıdır. Renk resmi yaklaşıktır.
""", """COMMANDS (type them in the Ctrl+K box, or say them with 🎤 / Ctrl+Space)

  Ising start                  temperature 2.3     scan
  every state                  chain               Wolff, Swendsen Wang
  field 0.1                    L 64                Metropolis
  random walk                  dimension 3         steps 1000, walkers 5000, Gaussian step
  return to the origin (Pólya) diffusion           reflecting, absorbing, step start, peak
  quantum gas, fermi, bose     trap, atoms 1000    black body, kelvin 3000
  heat capacity, debye, copper data, fit           schottky, two levels
  hard disks, area fraction 0.3  cycle, otto, diesel carnot, stirling, volume ratio 10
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
• Heat capacity: the Debye model replaces the whole phonon spectrum by one θ_D; in real solids θ_D changes with temperature,
  and at high temperature thermal expansion and anharmonicity can lift C above 3R (the difference between C_p and C_v). The γ of
  Al and Pb is for the normal state; below T_c (Al 1.14 K, Pb 7.19 K) the electrons of the superconductor do not give γT.
• Hard disks: two-dimensional, no attraction, only elastic collisions; molecules of a real gas attract each other at a distance
  (van der Waals) and move in three dimensions. The box is small and has walls; at high density finite-size and wall effects
  reach a few per cent.
  The A in Z = PA/NkT is the area the centres of the disks can reach, (1 − σ)²; Z worked out with the whole box comes out
  different (about 12 % at N = 100, η = 0.3). This choice makes the wall and the virial pressure agree.
• Cycles: reversible, no friction, 1 mol of ideal gas, constant heat capacity; in a real engine combustion, heat losses and fast
  processes lower the efficiency.
• Black body: a perfect absorber; real surfaces have an emissivity below 1 that depends on the wavelength. The colour picture
  is approximate.
""")

# the fields that stand behind one name in the experiment files, each with a row, a name and a unit of its own in the form
T.update({
    "h_deg.1": ("Alt düzey katlılığı g₀", "Lower degeneracy g₀"), "h_deg.2": ("Üst düzey katlılığı g₁", "Upper degeneracy g₁"),
    "t_from.1": ("İlk sıcaklık T (J/k_B)", "First temperature T (J/k_B)"), "t_from.2": ("Son sıcaklık T (J/k_B)", "Last temperature T (J/k_B)"),
})

# what a field means, shown under the mouse beside its unit and the values it takes
T.update({
    "size_L.tip": ("örgü L×L spindir; süre L² ile artar", "the lattice has L×L spins; the time grows with L²"),
    "temp.tip": ("kritik sıcaklık 2,269'dur (Onsager)", "the critical temperature is 2.269 (Onsager)"),
    "sweeps.tip": ("çok tarama hatayı küçültür; bir tarama her spini bir kez dener", "more sweeps make the error smaller; one sweep tries every spin once"),
    "w_walkers.tip": ("çok yürüyücü istatistik hatayı küçültür", "more walkers make the statistical error smaller"),
    "w_points.tip": ("sık ızgara konum hatasını küçültür", "a finer grid makes the error in space smaller"),
    "w_dt.tip": ("küçük adım zaman hatasını küçültür; Crank–Nicolson her adımda kararlıdır",
        "a small step makes the error in time smaller; Crank–Nicolson is stable for any step"),
    "q_t.tip": ("T_F: Fermi sıcaklığı", "T_F: the Fermi temperature"),
    "h_tfit.tip": ("bu sıcaklığın altındaki noktalara γ + βT² doğrusu uyarlanır", "points below this temperature are fitted to γ + βT²"),
    "h_gamma.tip": ("elektronların ısı sığası katsayısı", "coefficient of the electronic heat capacity"),
    "g_eta.tip": ("disklerin kapladığı alanın payı", "share of the area covered by the disks"),
    "g_per.tip": ("ölçümden önce ve sırasında disk başına ortalama çarpışma", "mean number of collisions per disk"),
})


def text(lang: str, key: str, **kw) -> str:
    s = T[key][0 if lang == "tr" else 1]
    return shown(s.format(**kw), lang) if kw else s
