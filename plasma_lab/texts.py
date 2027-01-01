"""Texts of the Plasma Physics Laboratory window, Turkish and English."""
from __future__ import annotations

from lab_common.decimals import shown
from lab_common.texts import COMMON

T = {
    **COMMON,
    "title": ("Plazma Fiziği Laboratuvarı", "Plasma Physics Laboratory"),
    "cmd_hint": ("örnek: yörüngeler · manyetik ayna · E×B · Debye · iki akım başlat",
                 "example: orbits · magnetic mirror · E×B · Debye · two-stream start"),
    "kind": ("Deney", "Experiment"),
    "sp_electron": ("elektron", "electron"), "sp_proton": ("proton", "proton"), "sp_deuteron": ("döteron", "deuteron"), "sp_alpha": ("alfa", "alpha"),
    # tab 1: particle orbits
    "orbit": ("Yörüngeler", "Particle orbits"),
    "orbit_d": ("Alanlardaki yüklü parçacık: dönme hareketi, E×B ve ∇B sürüklenmeleri, manyetik ayna.",
                "A charged particle in fields: gyration, the E×B and grad-B drifts, the magnetic mirror."),
    "k_gyro": ("Düzgün alanda dönme", "Gyration in a uniform field"), "k_exb": ("E×B sürüklenmesi", "E×B drift"),
    "k_gradb": ("∇B sürüklenmesi", "Grad-B drift"), "k_mirror": ("Manyetik ayna", "Magnetic mirror"),
    "o_species": ("Parçacık", "Particle"), "o_pair_wb": ("Enerji W (eV), B (T)", "W (eV), B (T)"),
    "o_pair_as": ("Eğim açısı (°), adım/tur", "Pitch angle (°), steps/turn"), "o_pair_lr": ("L (m), oran R_m", "L (m), ratio R_m"),
    "o_W": ("Enerji W (eV)", "Energy W (eV)"), "o_B": ("Alan B (T)", "Field B (T)"), "o_pitch": ("Eğim açısı α (°)", "Pitch α (°)"),
    "o_spp": ("Dönme başına adım", "Steps per turn"), "o_E": ("Elektrik alanı E (V/m)", "Electric field E (V/m)"),
    "o_Lg": ("Eğim uzunluğu L (m)", "Gradient length L (m)"), "o_L": ("Ayna uzunluğu L (m)", "Mirror length L (m)"), "o_Rm": ("Ayna oranı R_m", "Mirror ratio R_m"),
    "o_e_cb": ("E, cB'den küçük olmalı (yoksa sürüklenme ışıktan hızlı olurdu).", "E must be smaller than cB (else the drift would beat light)."),
    "o_rl_big": ("r_L/L = {r:.3g}: 0,2'den büyük; sürüklenme kuramı burada geçersiz. B'yi ya da L'yi büyütün.",
                 "r_L/L = {r:.3g}: above 0.2, the drift theory fails here. Raise B or L."),
    "cap_gyro": ("Düzgün B'de {s}: sarmal", "{s} in a uniform B: a helix"), "cap_exb": ("E×B: {s} y'ye dik x boyunca kayar", "E×B: the {s} slides along x"),
    "cap_gradb": ("∇B: {s} B'nin değiştiği yöne dik kayar", "Grad-B: the {s} slides across the gradient"),
    "cap_mirror": ("Manyetik şişede {s}", "The {s} in a magnetic bottle"), "cap_t": ("t = {t:.1f} T_c", "t = {t:.1f} T_c"),
    "cap_mag": ("yarıçap büyütülmüş", "radius magnified"), "cap_squeeze": ("B boyunca sıkıştırılmış", "squeezed along B"),
    "p_xt": ("x(t)", "x(t)"), "p_dev": ("Kesin sarmaldan uzaklık", "Distance from the exact helix"),
    "p_conv": ("Adım küçüldükçe hata", "Error as the step shrinks"), "l_spp": ("adım/tur", "steps/turn"),
    "p_path": ("Yörünge (B'ye dik düzlem)", "Path (plane across B)"), "p_gc": ("Kılavuz merkez", "Guiding centre"),
    "p_sweep_exb": ("Sürüklenme hızı ve E", "Drift speed against E"), "p_sweep_gradb": ("Ölçülen/kuram ve r_L/L", "Measured/theory against r_L/L"),
    "l_vd": ("v_d (m/s)", "v_d (m/s)"), "l_ratio": ("v_ölçülen / v_kuram", "v_measured / v_theory"), "l_gc": ("kılavuz merkez", "guiding centre"),
    "l_first": ("birinci mertebe kuram", "first-order theory"), "l_coil": ("bobinler", "coils"), "l_exact": ("kesin", "exact"),
    "p_zt": ("Eksen boyunca z(t)", "z(t) along the axis"), "p_mu": ("Manyetik moment μ", "Magnetic moment μ"), "p_turn": ("Dönüş noktası ve α", "Turning point against α"),
    "i_note_gyro": ("Hesap: göreli Boris itici, kesin sarmalla karşılaştırılır; adım küçüldükçe hatanın N⁻² ile düştüğü gösterilir. Gösterim: "
                    "yörünge ve parçacık.",
                    "Calculation: the relativistic Boris push, compared with the exact helix; the error is shown to fall as N⁻² as the step "
                    "shrinks. Picture: the path and the particle."),
    "i_gyro": ("f_c = {f:.4g} Hz, T_c = {T:.3g} s, r_L = v⊥/ω_c = {r:.4g} m, γ = {g:.6g}", "f_c = {f:.4g} Hz, T_c = {T:.3g} s, r_L = v⊥/ω_c = {r:.4g} m, γ = {g:.6g}"),
    "i_dev": ("Kesin sarmaldan en büyük uzaklık {d:.2e} v/ω_c (turda {n} adım)", "Largest distance from the exact helix {d:.2e} v/ω_c ({n} steps per turn)"),
    "i_phase": ("Boris'in dönme açısı hatası 2atan(ωΔt/2)/(ωΔt) − 1 = {e:.2e}", "Boris's error in the turning angle 2atan(ωΔt/2)/(ωΔt) − 1 = {e:.2e}"),
    "i_conv": ("log hata – log N eğimi {s:.3f} (ikinci mertebe: −2)", "Slope of log error against log N {s:.3f} (second order: −2)"),
    "i_note_exb": ("Hesap: göreli Boris itici; kılavuz merkezin hızı bir tur üzerinden ortalamayla, E/B ile karşılaştırılır. Gösterim: yörünge, "
                   "B ve E.",
                   "Calculation: the relativistic Boris push; the speed of the guiding centre from an average over one turn, compared with "
                   "E/B. Picture: the path, B and E."),
    "i_exb": ("E/B = {v:.6g} m/s; ölçülen {m:.6g} m/s (bağıl fark {e:.1e})", "E/B = {v:.6g} m/s; measured {m:.6g} m/s (relative difference {e:.1e})"),
    "i_troch": ("Göreli olmayan kesin trokoidden en büyük uzaklık {d:.2e} r_L", "Largest distance from the non-relativistic exact trochoid {d:.2e} r_L"),
    "i_note_gradb": ("Hesap: B = B₀(1 + y/L) içinde göreli Boris itici; kılavuz merkezin hızı birinci mertebe kuram v = mv⊥²/(2qB₀L) ile "
                     "karşılaştırılır. Gösterim: yörünge, B ve ∇B.",
                     "Calculation: the relativistic Boris push in B = B₀(1 + y/L); the speed of the guiding centre compared with the first-order "
                     "theory v = mv⊥²/(2qB₀L). Picture: the path, B and grad B."),
    "i_gradb": ("Kuram {v:.6g} m/s, ölçülen {m:.6g} m/s; r_L/L = {q:.3g}, bağıl fark {e:.1e}", "Theory {v:.6g} m/s, measured {m:.6g} m/s; r_L/L = {q:.3g}, relative difference {e:.1e}"),
    "i_gradb_dir": ("Yön B×∇B/q: pozitif iyonlar −x'e, elektronlar +x'e kayar; bu ayrışma bir akım doğurur.",
                    "Direction B×∇B/q: positive ions drift to −x, electrons to +x; the separation makes a current."),
    "i_note_mirror": ("Hesap: B_z = B₀(1 + z²/L²) şişesinde göreli Boris itici; kılavuz merkez kuramıyla (zıplama 2πL/v⊥₀, dönüş L cot α, "
                      "kayıp konisi sin²α = 1/R_m). Gösterim: yörünge, alan çizgileri, bobinler.",
                      "Calculation: the relativistic Boris push in the bottle B_z = B₀(1 + z²/L²), against guiding-centre theory (bounce "
                      "2πL/v⊥₀, turn L cot α, loss cone sin²α = 1/R_m). Picture: path, field lines, coils."),
    "i_cone": ("Kayıp konisi {a:.2f}°: kuramda {s}, benzetimde {n}", "Loss cone {a:.2f}°: {s} by theory, {n} in the run"),
    "i_trapped": ("tutuldu", "trapped"), "i_lost": ("kaçtı", "escaped"),
    "i_bounce": ("Zıplama {n:.5g} s (kuram {e:.5g}); dönüş z = {z:.5g} m (kuram {w:.5g})", "Bounce {n:.5g} s (theory {e:.5g}); turn at z = {z:.5g} m (theory {w:.5g})"),
    "i_mu": ("Değişmez μ: bağıl değişim ≤ {d:.1e}", "Invariant μ: relative change ≤ {d:.1e}"),
    # tab 2: waves and collective effects
    "waves": ("Dalgalar ve perdeleme", "Waves and shielding"),
    "waves_d": ("Topluca davranış: Debye perdelemesi, soğuk mıknatıslı plazmada dalgalar, iki akım kararsızlığı.",
                "Collective behaviour: Debye shielding, waves in a cold magnetised plasma, the two-stream instability."),
    "k_debye": ("Debye perdelemesi", "Debye shielding"), "k_cold": ("Soğuk plazmada dalgalar", "Waves in a cold plasma"),
    "k_twostream": ("İki akım kararsızlığı (PIC)", "Two-stream instability (PIC)"),
    "w_pair_nt": ("n₀ (m⁻³), kT (eV)", "n₀ (m⁻³), kT (eV)"), "w_phi0": ("Plaka gerilimi φ₀ (V)", "Plate potential φ₀ (V)"),
    "w_pair_nb": ("n_e (m⁻³), B (T)", "n_e (m⁻³), B (T)"), "w_pair_tw": ("Açı θ (°), ω/ω_p", "Angle θ (°), ω/ω_p"),
    "w_pair_kn": ("kv₀/ω_p, demet başına parçacık", "kv₀/ω_p, particles per beam"), "w_pair_gt": ("Hücre, süre (1/ω_p)", "Cells, time (1/ω_p)"),
    "w_n0": ("Yoğunluk n₀ (m⁻³)", "Density n₀ (m⁻³)"), "w_T": ("Sıcaklık kT (eV)", "Temperature kT (eV)"), "w_ne": ("Elektron yoğunluğu (m⁻³)", "Electron density (m⁻³)"),
    "w_B": ("Alan B (T)", "Field B (T)"), "w_theta": ("B ile k arası açı θ (°)", "Angle θ between B and k (°)"), "w_wf": ("Frekans ω/ω_p", "Frequency ω/ω_p"),
    "w_kappa": ("kv₀/ω_p", "kv₀/ω_p"), "w_np": ("Demet başına parçacık", "Particles per beam"), "w_ng": ("Hücre sayısı", "Number of cells"),
    "w_tend": ("Süre (1/ω_p)", "Time (1/ω_p)"),
    "w_psi_big": ("eφ₀/kT = {p:.3g}: |eφ₀/kT| ≤ 10 olmalı.", "eφ₀/kT = {p:.3g}: |eφ₀/kT| must be at most 10."),
    "w_psi_zero": ("φ₀ sıfır olamaz.", "φ₀ cannot be zero."),
    "w_too_long": ("Çok uzun sürer: parçacığı ya da süreyi azaltın.", "This would take too long: use fewer particles or a shorter time."),
    "w_evan": ("bu frekansta yayılmaz (n² < 0)", "does not travel at this frequency (n² < 0)"), "w_ez": ("|E_z|/|E| = {r:.3f}", "|E_z|/|E| = {r:.3f}"),
    "w_bk": ("B ekrandan dışarı; k, B ile θ = {t:g}° açıda", "B out of the screen; k at θ = {t:g}° to B"),
    "l_mode1": ("dalga 1 (n² küçük)", "wave 1 (smaller n²)"), "l_mode2": ("dalga 2 (n² büyük)", "wave 2 (larger n²)"),
    "cap_debye": ("Plakanın önünde iyon (kırmızı) ve elektron (mavi) bulutu", "Ions (red) and electrons (blue) in front of the plate"),
    "cap_lam": ("λ_D = {l:.4g} μm", "λ_D = {l:.4g} μm"), "cap_cold": ("İki dalganın E alanı, B'ye dik düzlemde", "E field of the two waves, in the plane across B"),
    "cap_wf": ("ω = {w:g} ω_p", "ω = {w:g} ω_p"), "cap_twostream": ("Faz uzayı: iki elektron demeti", "Phase space: two electron beams"),
    "cap_tw": ("t = {t:.1f}/ω_p", "t = {t:.1f}/ω_p"),
    "p_phi": ("Potansiyel φ(x)", "Potential φ(x)"), "p_dens": ("Yoğunluklar", "Densities"), "p_sigma": ("Perdeleyen yük", "Shielding charge"),
    "l_gchap": ("kesin (Gouy–Chapman)", "exact (Gouy–Chapman)"), "l_dh": ("doğrusal (Debye–Hückel)", "linear (Debye–Hückel)"), "l_fd": ("sonlu fark", "finite differences"),
    "p_n2": ("Kırılma indisi n²", "Refractive index n²"), "p_disp": ("Dağınım ω(k)", "Dispersion ω(k)"), "p_cut": ("Kesilmeler ve rezonanslar", "Cutoffs and resonances"),
    "l_eig": ("dielektrik tensörün özdeğerleri", "eigenvalues of the dielectric tensor"),
    "p_growth": ("Birinci kipin büyümesi", "Growth of the first mode"), "p_gamma": ("Büyüme hızı γ(k)", "Growth rate γ(k)"),
    "p_energy": ("Enerjiler", "Energies"), "l_linear": ("doğrusal kuram", "linear theory"), "l_theory": ("kuram", "theory"),
    "l_kin": ("kinetik (değişim)", "kinetic (change)"), "l_field": ("alan", "field"), "l_total": ("toplam (değişim)", "total (change)"),
    "i_note_debye": ("Hesap: ψ'' = sinh ψ, sonlu farklar ve Newton yöntemiyle; kesin Gouy–Chapman çözümü ve Grahame bağıntısıyla "
                     "karşılaştırılır. Gösterim: Boltzmann yoğunluklarına göre dağılmış iyon ve elektronlar.",
                     "Calculation: ψ'' = sinh ψ by finite differences and Newton's method, compared with the exact Gouy–Chapman solution and the "
                     "Grahame equation. Picture: ions and electrons spread by their Boltzmann densities."),
    "i_lam": ("λ_D = {l:.4g} μm (iki tür), λ_De = {e:.4g} μm; Debye küresinde {n:.3g} elektron", "λ_D = {l:.4g} μm (both species), λ_De = {e:.4g} μm; {n:.3g} electrons in a Debye sphere"),
    "i_pb": ("Kesin çözümden en büyük bağıl fark {e:.1e} ({k} Newton adımı, eφ₀/kT = {p:.3g})", "Largest relative difference from the exact solution {e:.1e} ({k} Newton steps, eφ₀/kT = {p:.3g})"),
    "i_grahame": ("Perdeleyen yük σ = {s:.6g}, Grahame 2 sinh(ψ₀/2) = {g:.6g} (ε₀kT/eλ_D birimi)", "Shielding charge σ = {s:.6g}, Grahame 2 sinh(ψ₀/2) = {g:.6g} (units of ε₀kT/eλ_D)"),
    "i_lin": ("x = λ_D'de doğrusal yasanın bağıl hatası {e:.1%}", "Relative error of the linear law at x = λ_D: {e:.1%}"),
    "i_note_cold": ("Hesap: soğuk elektron plazmasının dielektrik tensöründen genelleştirilmiş özdeğer problemiyle n²; Appleton–Hartree "
                    "formülüyle karşılaştırılır. Gösterim: iki dalganın E alanının dönüşü.",
                    "Calculation: n² from the generalised eigenproblem of the dielectric tensor of a cold electron plasma, compared with the "
                    "Appleton–Hartree formula. Picture: how the E field of each wave turns."),
    "i_freq": ("f_p = {p:.4g} GHz, f_c = {c:.4g} GHz", "f_p = {p:.4g} GHz, f_c = {c:.4g} GHz"),
    "i_cut": ("Kesilmeler ω_L = {l:.4f}, ω_R = {r:.4f}; üst hibrit ω_UH = {u:.4f} (ω_p biriminde)", "Cutoffs ω_L = {l:.4f}, ω_R = {r:.4f}; upper hybrid ω_UH = {u:.4f} (units of ω_p)"),
    "i_cold_err": ("Özdeğerler ile Appleton–Hartree arasında en büyük fark {e:.1e}", "Largest difference between the eigenvalues and Appleton–Hartree {e:.1e}"),
    "i_at": ("ω = {w:g} ω_p'de n² = {a:.5g} ve {b:.5g}", "At ω = {w:g} ω_p, n² = {a:.5g} and {b:.5g}"),
    "i_note_twostream": ("Hesap: bir boyutlu elektrostatik PIC (bulut-hücre, FFT ile Poisson, sıçramalı adım); birinci kipin büyüme hızı doğrusal "
                         "kuramla karşılaştırılır. Gösterim: elektronların faz uzayı.",
                         "Calculation: a one-dimensional electrostatic PIC code (cloud in cell, Poisson by FFT, leapfrog); the growth rate of the "
                         "first mode compared with linear theory. Picture: the phase space of the electrons."),
    "i_pic": ("{n} parçacık, {g} hücre, Δt = {d:g}/ω_p, kutu L = {L:.4g} v₀/ω_p", "{n} particles, {g} cells, Δt = {d:g}/ω_p, box L = {L:.4g} v₀/ω_p"),
    "i_gamma": ("γ = {m:.4f} ω_p, kuram {e:.4f} (bağıl fark {r:.1e}); uyarlama t = {a:.1f}…{b:.1f}", "γ = {m:.4f} ω_p, theory {e:.4f} (relative difference {r:.1e}); fit t = {a:.1f}…{b:.1f}"),
    "i_energy": ("Toplam enerjinin bağıl değişimi {e:.1e}; alana geçen en çok {f:.3f}", "Relative change of the total energy {e:.1e}; most given to the field {f:.3f}"),
}

