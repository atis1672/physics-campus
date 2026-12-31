"""Texts of the Solid State Physics Laboratory window, Turkish and English."""
from __future__ import annotations

from lab_common.decimals import shown
from lab_common.texts import COMMON

T = {
    **COMMON,
    "title": ("Katıhal Fiziği Laboratuvarı", "Solid State Physics Laboratory"),
    "cmd_hint": ("örnek: fononlar · iki atomlu zincir · Kronig Penney · grafen · bantlar başlat",
                 "example: phonons · diatomic chain · Kronig Penney · graphene · bands start"),
    "kind": ("Deney", "Experiment"),
    # tab 1: phonons
    "phonon": ("Fononlar", "Phonons"),
    "phonon_d": ("Örgü titreşimleri: zincirin dağınım bağıntısı, durum yoğunluğu, ısı sığası ve sonlu zincirin kipleri.",
                 "Lattice vibrations: the dispersion of a chain, the density of states, the heat capacity and the modes of a finite chain."),
    "k_mono": ("Tek atomlu zincir", "Monatomic chain"), "k_diatomic": ("İki atomlu zincir", "Diatomic chain"),
    "k_finite": ("Sonlu zincir: kipler", "Finite chain: modes"),
    "p_pair_km": ("Yay K (N/m), kütle M (u)", "Spring K (N/m), mass M (u)"), "p_pair_mm": ("Kütleler M₁, M₂ (u)", "Masses M₁, M₂ (u)"),
    "p_pair_ka": ("Yay K (N/m), hücre a (nm)", "Spring K (N/m), cell a (nm)"), "p_pair_nj": ("Atom n, kip j", "Atoms n, mode j"),
    "p_K": ("Yay K (N/m)", "Spring K (N/m)"), "p_M": ("Kütle M (u)", "Mass M (u)"), "p_M2": ("Kütle M₂ (u)", "Mass M₂ (u)"),
    "p_a": ("Örgü sabiti a (nm)", "Lattice constant a (nm)"), "p_kf": ("Dalga sayısı k (π/a)", "Wavevector k (π/a)"),
    "p_n": ("Atom sayısı n", "Number of atoms n"), "p_j": ("Kip j", "Mode j"),
    "p_branch": ("Dal", "Branch"), "p_acoustic": ("akustik", "acoustic"), "p_optical": ("optik", "optical"),
    "cap_mono": ("Tek atomlu zincir", "Monatomic chain"), "cap_diatomic": ("İki atomlu zincir", "Diatomic chain"),
    "cap_k": ("k = {k:.3g} π/a", "k = {k:.3g} π/a"), "cap_finite": ("{n} atom, kip j = {j}", "{n} atoms, mode j = {j}"),
    "cap_nu": ("ν = {f:.4g} THz", "ν = {f:.4g} THz"),
    "p_disp": ("Dağınım ν(k)", "Dispersion ν(k)"), "p_dos": ("Durum yoğunluğu g(ν)", "Density of states g(ν)"),
    "p_cv": ("Isı sığası C(T)", "Heat capacity C(T)"), "p_modes": ("Kiplerin frekansları", "Frequencies of the modes"),
    "p_shape": ("Kip j'nin biçimi", "Shape of mode j"), "p_fill": ("Kipler ve sonsuz zincir", "Modes and the infinite chain"),
    "l_exact": ("kesin", "exact"), "l_dynmat": ("dinamik matris", "dynamical matrix"), "l_hist": ("sayısal", "numerical"),
    "l_chain": ("zincir (sayısal)", "chain (numerical)"), "l_classical": ("klasik (Dulong–Petit)", "classical (Dulong–Petit)"),
    "l_debye": ("Debye (1B)", "Debye (1D)"), "l_eig": ("özdeğer", "eigenvalue"), "l_infinite": ("sonsuz zincir", "infinite chain"),
    "i_note_mono": ("Hesap: her k'de dinamik matrisin özdeğerleri, kapalı formülle karşılaştırılır; durum yoğunluğu ve ısı sığası bu "
                    "dağınımdan. Gösterim: k'deki dalganın atomları (boyuna, büyütülmüş).",
                    "Calculation: eigenvalues of the dynamical matrix at each k, compared with the closed formula; the density of states and "
                    "the heat capacity from this dispersion. Picture: the atoms of the wave at k (longitudinal, magnified)."),
    "i_note_diatomic": ("Hesap: her k'de 2×2 dinamik matrisin özdeğerleri, iki dalın kapalı formülüyle karşılaştırılır. Gösterim: seçilen "
                        "dalın atomları (mavi M₁, turuncu M₂).",
                        "Calculation: eigenvalues of the 2×2 dynamical matrix at each k, compared with the closed formula of both branches. "
                        "Picture: the atoms of the chosen branch (blue M₁, orange M₂)."),
    "i_note_finite": ("Hesap: duvarlar arasında n kütlenin üç köşegenli matrisinin özdeğerleri ve özvektörleri, kesin sinüslerle "
                      "karşılaştırılır. Gösterim: kip j'nin salınımı.",
                      "Calculation: eigenvalues and eigenvectors of the tridiagonal matrix of n masses between walls, compared with the exact "
                      "sines. Picture: mode j swinging."),
    "i_disp": ("Kapalı formülden en büyük bağıl fark {e:.1e}; en yüksek frekans {w:.4g} THz", "Largest relative difference from the closed formula {e:.1e}; highest frequency {w:.4g} THz"),
    "i_sound": ("Ses hızı a√(K/M) = {v:.0f} m/s; bu k'de grup hızı {g:.0f} m/s", "Speed of sound a√(K/M) = {v:.0f} m/s; group velocity at this k {g:.0f} m/s"),
    "i_debye1d": ("θ_D = ħv(π/a)/k_B = {t:.4g} K; en düşük T'de C/Nk = {c:.4f}, Debye {d:.4f}", "θ_D = ħv(π/a)/k_B = {t:.4g} K; at the lowest T, C/Nk = {c:.4f}, Debye {d:.4f}"),
    "i_gap": ("Bölge kenarında akustik dalın tepesi {a:.4g} THz, optik dalın dibi {o:.4g} THz: aralık {d:.4g} THz",
              "At the zone edge the acoustic branch tops out at {a:.4g} THz, the optical starts at {o:.4g} THz: a gap of {d:.4g} THz"),
    "i_optic0": ("Optik dal k = 0'da √(2K(1/M₁ + 1/M₂))/2π = {f:.4g} THz", "Optical branch at k = 0: √(2K(1/M₁ + 1/M₂))/2π = {f:.4g} THz"),
    "i_modes": ("Kesin sinüslerden en büyük bağıl fark {e:.1e}; {n} kip, {l:.4g}…{h:.4g} THz", "Largest relative difference from the exact sines {e:.1e}; {n} modes, {l:.4g}…{h:.4g} THz"),
    "i_mode_j": ("Kip {j}: ν = {f:.5g} THz, sonsuz zincirde k = {k:.4g} π/a'daki frekans", "Mode {j}: ν = {f:.5g} THz, the frequency of the infinite chain at k = {k:.4g} π/a"),
    "i_shape": ("Biçimin sin(jπl/(n+1))'den en büyük farkı {d:.1e}", "Largest difference of the shape from sin(jπl/(n+1)) {d:.1e}"),
    # tab 2: bands
    "bands": ("Elektron bantları", "Electron bands"),
    "bands_d": ("Periyodik potansiyelde elektron: Kronig–Penney, grafende sıkı bağ ve iki atlamalı zincir.",
                "An electron in a periodic potential: Kronig–Penney, tight binding in graphene and a chain with two hoppings."),
    "k_kp": ("Kronig–Penney zinciri", "Kronig–Penney chain"), "k_graphene": ("Grafen (sıkı bağ)", "Graphene (tight binding)"),
    "k_ssh": ("İki atlamalı zincir (SSH)", "Chain with two hoppings (SSH)"),
    "e_pair_ab": ("Dönem a, engel b (nm)", "Period a, barrier b (nm)"), "e_pair_vm": ("V₀ (eV), kütle m (mₑ)", "V₀ (eV), mass m (mₑ)"),
    "e_pair_t": ("Atlama t (eV), a_CC (nm)", "Hopping t (eV), a_CC (nm)"), "e_pair_ssh": ("Atlamalar t₁, t₂", "Hoppings t₁, t₂"),
    "e_cells": ("Hücre sayısı N", "Number of cells N"), "e_a": ("Dönem a (nm)", "Period a (nm)"), "e_b": ("Engel b (nm)", "Barrier b (nm)"),
    "e_V0": ("Engel V₀ (eV)", "Barrier V₀ (eV)"), "b_m": ("Kütle m (mₑ)", "Mass m (mₑ)"), "e_t": ("Atlama t (eV)", "Hopping t (eV)"),
    "e_acc": ("C–C uzaklığı (nm)", "C–C distance (nm)"), "e_t1": ("Atlama t₁", "Hopping t₁"), "e_t2": ("Atlama t₂", "Hopping t₂"),
    "e_b_lt_a": ("Engel genişliği b dönem a'dan küçük olmalı.", "The barrier width b must be smaller than the period a."),
    "cap_kp": ("Kronig–Penney: |ψ|² durur, Re ψ e^(−iEt/ħ) ile döner", "Kronig–Penney: |ψ|² stands, Re ψ turns as e^(−iEt/ħ)"),
    "cap_kp_t": ("k = {k:.3g} π/a, t = {u:.2f} h/E₁ (ince çizgi: Re ψ)", "k = {k:.3g} π/a, t = {u:.2f} h/E₁ (thin line: Re ψ)"),
    "cap_graphene": ("Grafen: E±(k), Dirac konileri (fareyle döndürün)", "Graphene: E±(k), Dirac cones (turn with the mouse)"), "cap_vf": ("v_F = {v:.3g}·10⁶ m/s", "v_F = {v:.3g}·10⁶ m/s"),
    "cap_ssh_t": ("Açık zincir: 1. atoma konan elektron, t = {t:.1f} ħ/{u}", "Open chain: electron put on atom 1, t = {t:.1f} ħ/{u}"),
    "cap_ssh_p": ("İlk 4 atomda {p:.0%}; çubuklar: E = {e:.1e} durumu", "{p:.0%} on the first 4 atoms; bars: the state at E = {e:.1e}"),
    "l_upper": ("üst bant E₊", "upper band E₊"), "l_lower": ("alt bant E₋", "lower band E₋"), "l_dirac": ("Γ–M–K–Γ yolu; bantlar K'de değer", "the path Γ–M–K–Γ; the bands touch at K"),
    "p_bands": ("Bantlar E(k)", "Bands E(k)"), "p_kpf": ("cos(ka) = f(E)", "cos(ka) = f(E)"), "p_gaps": ("Bant aralıkları", "Band gaps"),
    "p_gbands": ("Grafenin bantları", "Bands of graphene"), "p_cone": ("K çevresinde Dirac konisi", "Dirac cone around K"),
    "p_gdos": ("Durum yoğunluğu", "Density of states"), "p_ssh": ("Sonsuz zincirin bantları", "Bands of the infinite chain"),
    "p_open": ("Açık zincirin özdeğerleri", "Eigenvalues of the open chain"), "p_edge": ("E = 0'a en yakın durum", "State nearest E = 0"),
    "l_pw": ("düzlem dalgalar", "plane waves"), "l_nfe": ("2|V_G| (neredeyse serbest)", "2|V_G| (nearly free)"), "l_hmat": ("Hamilton matrisi", "Hamiltonian matrix"),
    "l_tb": ("sıkı bağ", "tight binding"), "l_linear": ("|E|A/(π(ħv_F)²)", "|E|A/(π(ħv_F)²)"), "l_open": ("açık zincir", "open chain"),
    "l_index": ("sıra", "index"), "l_site": ("konum", "site"),
    "i_note_kp": ("Hesap: düzlem dalga açılımı (161 dalga) ile sayısal bantlar, cos(ka) = f(E) koşulunun kesin kökleriyle karşılaştırılır. "
                  "Gösterim: potansiyel, k'de durgun |ψ|² ve dönen Re ψ.",
                  "Calculation: bands from a plane-wave expansion (161 waves), compared with the exact roots of cos(ka) = f(E). Picture: "
                  "the potential, steady |ψ|² and turning Re ψ at k."),
    "i_kp_err": ("Düzlem dalgalar ile kesin kökler arasında en büyük fark {e:.1e} eV ({n} dalga)", "Largest difference between plane waves and exact roots {e:.1e} eV ({n} waves)"),
    "i_kp_edges": ("İzinli bantlar (eV): {v}", "Allowed bands (eV): {v}"),
    "i_kp_gaps": ("Aralıklar (eV): {v}; neredeyse serbest 2|V_G|: {w}", "Gaps (eV): {v}; nearly free 2|V_G|: {w}"),
    "i_kp_free": ("Serbest elektronun bölge kenarındaki enerjisi ħ²(π/a)²/2m = {e:.4g} eV", "Free electron at the zone edge ħ²(π/a)²/2m = {e:.4g} eV"),
    "i_note_graphene": ("Hesap: en yakın komşu sıkı bağ, her k'de 2×2 Hamilton matrisinin özdeğerleri, kapalı biçimle karşılaştırılır; durum "
                        "yoğunluğu 360 000 noktalı ızgaradan. Gösterim: iki bant E±(k), K'de Dirac konileri ve Γ–M–K–Γ yolu (3B, döner).",
                        "Calculation: nearest-neighbour tight binding, eigenvalues of the 2×2 Hamiltonian at each k, compared with the closed "
                        "form; the density of states from a grid of 360 000 points. Picture: both bands E±(k), the Dirac cones at K and the path Γ–M–K–Γ (3D, turns)."),
    "i_g_err": ("Kapalı biçimden en büyük fark {e:.1e} eV", "Largest difference from the closed form {e:.1e} eV"),
    "i_g_points": ("Γ'da ±3t = ±{g:.4g} eV, M'de ±t = ±{m:.4g} eV, K'da 0", "At Γ ±3t = ±{g:.4g} eV, at M ±t = ±{m:.4g} eV, at K 0"),
    "i_vf": ("Fermi hızı 3ta/(2ħ) = {v:.4g} m/s; ħv_F = {h:.4g} eV·nm", "Fermi velocity 3ta/(2ħ) = {v:.4g} m/s; ħv_F = {h:.4g} eV·nm"),
    "i_gdos": ("|E| < 0,15t'de sayısal durum yoğunluğu doğrusal yasanın {r:.4f} katı", "For |E| < 0.15t the numerical density of states is {r:.4f} times the linear law"),
    "i_note_ssh": ("Hesap: sonsuz zincirde 2×2 matrisin özdeğerleri kapalı biçimle; açık zincirde üç köşegenli matrisin özdeğerleri. Gösterim: "
                   "1. atoma konan elektronun zamanla yayılışı (kesin: özdurumlar toplamı); çubuklar E = 0'a en yakın durum.",
                   "Calculation: eigenvalues of the 2×2 matrix of the infinite chain against the closed form; eigenvalues of the tridiagonal "
                   "matrix of the open chain. Picture: an electron put on atom 1 as it spreads in time (exact: a sum over eigenstates); bars: the state nearest E = 0."),
    "i_ssh_err": ("Kapalı biçimden en büyük fark {e:.1e}; aralık 2|t₁ − t₂| = {g:.4g}", "Largest difference from the closed form {e:.1e}; gap 2|t₁ − t₂| = {g:.4g}"),
    "i_ssh_zero": ("E = 0'a en yakın durum |E| = {e:.2e}; ölçek (t₁/t₂)^N = {r:.2e}", "State nearest E = 0: |E| = {e:.2e}; scale (t₁/t₂)^N = {r:.2e}"),
    "i_ssh_topo": ("t₁ < t₂: uçlarda iki durum E ≈ 0'da (topolojik evre).", "t₁ < t₂: two states at E ≈ 0 sit at the ends (topological phase)."),
    "i_ssh_trivial": ("t₁ ≥ t₂: uç durumu yok, E = 0 aralığın ortasında boş.", "t₁ ≥ t₂: no end states, E = 0 stays empty in the middle of the gap."),
}

