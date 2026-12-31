"""Texts of the Particle Lab window, Turkish and English (the language is shared with the other two windows)."""
from __future__ import annotations

from lab_common.decimals import shown
from lab_common.texts import COMMON
from particle_lab import texts_decay as _D
from particle_lab import texts_design as _DZ
from particle_lab import texts_light as _L
from particle_lab import texts_linac as _LA
from particle_lab import texts_neutrino as _NU
from particle_lab import texts_nuclear as _N
from particle_lab import texts_readout as _R
from particle_lab import texts_scatter as _S

T = {
    **COMMON, **_N.T, **_L.T, **_R.T, **_D.T, **_NU.T, **_S.T, **_DZ.T, **_LA.T,
    "g_nuclear": ("Çekirdek", "Nuclei"), "g_matter": ("Madde", "Matter"), "g_accel": ("Hızlandırıcı", "Accelerators"),
    "title": ("Nükleer ve Parçacık Fiziği Laboratuvarı", "Nuclear and Particle Physics Laboratory"),
    "safety_dose": ("Doz ya da zırh hesabı değildir (bunun için Geant4, FLUKA).", "No dose or shielding calculation (for that: Geant4, FLUKA)."),
    "matter": ("Maddeden geçiş", "Through matter"), "events": ("Çarpışma ve bozunum", "Collisions and decays"),
    "ring": ("Hızlandırıcı", "Accelerator"), "crystal": ("Kristale çarpma", "Crystal hit"),
    "matter_d": ("Parçacıklar maddeden geçerken ne olur?", "What happens to particles inside matter?"),
    "events_d": ("Kütle tepesi olay olay belirir.", "A mass peak appears event by event."),
    "ring_d": ("Demet FODO halkasında döner.", "A beam goes round a FODO ring."),
    "crystal_d": ("Bir atom yerinden çıkar mı?", "Does an atom leave its site?"),
    "cmd_hint": ("örnek: kurşuna 5 GeV elektron gönder", "example: send 5 GeV electrons into lead"),
    "preset": ("Hazır deney", "Ready experiment"), "beam": ("Parçacık", "Particle"), "energy": ("Kinetik enerji", "Kinetic energy"),
    "material": ("Malzeme", "Material"), "thickness": ("Kalınlık (cm)", "Thickness (cm)"), "second": ("İkinci katman", "Second layer"),
    "repeat": ("Katman tekrarı", "Repeat layers"), "field": ("Manyetik alan (T)", "Magnetic field (T)"),
    "spread2": ("Demet σ: E (%), en (mm)", "Beam σ: E (%), width (mm)"), "n_show": ("Çizilen parçacık", "Particles drawn"),
    "n_total": ("İstatistik için toplam", "Total for statistics"), "process": ("Olay türü", "Process"), "n_events": ("Çarpışma sayısı", "Collisions"),
    "metal": ("Metal", "Metal"), "direction": ("Çarpma yönü", "Direction"), "energy_ev": ("Atoma verilen enerji (eV)", "Energy given to the atom (eV)"),
    "size": ("Kristal kenarı (hücre)", "Crystal edge (cells)"), "temperature": ("Sıcaklık (K)", "Temperature (K)"), "time_ps": ("Süre (ps)", "Time (ps)"),
    "threshold": ("Eşik enerjisini ara", "Search the threshold energy"), "random": ("rastgele", "random"),
    "knock": ("{e:g} MeV {p} bu atoma en çok {v} verebilir.", "A {e:g} MeV {p} can give this atom at most {v}."),
    "cells": ("Hücre sayısı", "Number of cells"), "cell_m": ("Hücre boyu (m)", "Cell length (m)"), "focal": ("Odak uzaklığı (m)", "Focal length (m)"),
    "momentum": ("Momentum (GeV/c)", "Momentum (GeV/c)"), "emit": ("Emitans (mm·mrad)", "Emittance (mm·mrad)"), "dp": ("Momentum yayılımı (%)", "Momentum spread (%)"),
    "sext": ("Sekstupol, QF (1/m²)", "Sextupole, QF (1/m²)"), "sext_d": ("Sekstupol, QD (1/m²)", "Sextupole, QD (1/m²)"),
    "accel": ("Tur başına kazanç (MeV)", "Energy gain per turn (MeV)"), "radiate": ("Sinkrotron ışıması", "Synchrotron radiation"),
    "cells2": ("Hücre: sayı, boy (m)", "Cells: number, length (m)"), "beam2": ("Emitans (µm), Δp/p (%)", "Emittance (µm), Δp/p (%)"),
    "volt2": ("Kavite (MV), kazanç (MeV)", "Cavity (MV), gain (MeV)"), "sext2": ("Sekstupol QF, QD (1/m²)", "Sextupole QF, QD (1/m²)"), "volt": ("Kavite gerilimi (MV)", "Cavity voltage (MV)"), "offset": ("Başlangıç sapması (mm)", "Starting offset (mm)"),
    "m_vacuum": ("boşluk", "vacuum"), "m_air": ("hava", "air"), "m_water": ("su", "water"), "m_plastic": ("plastik (polistiren)", "plastic (polystyrene)"),
    "m_al": ("alüminyum", "aluminium"), "m_si": ("silisyum", "silicon"), "m_fe": ("demir", "iron"), "m_pb": ("kurşun", "lead"),
    "b_p": ("proton", "proton"), "b_e-": ("elektron", "electron"), "b_e+": ("pozitron", "positron"), "b_gamma": ("gama (foton)", "gamma (photon)"),
    "b_mu-": ("müon −", "muon −"), "b_mu+": ("müon +", "muon +"), "b_pi+": ("pion +", "pion +"), "b_pi-": ("pion −", "pion −"), "b_alpha": ("alfa", "alpha"), "b_C12": ("karbon iyonu", "carbon ion"),
    "ps_bragg": ("Bragg tepesi: suda 150 MeV proton", "Bragg peak: 150 MeV protons"), "ps_carbon": ("Suda karbon iyonu", "Carbon ions in water"),
    "ps_shower": ("Kurşunda elektromanyetik duş", "Electromagnetic shower in lead"), "ps_calorimeter": ("Katmanlı kalorimetre", "Sandwich calorimeter"),
    "ps_cloud": ("Sis odası: havada alfa", "Cloud chamber: alphas in air"), "ps_muon": ("Müon durur ve bozunur", "A muon stops and decays"),
    "ps_curl": ("Manyetik alanda elektron", "Electrons in a magnetic field"), "ps_gammas": ("Kurşunda ¹³⁷Cs gaması", "¹³⁷Cs gammas in lead"),
    "ps_pions": ("Demirde hadron duşu", "Hadron shower in iron"),
    "p_depth": ("Derinliğe göre bırakılan enerji", "Energy left at each depth"), "p_loss": ("Enerji kaybı", "Energy loss"), "p_atten": ("Foton zayıflaması", "Photon attenuation"),
    "p_layers": ("Çıkan parçacıklar / ikinciller", "Particles leaving / made"), "depth": ("derinlik (cm)", "depth (cm)"), "per": ("MeV/cm, parçacık başına", "MeV/cm per particle"),
    "total": ("toplam", "total"), "pe": ("fotoelektrik", "photoelectric"), "compton": ("Compton", "Compton"), "pair": ("çift oluşumu", "pair"), "coherent": ("koherent", "coherent"), "ion": ("iyonlaşma", "ionisation"), "rad": ("ışıma", "radiation"),
    "made": ("içeride oluşan", "made inside"), "left": ("arkadan çıkan", "left behind"),
    "i_range": ("Menzil (ortalama kayıptan): {a:.4g} cm", "Range (from the mean loss): {a:.4g} cm"),
    "i_stop": ("Simülasyonda duran: ortalama {m:.4g} cm, saçılma {s:.2g} cm", "Stopped in the simulation: mean {m:.4g} cm, spread {s:.2g} cm"),
    "i_x0": ("Radyasyon uzunluğu: {a:.4g} cm", "Radiation length: {a:.4g} cm"), "i_max": ("Duş doruğu: {a:.3g} cm ({b:.3g} X₀)", "Shower maximum: {a:.3g} cm ({b:.3g} X₀)"),
    "i_through": ("Demetten arkaya geçen: %{a:.3g}", "Beam particles that got through: {a:.3g} %"),
    "i_narrow": ("Hiç etkileşmeden geçme olasılığı: %{a:.3g}", "Chance to pass without any interaction: {a:.3g} %"),
    "i_energy": ("Enerji: %{d:.1f} malzemede, %{e:.1f} dışarı, %{l:.1f} nötrino ve nötronla", "Energy: {d:.1f} % in the target, {e:.1f} % out, {l:.1f} % with neutrinos and neutrons"),
    "i_balance": ("Enerji hesabı kapanışı: {a:.1e} MeV", "Energy balance closes to {a:.1e} MeV"),
    "i_cher": ("Çerenkov: eşik {t:.4g} MeV", "Cherenkov: threshold {t:.4g} MeV"), "i_cher_on": (", açı {a:.1f}°, {n:.0f} foton/cm (300–600 nm)", ", angle {a:.1f}°, {n:.0f} photons/cm (300–600 nm)"),
    "i_radius": ("Alanda eğrilik yarıçapı: {a:.4g} cm", "Bending radius in the field: {a:.4g} cm"),
    "i_cut": ("Çok fazla parçacık oluştu; bir bölümü izlenmedi.", "Too many particles were made; some were not followed."),
    "clock": ("saat: {t} ns", "clock: {t} ns"), "n_of": ("{a} / {b} parçacık sayıldı", "{a} / {b} particles counted"),
    "p_mass": ("Ölçülen kütle", "Measured mass"), "p_conv": ("Kütle ölçümü zamanla", "Mass measurement so far"), "p_pt": ("Enine momentum", "Transverse momentum"),
    "events_ax": ("olay", "events"), "true": ("PDG değeri", "PDG value"), "fit_l": ("uydurma", "fit"),
    "e_fit": ("Ölçülen kütle: {m:.5g} ± {e:.1g} GeV   (PDG: {p:.6g})", "Measured mass: {m:.5g} ± {e:.1g} GeV   (PDG: {p:.6g})"),
    "e_sig": ("Tepedeki olay: {s:.0f} ± {e:.0f}", "Events in the peak: {s:.0f} ± {e:.0f}"), "e_wait": ("Tepe için henüz yeterli olay yok.", "Not enough events for a peak yet."),
    "e_n": ("{a} çarpışma, {b} olay detektörde görüldü", "{a} collisions, {b} events seen in the detector"), "e_cap": ("Olay {n}: {k}, ölçülen kütle {m:.4g} GeV", "Event {n}: {k}, measured mass {m:.4g} GeV"),
    "sig": ("aranan bozunum", "the decay we look for"), "bkg": ("arka plan", "background"),
    "e_note": ("Kinematik kesin, üretim oranları temsilidir.", "Exact kinematics, illustrative production rates."),
    "p_phase": ("Enine faz uzayı", "Transverse phase space"), "p_long": ("Boyuna faz uzayı", "Longitudinal phase space"), "p_beta": ("Bir hücrede β ve dağılım D (m)", "β and dispersion D along a cell (m)"),
    "r_unstable": ("Kararsız: odak uzaklığı hücre boyunun dörtte birinden büyük olmalı.", "Unstable: the focal length must be above a quarter of the cell length."),
    "r_tune": ("Betatron ayarı {a:.3f} (ölçülen {b})", "Betatron tune {a:.3f} (measured {b})"), "r_chrom": ("Kromatiklik: doğal {a:.2f}; sekstupollerle {x:.2f} (x), {y:.2f} (y)", "Chromaticity: natural {a:.2f}; with sextupoles {x:.2f} (x), {y:.2f} (y)"),
    "r_correct": ("Kromatikliği düzelt", "Correct the chromaticity"), "r_corrected": ("Sekstupoller ayarlandı: iki düzlemde de kromatiklik sıfır.", "Sextupoles set: the chromaticity is zero in both planes."),
    "r_disp": ("Dağılım D: {a:.3g} m (QF), {b:.3g} m (QD)", "Dispersion D: {a:.3g} m (QF), {b:.3g} m (QD)"), "r_trans": ("Geçiş γt = {a:.3g}, demet γ = {b:.4g}", "Transition γt = {a:.3g}, beam γ = {b:.4g}"),
    "r_damp": ("Sönümleme {a:.0f} tur; denge: ε = {e:.3g} mm·mrad, Δp/p = %{d:.3g}", "Damping {a:.0f} turns; then ε = {e:.3g} mm·mrad, Δp/p = {d:.3g}%"),
    "r_weak": ("Kavite zayıf: tur başına {a:.3g} MeV gerekiyor, gerilim {v:.3g} MV. Gerilimi artırın.", "Cavity too weak: {a:.3g} MeV needed per turn, voltage {v:.3g} MV. Raise the voltage."),
    "r_bend": ("Momentum {p:.4g} GeV/c, ρ = {r:.1f} m, dipol alanı {b:.3g} T", "Momentum {p:.4g} GeV/c, ρ = {r:.1f} m, dipole field {b:.3g} T"), "r_loss": ("Işıma kaybı: tur başına {a:.3g} MeV", "Radiated: {a:.3g} MeV per turn"),
    "r_long": ("Sinkrotron ayarı {q:.4g}, kova yüksekliği ±%{h:.3g}, eşzamanlı faz {f:.1f}°", "Synchrotron tune {q:.4g}, bucket height ±{h:.3g} %, synchronous phase {f:.1f}°"), "r_alive": ("Tur {t}: demetin %{a:.1f} kadarı duruyor, emitans {e:.3g} mm·mrad", "Turn {t}: {a:.1f} % of the beam left, emittance {e:.3g} mm·mrad"),
    "r_scale": ("Enine hareket {k:.0f} kat büyütüldü", "Transverse motion enlarged {k:.0f} times"),
    "p_def": ("Boş örgü noktası sayısı", "Empty lattice sites"), "p_kin": ("En hızlı atomun enerjisi (eV)", "Energy of the fastest atom (eV)"), "p_scan": ("Eşik araması", "Threshold search"), "time_fs": ("zaman (fs)", "time (fs)"),
    "pairs": ("kalan boşluk", "vacancies left"),
    "c_live": ("{t:.0f} fs   boşluk {v}   en hızlı atom {k:.3g} eV", "{t:.0f} fs   vacancies {v}   fastest atom {k:.3g} eV"),
    "c_done": ("Kalan boşluk–ara yer çifti: {p} (en çok {m} oldu)", "Vacancy–interstitial pairs left: {p} (at most {m} on the way)"), "c_repl": ("Başka atomun yerine geçen atom: {r}", "Atoms that took another atom's site: {r}"),
    "c_close": ("En yakın yaklaşma: {d:.2f} Å (ZBL: 1,7 Å altı)", "Closest approach: {d:.2f} Å (ZBL below 1.7 Å)"),
    "c_drift": ("Enerji korunumu: sapma {d:.2g} eV", "Energy conservation: off by {d:.2g} eV"), "c_wrap": ("Dikkat: çarpışma zinciri kristalin kenarından geri döndü; kristali büyütün.", "Note: the chain of knocks came back through the crystal edge; use a larger crystal."),
    "c_hot": ("Dikkat: bu enerji bu kristal için çok; büyütün.", "Note: this energy is too much for this crystal; use a larger one."),
    "c_thr": ("Bulunan eşik: {e} eV ({m} <{d}>, adım 5 eV, tek deneme)", "Threshold found: {e} eV ({m} <{d}>, step 5 eV, one try each)"), "c_thr_none": ("120 eV'a kadar kalıcı kusur oluşmadı.", "No lasting defect up to 120 eV."), "c_try": ("{e:.0f} eV deneniyor…", "trying {e:.0f} eV…"),
    "c_nrt": ("NRT kestirimi: {n:.2g} çift (E_d = {d} eV)", "NRT estimate: {n:.2g} pairs (E_d = {d} eV)"), "c_atoms": ("{n} atom", "{n} atoms"),
    "l_hot": ("hızlı atom", "fast atom"), "l_vac": ("boş örgü noktası", "empty site"), "l_int": ("ara yerdeki atom", "atom sharing a site"),
}
HELP = ("""KOMUTLAR (Ctrl+K kutusuna yazın ya da 🎤 / Ctrl+Boşluk ile söyleyin)

@C  kurşuna 5 GeV elektron gönder
  suya 150 MeV proton gönder          "yüz elli mega" da olur
  demir 20 cm        manyetik alan 2 tesla        2000 parçacık
  Higgs çarpışması başlat        J/psi        lambda        kaon
  hızlandırıcı başlat
  linak başlat        şikan        kızılötesi FEL 25 MeV        TARLA
@L  bakıra 110 yönünde 40 eV çalıştır        eşik
  durdur, tekrar, yavaş, hızlan, yakınlaş, uzaklaş, sola dön, sağa dön, sığdır
  resim kaydet, animasyon kaydet, veri kaydet, rapor kaydet, yeni deney, ses aç, ses kapat

FARE: sol tuş döndürür, sağ tuş kaydırır, tekerlek yakınlaştırır, çift tık sığdırır.

NE GERÇEK, NE YALINLAŞTIRILMIŞ?
@F• Maddeden geçiş: Bethe formülü, çoklu saçılma, frenleme ışıması, fotoelektrik, Compton, çift oluşumu ve bozunumlar
  adım adım hesaplanır. Zayıflama katsayıları NIST, malzeme değerleri PDG tablosundandır. Çekirdek tepkimeleri
  yalınlaştırılmıştır ve nötronlar izlenmez. Işınlama dozu ya da zırh hesabı için Geant4 ya da FLUKA kullanın.
• Çarpışma ve bozunum: enerji-momentum, kütle dağılımı ve manyetik alandaki sarmallar kesindir; olay oranları temsilidir.
• Hızlandırıcı: ince mercekli FODO halkası; dağılım, kromatiklik ve sekstupoller, RF kovası, hızlandırma, sinkrotron
  ışıması ve sönümlemesi izlenen demete uygulanır. Uzay yükü, iz alanları ve mıknatıs hataları yoktur.
• Linak: ideal π kipli TESLA kovukları (alan irislerde sıfır, tek uzay harmoniği); kuplör, iz alanı, uzay yükü ve ilk
  kovuktan önce demetleyici yok; şikanda CSR yok; FEL'de kazanç hesaplanmaz. TARLA ön ayarı yayımlanan değerlerdir;
  şikan ölçüleri örnektir.
@K• Kristale çarpma: EMT potansiyeli, çok yakın atomlarda ZBL itmesi. Elektronlara giden enerji yoktur; eşik değeri
  kabaca 10 eV içinde güvenilirdir.
• Saat gerçek laboratuvar zamanını gösterir; oynatma hızı ise boş aralıklarda kendiliğinden artar.
""", """COMMANDS (type them in the Ctrl+K box, or say them with 🎤 / Ctrl+Space)

@C  send 5 GeV electrons into lead
  150 MeV protons into water, start          "one hundred fifty mega" works too
  iron 20 cm        2 tesla        2000 particles
  Higgs collision start        J/psi        lambda        kaon
  accelerator start
  linac start        chicane        infrared FEL 25 MeV        TARLA
@L  copper 110 40 eV run        threshold
  stop, replay, slower, faster, zoom in, zoom out, turn left, turn right, fit
  save picture, save animation, save data, save report, new experiment, sound on, sound off

MOUSE: left button turns, right button moves, wheel zooms, double click fits.

WHAT IS REAL AND WHAT IS SIMPLIFIED?
@F• Through matter: Bethe formula, multiple scattering, bremsstrahlung, photoelectric effect, Compton scattering, pair
  production and decays, step by step. Attenuation coefficients come from NIST, material data from the PDG tables.
  Nuclear reactions are simplified and neutrons are not followed. Use Geant4 or FLUKA for dose or shielding work.
• Collisions and decays: energy-momentum, mass distribution and helices in the field are exact; the rates are illustrative.
• Accelerator: a FODO ring of thin lenses; dispersion, chromaticity and sextupoles, the RF bucket, acceleration,
  synchrotron radiation and damping act on the tracked beam. No space charge, no wake fields, no magnet errors.
• Linac: ideal π-mode TESLA cavities (field zero at the irises, one space harmonic); no couplers, wake fields, space
  charge or buncher before the first cavity; no CSR in the chicane; no FEL gain. The TARLA preset uses published
  values; the chicane sizes are an example.
@K• Crystal hit: EMT potential with ZBL repulsion for atoms pressed together. Energy lost to electrons is left out; a
  threshold is good to roughly 10 eV.
• The clock shows real laboratory time; the playback speeds up by itself where nothing happens.
""")
HELP = tuple(h.replace("@C", c).replace("@F", f).replace("@L", x).replace("@K", y) for h, c, f, x, y in zip(HELP, _N.HELP_COMMANDS, _N.HELP_FACTS, _L.HELP_COMMANDS, _L.HELP_FACTS))