HELP = ("""KOMUTLAR (Ctrl+K kutusuna yazın ya da 🎤 / Ctrl+Boşluk ile söyleyin)

  yörüngeler, dönme              elektron, proton, döteron, alfa      enerji 1000, alan 0,01
  E×B, elektrik 10000            grad B, eğim uzunluğu 1               manyetik ayna, oran 4, açı 60
  dalgalar, Debye, yoğunluk 1e16, sıcaklık 2, gerilim 10
  soğuk plazma, açı 60           iki akım, kv 0,6
  durdur, tekrar, yavaş, hızlı, yakınlaş, uzaklaş, sığdır
  resim kaydet, animasyon kaydet, veri kaydet, rapor kaydet, yeni deney

BİRİMLER: SI; enerji ve sıcaklık eV, alan T, uzunluk m; PIC'te ω_p, v₀ ve v₀/ω_p birimleri.

NE GERÇEK, NE YALINLAŞTIRILMIŞ?
• Yörüngeler verilmiş alanlardadır; parçacık alanı değiştirmez ve ışıma yapmaz (elektronun dönme ışıması yok).
• Manyetik şişe eksene yakın (paraksiyel) bir alandır; gerçek bobinlerin alanı uzakta farklılaşır.
• Debye perdelemesi: iki tür de Boltzmann dağılımında ve aynı sıcaklıkta, çarpışma yok, bir boyut (düz plaka).
• Soğuk plazma: yalnız elektronlar, sıcaklık ve çarpışma yok; iyonlar düşük frekansta önemlidir (alt hibrit, Alfvén dalgaları).
• PIC: bir boyut, elektrostatik, iyonlar hareketsiz; parçacık sayısı gerçekten çok azdır, gürültü bu yüzdendir.
""", """COMMANDS (type them in the Ctrl+K box, or say them with 🎤 / Ctrl+Space)

  orbits, gyration               electron, proton, deuteron, alpha     energy 1000, field 0.01
  E×B, electric 10000            grad B, gradient length 1             magnetic mirror, ratio 4, angle 60
  waves, Debye, density 1e16, temperature 2, potential 10
  cold plasma, angle 60          two-stream, kv 0.6
  stop, replay, slower, faster, zoom in, zoom out, fit
  save picture, save animation, save data, save report, new experiment

UNITS: SI; energy and temperature in eV, field in T, lengths in m; in the PIC code units of ω_p, v₀ and v₀/ω_p.

WHAT IS REAL AND WHAT IS SIMPLIFIED?
• The orbits are in given fields; the particle does not change the field and does not radiate (no cyclotron radiation).
• The magnetic bottle is a field near the axis (paraxial); the field of real coils differs further out.
• Debye shielding: both species in Boltzmann equilibrium at one temperature, no collisions, one dimension (a flat plate).
• Cold plasma: electrons only, no temperature and no collisions; ions matter at low frequency (lower hybrid, Alfvén waves).
• PIC: one dimension, electrostatic, ions at rest; far fewer particles than a real plasma, hence the noise.
""")