HELP = ("""KOMUTLAR (Ctrl+K kutusuna yazın ya da 🎤 / Ctrl+Boşluk ile söyleyin)

  fononlar                     tek atomlu zincir     iki atomlu zincir, optik, akustik
  sonlu zincir, kip 3          yay 10, kütle 40      dalga sayısı 0,5
  bantlar, Kronig Penney       engel 2               grafen, atlama 2,8
  SSH zinciri, hücre 20
  durdur, tekrar, yavaş, hızlı, yakınlaş, uzaklaş, sığdır
  resim kaydet, animasyon kaydet, veri kaydet, rapor kaydet, yeni deney

BİRİMLER: yay N/m, kütle atomik kütle birimi u, a nm, frekans THz; elektronlarda x nm, E eV, kütle mₑ.

NE GERÇEK, NE YALINLAŞTIRILMIŞ?
• Zincirler bir boyutlu ve yalnız en yakın komşu yaylı; gerçek katıda üç boyut, enine dallar ve uzak komşular vardır.
• Isı sığası bu zincirin kendi dağınımındandır; üç boyutlu Debye modeli İstatistiksel Fizik laboratuvarındadır.
• Kronig–Penney: tek elektron, kare engeller; gerçek kristal potansiyeli yumuşaktır ve elektronlar etkileşir.
• Grafen: yalnız en yakın komşu atlaması t = 2,8 eV; ikinci komşular elektron–boşluk simetrisini biraz bozar.
• SSH: atlamalar elle seçilir; poliasetilende bunlar örgünün kendi bozulmasından gelir.
""", """COMMANDS (type them in the Ctrl+K box, or say them with 🎤 / Ctrl+Space)

  phonons                      monatomic chain       diatomic chain, optical, acoustic
  finite chain, mode 3         spring 10, mass 40    wavevector 0.5
  bands, Kronig Penney         barrier 2             graphene, hopping 2.8
  SSH chain, cells 20
  stop, replay, slower, faster, zoom in, zoom out, fit
  save picture, save animation, save data, save report, new experiment

UNITS: springs in N/m, masses in atomic mass units u, a in nm, frequencies in THz; for electrons x in nm, E in eV, mass in mₑ.

WHAT IS REAL AND WHAT IS SIMPLIFIED?
• The chains are one-dimensional with nearest-neighbour springs only; a real solid has three dimensions, transverse branches and
  further neighbours.
• The heat capacity comes from this chain's own dispersion; the three-dimensional Debye model is in the Statistical Physics lab.
• Kronig–Penney: one electron, square barriers; a real crystal potential is smooth and the electrons interact.
• Graphene: nearest-neighbour hopping t = 2.8 eV only; second neighbours break the electron–hole symmetry a little.
• SSH: the hoppings are chosen by hand; in polyacetylene they come from the lattice's own distortion.
""")

