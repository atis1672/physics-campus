"""Help → Physics and mathematics of the Nuclear and Particle Physics Laboratory (lab_common.help_window). The equations are
those of particle_lab (nuclei, decays, scattering, neutrinos, matter, crystal, collisions, detector, ring, linac, light); every
"⚠" line beside the equations is a deliberate limit of the model."""

TOPICS = {
    "nuclear": ("""# Çekirdek
Ölçülmüş çekirdekler (NUBASE2020) ve onlardan çıkan hesaplar: bozunma zincirleri, tepkime enerjileri, füzyon, fisyon, Rutherford saçılması,
kabuk modeli. Enerjiler MeV, uzunluklar fm.

## Nüklid haritası ve kararlılık vadisi
### Model ve varsayımlar
Kütleler, yarı ömürler ve dallanmalar NUBASE2020 değerlendirmesinden (sonraki ölçümler NEWER listesinde). Bağlanma enerjisinin düzgün
kısmı sıvı damla modeli; katsayılar A ≥ 16 çekirdeklerin ölçülmüş kütlelerine burada uyarlanır.
### Denklemler
    B(A, Z) = a_v A − a_s A^{2/3} − a_c Z(Z − 1)/A^{1/3} − a_a (A − 2Z)²/A ± δ(A)   (Bethe–Weizsäcker)
    ayırma enerjileri S_n = B(A, Z) − B(A − 1, Z),  S_p = B(A, Z) − B(A − 1, Z − 1)
    Q_α = [M(A, Z) − M(A − 4, Z − 2) − M(⁴He)]c²;  Royer: log₁₀ T½ = a + b A^{1/6} √Z + c Z/√Q_α
    ⚠ sınır: sıvı damla kabuk etkilerini içermez: sihirli sayılarda ve hafif çekirdeklerde birkaç MeV sapar
### Türetme
Hacim terimi doymuş çekirdek kuvvetinden, yüzey terimi yüzeydeki eksik bağlardan, Coulomb terimi düzgün yüklü küreden (3/5 · e²Z²/R), asimetri
terimi Pauli ilkesinden (Fermi gazı), çiftlenim terimi çift-çift çekirdeklerin fazla bağından gelir. Royer formülü Gamow tünellemesinin
logaritmasıdır; boy terimi uyarlamadan gelir.
### Sayısal yöntem ve hata
Katsayılar doğrusal en küçük kareler; ölçülen kütlelerden kök ortalama kare sapma pencerede yazılır (yaklaşık 3 MeV). Q değerleri ölçülmüş
kütle farklarından; ²³⁸U için Q_α = 4,27 MeV testte.
### Geçerlilik sınırı
Sıvı damla kabuk etkilerini (sihirli sayılar) içermez; hafif çekirdeklerde ve kapalı kabuklarda sapma büyüktür. Royer formülü yalnız çift-çift
alfa yayıcılar içindir.
### Kaynaklar
F. G. Kondev ve ark., NUBASE2020, Chin. Phys. C 45, 030001 (2021); C. F. von Weizsäcker, Z. Phys. 96, 431 (1935); G. Royer, J. Phys. G 26,
1149 (2000); K. S. Krane, Introductory Nuclear Physics (Wiley, 1988) bölüm 3, 8.

## Bozunma zinciri
### Model ve varsayımlar
Bir başlangıç çekirdeğinin bütün torunları, NUBASE2020 dallanmalarıyla; her çekirdek kendi yarı ömrüyle bozunur. Ya Bateman çözümü
(ortalama sayılar) ya da tek tek atomlar (Monte Carlo).
### Denklemler
    dN_i/dt = −λ_i N_i + Σ_j b_ji λ_j N_j,  λ = ln 2 / T½
    Bateman (doğrusal zincir): N_n(t) = N₁(0) (Π_{i<n} λ_i) Σ_i e^{−λ_i t} / Π_{j≠i}(λ_j − λ_i)
    aktiflik A_i = λ_i N_i;  dünyevi denge A_n = A₁ (T½,₁ ≫ T½,n)
    ⚠ sınır: dallanmalar ve yarı ömürler ölçülmüş değerlerdir; uyarılmış durum (izomer) ayrımı yalnız NUBASE'deki kadar
### Türetme
Her çekirdeğin bozunma olasılığı birim zamanda sabittir (üstel yasa); besleyen ve bozunan terimlerin dengesi doğrusal diferansiyel denklem
sistemi kurar. Doğrusal zincirde Laplace dönüşümüyle Bateman toplamı çıkar.
### Sayısal yöntem ve hata
Dallanan zincir, besleyenler önce gelecek sırayla matris üstel (özdeğerlerle) çözülür; yarı ömürleri çok yakın çekirdeklerde tekilliğe karşı
küçük bir ayrım kullanılır. Tek atomlar üstel bekleme süreleriyle (tohumlu).
### Geçerlilik sınırı
NUBASE2020 izomerlere giden dalları listelemez (⁹⁹Mo doğrudan ⁹⁹Tc'ye gider). Nötron yakalama ve dış besleme yok.
### Kaynaklar
H. Bateman, Proc. Cambridge Philos. Soc. 15, 423 (1910); F. G. Kondev ve ark. (2021); K. S. Krane (1988) bölüm 6.

## Reaksiyon ve füzyon
### Model ve varsayımlar
İki cisim tepkimesi a + A → b + B; Q değeri ölçülmüş kütlelerden. Füzyonda Maxwell dağılımlı plazma, Bosch–Hale tepkime hızları.
### Denklemler
    Q = (m_a + m_A − m_b − m_B)c²;  eşik (Q < 0) T_eş = −Q (m_a + m_A + m_b + m_B)/(2m_A)
    Coulomb engeli V_C = Z_aZ_A e²/(4πε₀ (R_a + R_A)),  R = 1,2 A^{1/3} fm;  Gamow enerjisi E_G = 2μc²(παZ_aZ_A)²
    Gamow tepesi E₀ = (E_G (kT)²/4)^{1/3};  ⟨σv⟩ Bosch–Hale parametrik biçimi (0,2–100 keV)
    tutuşma (yalnız alfa ısıtması) n T τ = 12 T² / (⟨σv⟩ E_α)
    ⚠ sınır: Bosch–Hale formülü 0,2–100 keV aralığında; tutuşma ölçütü ışıma ve taşınım kayıplarını içermez
### Türetme
Eşik, kütle merkezinde yeterli enerji koşulundan (değişmez kütle). Coulomb engelinin altında tünelleme olasılığı e^{−√(E_G/E)}, Maxwell
dağılımı e^{−E/kT} ile çarpılınca dar bir tepe verir (Gamow penceresi). Tutuşma, alfa ısıtmasının yayılan enerjiyi dengelemesidir.
### Sayısal yöntem ve hata
Kapalı formüller; Bosch–Hale tablosuyla bağıl 10⁻³ içinde sınanır.
### Geçerlilik sınırı
Işınım kaybı (bremsstrahlung) tutuşmada yok; ⟨σv⟩ yalnız 0,2–100 keV aralığında.
### Kaynaklar
H.-S. Bosch, G. M. Hale, Nucl. Fusion 32, 611 (1992); J. D. Lawson, Proc. Phys. Soc. B 70, 6 (1957); K. S. Krane (1988) bölüm 11, 14.

## Fisyon ve reaktör kinetiği
### Model ve varsayımlar
Tek tek fisyonlar: parça kütleleri beş Gauss'un toplamından (asimetrik standart I/II ve küçük simetrik pay), yük ortalama yük yoğunluğu
yakınında, kinetik enerji Viola formülünden. Reaktör kinetiği: ²³⁵U'nun altı gecikmeli nötron grubu, geri besleme yok.
### Denklemler
    toplam kinetik enerji (Viola) TKE = 0,1189 Z²/A^{1/3} + 7,3 MeV
    nokta kinetik: dn/dt = ((ρ − β)/Λ) n + Σ λ_i C_i,  dC_i/dt = (β_i/Λ) n − λ_i C_i
    istemsiz kritiklik ρ < β;  kararlı periyot T: ρ = Λ/T + Σ β_i/(1 + λ_i T)  (inhour)
    ⚠ sınır: nokta kinetiği: uzaysal dağılım ve sıcaklık geri beslemesi yok; ρ ≥ β (anında kritik) reddedilir
### Türetme
Viola formülü iki parçanın Coulomb itmesinin, ölçülmüş TKE'lere uyarlanmış biçimidir. Nokta kinetik, nötron sayısının ve gecikmeli nötron
öncüllerinin dengesidir; gecikmeli nötronlar reaktörü denetlenebilir yapar.
### Sayısal yöntem ve hata
Fisyonlar tohumlu Monte Carlo. Kinetik denklemler sabit katsayılı doğrusal bir sistemdir: özdeğer ve özvektörleriyle kesin çözülür (SciPy eig). Keepin grup verileri.
### Geçerlilik sınırı
Kritik kütleler ve düzenekler kasıtlı olarak hesaplanmaz; kinetik verilmiş reaktiviteyle ve istemsiz kritikliğin altında çalışır. Sıcaklık ve
zehirlenme geri beslemesi yok.
### Kaynaklar
V. E. Viola ve ark., Phys. Rev. C 31, 1550 (1985); G. R. Keepin ve ark., Phys. Rev. 107, 1044 (1957); J. R. Lamarsh, Introduction to Nuclear
Reactor Theory (Addison-Wesley, 1966).

## Rutherford saçılması
### Model ve varsayımlar
Nokta yükler arasında klasik Coulomb itmesi; hedef çekirdek geri teper (indirgenmiş kütle), göreli olmayan.
### Denklemler
    dσ/dΩ = (zZe²/(4πε₀ · 4E))² / sin⁴(θ/2)  (kütle merkezinde)
    çarpma parametresi b = (d/2) cot(θ/2);  en yakın yaklaşma (kafa kafaya) d = zZe²/(4πε₀ E)
    ⚠ sınır: nokta yükler: d çekirdek yarıçapına yaklaşınca (büyük açı, yüksek enerji) çekirdek kuvveti sapma verir
### Türetme
Coulomb yörüngesi hiperboldür; açısal momentum ve enerji korunumu b ile saçılma açısını bağlar. Halkaya düşen parçacık sayısı 2πb db'den
kesit çıkar.
### Sayısal yöntem ve hata
Yörüngeler hareket denkleminin sayısal tümleviyle çizilir; formülle karşılaştırılır.
### Geçerlilik sınırı
Mermi çekirdeğe değecek kadar yaklaşırsa (d ≲ R_a + R_A) çekirdek kuvveti devreye girer ve formül bozulur; perdeleme yok.
### Kaynaklar
E. Rutherford, Phil. Mag. 21, 669 (1911); H. Geiger, E. Marsden, Phil. Mag. 25, 604 (1913); H. Goldstein, Classical Mechanics, 3. bs. bölüm 3.

## Kabuk modeli ve yoğunluk
### Model ve varsayımlar
Bağımsız nükleonlar Bohr–Mottelson Woods–Saxon kuyusunda, spin-yörünge terimiyle; protonlara Coulomb eklenir.
### Denklemler
    V(r) = −V₀ f(r) + V_ls (l·s) (r₀²/r) df/dr,  f = 1/(1 + e^{(r − R)/a}),  R = 1,27 A^{1/3} fm,  a = 0,67 fm
    V₀ = 51 ∓ 33 (N − Z)/A MeV (nötron/proton), V_ls = 0,44 V₀;  radyal denklem −(ħ²/2m)u'' + [V + ħ²l(l+1)/(2mr²)]u = Eu
    yoğunluk ρ(r) = Σ_dolu (2j + 1) |u(r)/r|² / 4π
    ⚠ sınır: tek parçacık Woods–Saxon; çiftlenim, deformasyon ve öz-tutarlı alan yok, üst düzeyler sırası değişebilir
### Türetme
Ortalama alan yaklaşımı her nükleonun ötekilerin oluşturduğu kuyuda bağımsız hareket ettiğini söyler; güçlü spin-yörünge yarılması sihirli
sayıları (2, 8, 20, 28, 50, 82, 126) verir.
### Sayısal yöntem ve hata
Radyal denklem sonlu farklarla, üç köşegenli özdeğer problemi; ²⁰⁸Pb proton yarıçapı 5,5 fm ve sihirli sayılar testte.
### Geçerlilik sınırı
Artık etkileşim, deformasyon ve çiftlenim yok; uyarılmış durumlar yalnız tek parçacık düzeyleridir.
### Kaynaklar
A. Bohr, B. R. Mottelson, Nuclear Structure I (Benjamin, 1969); M. G. Mayer, Phys. Rev. 75, 1969 (1949); O. Haxel, J. H. D. Jensen,
H. E. Suess, Phys. Rev. 75, 1766 (1949).
""", """# Nucleus
The measured nuclides (NUBASE2020) and what follows from them: decay chains, reaction energies, fusion, fission, Rutherford scattering,
the shell model. Energies in MeV, lengths in fm.

## Nuclide chart, valley of stability
### Model and assumptions
Masses, half-lives and branches from the NUBASE2020 evaluation (later measurements in the NEWER list). The smooth part of the binding
energy is the liquid-drop model; its coefficients are fitted here to the measured masses of nuclides with A ≥ 16.
### Equations
    B(A, Z) = a_v A − a_s A^{2/3} − a_c Z(Z − 1)/A^{1/3} − a_a (A − 2Z)²/A ± δ(A)   (Bethe–Weizsäcker)
    separation energies S_n = B(A, Z) − B(A − 1, Z),  S_p = B(A, Z) − B(A − 1, Z − 1)
    Q_α = [M(A, Z) − M(A − 4, Z − 2) − M(⁴He)]c²;  Royer: log₁₀ T½ = a + b A^{1/6} √Z + c Z/√Q_α
    ⚠ limit: the liquid drop has no shell effects: it is off by several MeV at magic numbers and for light nuclei
### Derivation
The volume term comes from the saturated nuclear force, the surface term from the missing bonds at the surface, the Coulomb term from a
uniformly charged sphere (3/5 · e²Z²/R), the asymmetry term from the Pauli principle (Fermi gas), the pairing term from the extra binding
of even-even nuclei. Royer's formula is the logarithm of Gamow tunnelling with a fitted size term.
### Numerical method and error
Coefficients by linear least squares; the root-mean-square deviation from the measured masses is written in the window (about 3 MeV). Q
values from measured mass differences; Q_α = 4.27 MeV for ²³⁸U in the test.
### Limits of validity
The liquid drop has no shell effects (magic numbers); deviations are large for light nuclei and closed shells. Royer's formula is for
even-even alpha emitters only.
### Sources
F. G. Kondev et al., NUBASE2020, Chin. Phys. C 45, 030001 (2021); C. F. von Weizsäcker, Z. Phys. 96, 431 (1935); G. Royer, J. Phys. G 26,
1149 (2000); K. S. Krane, Introductory Nuclear Physics (Wiley, 1988) ch. 3, 8.

## Decay chain
### Model and assumptions
All descendants of a starting nuclide with the NUBASE2020 branches; every nuclide decays with its own half-life. Either Bateman's solution
(mean numbers) or single atoms (Monte Carlo).
### Equations
    dN_i/dt = −λ_i N_i + Σ_j b_ji λ_j N_j,  λ = ln 2 / T½
    Bateman (linear chain): N_n(t) = N₁(0) (Π_{i<n} λ_i) Σ_i e^{−λ_i t} / Π_{j≠i}(λ_j − λ_i)
    activity A_i = λ_i N_i;  secular equilibrium A_n = A₁ (T½,₁ ≫ T½,n)
    ⚠ limit: branchings and half-lives are measured values; isomers are told apart only as far as NUBASE does
### Derivation
Each nucleus decays with a constant probability per unit time (the exponential law); the balance of feeding and decay gives a linear system
of differential equations. For a linear chain the Laplace transform gives Bateman's sum.
### Numerical method and error
The branching chain, ordered so that feeders come first, is solved with the matrix exponential (eigenvalues); a small separation guards
against the singularity of nearly equal half-lives. Single atoms by exponential waiting times (seeded).
### Limits of validity
NUBASE2020 does not list branches to isomers (⁹⁹Mo goes straight to ⁹⁹Tc). No neutron capture and no outside feeding.
### Sources
H. Bateman, Proc. Cambridge Philos. Soc. 15, 423 (1910); F. G. Kondev et al. (2021); K. S. Krane (1988) ch. 6.

## Reactions and fusion
### Model and assumptions
Two-body reactions a + A → b + B; Q from measured masses. Fusion in a Maxwellian plasma with the Bosch–Hale reactivities.
### Equations
    Q = (m_a + m_A − m_b − m_B)c²;  threshold (Q < 0) T_th = −Q (m_a + m_A + m_b + m_B)/(2m_A)
    Coulomb barrier V_C = Z_aZ_A e²/(4πε₀ (R_a + R_A)),  R = 1.2 A^{1/3} fm;  Gamow energy E_G = 2μc²(παZ_aZ_A)²
    Gamow peak E₀ = (E_G (kT)²/4)^{1/3};  ⟨σv⟩ in the parametric form of Bosch–Hale (0.2–100 keV)
    ignition (alpha heating alone) n T τ = 12 T² / (⟨σv⟩ E_α)
    ⚠ limit: the Bosch–Hale fit holds over 0.2–100 keV; the ignition criterion leaves out radiation and transport losses
### Derivation
The threshold follows from enough energy in the centre of mass (the invariant mass). Below the Coulomb barrier the tunnelling probability
e^{−√(E_G/E)} times the Maxwell distribution e^{−E/kT} gives a narrow peak (the Gamow window). Ignition is where alpha heating balances the
energy that leaves.
### Numerical method and error
Closed formulas; checked against the Bosch–Hale table within 10⁻³ relative.
### Limits of validity
No radiation loss (bremsstrahlung) in the ignition condition; ⟨σv⟩ only for 0.2–100 keV.
### Sources
H.-S. Bosch, G. M. Hale, Nucl. Fusion 32, 611 (1992); J. D. Lawson, Proc. Phys. Soc. B 70, 6 (1957); K. S. Krane (1988) ch. 11, 14.

## Fission and reactor kinetics
### Model and assumptions
Fissions one by one: fragment masses from a sum of five Gaussians (asymmetric standard I/II and a small symmetric part), charges near the
mean charge density, kinetic energy from Viola's formula. Reactor kinetics: the six delayed-neutron groups of ²³⁵U, no feedback.
### Equations
    total kinetic energy (Viola) TKE = 0.1189 Z²/A^{1/3} + 7.3 MeV
    point kinetics: dn/dt = ((ρ − β)/Λ) n + Σ λ_i C_i,  dC_i/dt = (β_i/Λ) n − λ_i C_i
    prompt critical at ρ = β;  stable period T: ρ = Λ/T + Σ β_i/(1 + λ_i T)  (inhour)
    ⚠ limit: point kinetics: no spatial distribution and no temperature feedback; ρ ≥ β (prompt critical) is refused
### Derivation
Viola's formula is the Coulomb repulsion of the two fragments in a form fitted to measured TKE values. Point kinetics is the balance of the
neutrons and the delayed-neutron precursors; the delayed neutrons make a reactor controllable.
### Numerical method and error
Fissions by seeded Monte Carlo. The kinetic equations are a linear system with constant coefficients: solved exactly with its eigenvalues and eigenvectors (SciPy eig). Keepin's group data.
### Limits of validity
Critical masses and assemblies are left out on purpose; kinetics works with a given reactivity, below prompt critical only. No temperature or
poisoning feedback.
### Sources
V. E. Viola et al., Phys. Rev. C 31, 1550 (1985); G. R. Keepin et al., Phys. Rev. 107, 1044 (1957); J. R. Lamarsh, Introduction to Nuclear
Reactor Theory (Addison-Wesley, 1966).

## Rutherford scattering
### Model and assumptions
Classical Coulomb repulsion between point charges; the target nucleus recoils (reduced mass), non-relativistic.
### Equations
    dσ/dΩ = (zZe²/(4πε₀ · 4E))² / sin⁴(θ/2)  (centre of mass)
    impact parameter b = (d/2) cot(θ/2);  closest approach (head on) d = zZe²/(4πε₀ E)
    ⚠ limit: point charges: when d approaches the nuclear radius (large angle, high energy) the nuclear force makes it deviate
### Derivation
A Coulomb orbit is a hyperbola; conservation of angular momentum and energy relates b to the scattering angle. The number of particles
falling into a ring 2πb db gives the cross section.
### Numerical method and error
The orbits are drawn from a numerical integration of the equation of motion; compared with the formula.
### Limits of validity
When the projectile comes close enough to touch (d ≲ R_a + R_A) the nuclear force acts and the formula fails; no screening.
### Sources
E. Rutherford, Phil. Mag. 21, 669 (1911); H. Geiger, E. Marsden, Phil. Mag. 25, 604 (1913); H. Goldstein, Classical Mechanics, 3rd ed. ch. 3.

## Shell model and density
### Model and assumptions
Independent nucleons in the Bohr–Mottelson Woods–Saxon well with a spin-orbit term; Coulomb added for protons.
### Equations
    V(r) = −V₀ f(r) + V_ls (l·s) (r₀²/r) df/dr,  f = 1/(1 + e^{(r − R)/a}),  R = 1.27 A^{1/3} fm,  a = 0.67 fm
    V₀ = 51 ∓ 33 (N − Z)/A MeV (neutron/proton), V_ls = 0.44 V₀;  radial equation −(ħ²/2m)u'' + [V + ħ²l(l+1)/(2mr²)]u = Eu
    density ρ(r) = Σ_filled (2j + 1) |u(r)/r|² / 4π
    ⚠ limit: a single-particle Woods–Saxon; no pairing, deformation or self-consistent field, the order of the upper levels can change
### Derivation
The mean-field approximation says each nucleon moves independently in the well made by the others; the strong spin-orbit splitting gives
the magic numbers (2, 8, 20, 28, 50, 82, 126).
### Numerical method and error
The radial equation by finite differences, a tridiagonal eigenvalue problem; the proton radius of ²⁰⁸Pb (5.5 fm) and the magic numbers in
the test.
### Limits of validity
No residual interaction, deformation or pairing; excited states are single-particle levels only.
### Sources
A. Bohr, B. R. Mottelson, Nuclear Structure I (Benjamin, 1969); M. G. Mayer, Phys. Rev. 75, 1969 (1949); O. Haxel, J. H. D. Jensen,
H. E. Suess, Phys. Rev. 75, 1766 (1949).
"""),
    "decay": ("""# Bozunma
Beta bozunmasının tayfı ve ft değeri, gama geçişlerinin Weisskopf tahmini, NaI ve HPGe dedektörlerinde gama tayfı; kendi tayf dosyanız.
Elektron enerjisi T keV; formüllerin içinde toplam enerji W = 1 + T/mc² ve momentum p = √(W² − 1), mc² ve mc biriminde.

## Beta spektrumu (ölçüm benzetimi)
### Model ve varsayımlar
İzinli ve birinci yasaklı tek (unique) geçişler; göreli Fermi işlevi, çekirdek yarıçapı R = 1,2 A^{1/3} fm. Ölçüm: tayftan çekilen olaylar,
Gauss çözünürlük, eşik ve Poisson sayım.
### Denklemler
    dN/dW ∝ F(Z, W) p W (W₀ − W)² S(W),  S = 1 (izinli),  S = p² + q², q = W₀ − W (birinci yasaklı tek)
    F(Z, W) = 2(1 + γ)(2pR)^{2γ−2} e^{πη} |Γ(γ + iη)|² / Γ(2γ + 1)²,  γ = √(1 − (αZ)²),  η = ±αZ W/p (β⁻ +, β⁺ −; Z kız çekirdeğin)
    Kurie işlevi K = √(N/(F p W S)) ∝ (W₀ − W);  f = ∫₁^{W₀} F p W (W₀ − W)² S dW;  log ft, t = T½ / dal
    ⚠ sınır: çekirdeğin sonlu boyutu, perdeleme ve ışınım düzeltmeleri yok (ağır çekirdeklerde log ft'de birkaç yüzde)
### Türetme
Fermi'nin altın kuralı: bozunma hızı ∝ |M|² × son durum yoğunluğu. Elektron ve nötrino arasında enerji paylaşımı p²dp · (W₀ − W)²dq
evre uzayını verir; Fermi işlevi kız çekirdeğin Coulomb alanının elektron dalgasını çekirdekte büyütmesidir (β⁻) ya da küçültmesi (β⁺).
Kurie çizimi izinli tayfı doğruya çevirir; doğrunun sıfırı uç noktadır.
### Sayısal yöntem ve hata
f, p değişkeninde Simpson kuralıyla (W = 1'de düzgün). Kurie doğrusu Poisson ağırlıklı en küçük karelerle; uç nokta Q = −a/b ve hatası
kovaryanstan. Nötronun f'si (Wilkinson 1982), ³H, ¹⁴C, ³²P'nin log ft'si (ENSDF) ve 12 tohumda uç noktanın hatası içinde çıkması testte.
### Geçerlilik sınırı
Birinci yasaklı tek olmayan geçişlerin biçimi hesaplanmaz. Çözünürlük ve eşik bir ölçüm modelidir; dedektörün geri saçılması yok.
### Kaynaklar
E. Fermi, Z. Phys. 88, 161 (1934); P. Huber, Phys. Rev. C 84, 024617 (2011); H. Behrens, J. Jänecke, Landolt-Börnstein I/4 (1969);
D. H. Wilkinson, Nucl. Phys. A 377, 474 (1982); K. S. Krane (1988) bölüm 9.

## Kendi beta spektrumun (dosyadan)
### Model ve varsayımlar
Bir dosyadaki ölçülmüş tayf (enerji keV, sayım); Z, A ve geçiş türü sizin seçiminiz.
### Denklemler
    K(T) = √(N(T)/(F p W S));  doğru K = a + bT,  uç nokta Q = −a/b
    σ_K = 1/(2√(F p W S)) (Poisson, N > 0);  σ_Q kovaryanstan
    ⚠ sınır: Kurie doğrusu yalnız izinli geçişte; arka plan ve dedektör yanıtı dosyada önceden çıkarılmış olmalı
### Türetme
Beta spektrumundaki gibi: izinli (ya da doğru S ile yasaklı) bir tayfın Kurie işlevi enerjinin doğrusal işlevidir.
### Sayısal yöntem ve hata
Seçilen aralıkta ağırlıklı doğrusal en küçük kareler; boş kutular atlanır. Uyarlamanın χ²/serbestlik derecesi yazılır.
### Geçerlilik sınırı
Dedektörün çözünürlüğü ve geri saçılması tayfı uç noktada büker: uyarlama aralığını uç noktadan biraz uzakta seçin.
### Kaynaklar
K. S. Krane (1988) §9.3–9.4.

## Gama geçişi: Weisskopf
### Model ve varsayımlar
Kabuk modeli durumları arasında geçen tek proton (Weisskopf birimi); çekirdek yarıçapı R = 1,2 A^{1/3} fm. İç dönüşüm katsayıları
hesaplanmaz, ENSDF'den alınır.
### Denklemler
    λ(EL) = 2(L+1) / (L[(2L+1)!!]²) · α c k^{2L+1} (3/(L+3))² R^{2L},  k = E/ħc
    λ(ML) = λ(EL) biçiminde, (3/(L+2))² R^{2L−2} · 10 (ħ/m_p c)²
    Krane 10.13 (λ 1/s, E MeV): E1 1,0×10¹⁴ A^{2/3}E³, E2 7,3×10⁷ A^{4/3}E⁵, M1 5,6×10¹³ E³, M4 4,5×10⁻⁶ A²E⁹
    kısmi γ yarı ömrü T½,γ = T½ (1 + α);  engellenme = T½,γ(ölçülen)/T½(Weisskopf);  B(E2) Weisskopf birimi
    ⚠ sınır: tek parçacık tahmini, yalnız mertebe; toplu (collective) geçişler çok daha hızlıdır
### Türetme
Çok kutuplu ışıma alanının çekirdekteki tek protonla etkileşimi; uzun dalga boyu yaklaşımında (kR ≪ 1) hız k^{2L+1}R^{2L} gider: her
kutup derecesi (kR)² kadar yavaşlatır, manyetik geçiş elektrikten (ħ/m_pcR)² kadar yavaştır.
### Sayısal yöntem ve hata
Kapalı formüller; Krane'in yuvarlak sayılarıyla ve ¹³⁷ᵐBa (M4), ⁵⁷Fe (M1), ¹⁵²Sm'nin B(E2)'si (ENSDF) ile karşılaştırılır.
### Geçerlilik sınırı
Yalnız mertebe tahmini; deformasyon ve toplu hareket hızı yüz kat değiştirir.
### Kaynaklar
V. F. Weisskopf, Phys. Rev. 83, 1073 (1951); J. M. Blatt, V. F. Weisskopf, Theoretical Nuclear Physics (1952); K. S. Krane (1988) bölüm 10.

## Gama spektrumu: NaI ve HPGe
### Model ve varsayımlar
Eksen üzerindeki nokta kaynaktan çıkan fotonlar silindirik kristalde izlenir (3″×3″ NaI(Tl) ya da HPGe): fotoelektrik soğurma (Ge ve I'nın
K X-ışını kaçışıyla), Compton saçılması (Klein–Nishina açıları), çift oluşumu (iki 511 keV fotonu da izlenir). Elektronlar enerjilerini
oluştukları yerde bırakır. Bir bozunmanın bütün fotonları birlikte izlenir: toplama tepeleri kendiliğinden çıkar.
### Denklemler
    serbest yol s = −ln(u)/(μρ),  μ = μ_fe + μ_Compton + μ_çift (koherent saçılma izlenmez)
    Klein–Nishina dσ/dΩ = (r_e²/2)(E'/E)²(E'/E + E/E' − sin²θ),  E' = E/(1 + (E/mc²)(1 − cosθ))
    Compton kenarı E_C = E·2ε/(1 + 2ε), ε = E/mc²;  geri saçılma tepesi E/(1 + 2ε)
    çözünürlük NaI FWHM = %7 · 661,657 keV · √(E/661,657 keV);  HPGe FWHM² = 0,8² + 2,355² · F · w · E + (5,8×10⁻⁴E)²,  F = 0,1, w = 2,96 eV
    tepe: düz art alan üstünde Gauss (Poisson ağırlıklı en küçük kareler);  tam enerji verimi = net alan / yayımlanan foton
    ⚠ sınır: çıplak kristal (kutu, yansıtıcı, ölü katman, kalkan, geri saçılma tepesi yok); verim gerçek dedektörden yüksektir
### Türetme
Bir fotonun etkileşme olasılığı yol boyunca üstel azalır (Beer–Lambert); her etkileşmede hangi sürecin olacağı kısmi katsayıların oranıdır.
Compton açısı Klein–Nishina dağılımından; enerji korunumu Compton kenarını verir.
### Sayısal yöntem ve hata
Monte Carlo (tohumlu): Klein–Nishina örneklemesi Kahn'ın ret yöntemiyle; kristal yüzeyine uzaklık kesin silindir geometrisiyle. NIST
katsayıları, dar demette 1 − e^{−μρh}, enerji korunumu, Compton kenarı, kaçış ve toplama tepeleri, uyarlamadan bulunan alanın tam enerji olaylarına
eşitliği testte. 25 cm'de 3″×3″ NaI ve 1332 keV için model 1,38×10⁻³, IEEE 325 değeri 1,2×10⁻³ (oran 1,15).
### Geçerlilik sınırı
Rayleigh saçılması izlenmez (enerji almaz); Ba-133 ve Am-241'in X-ışınları, açısal bağıntı, ölü zaman ve üst üste binme yok; çözünürlükler
tipik veri sayfası değerleridir.
### Kaynaklar
O. Klein, Y. Nishina, Z. Phys. 52, 853 (1929); H. Kahn, RAND AECU-3259 (1954); G. F. Knoll, Radiation Detection and Measurement, 4. bs.
(Wiley, 2010); G. Gilmore, Practical Gamma-ray Spectrometry, 2. bs. (Wiley, 2008); NIST XCOM; IEEE Std 325-1996.

## Kendi gama spektrumun (dosyadan)
### Model ve varsayımlar
Bir dosyadaki ölçülmüş tayf (enerji ve sayım ya da yalnız kanal sayımları); tepeler aranır ve her birine eğri uyarlanır.
### Denklemler
    tepe arama: düzgünleştirilmiş art alanın min_σ kadar üstündeki kanallar
    uyarlama: N(E) = a + bE + A/(σ√2π) e^{−(E − E₀)²/(2σ²)},  FWHM = 2,355σ;  net alan A ve hatası kovaryanstan
    ⚠ sınır: doğrusal arka plan ve Gauss tepe; üst üste binen tepeler ve Compton kenarı yanında alan sapar
### Türetme
Bir çizginin tam enerji tepesi, dedektör çözünürlüğüyle genişlemiş Gauss'tur; dar bir pencerede Compton art alanı doğruyla yaklaşılır.
### Sayısal yöntem ve hata
Poisson ağırlıklı doğrusal olmayan en küçük kareler; χ²/serbestlik derecesi yazılır. Bilinen çizgide pencere ±1,3 FWHM.
### Geçerlilik sınırı
Üst üste binen tepeler ayrılmaz; kalibrasyon dosyadan gelir.
### Kaynaklar
G. Gilmore (2008) bölüm 6.
""", """# Decays
The beta spectrum and the ft value, Weisskopf estimates of gamma transitions, gamma spectra in NaI and HPGe detectors; your own spectrum
files. Electron energy T in keV; inside the formulas the total energy W = 1 + T/mc² and the momentum p = √(W² − 1), in units of mc² and mc.

## Beta spectrum (simulated)
### Model and assumptions
Allowed and first-forbidden unique transitions; the relativistic Fermi function, nuclear radius R = 1.2 A^{1/3} fm. The measurement: events
drawn from the spectrum, a Gaussian resolution, a threshold and Poisson counts.
### Equations
    dN/dW ∝ F(Z, W) p W (W₀ − W)² S(W),  S = 1 (allowed),  S = p² + q², q = W₀ − W (first-forbidden unique)
    F(Z, W) = 2(1 + γ)(2pR)^{2γ−2} e^{πη} |Γ(γ + iη)|² / Γ(2γ + 1)²,  γ = √(1 − (αZ)²),  η = ±αZ W/p (β⁻ +, β⁺ −; Z of the daughter)
    Kurie function K = √(N/(F p W S)) ∝ (W₀ − W);  f = ∫₁^{W₀} F p W (W₀ − W)² S dW;  log ft, t = T½ / branch
    ⚠ limit: no finite nuclear size, screening or radiative corrections (a few per cent in log ft for heavy nuclei)
### Derivation
Fermi's golden rule: the rate ∝ |M|² × the density of final states. Sharing the energy between electron and neutrino gives the phase space
p²dp · (W₀ − W)²dq; the Fermi function is the way the Coulomb field of the daughter enlarges (β⁻) or shrinks (β⁺) the electron wave at the
nucleus. The Kurie plot turns an allowed spectrum into a straight line; its zero is the end point.
### Numerical method and error
f by Simpson's rule in p (smooth at W = 1). The Kurie line by Poisson-weighted least squares; the end point Q = −a/b and its error from the
covariance. The f of the neutron (Wilkinson 1982), the log ft of ³H, ¹⁴C, ³²P (ENSDF) and the end point within its error on 12 seeds are
in the test.
### Limits of validity
The shape of first-forbidden non-unique transitions is not calculated. Resolution and threshold are a model of a measurement; no
backscattering from the detector.
### Sources
E. Fermi, Z. Phys. 88, 161 (1934); P. Huber, Phys. Rev. C 84, 024617 (2011); H. Behrens, J. Jänecke, Landolt-Börnstein I/4 (1969);
D. H. Wilkinson, Nucl. Phys. A 377, 474 (1982); K. S. Krane (1988) ch. 9.

## Your own beta spectrum (from file)
### Model and assumptions
A measured spectrum in a file (energy in keV, counts); Z, A and the kind of transition are your choice.
### Equations
    K(T) = √(N(T)/(F p W S));  a line K = a + bT,  end point Q = −a/b
    σ_K = 1/(2√(F p W S)) (Poisson, N > 0);  σ_Q from the covariance
    ⚠ limit: the Kurie line holds for allowed transitions only; background and detector response must be removed in the file beforehand
### Derivation
As for the beta spectrum: the Kurie function of an allowed spectrum (or a forbidden one with the right S) is linear in the energy.
### Numerical method and error
Weighted linear least squares over the range chosen; empty bins are skipped. The χ² per degree of freedom of the fit is written.
### Limits of validity
The resolution and backscattering of the detector bend the spectrum near the end point: choose the fit range a little away from it.
### Sources
K. S. Krane (1988) §9.3–9.4.

## Gamma transition: Weisskopf
### Model and assumptions
A single proton moving between shell-model states (the Weisskopf unit); nuclear radius R = 1.2 A^{1/3} fm. Internal conversion
coefficients are not calculated but taken from ENSDF.
### Equations
    λ(EL) = 2(L+1) / (L[(2L+1)!!]²) · α c k^{2L+1} (3/(L+3))² R^{2L},  k = E/ħc
    λ(ML) in the form of λ(EL), with (3/(L+2))² R^{2L−2} · 10 (ħ/m_p c)²
    Krane 10.13 (λ in 1/s, E in MeV): E1 1.0×10¹⁴ A^{2/3}E³, E2 7.3×10⁷ A^{4/3}E⁵, M1 5.6×10¹³ E³, M4 4.5×10⁻⁶ A²E⁹
    partial γ half-life T½,γ = T½ (1 + α);  hindrance = T½,γ(measured)/T½(Weisskopf);  B(E2) in Weisskopf units
    ⚠ limit: a single-particle estimate, an order of magnitude only; collective transitions are much faster
### Derivation
The multipole radiation field acting on one proton in the nucleus; in the long-wavelength approximation (kR ≪ 1) the rate goes as
k^{2L+1}R^{2L}: each higher multipole is slower by (kR)², and a magnetic transition is slower than an electric one by (ħ/m_pcR)².
### Numerical method and error
Closed formulas; compared with Krane's rounded numbers and with ¹³⁷ᵐBa (M4), ⁵⁷Fe (M1) and the B(E2) of ¹⁵²Sm (ENSDF).
### Limits of validity
An order-of-magnitude estimate only; deformation and collective motion change the rate a hundredfold.
### Sources
V. F. Weisskopf, Phys. Rev. 83, 1073 (1951); J. M. Blatt, V. F. Weisskopf, Theoretical Nuclear Physics (1952); K. S. Krane (1988) ch. 10.

## Gamma spectrum: NaI and HPGe
### Model and assumptions
Photons from a point source on the axis are followed in a cylindrical crystal (3″×3″ NaI(Tl) or HPGe): photoelectric absorption (with the
escape of K X-rays of Ge and I), Compton scattering (Klein–Nishina angles), pair production (both 511 keV photons followed). Electrons
leave their energy where they are made. All photons of one decay are followed together: sum peaks come out by themselves.
### Equations
    free path s = −ln(u)/(μρ),  μ = μ_pe + μ_Compton + μ_pair (coherent scattering not followed)
    Klein–Nishina dσ/dΩ = (r_e²/2)(E'/E)²(E'/E + E/E' − sin²θ),  E' = E/(1 + (E/mc²)(1 − cosθ))
    Compton edge E_C = E·2ε/(1 + 2ε), ε = E/mc²;  backscatter peak E/(1 + 2ε)
    resolution NaI FWHM = 7 % · 661.657 keV · √(E/661.657 keV);  HPGe FWHM² = 0.8² + 2.355² · F · w · E + (5.8×10⁻⁴E)²,  F = 0.1, w = 2.96 eV
    peak: a Gaussian on a straight background (Poisson-weighted least squares);  full-energy efficiency = net area / photons emitted
    ⚠ limit: a bare crystal (no can, reflector, dead layer, shield or backscatter peak); efficiencies come out higher than for a real detector
### Derivation
The probability that a photon interacts falls exponentially along its path (Beer–Lambert); which process happens at each interaction is the
ratio of the partial coefficients. The Compton angle from the Klein–Nishina distribution; energy conservation gives the Compton edge.
### Numerical method and error
Monte Carlo (seeded): Klein–Nishina sampling by Kahn's rejection method; the distance to the crystal surface from the exact cylinder
geometry. NIST coefficients, 1 − e^{−μρh} for a narrow beam, energy conservation, the Compton edge, escape and sum peaks, and fitted area =
full-energy events are in the test. For a 3″×3″ NaI at 25 cm and 1332 keV the model gives 1.38×10⁻³, the IEEE 325 value is 1.2×10⁻³
(ratio 1.15).
### Limits of validity
Rayleigh scattering is not followed (it takes no energy); no X-rays of Ba-133 and Am-241, angular correlation, dead time or pile-up; the
resolutions are typical data-sheet values.
### Sources
O. Klein, Y. Nishina, Z. Phys. 52, 853 (1929); H. Kahn, RAND AECU-3259 (1954); G. F. Knoll, Radiation Detection and Measurement, 4th ed.
(Wiley, 2010); G. Gilmore, Practical Gamma-ray Spectrometry, 2nd ed. (Wiley, 2008); NIST XCOM; IEEE Std 325-1996.

## Your own gamma spectrum (from file)
### Model and assumptions
A measured spectrum in a file (energy and counts, or channel counts alone); peaks are searched for and fitted.
### Equations
    peak search: channels standing min_σ above a smoothed background
    fit: N(E) = a + bE + A/(σ√2π) e^{−(E − E₀)²/(2σ²)},  FWHM = 2.355σ;  net area A and its error from the covariance
    ⚠ limit: a linear background and a Gaussian peak; the area is off for overlapping peaks and next to a Compton edge
### Derivation
The full-energy peak of a line is a Gaussian widened by the resolution of the detector; in a narrow window the Compton background is
close to a straight line.
### Numerical method and error
Poisson-weighted nonlinear least squares; the χ² per degree of freedom is written. At a known line the window is ±1.3 FWHM.
### Limits of validity
Overlapping peaks are not separated; the calibration comes from the file.
### Sources
G. Gilmore (2008) ch. 6.
"""),
    "scatter": ("""# Saçılma
Elektronların çekirdeklerden esnek saçılması: Rutherford ve Mott kesitleri, çekirdek yükünün form faktörü, çekirdeklerin boyutu.

## Mott saçılması ve form faktörü
### Model ve varsayımlar
Göreli elektron (β = 1), spin 0 ve geri tepen çekirdek; birinci Born yaklaşımı (düzlem dalgalar). Yük yoğunluğu: nokta, düzgün küre,
iki parametreli Fermi (a = 0,52 fm) ya da hafif çekirdekte kabuk modelinin değiştirilmiş harmonik salınıcısı; her biri ölçülmüş rms yarıçapa
ayarlı.
### Denklemler
    dσ/dΩ = (Zαħc/2E)² cos²(θ/2)/sin⁴(θ/2) · E'/E · |F(q)|²,  E'/E = 1/(1 + (2E/Mc²) sin²(θ/2))
    q = 2√(EE') sin(θ/2)/ħc;  F(q) = (4π/Zq) ∫ ρ(r) sin(qr) r dr,  F(0) = 1
    düzgün küre F = 3(sin qR − qR cos qR)/(qR)³;  ilk sıfır qR = 4,493;  rms² = −6 dF/dq²|₀
    ⚠ sınır: birinci Born: ağır çekirdekte Coulomb bozulması sıfırları doldurur; ışınım düzeltmesi ve manyetik saçılma yok
### Türetme
Rutherford kesiti Coulomb potansiyelinin Fourier dönüşümünün karesidir; Dirac elektronu için spin cos²(θ/2) çarpanını getirir (Mott).
Yayılmış yük için potansiyelin dönüşümü yoğunluğun dönüşümüyle çarpılır: form faktörü. Kırınım minimumu çekirdeğin boyutunu verir.
### Sayısal yöntem ve hata
Form faktörleri kapalı biçimlerden; testte yoğunluğun sayısal Fourier dönüşümüne eşit. Fermi yoğunluğunun yarı yoğunluk yarıçapı rms'den
kesin momentlerle (ikiye bölme).
### Geçerlilik sınırı
Düzlem dalga; ağır çekirdekte ölçülen minimumlar dolu ve kaymıştır (DWBA gerekir). Esnek olmayan saçılma yok.
### Kaynaklar
N. F. Mott, Proc. R. Soc. A 124, 425 (1929); R. Hofstadter, Rev. Mod. Phys. 28, 214 (1956); I. Angeli, K. P. Marinova, At. Data Nucl.
Data Tables 99, 69 (2013); K. S. Krane (1988) bölüm 3.

## Çekirdeklerin boyutu: R = r₀ A^(1/3)
### Model ve varsayımlar
Ölçülmüş rms yük yarıçapları (Angeli–Marinova 2013) eşdeğer düzgün küre yarıçapına çevrilir.
### Denklemler
    R_eş = √(5/3) r_rms;  R = r₀ A^{1/3} başlangıçtan geçen doğru;  r₀ = Σ xy/Σ x²,  x = A^{1/3}
    merkez yoğunluğu ρ₀ = 3A/(4πR³) ≈ 0,16 nükleon/fm³ (doyma)
    ⚠ sınır: R = r₀A^{1/3} ortalama bir yasadır; hafif çekirdeklerde ve hale çekirdeklerinde sapma büyüktür
### Türetme
Çekirdek kuvveti doymuş olduğundan yoğunluk her çekirdekte yaklaşık aynıdır; hacim A ile, yarıçap A^{1/3} ile büyür.
### Sayısal yöntem ve hata
Doğrusal en küçük kareler, standart hata artıklardan; r₀ ≈ 1,2 fm testte.
### Geçerlilik sınırı
Hafif çekirdeklerde ve hale çekirdeklerinde yasa bozulur; yük yarıçapı nötron dağılımından farklıdır.
### Kaynaklar
I. Angeli, K. P. Marinova (2013); H. de Vries, C. W. de Jager, C. de Vries, At. Data Nucl. Data Tables 36, 495 (1987).
""", """# Scattering
Elastic scattering of electrons on nuclei: Rutherford and Mott cross sections, the form factor of the nuclear charge, sizes of nuclei.

## Mott scattering and form factor
### Model and assumptions
A relativistic electron (β = 1), a spin-0 nucleus that recoils; the first Born approximation (plane waves). Charge densities: point,
uniform sphere, two-parameter Fermi (a = 0.52 fm) or, for light nuclei, the modified harmonic oscillator of the shell model; each set to the
measured rms radius.
### Equations
    dσ/dΩ = (Zαħc/2E)² cos²(θ/2)/sin⁴(θ/2) · E'/E · |F(q)|²,  E'/E = 1/(1 + (2E/Mc²) sin²(θ/2))
    q = 2√(EE') sin(θ/2)/ħc;  F(q) = (4π/Zq) ∫ ρ(r) sin(qr) r dr,  F(0) = 1
    uniform sphere F = 3(sin qR − qR cos qR)/(qR)³;  first zero at qR = 4.493;  rms² = −6 dF/dq²|₀
    ⚠ limit: first Born: Coulomb distortion fills the minima for heavy nuclei; no radiative corrections or magnetic scattering
### Derivation
The Rutherford cross section is the square of the Fourier transform of the Coulomb potential; for a Dirac electron the spin brings the factor
cos²(θ/2) (Mott). For a spread-out charge the transform of the potential is multiplied by the transform of the density: the form factor.
The diffraction minimum gives the size of the nucleus.
### Numerical method and error
Form factors from closed forms; in the test they equal a numerical Fourier transform of the density. The half-density radius of the Fermi
density from the rms by exact moments (bisection).
### Limits of validity
Plane waves; for heavy nuclei the measured minima are filled and shifted (DWBA is needed). No inelastic scattering.
### Sources
N. F. Mott, Proc. R. Soc. A 124, 425 (1929); R. Hofstadter, Rev. Mod. Phys. 28, 214 (1956); I. Angeli, K. P. Marinova, At. Data Nucl.
Data Tables 99, 69 (2013); K. S. Krane (1988) ch. 3.

## Sizes of nuclei: R = r₀ A^(1/3)
### Model and assumptions
Measured rms charge radii (Angeli–Marinova 2013) turned into the radius of an equivalent uniform sphere.
### Equations
    R_eq = √(5/3) r_rms;  R = r₀ A^{1/3}, a line through the origin;  r₀ = Σ xy/Σ x²,  x = A^{1/3}
    central density ρ₀ = 3A/(4πR³) ≈ 0.16 nucleons/fm³ (saturation)
    ⚠ limit: R = r₀A^{1/3} is an average law; light nuclei and halo nuclei deviate strongly
### Derivation
The nuclear force saturates, so the density is about the same in every nucleus; the volume grows with A and the radius with A^{1/3}.
### Numerical method and error
Linear least squares, standard error from the residuals; r₀ ≈ 1.2 fm in the test.
### Limits of validity
The law breaks down for light nuclei and halo nuclei; the charge radius differs from the neutron distribution.
### Sources
I. Angeli, K. P. Marinova (2013); H. de Vries, C. W. de Jager, C. de Vries, At. Data Nucl. Data Tables 36, 495 (1987).
"""),
    "neutrino": ("""# Nötrino
Nötrino salınımı: iki ya da üç tat, boşlukta ya da sabit yoğunluklu maddede. Uzunluk km, enerji GeV, kütle farkları eV².

## Üç tat (NuFIT 6.0)
### Model ve varsayımlar
Standart parametrelemede PMNS matrisi; parametreler NuFIT 6.0 (Süper-Kamiokande atmosferik verisi olmadan, iki sıralama). Madde sabit
yoğunluklu; karşı nötrinolar V'nin eksisini ve U*'ı alır.
### Denklemler
    H = U diag(0, Δm²₂₁, Δm²₃₁) U† / 2E + diag(V, 0, 0),  V = √2 G_F N_e
    P(α → β) = |Σ_i W_βi e^{−iλ_i L} W*_αi|²  (H = W diag(λ) W†)
    boşlukta 1,267 Δm²[eV²] L[km] / E[GeV] faz;  bir enerji bandında ortalama (Gauss–Hermite)
    ⚠ sınır: sabit yoğunluk (Güneş ve Dünya çekirdeği yok); akı, kesit ve dedektör verimi yok, sonuçlar olasılıktır
### Türetme
Tat durumları kütle durumlarının karışımıdır; her kütle durumu kendi fazıyla ilerler ve tatlar arasında girişim olur. Maddede elektronlarla
yüklü akım saçılması yalnız ν_e'ye ek potansiyel verir (Wolfenstein); bu, karışım açısını değiştirir (MSW).
### Sayısal yöntem ve hata
3×3 Hermitsel H'nin kesin köşegenleştirilmesi (NumPy eigh); sabit yoğunlukta yaklaşıksız. Olasılıkların toplamının 1, CPT, MSW rezonansı,
T2K ve DUNE'un ilk maksimumu ve Daya Bay açığı testte; madde çözümü bağımsız sayısal tümlevle karşılaştırılır.
### Geçerlilik sınırı
NuFIT parametrelerinin belirsizlikleri sonuca girmez; steril nötrino ve standart dışı etkileşme yok.
### Kaynaklar
I. Esteban ve ark., NuFIT 6.0, JHEP 12 (2024) 216; L. Wolfenstein, Phys. Rev. D 17, 2369 (1978); S. P. Mikheyev, A. Yu. Smirnov,
Sov. J. Nucl. Phys. 42, 913 (1985); Particle Data Group, "Neutrino mixing".

## İki tat
### Model ve varsayımlar
İki tat, tek karışım açısı θ ve tek kütle farkı Δm²; boşlukta ya da sabit yoğunluklu maddede (ilk tat V'yi hisseder).
### Denklemler
    P = sin²2θ sin²(1,267 Δm² L/E)
    maddede: sin²2θ_m = sin²2θ / [(cos2θ − A/Δm²)² + sin²2θ],  Δm²_m = Δm² √((cos2θ − A/Δm²)² + sin²2θ),  A = 2EV
    rezonans enerjisi: A = Δm² cos 2θ
    ⚠ sınır: iki tat yaklaşıklığı; üçüncü tat ve CP fazı yok
### Türetme
2×2 Hamilton matrisinin özdeğer farkı ve dönme açısı; rezonansta karışım tam olur (sin²2θ_m = 1).
### Sayısal yöntem ve hata
Kapalı formüller.
### Geçerlilik sınırı
Sabit yoğunluk; gerçek deneyde üç tat gereklidir.
### Kaynaklar
B. Pontecorvo, Sov. Phys. JETP 26, 984 (1968); S. P. Mikheyev, A. Yu. Smirnov (1985).
""", """# Neutrinos
Neutrino oscillation: two or three flavours, in vacuum or in matter of constant density. Lengths in km, energies in GeV, mass splittings
in eV².

## Three flavours (NuFIT 6.0)
### Model and assumptions
The PMNS matrix in the standard parametrisation; parameters from NuFIT 6.0 (without Super-Kamiokande atmospheric data, both orderings).
Matter of constant density; antineutrinos take −V and U*.
### Equations
    H = U diag(0, Δm²₂₁, Δm²₃₁) U† / 2E + diag(V, 0, 0),  V = √2 G_F N_e
    P(α → β) = |Σ_i W_βi e^{−iλ_i L} W*_αi|²  (H = W diag(λ) W†)
    in vacuum the phase 1.267 Δm²[eV²] L[km] / E[GeV];  averaged over an energy band (Gauss–Hermite)
    ⚠ limit: constant density (no Sun, no Earth core); no flux, cross section or detector efficiency, the results are probabilities
### Derivation
Flavour states are mixtures of mass states; each mass state advances with its own phase and the flavours interfere. In matter
charged-current scattering on electrons gives ν_e alone an extra potential (Wolfenstein); this changes the mixing angle (MSW).
### Numerical method and error
Exact diagonalisation of the 3×3 Hermitian H (NumPy eigh); no approximation at constant density. Probabilities adding to 1, CPT, the MSW
resonance, the first maxima of T2K and DUNE and the Daya Bay deficit are in the test; the matter solution is compared with an independent
numerical integration.
### Limits of validity
The uncertainties of the NuFIT parameters do not enter the result; no sterile neutrinos or non-standard interactions.
### Sources
I. Esteban et al., NuFIT 6.0, JHEP 12 (2024) 216; L. Wolfenstein, Phys. Rev. D 17, 2369 (1978); S. P. Mikheyev, A. Yu. Smirnov,
Sov. J. Nucl. Phys. 42, 913 (1985); Particle Data Group, "Neutrino mixing".

## Two flavours
### Model and assumptions
Two flavours, one mixing angle θ and one mass splitting Δm²; in vacuum or in matter of constant density (the first flavour feels V).
### Equations
    P = sin²2θ sin²(1.267 Δm² L/E)
    in matter: sin²2θ_m = sin²2θ / [(cos2θ − A/Δm²)² + sin²2θ],  Δm²_m = Δm² √((cos2θ − A/Δm²)² + sin²2θ),  A = 2EV
    resonance energy: A = Δm² cos 2θ
    ⚠ limit: the two-flavour approximation; no third flavour and no CP phase
### Derivation
The difference of the eigenvalues of the 2×2 Hamiltonian and its rotation angle; at resonance the mixing is complete (sin²2θ_m = 1).
### Numerical method and error
Closed formulas.
### Limits of validity
Constant density; a real experiment needs three flavours.
### Sources
B. Pontecorvo, Sov. Phys. JETP 26, 984 (1968); S. P. Mikheyev, A. Yu. Smirnov (1985).
"""),
    "matter": ("""# Maddeden geçiş
Parçacıkların bir malzeme bloğunda Monte Carlo ile izlenmesi: iyonlaşma, çoklu saçılma, frenleme ışıması, fotoelektrik olay, Compton,
koherent saçılma, çift oluşumu, yok olma, müon ve pion bozunması, yalınlaştırılmış çekirdek tepkimeleri. Enerji MeV, uzunluk cm.

## Yüklü parçacıklar: iyonlaşma ve saçılma
### Model ve varsayımlar
Yoğunlaştırılmış öykü adımları: bir kesimin altındaki çarpışmalar ortalama kayıp ve Gauss dalgalanması, üstündekiler ayrı ayrı izlenen
vuruk elektronlar. Malzeme verileri (yoğunluk, Z/A, I, X₀, λ) PDG'den, yoğunluk etkisi Sternheimer'dan.
### Denklemler
    Bethe: −dE/dx = K z² (Z/A)(1/β²)[½ ln(2m_ec²β²γ²T_üst/I²) − β²/2(1 + T_üst/T_max) − δ(βγ)/2],  K = 0,307075 MeV cm²/mol
    T_max = 2m_ec²β²γ² / (1 + 2γm_e/M + (m_e/M)²);  T_üst = min(T_kesim, T_max)
    elektronlar: Berger–Seltzer kaybı; frenleme ışıması −dE/dx = E/X₀ (tam perdelemede)
    çoklu saçılma (Highland) θ₀ = (13,6 MeV/βcp) z √(x/X₀)[1 + 0,038 ln(x/X₀)]
    menzil (CSDA) R = ∫ dE/(dE/dx);  Cherenkov eşiği β > 1/n,  cos θ_C = 1/(nβ)
    demet: T Gauss dağılımlı (σ_T/T), y ve z'de Gauss genişlik σ;  menzil dağılması σ_R² = σ_yol² + (dR/dT)² σ_T²,  dR/dT ≈ 1,77 R/T (suda proton)
    ⚠ sınır: blok sonlu genişlikte; yandan çıkan saçılmış parçacıklar kaybolur, sonuç genişliğe bağlıdır
### Türetme
Bethe formülü, hızlı yüklü parçacığın atom elektronlarına verdiği momentumun çarpma parametresi üzerinden tümlevidir (kuantum düzeltmeli);
yoğunluk etkisi uzak elektronların kutuplanmasıdır. Highland formülü Molière kuramına uyarlanmıştır.
### Sayısal yöntem ve hata
Adımlı Monte Carlo (tohumlu). Proton menzilleri (NIST PSTAR), en az iyonlaşma ve kritik enerjiler (PDG), enerji dengesi testte.
Araştırma modu durma derinliğini, menzil dağılmasını ve enerji paylarını hatalarıyla verir. Suda 60–160 MeV protonun derinliği CSDA
menzilinden %0,1 kısadır (çoklu saçılma); dağılma Bortfeld'in 0,012·R^{0,935} cm'inden (1997) yaklaşık %6 büyüktür.
### Geçerlilik sınırı
Nötronlar izlenmez; çekirdek tepkimeleri yalınlaştırılmıştır: 1 GeV altında enerjinin %60'ı yerinde kalır, gerisi izlenmeyen nötronlarla
gider. **Doz, tedavi ya da zırh kararı için kullanmayın** (Geant4, FLUKA, MCNP kullanın).
### Kaynaklar
Particle Data Group, "Passage of particles through matter" ve "Atomic and Nuclear Properties of Materials"; R. M. Sternheimer, M. J. Berger,
S. M. Seltzer, At. Data Nucl. Data Tables 30, 261 (1984); V. L. Highland, Nucl. Instrum. Methods 129, 497 (1975); NIST PSTAR.

## Fotonlar: soğurma ve saçılma
### Model ve varsayımlar
Fotoelektrik soğurma, Compton (Klein–Nishina), koherent (Rayleigh) saçılma ve çift oluşumu; katsayılar NIST toplamına bölünmüş kısımlardır.
Pozitron durunca yok olur (iki 511 keV foton).
### Denklemler
    I(x) = I₀ e^{−μρx},  μ = μ_fe + μ_C + μ_koh + μ_çift
    Klein–Nishina: E' = E/(1 + ε(1 − cosθ)),  ε = E/m_ec²
    koherent açı: Thomson (1 + cos²θ) × |F|²,  F = Z/(1 + (qa)²)²,  a = 0,885 a₀ Z^{−1/3}
    çift oluşumu eşiği 1,022 MeV; elektromanyetik sağanak tepesi t_max ≈ ln(E/E_c) − 0,5 (X₀ biriminde)
    ⚠ sınır: dar demet formülü yalnız saçılmamış fotonlar içindir; blokta saçılan fotonlar da sayılır (birikim)
### Türetme
Her süreç bağımsız; toplam kesit kısmi kesitlerin toplamıdır. Klein–Nishina, serbest elektrondan Compton saçılmasının QED kesitidir.
### Sayısal yöntem ve hata
NIST toplamı ve kısımları (Kissel, Hubbell, EPDL97; programın dışında xraylib 4.3 ile okundu); 1 MeV altında toplam %0,2 içinde, 2 MeV'den
sonra tam. Sağanak tepesi ve 662 keV fotonların 2 cm kurşundan geçişi testte.
Araştırma modu etkileşmeden geçen payı e^{−μρx} ile karşılaştırır (hatası içinde aynı). Sağanak tepesi, yukarıdaki formülden 0,3–0,6 X₀
önde çıkar: formül, uyarlamayla bulunmuş bir ortalamadır, tepe burada bırakılan enerjinin momentlerinden bulunur.
### Geçerlilik sınırı
Floresans ve Auger elektronları yerinde bırakılır; kutuplanma izlenmez.
### Kaynaklar
J. H. Hubbell, S. M. Seltzer, NIST X-Ray Mass Attenuation Coefficients; O. Klein, Y. Nishina (1929); D. E. Cullen ve ark., EPDL97 (1997).

## FLUKA'ya yazılan girdi
### Model ve varsayımlar
Dosya → FLUKA (isteğe bağlı) bu deneyi bir FLUKA girdisine yazar: aynı katmanlar, demet, enerji yayılımı, genişlik ve alan. FLUKA bu programda
yoktur ve burada çalışmaz. Laboratuvar ile FLUKA büyüklükleri aynı biçimde tanımlamaz; çevrimler aşağıdadır.
### Denklemler
    BEAM enerjisi: −T (GeV); α için çekirdeğin toplam kinetik enerjisi, ¹²C için nükleer kütle birimi başına −T/12
    BEAM yayılımı: momentumun FWHM'si = 2,3548 σ_T/β (GeV/c);  eksi işaret Gauss biçimini seçer
    BEAM genişliği: FWHM = 2,3548 σ (cm), iki yönde;  eksi işaret Gauss biçimini seçer
    MGNFIELD: laboratuvarın (x, y, z) eksenleri FLUKA'nın (z, x, y) eksenleridir;  B_z → B_y, aynı işaretle
    ⚠ sınır: ¹²C'nin enerji yayılımı yazılmaz, dosyada not olarak durur: kılavuz birimini belirtmiyor
### Türetme
E² = p² + m² bağıntısından E dE = p dp, yani dp = dT/β. Gauss dağılımının yarı yükseklikteki tam genişliği 2√(2 ln 2) σ = 2,3548 σ. Eksenlerin
döngüsel değişimi sağ el düzenini korur; bu yüzden kuvvetin ve sapmanın işareti değişmez: artı yük −x'e bükülür.
### Sayısal yöntem ve hata
Testte: yayılım laboratuvarın çektiği demetin momentumlarıyla %0,6, genişlik %4 (4000 parçacık), alan laboratuvarın izinin sapmasıyla %1 içinde.
Yayılım çevrimi birinci mertebe bir yaklaşımdır; %20'lik yayılımda hatası yaklaşık %1,5'tir.
### Geçerlilik sınırı
Girdi henüz gerçek FLUKA ile çalıştırılmadı; kartlar INFN kılavuzundan okundu, CERN sürümünün kılavuzuyla karşılaştırılmadı. Nükleon başına
125 MeV'in üstünde iyonlar için FLUKA'ya DPMJET ve RQMD bağlanmalıdır. Koşudan önce her kartı kendi kılavuzunuzla denetleyin.
### Kaynaklar
FLUKA kılavuzu (INFN, manual.fluka.eu, 2025): BEAM, HI-PROPE, IONTRANS, MGNFIELD, ASSIGNMA, USRBDX kartları; ayrıntılar FLUKA_BRIDGE.md.
""", """# Through matter
Particles followed by Monte Carlo through a block of material: ionisation, multiple scattering, bremsstrahlung, photoelectric effect,
Compton, coherent scattering, pair production, annihilation, muon and pion decay, simplified nuclear reactions. Energy in MeV, length in cm.

## Charged particles: ionisation and scattering
### Model and assumptions
Condensed-history steps: collisions below a cut as a mean loss with Gaussian straggling, those above it as knock-on electrons followed one
by one. Material data (density, Z/A, I, X₀, λ) from the PDG, the density effect from Sternheimer.
### Equations
    Bethe: −dE/dx = K z² (Z/A)(1/β²)[½ ln(2m_ec²β²γ²T_up/I²) − β²/2(1 + T_up/T_max) − δ(βγ)/2],  K = 0.307075 MeV cm²/mol
    T_max = 2m_ec²β²γ² / (1 + 2γm_e/M + (m_e/M)²);  T_up = min(T_cut, T_max)
    electrons: the Berger–Seltzer loss; bremsstrahlung −dE/dx = E/X₀ (complete screening)
    multiple scattering (Highland) θ₀ = (13.6 MeV/βcp) z √(x/X₀)[1 + 0.038 ln(x/X₀)]
    range (CSDA) R = ∫ dE/(dE/dx);  Cherenkov threshold β > 1/n,  cos θ_C = 1/(nβ)
    beam: T Gaussian (σ_T/T), a Gaussian width σ in y and z;  range straggling σ_R² = σ_path² + (dR/dT)² σ_T²,  dR/dT ≈ 1.77 R/T (protons in water)
    ⚠ limit: the block is finite; scattered particles that leave through the side are lost, so the result depends on its width
### Derivation
Bethe's formula is the momentum a fast charged particle gives the atomic electrons, integrated over the impact parameter (with quantum
corrections); the density effect is the polarisation of the distant electrons. Highland's formula is a fit to Molière's theory.
### Numerical method and error
Stepwise Monte Carlo (seeded). Proton ranges (NIST PSTAR), minimum ionisation and critical energies (PDG) and the energy balance are in the
test.
Research mode gives the stopping depth, the range straggling and the shares of the energy with their errors. For 60–160 MeV protons in water
the depth is 0.1 % shorter than the CSDA range (multiple scattering); the straggling is about 6 % above Bortfeld's 0.012·R^{0.935} cm (1997).
### Limits of validity
Neutrons are not followed; nuclear reactions are simplified: below 1 GeV 60 % of the energy stays on the spot and the rest leaves with
neutrons that are not followed. **Do not use it for dose, treatment or shielding decisions** (use Geant4, FLUKA, MCNP).
### Sources
Particle Data Group, "Passage of particles through matter" and "Atomic and Nuclear Properties of Materials"; R. M. Sternheimer, M. J. Berger,
S. M. Seltzer, At. Data Nucl. Data Tables 30, 261 (1984); V. L. Highland, Nucl. Instrum. Methods 129, 497 (1975); NIST PSTAR.

## Photons: absorption and scattering
### Model and assumptions
Photoelectric absorption, Compton (Klein–Nishina), coherent (Rayleigh) scattering and pair production; the coefficients are the parts of
the NIST total. A positron annihilates at rest (two 511 keV photons).
### Equations
    I(x) = I₀ e^{−μρx},  μ = μ_pe + μ_C + μ_coh + μ_pair
    Klein–Nishina: E' = E/(1 + ε(1 − cosθ)),  ε = E/m_ec²
    coherent angle: Thomson (1 + cos²θ) × |F|²,  F = Z/(1 + (qa)²)²,  a = 0.885 a₀ Z^{−1/3}
    pair threshold 1.022 MeV; electromagnetic shower maximum t_max ≈ ln(E/E_c) − 0.5 (in X₀)
    ⚠ limit: the narrow-beam formula is for unscattered photons only; in the block scattered photons are counted too (build-up)
### Derivation
Each process is independent; the total cross section is the sum of the partial ones. Klein–Nishina is the QED cross section of Compton
scattering on a free electron.
### Numerical method and error
The NIST total and its parts (Kissel, Hubbell, EPDL97; read with xraylib 4.3 outside the program); within 0.2 % of the total below 1 MeV,
exact from 2 MeV on. The shower maximum and 662 keV photons through 2 cm of lead are in the test.
Research mode compares the share that passes without interaction with e^{−μρx} (equal within its error). The shower maximum comes out
0.3–0.6 X₀ before the formula above: the formula is a fitted mean, the maximum here is found from the moments of the deposited energy.
### Limits of validity
Fluorescence and Auger electrons are left on the spot; polarisation is not followed.
### Sources
J. H. Hubbell, S. M. Seltzer, NIST X-Ray Mass Attenuation Coefficients; O. Klein, Y. Nishina (1929); D. E. Cullen et al., EPDL97 (1997).

## The input written for FLUKA
### Model and assumptions
File → FLUKA (optional) writes this experiment into a FLUKA input: the same layers, beam, energy spread, width and field. FLUKA is not in this
program and does not run here. The laboratory and FLUKA do not define the quantities in the same way; the conversions are below.
### Equations
    BEAM energy: −T (GeV); for α the kinetic energy of the whole nucleus, for ¹²C per nuclear mass unit, −T/12
    BEAM spread: FWHM of the momentum = 2.3548 σ_T/β (GeV/c);  the minus sign selects a Gaussian
    BEAM width: FWHM = 2.3548 σ (cm), both ways;  the minus sign selects a Gaussian
    MGNFIELD: the laboratory's axes (x, y, z) are FLUKA's (z, x, y);  B_z → B_y, with the same sign
    ⚠ limit: the energy spread of ¹²C is not written, it stays a note in the file: the manual does not state its unit
### Derivation
From E² = p² + m², E dE = p dp, that is dp = dT/β. The full width at half maximum of a Gaussian is 2√(2 ln 2) σ = 2.3548 σ. A cyclic change
of the axes keeps them right-handed, so the force and the bend keep their sign: a positive charge bends towards −x.
### Numerical method and error
In the test: the spread against the momenta of the beam that the laboratory draws, within 0.6 %; the width within 4 % (4000 particles); the
field against the bend of the laboratory's track, within 1 %. The conversion of the spread is first order; at a spread of 20 % its error is
about 1.5 %.
### Limits of validity
The input has not been run in real FLUKA yet; the cards were read in INFN's manual and not compared with the manual of the CERN version. Ions
above 125 MeV per nucleon need DPMJET and RQMD linked into FLUKA. Check every card against your own manual before a run.
### Sources
FLUKA manual (INFN, manual.fluka.eu, 2025): the cards BEAM, HI-PROPE, IONTRANS, MGNFIELD, ASSIGNMA, USRBDX; details in FLUKA_BRIDGE.md.
"""),
    "crystal": ("""# Kristale çarpma
Hızlı bir parçacık bir metal kristalinde bir atoma çarpar: vurulan atomun moleküler dinamiği ve geride bıraktıkları.

## EMT ve ZBL ile çarpma kaskadı
### Model ve varsayımlar
fcc metaller (Al, Ni, Cu, Pd, Ag, Pt, Au); kuvvetler programın kendi EMT kodundan, ~1,7 Å altında ZBL çekirdek itmesine bağlanır. Hücre
kenarındaki atomlar soğutulur (çevreleyen kristal gibi). Kusurlar mükemmel örgüye göre Wigner–Seitz hücreleriyle sayılır.
### Denklemler
    EMT: E = Σ_i [E_c(n_i) + ½ Σ_j V(r_ij)],  n_i komşuların yoğunluk katkısı (Jacobsen–Stoltze–Nørskov)
    ZBL: V = (Z₁Z₂e²/4πε₀r) Σ c_k e^{−d_k r/a},  a = 0,4685 Å/(Z₁^{0,23} + Z₂^{0,23})
    vurulan atomun en büyük enerjisi T_max = 2E(E + 2mc²)/(Mc²) (elektron)  ya da  4mM E/(m + M)² (ağır parçacık)
    NRT: N_d = 0,8 T_hasar/(2E_d) (T_hasar > 2,5E_d),  Robinson'un elektron kaybı düzeltmesiyle
    ⚠ sınır: elektronlara enerji kaybı yok (birkaç 100 eV altında küçük); EMT basit bir potansiyeldir, eşikler ~10 eV doğrulukta
### Türetme
EMT her atomu yerel elektron yoğunluğuna gömülmüş sayar; ZBL kısa mesafede perdelenmiş Coulomb itmesidir. NRT, kaskadın kaba enerji
bölüşümünden çıkan yer değiştirme sayısıdır.
### Sayısal yöntem ve hata
Hız Verlet tümlevi; zaman adımı en hızlı atoma göre küçülür (≤ 3 fs). Kendi EMT kodumuz ASE 3.30.0'ın EMT'siyle yedi metalin hepsinde
aynı enerji ve kuvveti verir (saklı karşılaştırma sayıları); ZBL ve enerji korunumu testte.
### Geçerlilik sınırı
Uzun süreli tavlama (saniyeler) yok; yalnız pikosaniyeler. Alaşımlar ve bcc metaller yok.
### Kaynaklar
K. W. Jacobsen, P. Stoltze, J. K. Nørskov, Surf. Sci. 366, 394 (1996) (parametreler ASE 3.30.0 tablosundan); J. F. Ziegler, J. P. Biersack,
U. Littmark, The Stopping and Range of Ions in Solids (1985); M. J. Norgett, M. T. Robinson, I. M. Torrens, Nucl. Eng. Des. 33, 50 (1975).
""", """# Crystal hit
A fast particle hits one atom of a metal crystal: molecular dynamics of the knocked atom and what it leaves behind.

## Cascade with EMT and ZBL
### Model and assumptions
fcc metals (Al, Ni, Cu, Pd, Ag, Pt, Au); forces from the program's own EMT code, joined below ~1.7 Å to the ZBL nuclear repulsion. Atoms
at the cell border are cooled (as the surrounding crystal would do). Defects are counted with Wigner–Seitz cells against the perfect lattice.
### Equations
    EMT: E = Σ_i [E_c(n_i) + ½ Σ_j V(r_ij)],  n_i the density from the neighbours (Jacobsen–Stoltze–Nørskov)
    ZBL: V = (Z₁Z₂e²/4πε₀r) Σ c_k e^{−d_k r/a},  a = 0.4685 Å/(Z₁^{0.23} + Z₂^{0.23})
    largest energy given to the atom T_max = 2E(E + 2mc²)/(Mc²) (electron)  or  4mM E/(m + M)² (heavy particle)
    NRT: N_d = 0.8 T_dam/(2E_d) (T_dam > 2.5E_d),  with Robinson's correction for the energy lost to electrons
    ⚠ limit: no energy lost to electrons (small below some 100 eV); EMT is a simple potential, thresholds good to ~10 eV
### Derivation
EMT treats every atom as embedded in the local electron density; ZBL is the screened Coulomb repulsion at short range. NRT is the number
of displacements from a rough energy partition of the cascade.
### Numerical method and error
Velocity Verlet; the time step shrinks with the fastest atom (≤ 3 fs). Our own EMT code gives the same energies and forces as the EMT of
ASE 3.30.0 for all seven metals (stored comparison numbers); ZBL and energy conservation are in the test.
### Limits of validity
No long-time annealing (seconds); picoseconds only. No alloys and no bcc metals.
### Sources
K. W. Jacobsen, P. Stoltze, J. K. Nørskov, Surf. Sci. 366, 394 (1996) (parameters as tabulated in ASE 3.30.0); J. F. Ziegler, J. P. Biersack,
U. Littmark, The Stopping and Range of Ions in Solids (1985); M. J. Norgett, M. T. Robinson, I. M. Torrens, Nucl. Eng. Des. 33, 50 (1975).
"""),
    "events": ("""# Çarpışma ve bozunum
Basit bir çarpıştırıcı dedektöründe çarpışmalar ve bozunmalar; olay okuma. Uzunluk m, enerji GeV.

## Kütle tepeleri ve bozunma zincirleri
### Model ve varsayımlar
Kinematik kesin (göreli Breit–Wigner kütle, iki ve üç adımlı bozunmalar, Lorentz dönüşümleri, solenoitte sarmallar); üretim bir oyuncaktır:
enine momentum, hızlılık ve yumuşak izler basit biçimlerden, hızlar kesit değildir. Dedektör: varil izleyici, elektromanyetik kalorimetre,
dışarıda görülen müonlar.
### Denklemler
    Breit–Wigner (m² içinde): P(m²) ∝ 1/[(m² − M²)² + M²Γ²]
    değişmez kütle m² = (Σ E)² − |Σ p|²;  sarmal yarıçapı R = p_T/(0,2998 B)  (GeV, T, m)
    izleyici σ(p_T)/p_T = a p_T ⊕ b;  W → μν: m_T = √(2p_T E_T^kayıp(1 − cos Δφ)) ≤ m_W
    ⚠ sınır: çözünürlükler modelin seçimidir; malzeme, yeniden yapılandırma hatası ve üst üste binme yok
### Türetme
Bozunan parçacığın kütlesi, ürünlerinin dört-momentumlarının toplamının değişmezidir. Solenoit alanında yüklü parçacık sarmal çizer;
eğrilikten momentum çıkar. W'nin enine kütlesi, kaybolan nötrino yüzünden yalnız alt sınır verir (Jacobi tepesi m_W'de).
### Sayısal yöntem ve hata
Tohumlu Monte Carlo; tepeye Breit–Wigner ile Gauss'un katlaması uyarlanır. Bulunan kütleler PDG değerleriyle karşılaştırılır.
### Geçerlilik sınırı
Olay hızları açıklayıcıdır; Monte Carlo üretecinin fiziği (parton yağmuru, hadronlaşma) yok.
### Kaynaklar
Particle Data Group, "Kinematics" ve "Passage of particles through matter"; G. Breit, E. Wigner, Phys. Rev. 49, 519 (1936).

## Olay okuma
### Model ve varsayımlar
Tutulan bir olayın her parçacığı için dedektörün ölçtüğü: yük, p_T ve p, uçuş süresinden β, ayrı ölçülen p ve β'dan kütle, kalorimetrelerdeki
enerji ve durduğu yer. Dedektör tek silindir, katmanlar arası malzeme yok; çözünürlükler: izleyici 3×10⁻⁴·p_T ⊕ %0,8, uçuş süresi 80 ps,
EM kalorimetre %5/√E ⊕ %0,7, hadron %100/√E ⊕ %5.
### Denklemler
    β = L/(c t),  m = p √(1/β² − 1),  σ_m/m = γ² σ_β/β ⊕ σ_p/p
    ayırma sınırı (p ≫ m): Δt = L(m_b² − m_a²)/(2p²c) = n σ_t
    π/K ayrımı 1,31 GeV/c, K/p 2,21 GeV/c'ye kadar (L = 1,1 m, σ_t = 80 ps, 3σ)
    ⚠ sınır: uçuş yolu demet çizgisinden alınır; dE/dx yok, çözünürlükler tipik değerdir
### Türetme
Momentum eğrilikten, hız uçuş süresinden bağımsız ölçülür; ikisi birlikte kütleyi verir. Yüksek momentumda bütün parçacıklar β → 1'e
yaklaştığı için ayrım kaybolur.
### Sayısal yöntem ve hata
Her ölçüm kendi Gauss hatasıyla bulanıklaştırılır; değişmez kütlenin hatası doğrusal yayılımla. Uçuş süresi sınırları testte.
### Geçerlilik sınırı
Yeniden yapılandırma hatası, kayıp izler ve üst üste binme yok.
### Kaynaklar
Particle Data Group, "Particle detectors at accelerators"; W. Blum, W. Riegler, L. Rolandi, Particle Detection with Drift Chambers, 2. bs.
(Springer, 2008).
""", """# Collisions and decays
Collisions and decays in a simple collider detector; event reading. Lengths in m, energies in GeV.

## Mass peaks and decay chains
### Model and assumptions
The kinematics is exact (relativistic Breit–Wigner mass, two- and three-step decays, Lorentz boosts, helices in a solenoid); the production
is a toy: transverse momentum, rapidity and the soft tracks come from simple shapes, and rates are not cross sections. The detector: a
barrel tracker, an electromagnetic calorimeter, muons seen outside.
### Equations
    Breit–Wigner (in m²): P(m²) ∝ 1/[(m² − M²)² + M²Γ²]
    invariant mass m² = (Σ E)² − |Σ p|²;  helix radius R = p_T/(0.2998 B)  (GeV, T, m)
    tracker σ(p_T)/p_T = a p_T ⊕ b;  W → μν: m_T = √(2p_T E_T^miss(1 − cos Δφ)) ≤ m_W
    ⚠ limit: the resolutions are choices of the model; no material, reconstruction error or pile-up
### Derivation
The mass of a decaying particle is the invariant of the summed four-momenta of its products. In a solenoid field a charged particle follows
a helix; the momentum follows from the curvature. The transverse mass of the W gives only a lower limit because of the missing neutrino (a
Jacobian peak at m_W).
### Numerical method and error
Seeded Monte Carlo; the peak fit with a Breit–Wigner folded with a Gaussian. The fitted masses are compared with the PDG values.
### Limits of validity
Event rates are illustrative; no physics of a Monte Carlo generator (parton showers, hadronisation).
### Sources
Particle Data Group, "Kinematics" and "Passage of particles through matter"; G. Breit, E. Wigner, Phys. Rev. 49, 519 (1936).

## Event reading
### Model and assumptions
For every particle of a held event what the detector measures: charge, p_T and p, β from the time of flight, the mass from p and β measured
separately, the energy in the calorimeters and where it stopped. One cylinder, no material between the layers; resolutions: tracker
3×10⁻⁴·p_T ⊕ 0.8 %, time of flight 80 ps, EM calorimeter 5 %/√E ⊕ 0.7 %, hadronic 100 %/√E ⊕ 5 %.
### Equations
    β = L/(c t),  m = p √(1/β² − 1),  σ_m/m = γ² σ_β/β ⊕ σ_p/p
    separation limit (p ≫ m): Δt = L(m_b² − m_a²)/(2p²c) = n σ_t
    π/K up to 1.31 GeV/c, K/p up to 2.21 GeV/c (L = 1.1 m, σ_t = 80 ps, 3σ)
    ⚠ limit: the flight path is taken from the beam line; no dE/dx, the resolutions are typical values
### Derivation
The momentum from the curvature and the speed from the time of flight are measured independently; together they give the mass. At high
momentum all particles approach β → 1 and the separation is lost.
### Numerical method and error
Each measurement is smeared with its own Gaussian error; the error of the invariant mass by linear propagation. The time-of-flight limits
are in the test.
### Limits of validity
No reconstruction errors, lost tracks or pile-up.
### Sources
Particle Data Group, "Particle detectors at accelerators"; W. Blum, W. Riegler, L. Rolandi, Particle Detection with Drift Chambers, 2nd ed.
(Springer, 2008).
"""),
    "design": ("""# Dedektör tasarımı
TURNA: öğretim için yapılmış genel amaçlı çarpıştırıcı dedektörü başvuru tasarımı (4 piksel + 6 şerit katmanı, 80 ps uçuş süresi, PbWO₄
EM kalorimetre, 2 T bobin, çelik/sintilatör hadron kalorimetre, müon istasyonları). Tasarım programın seçimidir; ondan çıkanlar hesaptır.

## İzleyici: momentum ve d₀
### Model ve varsayımlar
Varil katmanları, her birinin yarıçapı, kalınlığı (X₀) ve nokta çözünürlüğü; izin her katmandan geçişi. Çoklu saçılma her katmanda,
birbirine bağıntılı.
### Denklemler
    iz y = y₀ + φ r + κ r²/2,  κ = 0,2998 B/p_T;  kovaryans C = (AᵀV⁻¹A)⁻¹
    V = V_isabet + V_saçılma,  V_saçılma,ij = Σ_k θ₀,k² (r_i − r_k)(r_j − r_k)  (r_k < r_i, r_j)
    θ₀ = (13,6 MeV/βcp) √x [1 + 0,038 ln(x/β²)],  x = t/(X₀ sin θ)
    σ(p_T)/p_T = σ_κ/κ;  Gluckstern (eşit aralıklı n nokta): σ_κ = (σ/L²)√(720(n−1)³/((n−2)n(n+1)(n+2)))
    ⚠ sınır: yalnız varil (η ≤ 1,6), ince düzgün katmanlar, hizalama hatası ve kayıp isabet yok
### Türetme
Bir parabolün üç parametresinin en küçük kareler kestirimi; ölçümler arasındaki bağıntı (aynı saçılmayı paylaşan noktalar) kovaryans
matrisinin köşegen dışına girer. Yüksek momentumda isabet hatası (∝ p_T), düşük momentumda saçılma (sabit) baskındır.
### Sayısal yöntem ve hata
Doğrusal en küçük kareler; Gluckstern'in kesin formülü, ince katmanlar için yayımlanmış saçılma formülü ve kendi Monte Carlo'su ile sınanır.
Araştırma modu benzetilen izlerin dağılımını hatasıyla ölçer; kovaryans formülüyle istatistik hata içinde aynıdır.
### Geçerlilik sınırı
Uç kapaklar yok; malzeme ortalaması ince katmanlarla; manyetik alan düzgün.
### Kaynaklar
R. L. Gluckstern, Nucl. Instrum. Methods 24, 381 (1963); Particle Data Group, "Passage of particles through matter"; C. Grefe, arXiv:1402.2780.

## Kalorimetreler: sağanak ve sızma
### Model ve varsayımlar
Elektromanyetik sağanak: PDG gama işlevi profili; hadron sağanağı: t_max ve sönüm uzunluğu kurallı gama işlevi. Çözünürlük terimleri
(%5/√E, %100/√E) seçimdir.
### Denklemler
    dE/dt = E b (bt)^{a−1} e^{−bt} / Γ(a),  b = 0,5,  t_max = (a − 1)/b = ln(E/E_c) + C  (C = −0,5 elektron, +0,5 foton)
    hadron: t_max = 0,2 ln E[GeV] + 0,7 (λ biriminde),  %95 t_max + λ_att içinde,  λ_att = E^{0,3}
    sızan kesir 1 − P(a, b·d) (düzenlileştirilmiş tamamlanmamış gama)
    ⚠ sınır: basit hadron profili 180 GeV'e kadar ölçülenden kısadır, sızmayı olduğundan az gösterir; derinlik seçimi için Tile ölçümüne uyarlanmış formül: %98 0,95 ln E + 4,7 λ
### Türetme
Sağanak, bremsstrahlung ve çift oluşumunun X₀ başına çoğalmasıdır; parçacık enerjisi kritik enerjiye düşünce büyüme durur (Heitler
modeli: t_max ∝ ln(E/E_c)). Gama işlevi bu büyüme ve sönüme uyarlanmıştır.
### Sayısal yöntem ve hata
SciPy gammainc; PDG malzeme değerleri ve ATLAS Tile %98 ölçümüyle karşılaştırılır.
Araştırma modu profilden derinlik çeker: sızan pay ve %95, %98 derinlikleri hatalarıyla. Basit hadron profili %98 için 10 GeV'de 3,7 λ
(Tile ölçümü 5,9–6,9), 50 GeV'de 5,6 λ (7,1–8,4), 180 GeV'de 7,9 λ (8,0–9,6) verir. Kalorimetre boyutlandırırken Tile değerini kullanın.
### Geçerlilik sınırı
Enine yayılım (Molière yarıçapı) yalnız bilgi olarak; ölü malzeme ve örnekleme dalgalanması yok.
### Kaynaklar
Particle Data Group (2024); W. Heitler, The Quantum Theory of Radiation (1954); T. Carli ve ark., arXiv:1604.01415; J. Stachel, Detectors in
Nuclear and Particle Physics (Heidelberg, 2015).

## Uçuş süresi: parçacık ayırma
### Model ve varsayımlar
TOF katmanı yarıçapı r'de; yol solenoitteki sarmalın boyu; zaman çözünürlüğü σ_t (80 ps).
### Denklemler
    yol L = 2R asin(r/2R) cosh η,  R = p_T/(0,2998B);  t = L/(βc)
    aynı p'de iki kütle: Δt = (L/c)(√(1 + m₂²/p²) − √(1 + m₁²/p²));  ayırma Δt/σ_t
    müonun istasyonlara ulaşması: geriye doğru ortalama kayıpla en küçük momentum
    ⚠ sınır: dE/dx ile ayırma yok; sarmal düşük p_T'de kıvrılırsa katmana ulaşmaz
### Türetme
β = p/E; aynı momentumda ağır parçacık yavaştır. Yüksek momentumda fark m²/p² ile söner.
### Sayısal yöntem ve hata
Kapalı formüller; Olaylar sekmesinin sınırlarıyla aynı (π/K 1,31 GeV/c, K/p 2,21 GeV/c).
Araştırma modu 3σ ayırma sınırını eğri yolla arar ve sınırda yanlış tanınan payı ölçer (kuram %6,68). p ≫ m için düz yol formülü
p = √(L(m₂² − m₁²)c²/(6cσ_t)) sınırı %2–3 yüksek gösterir.
### Geçerlilik sınırı
Zaman çözünürlüğü sabit; başlangıç zamanının belirsizliği yok.
### Kaynaklar
Particle Data Group, "Particle detectors at accelerators".
""", """# Detector design
TURNA: a reference design of a general-purpose collider detector made for teaching (4 pixel + 6 strip layers, 80 ps time of flight, PbWO₄
EM calorimeter, 2 T coil, steel/scintillator hadron calorimeter, muon stations). The design is the program's choice; what follows from it
is calculation.

## Tracker: momentum and d₀
### Model and assumptions
Barrel layers, each with its radius, thickness (in X₀) and point resolution; the track crosses every layer. Multiple scattering in each
layer, correlated between them.
### Equations
    track y = y₀ + φ r + κ r²/2,  κ = 0.2998 B/p_T;  covariance C = (AᵀV⁻¹A)⁻¹
    V = V_hits + V_scatter,  V_scatter,ij = Σ_k θ₀,k² (r_i − r_k)(r_j − r_k)  (r_k < r_i, r_j)
    θ₀ = (13.6 MeV/βcp) √x [1 + 0.038 ln(x/β²)],  x = t/(X₀ sin θ)
    σ(p_T)/p_T = σ_κ/κ;  Gluckstern (n equally spaced points): σ_κ = (σ/L²)√(720(n−1)³/((n−2)n(n+1)(n+2)))
    ⚠ limit: barrel only (η ≤ 1.6), thin uniform layers, no misalignment and no lost hits
### Derivation
A least-squares estimate of the three parameters of a parabola; the correlation between measurements (points sharing the same scattering)
enters the off-diagonal of the covariance matrix. At high momentum the hit error (∝ p_T) dominates, at low momentum the scattering
(constant).
### Numerical method and error
Linear least squares; checked against Gluckstern's exact formula, the published multiple-scattering formula for thin layers and its own
Monte Carlo.
Research mode measures the spread of simulated tracks with its error; it equals the covariance formula within the statistical error.
### Limits of validity
No end caps; the material as thin layers; a uniform magnetic field.
### Sources
R. L. Gluckstern, Nucl. Instrum. Methods 24, 381 (1963); Particle Data Group, "Passage of particles through matter"; C. Grefe, arXiv:1402.2780.

## Calorimeters: showers and leakage
### Model and assumptions
Electromagnetic showers: the PDG gamma-function profile; hadron showers: a gamma function with rules for t_max and the attenuation
length. The resolution terms (5 %/√E, 100 %/√E) are choices.
### Equations
    dE/dt = E b (bt)^{a−1} e^{−bt} / Γ(a),  b = 0.5,  t_max = (a − 1)/b = ln(E/E_c) + C  (C = −0.5 electron, +0.5 photon)
    hadrons: t_max = 0.2 ln E[GeV] + 0.7 (in λ),  95 % within t_max + λ_att,  λ_att = E^{0.3}
    leaking fraction 1 − P(a, b·d) (regularised incomplete gamma)
    ⚠ limit: up to 180 GeV the simple hadron profile is shorter than measured and understates the leakage; to choose a depth use the Tile fit: 98 % in 0.95 ln E + 4.7 λ
### Derivation
A shower is the multiplication by bremsstrahlung and pair production per X₀; growth stops when the particle energy falls to the critical
energy (Heitler's model: t_max ∝ ln(E/E_c)). The gamma function fits this growth and decay.
### Numerical method and error
SciPy gammainc; compared with PDG material values and the 98 % ATLAS Tile measurement.
Research mode draws depths from the profile: the share leaking and the 95 and 98 % depths with their errors. For 98 % the simple hadron
profile gives 3.7 λ at 10 GeV (Tile measurement 5.9–6.9), 5.6 λ at 50 GeV (7.1–8.4) and 7.9 λ at 180 GeV (8.0–9.6). To size a
calorimeter use the Tile value.
### Limits of validity
The lateral spread (Molière radius) as information only; no dead material and no sampling fluctuations.
### Sources
Particle Data Group (2024); W. Heitler, The Quantum Theory of Radiation (1954); T. Carli et al., arXiv:1604.01415; J. Stachel, Detectors in
Nuclear and Particle Physics (Heidelberg, 2015).

## Time of flight: particle type
### Model and assumptions
A TOF layer at radius r; the path is the length of the helix in the solenoid; time resolution σ_t (80 ps).
### Equations
    path L = 2R asin(r/2R) cosh η,  R = p_T/(0.2998B);  t = L/(βc)
    two masses at the same p: Δt = (L/c)(√(1 + m₂²/p²) − √(1 + m₁²/p²));  separation Δt/σ_t
    a muon reaching the stations: the smallest momentum from the mean loss taken backwards
    ⚠ limit: no separation by dE/dx; at low p_T the helix curls up before it reaches the layer
### Derivation
β = p/E; at the same momentum a heavier particle is slower. At high momentum the difference fades as m²/p².
### Numerical method and error
Closed formulas; the same limits as the Events tab (π/K 1.31 GeV/c, K/p 2.21 GeV/c).
Research mode looks for the 3σ separation limit along the curved path and measures the share identified wrongly at the limit (theory 6.68 %).
For p ≫ m the straight-path formula p = √(L(m₂² − m₁²)c²/(6cσ_t)) puts the limit 2–3 % too high.
### Limits of validity
A fixed time resolution; no uncertainty of the start time.
### Sources
Particle Data Group, "Particle detectors at accelerators".
"""),
    "ring": ("""# Halka
FODO hücrelerinden bir halka: ince kuadrupoller, dipoller, sekstupoller ve bir RF kovuğuyla tek parçacık izleme. Enine ve boyuna hareket,
istenirse sinkrotron ışıması.

## Enine hareket: FODO, ayar ve renklilik
### Model ve varsayımlar
Her hücre: odaklayan ince kuadrupol, sürüklenme ve dipol, saptıran ince kuadrupol. Kuadrupol gücü parçacığın momentumuna bölünür (renk
hatası); her kuadrupolde bir sekstupol. Dipollerin zayıf odaklaması, düzlemler arası bağlaşım ve mıknatıs hataları yok.
### Denklemler
    hücre faz ilerlemesi sin(μ/2) = L/(4f);  β_max,min = L(1 ± sin(μ/2))/sin μ
    ayar Q = N μ/(2π);  doğal renklilik ξ = dQ/dδ = −(N/π) tan(μ/2)
    sekstupollerle ξ_x = ξ₀ + (N/4π)(β_F k₂ₗ,F D_F + β_D k₂ₗ,D D_D)  (y düzleminde β'lar yer değiştirir, işaret ters)
    momentum sıkıştırması α_c = (1/C)∮ D/ρ ds,  geçiş γ_t = 1/√α_c,  kayma η = α_c − 1/γ²
    ⚠ sınır: ince mercekler; tam sıfır renklilikte bile yüksek dereceden (δ²) ayar kayması kalır
### Türetme
Her öğenin 2×2 aktarım matrisi çarpılarak tek hücre matrisi bulunur; izi 2cos μ'dur (|iz| < 2 kararlı). Courant–Snyder parametreleri
matrisin öğelerinden okunur. Renklilik, odak uzaklığının momentumla f(1 + δ) değişmesinden; sekstupol dispersiyonlu yerde momentuma
bağlı bir kuadrupol gibi davranır.
### Sayısal yöntem ve hata
Kesin doğrusal haritalar (ince mercek ve sürüklenme); ayar izlemeden FFT ile de ölçülür ve formülle karşılaştırılır. Sıfır renkliliği veren
iki sekstupol ailesi doğrusal denklemden.
Araştırma modunda ayar demet merkezinin salınımından, renklilik δ = ±2·10⁻⁴'teki bir turluk matrislerden bulunur; formülle fark %0,001'in
altındadır. Ayar tam sayıya çok yakınsa demet merkezi salınmaz ve nokta boş bırakılır. Kaydırılmış demet renklilikle karışır; yayınımı
ε + x₀²/2β'ya büyür.
### Geçerlilik sınırı
Uzay yükü, uyanış alanları, mıknatıs hataları ve rezonans sürüşü yok; dinamik açıklık yalnız sekstupollerden.
### Kaynaklar
E. D. Courant, H. S. Snyder, Ann. Phys. 3, 1 (1958); H. Wiedemann, Particle Accelerator Physics, 4. bs. (Springer, 2015); S. Y. Lee,
Accelerator Physics, 4. bs. (World Scientific, 2019).

## Boyuna hareket ve sinkrotron ışıması
### Model ve varsayımlar
Turda bir kez, dispersiyonsuz bir yerde bir RF kovuğu; istenirse hızlanma. Işıma açıksa her turda ortalama kayıp, üç düzlemde sönüm ve
kuantum uyarma.
### Denklemler
    tur başına kayıp U₀ = C_γ E⁴/ρ,  C_γ = 8,846×10⁻⁵ m/GeV³ (elektron);  başka parçacık için × z²(m_e/m)⁴
    senkron faz (RF geriliminin sıfır geçişinden) sin φ_s = (ΔE_hız + U₀)/(eV);  sinkrotron ayarı Q_s = √(h|η| eV cos φ_s /(2πβ²E))
    ayırıcı δ(φ)² = (eV/(πβ²h|η|E))[cos θ + cos φ_s − (π − φ_s − θ) sin φ_s],  θ = φ_s − sgn(η)φ  (φ: tasarım parçacığına göre faz)
    kova yüksekliği (φ = 0, θ = φ_s): (δ_max)² = (eV/(πβ²h|η|E))[2cos φ_s − (π − 2φ_s) sin φ_s]
    sönüm bölüşümü J_x = 1 − D, J_E = 2 + D,  τ_x = 2E T₀/(J_x U₀)
    denge yayınımı ε_x = C_q γ² ⟨H⟩/(J_x ρ),  σ_δ² = C_q γ²/(J_E ρ),  C_q = 3,832×10⁻¹³ m
    ⚠ sınır: ışıma tur başına bir kez uygulanır; sönüm süresi birkaç turdan kısaysa izleme ayrıntısı yanlıştır
### Türetme
Boyuna hareket bir sarkaç gibidir: zaman farkı kaymayla büyür, kovuk enerji farkını geri çeker; ayırıcı (separatris) bu sarkacın kararlı
bölgesinin sınırıdır. Işıma enerji kaybettirir, kovuk yalnız boyuna momentumu geri verdiği için enine açılar söner; foton yayımının
rastgeleliği uyarmadır, ikisinin dengesi denge yayınımıdır.
### Sayısal yöntem ve hata
Turdan tura harita; kayıp LEP (45,6 GeV'de 126 MeV) ve LHC (7 TeV'de yaklaşık 6,7 keV) ile karşılaştırılır; denge yayınımı ve
sinkrotron ayarı formüllerle testte.
Araştırma modu küçük genlikte sinkrotron ayarını ve kova yüksekliğini izleyerek ölçer; formüllerle %0,1 içinde aynıdır.
### Geçerlilik sınırı
Halka içi saçılma, Touschek ömrü, uyanışlar ve çok demetli etkiler yok.
### Kaynaklar
M. Sands, "The physics of electron storage rings", SLAC-121 (1970); S. Y. Lee, Accelerator Physics (2019) bölüm 3, 4; H. Wiedemann (2015).
""", """# Ring
A ring of FODO cells: single-particle tracking with thin quadrupoles, dipoles, sextupoles and one RF cavity. Transverse and longitudinal
motion, with synchrotron radiation if wanted.

## Transverse motion: FODO, tune and chromaticity
### Model and assumptions
Each cell: a focusing thin quadrupole, drift and dipole, a defocusing thin quadrupole. The quadrupole strength is divided by the particle's
momentum (chromatic error); one sextupole at each quadrupole. No weak focusing of the dipoles, no coupling of the planes, no magnet errors.
### Equations
    cell phase advance sin(μ/2) = L/(4f);  β_max,min = L(1 ± sin(μ/2))/sin μ
    tune Q = N μ/(2π);  natural chromaticity ξ = dQ/dδ = −(N/π) tan(μ/2)
    with sextupoles ξ_x = ξ₀ + (N/4π)(β_F k₂ₗ,F D_F + β_D k₂ₗ,D D_D)  (in y the betas swap and the sign turns)
    momentum compaction α_c = (1/C)∮ D/ρ ds,  transition γ_t = 1/√α_c,  slip η = α_c − 1/γ²
    ⚠ limit: thin lenses; even at zero chromaticity a higher-order (δ²) tune shift remains
### Derivation
The 2×2 transfer matrices of the elements multiply into the cell matrix; its trace is 2cos μ (|trace| < 2 is stable). The Courant–Snyder
parameters are read from its elements. The chromaticity comes from the focal length changing as f(1 + δ); a sextupole at a place with
dispersion acts as a momentum-dependent quadrupole.
### Numerical method and error
Exact linear maps (thin lens and drift); the tune is also measured by FFT of the tracking and compared with the formula. The two sextupole
families that zero the chromaticity follow from a linear equation.
In research mode the tune comes from the oscillation of the beam centre, the chromaticity from one-turn matrices at δ = ±2·10⁻⁴; it departs
from the formula by less than 0.001 %. Very near a whole-number tune the beam centre does not oscillate and the point is left empty. A
displaced beam filaments through the chromaticity; its emittance grows to ε + x₀²/2β.
### Limits of validity
No space charge, wake fields, magnet errors or resonance driving; the dynamic aperture comes from the sextupoles alone.
### Sources
E. D. Courant, H. S. Snyder, Ann. Phys. 3, 1 (1958); H. Wiedemann, Particle Accelerator Physics, 4th ed. (Springer, 2015); S. Y. Lee,
Accelerator Physics, 4th ed. (World Scientific, 2019).

## Longitudinal motion and synchrotron radiation
### Model and assumptions
One RF cavity per turn in a dispersion-free place, with acceleration if wanted. With radiation on: the mean loss, damping in all three planes
and quantum excitation once per turn.
### Equations
    loss per turn U₀ = C_γ E⁴/ρ,  C_γ = 8.846×10⁻⁵ m/GeV³ (electron);  for another particle × z²(m_e/m)⁴
    synchronous phase (from the zero crossing of the RF voltage) sin φ_s = (ΔE_acc + U₀)/(eV);  synchrotron tune Q_s = √(h|η| eV cos φ_s /(2πβ²E))
    separatrix δ(φ)² = (eV/(πβ²h|η|E))[cos θ + cos φ_s − (π − φ_s − θ) sin φ_s],  θ = φ_s − sgn(η)φ  (φ: phase from the design particle)
    bucket height (φ = 0, θ = φ_s): (δ_max)² = (eV/(πβ²h|η|E))[2cos φ_s − (π − 2φ_s) sin φ_s]
    damping partition J_x = 1 − D, J_E = 2 + D,  τ_x = 2E T₀/(J_x U₀)
    equilibrium emittance ε_x = C_q γ² ⟨H⟩/(J_x ρ),  σ_δ² = C_q γ²/(J_E ρ),  C_q = 3.832×10⁻¹³ m
    ⚠ limit: radiation is applied once per turn; if a damping time is only a few turns, the details of the tracking are wrong
### Derivation
Longitudinal motion is a pendulum: the time offset grows with the slip and the cavity pulls the energy offset back; the separatrix bounds
the stable region of that pendulum. Radiation removes energy and the cavity gives back only longitudinal momentum, so transverse angles
damp; the randomness of photon emission is the excitation, and their balance is the equilibrium emittance.
### Numerical method and error
A turn-by-turn map; the loss is compared with LEP (126 MeV at 45.6 GeV) and the LHC (about 6.7 keV at 7 TeV); the equilibrium emittance
and the synchrotron tune are checked against the formulas in the test.
Research mode measures the small-amplitude synchrotron tune and the bucket height by tracking; both equal the formulas within 0.1 %.
### Limits of validity
No intrabeam scattering, Touschek lifetime, wakes or multi-bunch effects.
### Sources
M. Sands, "The physics of electron storage rings", SLAC-121 (1970); S. Y. Lee, Accelerator Physics (2019) chapters 3, 4; H. Wiedemann (2015).
"""),
    "linac": ("""# Linak
TESLA tipi süperiletken kovuklarla bir elektron linakı: dokuz hücreli duran dalga kovuğunda hızlanma, demeti sıkıştıran manyetik şikan ve
kızılötesi serbest elektron lazerinin dalga boyu aralığı. TARLA (Ankara) ön ayarı yalnız yayımlanmış sayıları kullanır.

## RF kovukları: hızlanma ve faz
### Model ve varsayımlar
TM010 π kipi, 1,3 GHz, 9 hücre × λ/2 = 1,038 m; alan ekseninde her hücrede yarım sinüs. Yavaş elektronlar (250 keV tabancadan) alanın içinden
izlenir; faz kayması ve durup kalanlar sayılır. Uzay yükü ve uyanış alanları yok.
### Denklemler
    E_z(z, t) = E₀ sin(πz/d) sin(ωt + φ),  d = λ/2,  E₀ = 2E_hız (π kipinde ortalama alan tepe değerinin yarısı)
    dW/dz = E_z(z, t),  dt/dz = 1/(βc)  (elektronun −e yükü fazın işaretine katılmıştır: φ = 0 hızlı elektronun tepesi)
    β = 1 için kazanç ΔW = N E_hız L cos φ
    demette ortalama ⟨ΔW⟩ = N E L cos φ e^{−σ_φ²/2},  σ_φ = ωσ_t
    yayılım σ_W² = (NEL)²[½(1 + cos 2φ e^{−2σ_φ²}) − cos²φ e^{−σ_φ²}] + σ_W,giriş²
    ⚠ sınır: tek kip, ideal alan biçimi; kovuk ucundaki saçak alanları ve demet yüklenmesi yok
### Türetme
Duran dalga, zıt yönlü iki ilerleyen dalganın toplamıdır; yalnız elektronla eş hızlı olan bileşen ortalamada iş yapar, bu da E_hız = E₀/2'yi
verir. β = 1 elektron her hücreye aynı fazda girer ve kazanç cos φ ile orantılıdır. Yavaş elektronda faz hücreden hücreye kayar; tepe
fazı geriye kayar (250 keV'de −36,3°).
### Sayısal yöntem ve hata
Kendi RK4 izleyicimiz, hücre başına 40 adım; 320 adımla 1 keV içinde, SciPy solve_ivp ile 0,5 keV içinde uyumlu. Zayıf alanda geçiş süresi
tümleviyle, β → 1'de kapalı formülle karşılaştırılır.
### Geçerlilik sınırı
Kovuklar arası sürüklenme ve odaklama yok; enine hareket yok.
### Kaynaklar
B. Aune ve ark., Phys. Rev. ST Accel. Beams 3, 092001 (2000); T. P. Wangler, RF Linear Accelerators, 2. bs. (Wiley, 2008); TARLA: IPAC2019 ve
tarla-fel.org (sayıların kaynağı her birinin yanında).

## Demet sıkıştırma (şikan)
### Model ve varsayımlar
Dört dikdörtgen dipolden simetrik şikan, kesin geometri. Kovukta tepeden önce bir faz demete enerji eğimi (chirp) verir; şikanda yüksek
enerjili elektronlar kısa yoldan geçer. Uzay yükü ve tutarlı sinkrotron ışıması (CSR) yok.
### Denklemler
    yol L(δ): dipollerde yay, aralarda eğik sürüklenme;  z_son = z − [L(δ) − L(0)] = z + R₅₆δ + T₅₆₆δ²
    küçük açıda R₅₆ ≈ 2θ²(d₁ + 2l_b/3),  T₅₆₆/R₅₆ ≈ −3/2
    eğim h = dδ/dz;  doğrusal sıkışma σ_z,son = |1 + hR₅₆| σ_z ⊕ |R₅₆| σ_δ,giriş;  tam sıkışma R₅₆ = −1/h
    tepe akımı I = Q c/(√(2π) σ_z)
    ⚠ sınır: tam sıkışmaya yakın sonuç ilk yayılıma ve T₅₆₆'ya duyarlıdır; CSR gerçekte en kısa boyu sınırlar
### Türetme
Momentumu farklı elektronun dipoldeki eğrilik yarıçapı ρ(1 + δ)'dır; yol farkı δ'ya göre açılır. R₅₆ yolun açıya göre türevinden (tan θ ·
dL/dθ) kesin bulunur.
### Sayısal yöntem ve hata
Her elektronun yolu kesin geometriyle; küçük R₅₆'da doğrusal formülle %1 içinde. Tepe akımı histogramdan.
### Geçerlilik sınırı
Enine dağılım ve şikanın enine etkileri yok.
### Kaynaklar
P. Emma, "Bunch compression", CERN Accelerator School; S. Y. Lee, Accelerator Physics (2019); T. P. Wangler (2008).

## Kızılötesi FEL dalga boyu
### Model ve varsayımlar
Düzlemsel ondülatör, eksende uzak alan; tek elektronun tayf çizgisi. Kazanç, doyma ve salınıcı kavitesinin kayıpları bu sekmede yok (Işık
sekmesindeki FEL'e bakın).
### Denklemler
    λ = λ_u(1 + K²/2)/(2hγ²),  K = eBλ_u/(2πm_ec) = 0,9337 B[T] λ_u[cm]
    salınım genliği x̂ = Kλ_u/(2πγβ);  çizgi biçimi (sin(πNx)/(πNx))²,  x = ω/ω₁ − 1,  tam genişlik 0,886/N
    ⚠ sınır: K tepe değeri olarak okunur; enerji yayılımı ve yayınım çizgiyi genişletir, burada yoktur
### Türetme
Ortalama hızın ışık hızından geri kalması (1 + K²/2)/(2γ²) ile ölçülür; bir periyotta elektron ışıktan tam bir dalga boyu geri kalınca
yayılan dalgalar üst üste biner.
### Sayısal yöntem ve hata
Kapalı formüller; TARLA U25 ve U90 ondülatörleri 15–40 MeV'de yayımlanmış 2,5–250 µm tasarım aralığının %25 içinde.
### Geçerlilik sınırı
Harmonikler yalnız tek sayılı; eksen dışı gözlem yok.
### Kaynaklar
K.-J. Kim, Z. Huang, R. Lindberg, Synchrotron Radiation and Free-Electron Lasers (Cambridge, 2017); TARLA tasarım raporu (IPAC2019).
""", """# Linac
An electron linac of superconducting TESLA-type cavities: acceleration in a nine-cell standing-wave cavity, a magnetic chicane that
compresses the bunch and the wavelength range of an infrared free-electron laser. The TARLA (Ankara) preset uses only published figures.

## RF cavities: acceleration and phase
### Model and assumptions
TM010 π mode, 1.3 GHz, 9 cells × λ/2 = 1.038 m; the field on the axis is half a sine in each cell. Slow electrons (from the 250 keV gun) are
followed through the field; the phase slip and electrons that stop are counted. No space charge and no wake fields.
### Equations
    E_z(z, t) = E₀ sin(πz/d) sin(ωt + φ),  d = λ/2,  E₀ = 2E_acc (in the π mode the mean field is half the peak)
    dW/dz = E_z(z, t),  dt/dz = 1/(βc)  (the electron's charge −e is folded into the sign of the phase: φ = 0 is the crest of a fast electron)
    gain for β = 1: ΔW = N E_acc L cos φ
    mean over the bunch ⟨ΔW⟩ = N E L cos φ e^{−σ_φ²/2},  σ_φ = ωσ_t
    spread σ_W² = (NEL)²[½(1 + cos 2φ e^{−2σ_φ²}) − cos²φ e^{−σ_φ²}] + σ_W,in²
    ⚠ limit: one mode, an ideal field shape; no fringe fields at the cavity ends and no beam loading
### Derivation
A standing wave is the sum of two travelling waves in opposite directions; only the one moving with the electron does work on average,
which gives E_acc = E₀/2. An electron with β = 1 enters every cell at the same phase and gains in proportion to cos φ. For a slow electron
the phase slips from cell to cell; the crest phase moves back (−36.3° at 250 keV).
### Numerical method and error
Our own RK4 tracker, 40 steps per cell; agrees with 320 steps within 1 keV and with SciPy solve_ivp within 0.5 keV. Compared with the
transit-time integral in a weak field and with the closed formula at β → 1.
### Limits of validity
No drifts or focusing between cavities; no transverse motion.
### Sources
B. Aune et al., Phys. Rev. ST Accel. Beams 3, 092001 (2000); T. P. Wangler, RF Linear Accelerators, 2nd ed. (Wiley, 2008); TARLA: IPAC2019 and
tarla-fel.org (the source of each figure stands beside it).

## Bunch compression (chicane)
### Model and assumptions
A symmetric chicane of four rectangular dipoles, exact geometry. A phase ahead of the crest in the cavity gives the bunch an energy chirp;
in the chicane the higher-energy electrons take the shorter path. No space charge and no coherent synchrotron radiation (CSR).
### Equations
    path L(δ): arcs in the dipoles, slanted drifts between them;  z_out = z − [L(δ) − L(0)] = z + R₅₆δ + T₅₆₆δ²
    at small angles R₅₆ ≈ 2θ²(d₁ + 2l_b/3),  T₅₆₆/R₅₆ ≈ −3/2
    chirp h = dδ/dz;  linear compression σ_z,out = |1 + hR₅₆| σ_z ⊕ |R₅₆| σ_δ,in;  full compression R₅₆ = −1/h
    peak current I = Q c/(√(2π) σ_z)
    ⚠ limit: near full compression the result depends on the initial spread and on T₅₆₆; in reality CSR limits the shortest length
### Derivation
An electron with a different momentum has the bending radius ρ(1 + δ) in a dipole; the path difference is expanded in δ. R₅₆ follows exactly
from the derivative of the path with respect to the angle (tan θ · dL/dθ).
### Numerical method and error
Each electron's path with the exact geometry; within 1 % of the linear formula at small R₅₆. The peak current from a histogram.
### Limits of validity
No transverse distribution and no transverse effects of the chicane.
### Sources
P. Emma, "Bunch compression", CERN Accelerator School; S. Y. Lee, Accelerator Physics (2019); T. P. Wangler (2008).

## Infrared FEL wavelength
### Model and assumptions
A planar undulator, far field on the axis; the spectral line of one electron. Gain, saturation and the losses of an oscillator cavity are not
in this tab (see the FEL in the Light tab).
### Equations
    λ = λ_u(1 + K²/2)/(2hγ²),  K = eBλ_u/(2πm_ec) = 0.9337 B[T] λ_u[cm]
    wiggle amplitude x̂ = Kλ_u/(2πγβ);  line shape (sin(πNx)/(πNx))²,  x = ω/ω₁ − 1,  full width 0.886/N
    ⚠ limit: K is read as the peak value; energy spread and emittance widen the line and are not included
### Derivation
The mean speed falls behind the speed of light by (1 + K²/2)/(2γ²); when the electron is one wavelength behind the light after one period,
the emitted waves add up.
### Numerical method and error
Closed formulas; the TARLA U25 and U90 undulators at 15–40 MeV lie within 25 % of the published 2.5–250 µm design range.
### Limits of validity
Odd harmonics only; no off-axis observation.
### Sources
K.-J. Kim, Z. Huang, R. Lindberg, Synchrotron Radiation and Free-Electron Lasers (Cambridge, 2017); TARLA design report (IPAC2019).
"""),
    "light": ("""# Işık
Elektronlardan ışık, kuşaklara göre: dipol mıknatıs, ondülatör, çok bükümlü akromat (MBA) halkası, serbest elektron lazeri, plazma
hızlandırıcı. Elektron enerjisi GeV, foton enerjisi keV, alan T.

## Dipol mıknatıs (1. ve 2. nesil)
### Model ve varsayımlar
Düzgün alanda dairesel yörüngedeki elektron; Schwinger'in formülleri, tek elektron ve ortalama akım.
### Denklemler
    ρ = p/(eB);  kritik enerji ε_c = (3/2)ħγ³c/ρ = 0,665 E²[GeV] B[T] keV
    akı dṄ/dθ = (√3/2π) α γ (I/e) (Δω/ω) G₁(y),  y = ε/ε_c,  G₁(y) = y ∫_y^∞ K_{5/3}
    açı dağılımı: halka düzleminde ve dik kutuplanma, K_{2/3} ve K_{1/3} ile
    tur başına kayıp U₀ = (4π/3) r_e m_ec² γ⁴/ρ;  toplam güç 88,46 E⁴/ρ (W m, GeV, A başına)
    ⚠ sınır: yakın alan ve dipol kenar etkileri yok; gerçek demetin yayınımı açıyı genişletir
### Türetme
Göreli elektronun ışıması 1/γ açılı bir koni içinde öne yığılır; gözlemci kısa bir darbe görür ve bu darbenin Fourier tayfı ε_c ölçeğinde
Bessel işlevleriyle verilir.
### Sayısal yöntem ve hata
SciPy kv; G₁'in tümlevi kapalı ifadeden (K_{5/3} için özdeşlik) ve sayısal tümlevle; tayfın tümlevi toplam güce %0,2 içinde eşit.
Araştırma modu akıyı dikey açılar üzerinden toplar ve K_{5/3} tümleviyle karşılaştırır; güç 88,46·E⁴I/ρ ile %0,01 içinde aynıdır.
### Geçerlilik sınırı
Kuantum geri tepme (ε ≈ E) yok.
### Kaynaklar
J. Schwinger, Phys. Rev. 75, 1912 (1949); J. D. Jackson, Classical Electrodynamics, 3. bs. (Wiley, 1999) bölüm 14; X-ray Data Booklet (LBNL, 2009).

## Ondülatör (3. nesil)
### Model ve varsayımlar
Düzlemsel ondülatör, eksende uzak alan; Bessel çarpanları; Gauss demetle parlaklık; enerji yayılımının koniyi genişletmesi
Tanaka–Kitamura'dan.
### Denklemler
    ε₁ = 0,9498 E²/(λ_u[cm](1 + K²/2)) keV;  ε_n = n ε₁ (tek n)
    F_n(K) = (n²K²/(1 + K²/2)²)[J_{(n−1)/2}(x) − J_{(n+1)/2}(x)]²,  x = nK²/(4 + 2K²)
    merkez koni σ_r' = √(λ/2L), σ_r = √(2λL)/(4π);  parlaklık B = Ṅ/((2π)² Σ_x Σ_x' Σ_y Σ_y')
    güç P = 0,633 E² B² L I kW;  enerji yayılımı: koni çarpanı Q(2πnNσ_E)
    ⚠ sınır: ondülatör hataları ve yakın alan yok; çift harmonikler eksende sıfırdır
### Türetme
Periyodik sapma, her periyotta bir dalga katarı üretir; N katarın girişimi dar çizgiyi (1/(nN) genişlik) verir. Bessel çarpanı, sekiz biçimli
yörüngenin harmoniklere dağılımıdır.
### Sayısal yöntem ve hata
Eksendeki yoğunluk, elektronun yolundan sayısal Fourier dönüşümüyle her harmonikte %1 içinde sınanır.
Araştırma modu bu karşılaştırmayı her noktada yapar (fark 10⁻⁶'nın altında); çift harmonikler eksende ışık vermediği için kabul edilmez.
### Geçerlilik sınırı
Halka içi saçılma ve ondülatör kesikliği (taper) yok.
### Kaynaklar
K.-J. Kim, AIP Conf. Proc. 184, 565 (1989); T. Tanaka, H. Kitamura, J. Synchrotron Rad. 16, 380 (2009); X-ray Data Booklet (2009).

## MBA halkası (4. nesil)
### Model ve varsayımlar
Bir birim hücrenin kesin doğrusal optiği (kalın gradyanlı dipol, iki kuadrupol), ışıma tümlevleri; uç dipoller idealleştirilmiş.
Kuadrupol güçleri hücre koşullarını sağlayacak biçimde çözülür.
### Denklemler
    ε_x = C_q γ² I₅/(J_x I₂),  I₂ = ∮ 1/ρ²,  I₅ = ∮ H/|ρ|³,  H = γD² + 2αDD' + βD'²
    en küçük yayınım (J_x = 1): ε_min = C_q γ² θ³/(12√15) (serbest dispersiyon), θ³/(4√15) (düz bölümlerde dispersiyonsuz)
    ölçek: aynı halkada iki kat dipol, yarım açı → ε/8
    tutarlı kesir F = Π (λ/4π)/√(ε² + (λ/4π)²)  (x ve y)
    ⚠ sınır: halka içi saçılma ve çalışma noktası bağlaşımı yok; sonuç tasarım yayınımıdır
### Türetme
Kuantum uyarma, dispersiyonun bulunduğu yerde (H) foton yayımıyla büyür, sönüm I₂ ile; dipol açısını küçültmek H'yi θ³ ile azaltır. Bu
yüzden dördüncü nesil halkalar hücre başına çok sayıda küçük dipol kullanır.
### Sayısal yöntem ve hata
Kalın öğeler dilimlenerek tümlev; MAX IV kendi hücresiyle, hiçbir değer uyarlanmadan 328 pm'nin %16'sı içinde; yayımlanmış halkalar
kuramsal alt sınırın üstünde.
Araştırma modunda yayınım dipol sayısının −3. kuvvetiyle azalır; MAX IV hücresinde yayınım %14 küçük, tur kaybı %4 büyük, α %1 içinde.
### Geçerlilik sınırı
Doğrusal olmayan dinamik (dinamik açıklık) yok.
### Kaynaklar
M. Sands, SLAC-121 (1970); S. C. Leemann ve ark., Phys. Rev. ST Accel. Beams 12, 120701 (2009) (MAX IV); R. Hettel, J. Synchrotron Rad. 21, 843 (2014).

## Serbest elektron lazeri (4. nesil)
### Model ve varsayımlar
Tek geçişli SASE: Pierce parametresi, Ming Xie'nin 3B kazanç uzunluğu için uyarladığı formül; büyüme ve doyma için tek frekanslı 1B Bonifacio
denklemleri.
### Denklemler
    ρ = [(I/(16I_A)) (K[JJ])²/(γ³σ_x²k_u²)]^{1/3},  I_A = 17,045 kA
    L_g,1B = λ_u/(4π√3 ρ);  L_g = L_g,1B(1 + Λ(η_d, η_ε, η_γ))  (Xie)
    doyma P_sat ≈ 1,6 ρ (L_g,1B/L_g)² P_demet;  gürültü P_n ≈ ρ² c E/λ;  doyma uzunluğu L_g ln(9P_sat/P_n)
    1B: dθ/dz = p,  dp/dz = −(A e^{iθ} + kk),  dA/dz = ⟨e^{−iθ}⟩ (+ uyumsuzluk)
    ⚠ sınır: SASE dikenleri, taper ve zaman bağımlılığı yok; çıkan güç ortalama bir değerdir
### Türetme
Işık alanı elektronları dalga boyu ölçeğinde demetler (mikro-demetlenme); demetlenmiş elektronlar tutarlı yayar ve alanı büyütür. Bu
kararsızlık kübik bir denklem verir; büyüme oranı √3 (ρ biriminde).
### Sayısal yöntem ve hata
LCLS tasarımı (Huang–Kim 2007) ρ = 4,5×10⁻⁴ ve L_g = 4,3 m; 1B denklemlerde büyüme oranı √3, ilk tepe gücü 1,37 ve enerji korunumu testte.
Araştırma modu kazanç uzunluğunu alanın üstel büyümesinden ölçer. Enerji yayılımı olan demet düzenli başlatılır (eşit olasılıklı enerjiler ×
eşit aralıklı fazlar); sonuç dağınım bağıntısının köküyle %0,1 içinde aynıdır.
### Geçerlilik sınırı
Salınıcı FEL'leri yok (Linak sekmesi yalnız dalga boyunu verir).
### Kaynaklar
R. Bonifacio, C. Pellegrini, L. M. Narducci, Opt. Commun. 50, 373 (1984); M. Xie, Proc. PAC 1995, 183; Z. Huang, K.-J. Kim, Phys. Rev. ST Accel.
Beams 10, 034801 (2007).

## Plazma hızlandırıcı (sonrası)
### Model ve varsayımlar
Lazer darbesinin 1B doğrusal olmayan yarı-durağan uyanışı, içinde bir elektron, ve Lu ve ark.'nın 3B ölçeklemesi. Demet yüklenmesi ve 3B
uyanış yok.
### Denklemler
    k_p = ω_p/c,  ω_p² = n e²/(ε₀m_e);  E₀ = m_ecω_p/e ≈ 96 √(n[cm⁻³]) V/m
    d²φ/dξ² = ½[(1 + ⟨a²⟩)/(1 + φ)² − 1],  ξ = k_p(z − ct)
    γ_p = √(n_c/n);  faz kayması L_d = (4/3)γ_p² √a₀/k_p;  tükenme L_pd = γ_p² c τ
    3B kazanç ΔE = (2/3) a₀ γ_p² m_ec²  (≈ 1,7 GeV (P/100 TW)^{1/3} kabaca)
    ⚠ sınır: 1B uyanış üst sınırdır; gerçek 3B kabarcıkta ve demet yüklenmesinde kazanç daha düşüktür
### Türetme
Lazerin ponderomotor kuvveti elektronları iter, iyonlar yerinde kalır; ortaya çıkan yük dalgası lazerle aynı hızda (γ_p) ilerler. Uyanışa
yetecek hızla giren elektron dalgada sörf yapar ve faz kayması uzunluğunda en yüksek enerjiye ulaşır.
### Sayısal yöntem ve hata
Kendi RK4 tümlevimiz; zayıf lazerde doğrusal kuramla %1, güçlü uyanışta φ–E ilişkisiyle %0,4 içinde; elektronun Hamiltonyeni sabit; BELLA
2019 (7,8 GeV) 3B ölçekleme ile 1B dalga arasında.
Araştırma modunda elektronun kazancı hareket sabitinden bulunan değerle %0,001 içinde aynıdır; lazerin giremediği yoğunlukta nokta boş kalır.
### Geçerlilik sınırı
Kendi kendine tuzaklanma, iyon hareketi ve lazerin kırınımı yok.
### Kaynaklar
E. Esarey, C. B. Schroeder, W. P. Leemans, Rev. Mod. Phys. 81, 1229 (2009); W. Lu ve ark., Phys. Rev. ST Accel. Beams 10, 061301 (2007);
A. J. Gonsalves ve ark., Phys. Rev. Lett. 122, 084801 (2019).
""", """# Light
Light from electrons, by generation: bending magnet, undulator, multi-bend achromat (MBA) ring, free-electron laser, plasma accelerator.
Electron energies in GeV, photon energies in keV, fields in T.

## Bending magnet (1st and 2nd gen.)
### Model and assumptions
An electron on a circle in a uniform field; Schwinger's formulas, one electron and the mean current.
### Equations
    ρ = p/(eB);  critical energy ε_c = (3/2)ħγ³c/ρ = 0.665 E²[GeV] B[T] keV
    flux dṄ/dθ = (√3/2π) α γ (I/e) (Δω/ω) G₁(y),  y = ε/ε_c,  G₁(y) = y ∫_y^∞ K_{5/3}
    angular distribution: polarised in the plane of the ring and across it, with K_{2/3} and K_{1/3}
    loss per turn U₀ = (4π/3) r_e m_ec² γ⁴/ρ;  total power 88.46 E⁴/ρ (W per A, with GeV and m)
    ⚠ limit: no near field and no dipole edge effects; the emittance of a real beam widens the angle
### Derivation
The radiation of a relativistic electron piles up forwards in a cone of angle 1/γ; the observer sees a short pulse, and the Fourier spectrum of
that pulse is given by Bessel functions on the scale ε_c.
### Numerical method and error
SciPy kv; the integral in G₁ from a closed identity for K_{5/3}, checked by numerical integration; the integral of the spectrum equals the
total power within 0.2 %.
Research mode adds the flux up over the vertical angles and compares it with the K_{5/3} integral; the power equals 88.46·E⁴I/ρ within 0.01 %.
### Limits of validity
No quantum recoil (ε ≈ E).
### Sources
J. Schwinger, Phys. Rev. 75, 1912 (1949); J. D. Jackson, Classical Electrodynamics, 3rd ed. (Wiley, 1999) chapter 14; X-ray Data Booklet (LBNL, 2009).

## Undulator (3rd generation)
### Model and assumptions
A planar undulator, far field on the axis; Bessel factors; Gaussian beams for the brilliance; the widening of the cone by the energy spread
after Tanaka and Kitamura.
### Equations
    ε₁ = 0.9498 E²/(λ_u[cm](1 + K²/2)) keV;  ε_n = n ε₁ (odd n)
    F_n(K) = (n²K²/(1 + K²/2)²)[J_{(n−1)/2}(x) − J_{(n+1)/2}(x)]²,  x = nK²/(4 + 2K²)
    central cone σ_r' = √(λ/2L), σ_r = √(2λL)/(4π);  brilliance B = Ṅ/((2π)² Σ_x Σ_x' Σ_y Σ_y')
    power P = 0.633 E² B² L I kW;  energy spread: the cone factor Q(2πnNσ_E)
    ⚠ limit: no undulator errors and no near field; even harmonics vanish on the axis
### Derivation
The periodic deflection makes one wave train per period; the interference of N trains gives the narrow line (width 1/(nN)). The Bessel factor
is how the figure-eight orbit spreads over the harmonics.
### Numerical method and error
The density on the axis is checked against a numerical Fourier transform of the electron's path at every harmonic within 1 %.
Research mode makes this comparison at every point (difference below 10⁻⁶); even harmonics give no light on the axis and are refused.
### Limits of validity
No intrabeam scattering and no undulator taper.
### Sources
K.-J. Kim, AIP Conf. Proc. 184, 565 (1989); T. Tanaka, H. Kitamura, J. Synchrotron Rad. 16, 380 (2009); X-ray Data Booklet (2009).

## MBA ring (4th generation)
### Model and assumptions
The exact linear optics of one unit cell (a thick gradient dipole, two quadrupoles), radiation integrals; idealised end dipoles. The
quadrupole strengths are solved to meet the cell conditions.
### Equations
    ε_x = C_q γ² I₅/(J_x I₂),  I₂ = ∮ 1/ρ²,  I₅ = ∮ H/|ρ|³,  H = γD² + 2αDD' + βD'²
    smallest emittance (J_x = 1): ε_min = C_q γ² θ³/(12√15) (free dispersion), θ³/(4√15) (no dispersion in the straights)
    scaling: twice as many dipoles in the same ring, half the angle → ε/8
    coherent fraction F = Π (λ/4π)/√(ε² + (λ/4π)²)  (x and y)
    ⚠ limit: no intrabeam scattering and no working-point coupling; the result is the design emittance
### Derivation
Quantum excitation grows with photon emission where there is dispersion (H), the damping with I₂; a smaller dipole angle reduces H as θ³.
This is why fourth-generation rings use many small dipoles per cell.
### Numerical method and error
Thick elements integrated in slices; MAX IV from its own cell with nothing fitted, within 16 % of 328 pm; published rings lie above the
theoretical minimum.
In research mode the emittance falls with the third power of the number of dipoles; for the MAX IV cell it is 14 % smaller, the loss per turn
4 % larger and α within 1 %.
### Limits of validity
No nonlinear dynamics (dynamic aperture).
### Sources
M. Sands, SLAC-121 (1970); S. C. Leemann et al., Phys. Rev. ST Accel. Beams 12, 120701 (2009) (MAX IV); R. Hettel, J. Synchrotron Rad. 21, 843 (2014).

## Free-electron laser (4th generation)
### Model and assumptions
Single-pass SASE: the Pierce parameter, Ming Xie's fit for the 3D gain length; the one-frequency 1D Bonifacio equations for growth and
saturation.
### Equations
    ρ = [(I/(16I_A)) (K[JJ])²/(γ³σ_x²k_u²)]^{1/3},  I_A = 17.045 kA
    L_g,1D = λ_u/(4π√3 ρ);  L_g = L_g,1D(1 + Λ(η_d, η_ε, η_γ))  (Xie)
    saturation P_sat ≈ 1.6 ρ (L_g,1D/L_g)² P_beam;  noise P_n ≈ ρ² c E/λ;  saturation length L_g ln(9P_sat/P_n)
    1D: dθ/dz = p,  dp/dz = −(A e^{iθ} + cc),  dA/dz = ⟨e^{−iθ}⟩ (+ detuning)
    ⚠ limit: no SASE spikes, taper or time dependence; the output power is an average value
### Derivation
The light field bunches the electrons on the scale of the wavelength (microbunching); bunched electrons radiate coherently and make the field
grow. This instability gives a cubic equation; the growth rate is √3 (in units of ρ).
### Numerical method and error
LCLS design (Huang–Kim 2007) ρ = 4.5×10⁻⁴ and L_g = 4.3 m; in the 1D equations the growth rate √3, the first peak power 1.37 and energy
conservation are in the test.
Research mode measures the gain length from the exponential growth of the field. A beam with an energy spread gets a quiet start (energies of
equal probability × evenly spaced phases); the result equals the root of the dispersion relation within 0.1 %.
### Limits of validity
No oscillator FELs (the Linac tab gives the wavelength only).
### Sources
R. Bonifacio, C. Pellegrini, L. M. Narducci, Opt. Commun. 50, 373 (1984); M. Xie, Proc. PAC 1995, 183; Z. Huang, K.-J. Kim, Phys. Rev. ST Accel.
Beams 10, 034801 (2007).

## Plasma accelerator (what follows)
### Model and assumptions
The 1D nonlinear quasi-static wake of a laser pulse, one electron in it, and the 3D scaling of Lu et al. No beam loading and no 3D wake.
### Equations
    k_p = ω_p/c,  ω_p² = n e²/(ε₀m_e);  E₀ = m_ecω_p/e ≈ 96 √(n[cm⁻³]) V/m
    d²φ/dξ² = ½[(1 + ⟨a²⟩)/(1 + φ)² − 1],  ξ = k_p(z − ct)
    γ_p = √(n_c/n);  dephasing L_d = (4/3)γ_p² √a₀/k_p;  depletion L_pd = γ_p² c τ
    3D gain ΔE = (2/3) a₀ γ_p² m_ec²  (roughly 1.7 GeV (P/100 TW)^{1/3})
    ⚠ limit: the 1D wake is an upper limit; in a real 3D bubble and with beam loading the gain is lower
### Derivation
The ponderomotive force of the laser pushes the electrons away while the ions stay; the resulting charge wave moves at the speed of the
laser (γ_p). An electron that enters fast enough surfs on the wave and reaches its highest energy over the dephasing length.
### Numerical method and error
Our own RK4 integration; within 1 % of linear theory for a weak laser and within 0.4 % of the φ–E relation for a strong wake; the electron's
Hamiltonian stays constant; BELLA 2019 (7.8 GeV) lies between the 3D scaling and the 1D wave.
In research mode the electron's gain equals the value from the constant of motion within 0.001 %; where the laser cannot enter the plasma the
point is left empty.
### Limits of validity
No self-injection, ion motion or diffraction of the laser.
### Sources
E. Esarey, C. B. Schroeder, W. P. Leemans, Rev. Mod. Phys. 81, 1229 (2009); W. Lu et al., Phys. Rev. ST Accel. Beams 10, 061301 (2007);
A. J. Gonsalves et al., Phys. Rev. Lett. 122, 084801 (2019).
"""),
}