# the fields that stand behind one name in the experiment files, each with a row, a name and a unit of its own in the form
T.update({
    "o_pair_wb.1": ("Enerji W (eV)", "Energy W (eV)"), "o_pair_wb.2": ("Manyetik alan B (T)", "Magnetic field B (T)"),
    "o_pair_as.1": ("Eğim açısı (°)", "Pitch angle (°)"), "o_pair_as.2": ("Tur başına adım", "Steps per turn"),
    "o_pair_lr.1": ("Ayna uzunluğu L (m)", "Mirror length L (m)"), "o_pair_lr.2": ("Ayna oranı R_m", "Mirror ratio R_m"),
    "w_pair_nt.1": ("Yoğunluk n₀ (m⁻³)", "Density n₀ (m⁻³)"), "w_pair_nt.2": ("Sıcaklık kT (eV)", "Temperature kT (eV)"),
    "w_pair_nb.1": ("Elektron yoğunluğu n_e (m⁻³)", "Electron density n_e (m⁻³)"), "w_pair_nb.2": ("Manyetik alan B (T)", "Magnetic field B (T)"),
    "w_pair_tw.1": ("B ile açı θ (°)", "Angle to B θ (°)"), "w_pair_tw.2": ("Frekans ω/ω_p", "Frequency ω/ω_p"),
    "w_pair_kn.1": ("Dalga sayısı kv₀/ω_p", "Wavevector kv₀/ω_p"), "w_pair_kn.2": ("Demet başına parçacık", "Particles per beam"),
    "w_pair_gt.1": ("Hücre sayısı", "Number of cells"), "w_pair_gt.2": ("Süre (1/ω_p)", "Time (1/ω_p)"),
})

# what a field means, shown under the mouse beside its unit and the values it takes
T.update({
    "o_pair_as.1.tip": ("hız ile manyetik alan arasındaki açı", "angle between the velocity and the magnetic field"),
    "o_pair_as.2.tip": ("küçük adım hatayı N⁻² ile küçültür", "smaller steps make the error smaller as N⁻²"),
    "o_pair_lr.2.tip": ("uçtaki alanın ortadakine oranı; kayıp konisini belirler", "field at the ends over the field in the middle; it sets the loss cone"),
    "w_pair_kn.1.tip": ("iki akım kararsızlığı kv₀/ω_p < 1 iken büyür", "the two-stream instability grows for kv₀/ω_p < 1"),
    "w_pair_kn.2.tip": ("çok parçacık gürültüyü azaltır", "more particles make less noise"),
    "w_pair_gt.1.tip": ("alanın çözüldüğü ızgara noktaları", "grid points on which the field is solved"),
})


def text(lang: str, key: str, **kw) -> str:
    s = T[key][0 if lang == "tr" else 1]
    return shown(s.format(**kw), lang) if kw else s