# the fields that stand behind one name in the experiment files, each with a row, a name and a unit of its own in the form
T.update({
    "p_pair_km.1": ("Yay sabiti K (N/m)", "Spring constant K (N/m)"), "p_pair_km.2": ("Kütle M (u)", "Mass M (u)"),
    "p_pair_mm.1": ("Kütle M₁ (u)", "Mass M₁ (u)"), "p_pair_mm.2": ("Kütle M₂ (u)", "Mass M₂ (u)"),
    "p_pair_ka.1": ("Yay sabiti K (N/m)", "Spring constant K (N/m)"), "p_pair_ka.2": ("Hücre boyu a (nm)", "Cell length a (nm)"),
    "p_pair_nj.1": ("Atom sayısı n", "Number of atoms n"), "p_pair_nj.2": ("Kip numarası j", "Mode number j"),
    "e_pair_ab.1": ("Dönem a (nm)", "Period a (nm)"), "e_pair_ab.2": ("Engel genişliği b (nm)", "Barrier width b (nm)"),
    "e_pair_vm.1": ("Engel yüksekliği V₀ (eV)", "Barrier height V₀ (eV)"), "e_pair_vm.2": ("Kütle m (mₑ)", "Mass m (mₑ)"),
    "e_pair_t.1": ("Atlama t (eV)", "Hopping t (eV)"), "e_pair_t.2": ("Bağ boyu a_CC (nm)", "Bond length a_CC (nm)"),
    "e_pair_ssh.1": ("Hücre içi atlama t₁", "Hopping in the cell t₁"), "e_pair_ssh.2": ("Hücreler arası t₂", "Between cells t₂"),
})

# what a field means, shown under the mouse beside its unit and the values it takes
T.update({
    "p_kf.tip": ("resimde gösterilen dalganın sayısı; 1 bölge sınırıdır", "wavevector of the wave in the picture; 1 is the zone boundary"),
    "e_pair_t.1.tip": ("komşu atomlar arasında elektronun atlama enerjisi", "energy of an electron hopping between neighbouring atoms"),
    "e_pair_ssh.1.tip": ("t₁ < t₂ iken uçlarda durum belirir", "end states appear when t₁ < t₂"),
    "p_pair_nj.2.tip": ("1 en uzun dalga boylu kiptir", "1 is the mode with the longest wave"),
})


def text(lang: str, key: str, **kw) -> str:
    s = T[key][0 if lang == "tr" else 1]
    return shown(s.format(**kw), lang) if kw else s