# the fields that stand behind one name in the experiment files, each with a row, a name and a unit of its own in the form
T.update({
    "spread2.1": ("Demet enerji yayılımı σ (%)", "Beam energy spread σ (%)"), "spread2.2": ("Demet genişliği σ (mm)", "Beam width σ (mm)"),
    "cells2.1": ("Hücre sayısı", "Number of cells"), "cells2.2": ("Hücre uzunluğu (m)", "Cell length (m)"),
    "beam2.1": ("Emitans (µm)", "Emittance (µm)"), "beam2.2": ("Momentum yayılımı Δp/p (%)", "Momentum spread Δp/p (%)"),
    "volt2.1": ("Kavite gerilimi (MV)", "Cavity voltage (MV)"), "volt2.2": ("Tur başına kazanç (MeV)", "Energy gain per turn (MeV)"),
    "sext2.1": ("Sekstupol QF yanında (1/m²)", "Sextupole at QF (1/m²)"), "sext2.2": ("Sekstupol QD yanında (1/m²)", "Sextupole at QD (1/m²)"),
    "dk_level.1": ("Kız düzeyi (keV)", "Daughter level (keV)"), "dk_level.2": ("Dal oranı (%)", "Branch (%)"),
    "dk_res.1": ("Çözünürlük FWHM (keV)", "Resolution FWHM (keV)"), "dk_res.2": ("Eşik (keV)", "Threshold (keV)"),
    "dk_fit.1": ("Kurie aralığının başı (keV)", "Kurie range from (keV)"), "dk_fit.2": ("Kurie aralığının sonu (keV)", "Kurie range to (keV)"),
    "dk_za.1": ("Kız çekirdek Z", "Daughter nucleus Z"), "dk_za.2": ("Kız çekirdek A", "Daughter nucleus A"),
    "dk_alpha.1": ("İç dönüşüm katsayısı α", "Conversion coefficient α"), "dk_alpha.2": ("γ dalı (%)", "γ branch (%)"),
    "dk_dist.1": ("Kaynak uzaklığı (cm)", "Source distance (cm)"), "dk_dist.2": ("Aktiflik (kBq)", "Activity (kBq)"),
    "dk_cal.1": ("Kalibrasyon E = a + b·kanal: a (keV)", "Calibration E = a + b·channel: a (keV)"),
    "dk_cal.2": ("Kalibrasyon b (keV)", "Calibration b (keV)"),
    "sc_angles.1": ("Açı aralığının başı (°)", "Angle from (°)"), "sc_angles.2": ("Açı aralığının sonu (°)", "Angle to (°)"),
    "nu_le.1": ("Uzaklık L (km)", "Distance L (km)"), "nu_le.2": ("Enerji E (GeV)", "Energy E (GeV)"),
    "dz_sigma.1": ("Piksel çözünürlüğü (µm)", "Pixel resolution (µm)"), "dz_sigma.2": ("Şerit çözünürlüğü (µm)", "Strip resolution (µm)"),
    "dz_strips.1": ("Şerit katmanı sayısı", "Number of strip layers"), "dz_strips.2": ("Dış yarıçap (m)", "Outer radius (m)"),
    "dz_depths.1": ("ECAL derinliği (X₀)", "ECAL depth (X₀)"), "dz_depths.2": ("HCAL derinliği (λ)", "HCAL depth (λ)"),
    "la_cav3.1": ("Kovuk sayısı", "Number of cavities"), "la_cav3.2": ("Gradyan (MV/m)", "Gradient (MV/m)"), "la_cav3.3": ("Faz φ (°)", "Phase φ (°)"),
    "la_bunch2.1": ("Demet boyu σt (ps)", "Bunch length σt (ps)"), "la_bunch2.2": ("Enerji yayılımı σE (keV)", "Energy spread σE (keV)"),
    "la_energy3.1": ("Demet enerjisi E (MeV)", "Beam energy E (MeV)"), "la_energy3.2": ("Kovuk kazancı ΔE (MeV)", "Cavity gain ΔE (MeV)"),
    "la_energy3.3": ("Faz φ (°)", "Phase φ (°)"),
    "la_geom4.1": ("Dipol açısı θ (°)", "Dipole angle θ (°)"), "la_geom4.2": ("Dipol uzunluğu Lb (m)", "Dipole length Lb (m)"),
    "la_geom4.3": ("Dış aralık d1 (m)", "Outer gap d1 (m)"), "la_geom4.4": ("Orta aralık d2 (m)", "Middle gap d2 (m)"),
    "la_und2.1": ("Periyot (mm)", "Period (mm)"), "la_und2.2": ("Ondülatör parametresi K", "Undulator parameter K"),
    "und2.1": ("Periyot (mm)", "Period (mm)"), "und2.2": ("Ondülatör parametresi K", "Undulator parameter K"),
    "per2.1": ("Periyot sayısı", "Number of periods"), "per2.2": ("Harmonik", "Harmonic"),
    "emit2.1": ("Yatay emitans ε_x (pm)", "Horizontal emittance ε_x (pm)"), "emit2.2": ("Düşey emitans ε_y (pm)", "Vertical emittance ε_y (pm)"),
    "betas.1": ("β_x (m)", "β_x (m)"), "betas.2": ("β_y (m)", "β_y (m)"),
    "mba2.1": ("Akromat sayısı", "Number of achromats"), "mba2.2": ("Akromat başına dipol", "Dipoles per achromat"),
    "ucell.1": ("Birim hücre uzunluğu (m)", "Unit cell length (m)"), "ucell.2": ("Dipol uzunluğu (m)", "Dipole length (m)"),
    "tunes.1": ("Yatay faz ilerlemesi/2π", "Horizontal phase advance/2π"), "tunes.2": ("Düşey faz ilerlemesi/2π", "Vertical phase advance/2π"),
    "ph2.1": ("Foton enerjisi (keV)", "Photon energy (keV)"), "ph2.2": ("Düşey emitans ε_y (pm)", "Vertical emittance ε_y (pm)"),
    "laser2.1": ("Lazer şiddeti a₀", "Laser strength a₀"), "laser2.2": ("Lazer dalga boyu λ (nm)", "Laser wavelength λ (nm)"),
})

# what a field means, shown under the mouse beside its unit and the values it takes
T.update({
    "energy.tip": ("eV, keV, MeV, GeV ya da TeV ile yazın, örneğin 150 MeV", "write it with eV, keV, MeV, GeV or TeV, for example 150 MeV"),
    "repeat.tip": ("iki katman bu kadar kez üst üste dizilir", "the two layers are stacked this many times"),
    "second.tip": ("malzemenin arkasına konan ikinci levha", "a second slab behind the material"),
    "n_show.tip": ("yalnız resimdeki iz sayısı; sonuç toplam parçacıktan hesaplanır", "only the number of tracks in the picture; the result comes from all particles"),
    "n_total.tip": ("çok parçacık istatistik hatayı küçültür (1/√N), süreyi uzatır", "more particles make the statistical error smaller (1/√N) and the run longer"),
    "spread2.1.tip": ("demetteki kinetik enerjilerin standart sapması", "standard deviation of the kinetic energies in the beam"),
    "spread2.2.tip": ("demet kesitinin standart sapması; 0 ince bir ışındır", "standard deviation of the beam's cross-section; 0 is a thin ray"),
    "cells2.1.tip": ("halkadaki odaklayan ve dağıtan mercek çiftleri", "pairs of a focusing and a defocusing lens in the ring"),
    "focal.tip": ("bir merceğin odak uzaklığı; hücre uzunluğunun dörtte birinden kısaysa hareket kararsızdır",
        "focal length of one lens; shorter than a quarter of the cell length the motion is unstable"),
    "beam2.1.tip": ("demetin konum ve açı uzayındaki alanı; büyüdükçe demet genişler", "area of the beam in position and angle; the larger, the wider the beam"),
    "sext2.1.tip": ("kromatikliği düzeltir; güçlü sekstupol kararlı bölgeyi daraltır", "corrects the chromaticity; a strong sextupole narrows the stable region"),
    "sext2.2.tip": ("kromatikliği düzeltir; güçlü sekstupol kararlı bölgeyi daraltır", "corrects the chromaticity; a strong sextupole narrows the stable region"),
    "radiate.tip": ("dipollerde yayılan ışımanın enerji kaybı ve sönümü", "energy loss and damping by the light radiated in the dipoles"),
    "offset.tip": ("demetin yörüngeden başlangıçtaki uzaklığı", "how far from the orbit the beam starts"),
    "size.tip": ("benzetilen kristal küpün bir kenarındaki birim hücre sayısı", "unit cells along one edge of the simulated crystal"),
    "pcm.tip": ("1 pcm = 10⁻⁵; çoğaltma katsayısındaki değişim", "1 pcm = 10⁻⁵; the change of the multiplication factor"),
    "dk_level.1.tip": ("bozunmanın bıraktığı düzeyin taban düzeyden yüksekliği", "height above the ground state of the level that the decay leaves"),
    "dk_level.2.tip": ("bozunmaların bu düzeye giden payı", "share of the decays that go to this level"),
    "dk_res.1.tip": ("dedektörün bir çizgiyi yaydığı tam genişlik, yarı yükseklikte", "full width at half height to which the detector spreads a line"),
    "dk_res.2.tip": ("bunun altındaki enerjiler sayılmaz", "energies below this are not counted"),
    "dk_fit.1.tip": ("Kurie doğrusunun uydurulduğu en küçük enerji; boşsa program seçer", "lowest energy of the straight-line fit; empty: the program chooses"),
    "dk_fit.2.tip": ("Kurie doğrusunun uydurulduğu en büyük enerji; boşsa program seçer", "highest energy of the straight-line fit; empty: the program chooses"),
    "dk_fermi.tip": ("çekirdeğin yükünün beta parçacığını yavaşlatması ya da hızlandırması", "how the charge of the nucleus slows or speeds the beta particle"),
    "dk_alpha.1.tip": ("gama yerine elektron atılan geçişlerin gamaya oranı", "ratio of transitions that eject an electron to those that emit a gamma"),
    "dk_live.tip": ("dedektörün saydığı gerçek süre", "the time during which the detector counts"),
    "nu_delta.tip": ("nötrino ve karşı nötrino farkını belirleyen faz", "the phase that makes neutrinos and antineutrinos differ"),
    "nu_rho.tip": ("yolun geçtiği kayanın yoğunluğu; madde etkisini belirler", "density of the rock on the way; it sets the matter effect"),
    "nu_width.tip": ("dedektörün enerji belirsizliği; salınımı siler", "energy uncertainty of the detector; it washes the oscillation out"),
    "dz_x_layer.tip": ("her katmandaki malzeme, ışınım uzunluğunun yüzdesi olarak; çoklu saçılmayı belirler",
        "material of each layer in percent of a radiation length; it sets the multiple scattering"),
    "dz_eta.tip": ("demete göre yön: 0 dik, büyüdükçe demete yakın", "direction to the beam: 0 is at a right angle, larger is closer to the beam"),
    "la_cav3.2.tip": ("kovuğun metre başına hızlandırma gerilimi", "accelerating voltage of the cavity per metre"),
    "la_cav3.3.tip": ("demetin RF tepesinden ne kadar önce ya da sonra geçtiği", "how far before or after the RF crest the bunch passes"),
    "la_energy3.2.tip": ("faz tepedeyken son kovuğun verdiği enerji", "energy that the last cavity gives on the crest"),
    "la_energy3.3.tip": ("demetin RF tepesinden kayması; sıkıştırma için eğim verir", "distance from the RF crest; it gives the slope needed for compression"),
    "la_geom4.1.tip": ("dört dipolün her birinin büküm açısı; R56'yı belirler", "bending angle of each of the four dipoles; it sets R56"),
    "la_und2.2.tip": ("K = 0,934 · B[T] · λu[cm]", "K = 0.934 · B[T] · λu[cm]"),
    "und2.2.tip": ("K = 0,934 · B[T] · λu[cm]", "K = 0.934 · B[T] · λu[cm]"),
    "betas.1.tip": ("ondülatördeki yatay demet boyutunu belirler", "sets the horizontal beam size in the undulator"),
    "betas.2.tip": ("ondülatördeki düşey demet boyutunu belirler", "sets the vertical beam size in the undulator"),
    "laser2.1.tip": ("elektronun lazer alanında ulaştığı indirgenmiş momentum; 1'in üstü görelidir",
        "reduced momentum of an electron in the laser field; above 1 it is relativistic"),
})


def text(lang: str, key: str, **kw) -> str:
    s = T[key][0 if lang == "tr" else 1]
    return shown(s.format(**kw), lang) if kw else s
