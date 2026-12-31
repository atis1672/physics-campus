"""Help → Physics and mathematics of the Optics and Laser Laboratory (lab_common.help_window). The equations are those of
optics_lab (rays, polarisation, diffraction, films, lasers, nonlinear, photonics); every "⚠" line beside the equations is a
deliberate limit of the model."""

TOPICS = {
    "beam": ("""# Işın
Işın optiği (ABCD matrisleri) ve Gauss demetleri; iki aynalı rezonatör. Birimler SI; alan exp[i(kz − ωt)] işaret düzeninde.

## Mercek dizisi
### Model ve varsayımlar
Eksene yakın (paraksiyel) ışınlar ve temel Gauss demeti; elemanlar boşluk, ince mercek, eğri ayna, plaka, kalın mercek ve GRIN çubuğu.
Demet kalitesi M² ile gerçek demet "M² kat kırınımlı" sayılır.
### Denklemler
    ışın (r, r') → M (r, r'),  boşluk [[1, d], [0, 1]],  mercek [[1, 0], [−1/f, 1]],  ayna [[1, 0], [−2/R, 1]]
    yüzey [[1, 0], [(n₁ − n₂)/(n₂R), n₁/n₂]],  GRIN (n = n₀(1 − g²r²/2)) [[cos gh, sin gh/g], [−g sin gh, cos gh]]
    q = z − i z_R,  z_R = π n w₀² / (λ M²),  q' = (Aq + B)/(Cq + D)
    w(z) = √(λM²/(πn Im(1/q))),  w = w₀√(1 + (z/z_R)²),  R = 1/Re(1/q),  Gouy fazı ψ = arctan(z/z_R)
    merceğin odağı (bel mercekte): z = f/(1 + (f/z_R)²),  w_f = w f/√(f² + z_R²);  tepe ışınım şiddeti I = 2P/(πw²)
    ⚠ sınır: paraksiyel: sin θ ≈ θ; hızlı merceğin (f/w küçük) sapıncı yok sayılır
### Türetme
Paraksiyel dalga denkleminin Gauss çözümü karmaşık eğrilik yarıçapı q ile yazılır; aynı ABCD kuralına uyar (Kogelnik). Gouy fazı, belden
geçerken demetin düzlem dalgaya göre fazça π kadar ilerlemesidir. Odaklama formülü, merceğin q'yu dönüştürmesinden ve yeni belin
yerinden çıkar.
### Sayısal yöntem ve hata
Kapalı formüller; dizinin matrisi elemanların çarpımı. Belin yeri her boşlukta q'nun gerçek kısmının işaret değiştirdiği yerden. Yaklaşıklık
yok; sonuç paraksiyel modelin kendisidir. Kırınım hesabıyla yayılan aynı demetle sınanır.
### Geçerlilik sınırı
Paraksiyel: büyük açıda ve hızlı merceklerde (f/w küçük) sapınç (aberasyon) ve vektör etkileri gelir. İnce mercek kalınlığını yok sayar.
### Kaynaklar
H. Kogelnik, T. Li, Appl. Opt. 5, 1550 (1966); A. E. Siegman, Lasers (University Science Books, 1986) bölüm 15–20; B. E. A. Saleh,
M. C. Teich, Fundamentals of Photonics, 3. bs. (Wiley, 2019) bölüm 1, 3.

## Rezonatör
### Model ve varsayımlar
L uzaklıkta iki küresel ayna (R₁, R₂; düz ayna R = ∞). Temel TEM₀₀ kipi, kayıp yok.
### Denklemler
    g₁ = 1 − L/R₁,  g₂ = 1 − L/R₂;  kararlılık 0 < g₁g₂ < 1 (eş odaklı g₁ = g₂ = 0 sınırda)
    kendini yineleyen q: 1/q = (D − A)/(2B) + i√(4 − (A + D)²)/(2|B|)  (tur matrisi ABCD)
    serbest izge aralığı FSR = c/(2L);  enine kip aralığı Δν = FSR · arccos(±√(g₁g₂))/π
    ⚠ sınır: kayıpsız, sonsuz geniş aynalar; kazanç ortamı ve ısıl mercek yok
### Türetme
Bir turdan sonra aynı kalan q, ABCD dönüşümünün sabit noktasıdır; |A + D| < 2 gerçek bir bel verir (kararlılık). Hermite–Gauss kiplerinin
Gouy fazı (m + n + 1)ψ olduğundan enine kipler arasındaki frekans farkı tur başına Gouy fazıyla belirlenir.
### Sayısal yöntem ve hata
Kapalı formüller ve 2×2 matris çarpımı. Eş odaklı durumda (B → 0 tekilliği) kapalı çözüm kullanılır.
### Geçerlilik sınırı
Sonlu ayna boyutu (kırınım kaybı), ısıl mercek ve kazanç ortamı yok; gerçek lazerde bunlar kipi değiştirir.
### Kaynaklar
H. Kogelnik, T. Li (1966); A. E. Siegman (1986) bölüm 19–21.
""", """# Beam
Ray optics (ABCD matrices) and Gaussian beams; a resonator of two mirrors. SI units; fields written as exp[i(kz − ωt)].

## Row of elements
### Model and assumptions
Paraxial rays close to the axis and the fundamental Gaussian beam; elements are free space, thin lens, curved mirror, plate, thick lens and
GRIN rod. Beam quality M² makes a real beam "M² times diffraction-limited".
### Equations
    ray (r, r') → M (r, r'),  space [[1, d], [0, 1]],  lens [[1, 0], [−1/f, 1]],  mirror [[1, 0], [−2/R, 1]]
    surface [[1, 0], [(n₁ − n₂)/(n₂R), n₁/n₂]],  GRIN (n = n₀(1 − g²r²/2)) [[cos gh, sin gh/g], [−g sin gh, cos gh]]
    q = z − i z_R,  z_R = π n w₀² / (λ M²),  q' = (Aq + B)/(Cq + D)
    w(z) = √(λM²/(πn Im(1/q))),  w = w₀√(1 + (z/z_R)²),  R = 1/Re(1/q),  Gouy phase ψ = arctan(z/z_R)
    focus of a lens (waist at the lens): z = f/(1 + (f/z_R)²),  w_f = w f/√(f² + z_R²);  peak intensity I = 2P/(πw²)
    ⚠ limit: paraxial: sin θ ≈ θ; aberrations of a fast lens (small f/w) are left out
### Derivation
The Gaussian solution of the paraxial wave equation is written with the complex radius of curvature q, which obeys the same ABCD law
(Kogelnik). The Gouy phase is the extra π the beam gains on a plane wave as it passes its waist. The focusing formula follows from the way
the lens transforms q and from the place of the new waist.
### Numerical method and error
Closed formulas; the matrix of the row is the product of its elements. The waist in each gap is where the real part of q changes sign.
No approximation beyond the paraxial model itself. Checked against the same beam propagated by a diffraction calculation.
### Limits of validity
Paraxial: at large angles and with fast lenses (small f/w) aberrations and vector effects appear. A thin lens has no thickness.
### Sources
H. Kogelnik, T. Li, Appl. Opt. 5, 1550 (1966); A. E. Siegman, Lasers (University Science Books, 1986) ch. 15–20; B. E. A. Saleh,
M. C. Teich, Fundamentals of Photonics, 3rd ed. (Wiley, 2019) ch. 1, 3.

## Resonator
### Model and assumptions
Two spherical mirrors (R₁, R₂; a flat mirror has R = ∞) a distance L apart. The fundamental TEM₀₀ mode, no losses.
### Equations
    g₁ = 1 − L/R₁,  g₂ = 1 − L/R₂;  stable for 0 < g₁g₂ < 1 (confocal g₁ = g₂ = 0 on the edge)
    self-repeating q: 1/q = (D − A)/(2B) + i√(4 − (A + D)²)/(2|B|)  (round-trip matrix ABCD)
    free spectral range FSR = c/(2L);  transverse mode spacing Δν = FSR · arccos(±√(g₁g₂))/π
    ⚠ limit: lossless mirrors of infinite size; no gain medium, no thermal lens
### Derivation
The q that comes back unchanged after one round trip is the fixed point of the ABCD transformation; |A + D| < 2 gives a real waist
(stability). Hermite–Gauss modes carry a Gouy phase (m + n + 1)ψ, so the frequency spacing of transverse modes is set by the Gouy phase per
round trip.
### Numerical method and error
Closed formulas and 2×2 matrix products. In the confocal case (the B → 0 singularity) the closed solution is used.
### Limits of validity
No finite mirror size (diffraction loss), no thermal lens and no gain medium; in a real laser these change the mode.
### Sources
H. Kogelnik, T. Li (1966); A. E. Siegman (1986) ch. 19–21.
"""),
    "polar": ("""# Kutuplanma
Jones ve Mueller hesabı, Stokes vektörleri, Fresnel yansıması; elektro-optik ve manyeto-optik aygıtlar. İşaret: (1, i)/√2 sol dairesel
(kaynağa bakan için saat yönünün tersi), S₃ = +1.

## Dalga plakası
### Model ve varsayımlar
Kalınlığı boyunca hızlı ve yavaş eksenleri arasında δ faz farkı üreten ideal geciktirici; θ açısında döndürülmüş; soğurma yok.
### Denklemler
    J(δ, θ) = R(θ) diag(1, e^{iδ}) R(−θ);  δ = 2π(n_e − n_o)d/λ
    Stokes: S₀ = |E_x|² + |E_y|², S₁ = |E_x|² − |E_y|², S₂ = 2 Re(E_x*E_y), S₃ = 2 Im(E_x*E_y)
    Mueller M_ab = ½ iz(σ_a J σ_b J†);  kutuplayıcı sonrası Malus: I = I₀ cos²θ
    ⚠ sınır: tek dalga boyu, tam tutarlı ışık; δ dalga boyuyla değişir
### Türetme
Bir geciktirici kendi eksenlerinde köşegendir; başka açıda döndürme matrisleriyle benzerlik dönüşümü. Çeyrek dalga (δ = π/2) 45°'de
doğrusal ışığı dairesele, yarım dalga (δ = π) doğrultuyu 2θ döndürür. Jones ve Mueller aynı fiziği iki dilde verir; Poincaré küresinde
geciktirici bir dönmedir.
### Sayısal yöntem ve hata
2×2 karmaşık matris çarpımı (NumPy); Jones ve Mueller sonuçlarının aynı olduğu testte sınanır. Hata yok.
### Geçerlilik sınırı
Tam tutarlı (koherent) ve tek dalga boylu ışık; geniş bantta δ dalga boyuyla değişir. Kısmen kutuplanmış ışık için Mueller gerekir.
### Kaynaklar
R. C. Jones, J. Opt. Soc. Am. 31, 488 (1941); E. Collett, Field Guide to Polarization (SPIE, 2005); M. Born, E. Wolf, Principles of
Optics, 7. bs. (Cambridge, 1999) bölüm 1.

## Pockels hücresi
### Model ve varsayımlar
Doğrusal elektro-optik etki. KDP ve KD*P'de boyuna hücre (alan ve ışık z boyunca); LiNbO₃'te enine hücre (alan z boyunca, ışık ona dik),
oran = boy / elektrot aralığı.
### Denklemler
    boyuna: V_π = λ / (2 n_o³ r₆₃)
    enine (LiNbO₃): V_π = λ / ((L/d)(n_e³ r₃₃ − n_o³ r₁₃));  faz kipleyici V_π = λ / ((L/d) n_e³ r₃₃)
    çapraz kutuplayıcılar arasında geçiş T = sin²(πV/(2V_π))
    ⚠ sınır: kenetlenmemiş (düşük frekans) r; ısıl ve piezo etkiler yok
### Türetme
Alan, indis elipsoidini Δ(1/n²) = r E ile bozar; küçük değişimde Δn = −½n³rE. İki eksen arasındaki gecikme π olduğunda yoğunluk
kipleyicisi tamamen açılır. Boyuna hücrede gecikme gerilime bağlıdır, boydan bağımsızdır.
### Sayısal yöntem ve hata
Kapalı formüller; indisler ölçülmüş Sellmeier denklemlerinden (KDP Zernike 1964, KD*P Kirby–DeShazer 1987, LiNbO₃ Zelmon 1997),
r katsayıları malzeme tablosundan. Ölçülen r₆₃ ve ticari KD*P hücresinin 6,6 kV'u ile sınanır.
### Geçerlilik sınırı
Düşük frekans r değerleri; yüksek frekansta (kenetli kristal) r farklıdır. Isıl ve piezo etkiler yok.
### Kaynaklar
A. Yariv, P. Yeh, Optical Waves in Crystals (Wiley, 1984) bölüm 7; F. Zernike, J. Opt. Soc. Am. 54, 1215 (1964).

## Kerr hücresi
### Model ve varsayımlar
İkinci dereceden elektro-optik etki (sıvı, örneğin nitrobenzen, K = 2,4×10⁻¹² m/V², tipik değer). Boy l, elektrot aralığı d.
### Denklemler
    gecikme δ = 2π K l E²,  E = V/d
    yarım dalga gerilimi V_π = d / √(2Kl)
    ⚠ sınır: K tipik değerdir, sıcaklık ve saflıkla değişir
### Türetme
Yalıtkan sıvıda alan molekülleri hizalar; Δn = λKE² (Kerr yasası), alanın karesiyle. δ = 2πΔn l/λ.
### Sayısal yöntem ve hata
Kapalı formül. K tipik değerdir; kendi değerinizi yazın.
### Geçerlilik sınırı
K sıcaklığa ve saflığa çok bağlıdır; çok yüksek alanda boşalma olur.
### Kaynaklar
J. Kerr, Phil. Mag. 50, 337 (1875); B. E. A. Saleh, M. C. Teich (2019) bölüm 21.

## Faraday (TGG)
### Model ve varsayımlar
B alanı ışık boyunca, terbiyum galyum granat (TGG) çubuğu, boy L.
### Denklemler
    dönme açısı θ = V(λ) B L
    V(λ) = −134 (a − x₀)/(λ² − x₀) rad/(T·m),  a = 0,6328²,  x₀ = (134a − 40b)/94,  b = 1,064²  (λ µm)
    ⚠ sınır: tek rezonanslı V(λ), oda sıcaklığı, 0,5–1,1 µm
### Türetme
Manyetik alan sol ve sağ dairesel kutuplanmanın indislerini ayırır; doğrusal ışık iki dairesel bileşenin toplamı olduğundan doğrultusu
döner. Dönme yönü ışığın gidiş yönüne değil alana bağlıdır: yalıtıcı (izolatör) bunu kullanır. V(λ), 632,8 nm'de −134 ve 1064 nm'de
−40 değerlerinden geçen tek rezonanslı eğri.
### Sayısal yöntem ve hata
Kapalı formül; 0,5–1,1 µm dışı reddedilir.
### Geçerlilik sınırı
Oda sıcaklığı; V sıcaklıkla ~1/T değişir. Isıl mercek ve depolarizasyon yüksek güçte önemlidir.
### Kaynaklar
E. G. Villora ve ark., Appl. Phys. Lett. 99, 011111 (2011); M. Faraday, Phil. Trans. R. Soc. 136, 1 (1846).

## MZ kipleyici
### Model ve varsayımlar
Mach–Zehnder girişimölçer kipleyici: iki kol, itme-çekme ya da tek kol sürüş, güç bölme oranı s, kayma (bias).
### Denklemler
    çıkış alanı t = s e^{ia} + (1 − s) e^{ib};  itme-çekme a = −b = φ/2, tek kol a = φ, b = 0;  φ = πV/V_π + bias
    güç |t|²;  s = 0,5'te tam sönüm;  sinüs faz kiplemesinde yan bantlar J_n(m)²
    ⚠ sınır: kayıpsız ideal bölücüler; sürüş bant genişliği ve kayma kayması yok
### Türetme
İki kolun alanları çıkışta toplanır; faz farkı φ olduğunda güç cos²(φ/2). Tek kol sürüşte ortak faz da değişir (cıvıltı, chirp). Faz
kiplemesi e^{im sin ωt} = Σ J_n(m)e^{inωt} açılımıyla yan bantlar verir.
### Sayısal yöntem ve hata
Kapalı formüller; Bessel işlevleri SciPy ile.
### Geçerlilik sınırı
Kayıpsız ve ideal bölücüler; gerçek kipleyicide sönüm oranı, sürüş bant genişliği ve kayma kayması sınırlıdır.
### Kaynaklar
E. L. Wooten ve ark., IEEE J. Sel. Top. Quantum Electron. 6, 69 (2000); A. Yariv, P. Yeh, Photonics, 6. bs. (Oxford, 2007) bölüm 9.

## Yüzeyde yansıma
### Model ve varsayımlar
İki ortam arasında düz yüzey; n₂ karmaşık olabilir (soğuran ya da metal). s ve p kutuplanma.
### Denklemler
    r_s = (n₁cosθ₁ − n₂cosθ₂)/(n₁cosθ₁ + n₂cosθ₂),  r_p = (n₂cosθ₁ − n₁cosθ₂)/(n₂cosθ₁ + n₁cosθ₂)
    t_s = 2n₁cosθ₁/(n₁cosθ₁ + n₂cosθ₂),  t_p = 2n₁cosθ₁/(n₂cosθ₁ + n₁cosθ₂);  n₁ sinθ₁ = n₂ sinθ₂
    R = |r|²,  T_s = Re(n₂cosθ₂)/(n₁cosθ₁)|t_s|²;  Brewster tan θ_B = n₂/n₁;  tam yansıma sinθ₁ > n₂/n₁
    ⚠ sınır: düz, pürüzsüz, sonsuz yüzey ve düzlem dalga
### Türetme
Yüzeyde E ve H'nin teğet bileşenlerinin sürekliliği. p kutuplanmada yansıyan dalga, kırılan dalgada dipollerin yansıma yönüne
ışımamasıyla Brewster açısında sıfırlanır.
### Sayısal yöntem ve hata
Kapalı formüller, karmaşık kök dalı Im(n₂cosθ₂) ≥ 0 seçilerek (sönen dalga). R + T = 1 kayıpsız durumda makine duyarlığında.
### Geçerlilik sınırı
Düz, pürüzsüz, sonsuz yüzey ve düzlem dalga; çok ince metalde ince film sekmesine bakın.
### Kaynaklar
M. Born, E. Wolf (1999) §1.5; E. Hecht, Optics, 5. bs. (Pearson, 2017) bölüm 4.
""", """# Polarisation
Jones and Mueller calculus, Stokes vectors, Fresnel reflection; electro-optic and magneto-optic devices. Sign: (1, i)/√2 is left circular
(anticlockwise for an observer facing the source), S₃ = +1.

## Wave plate
### Model and assumptions
An ideal retarder that gives a phase difference δ between its fast and slow axes over its thickness, turned by an angle θ; no absorption.
### Equations
    J(δ, θ) = R(θ) diag(1, e^{iδ}) R(−θ);  δ = 2π(n_e − n_o)d/λ
    Stokes: S₀ = |E_x|² + |E_y|², S₁ = |E_x|² − |E_y|², S₂ = 2 Re(E_x*E_y), S₃ = 2 Im(E_x*E_y)
    Mueller M_ab = ½ tr(σ_a J σ_b J†);  after a polariser, Malus: I = I₀ cos²θ
    ⚠ limit: one wavelength, fully coherent light; δ changes with wavelength
### Derivation
A retarder is diagonal in its own axes; at another angle it follows by a similarity transformation with rotation matrices. A quarter-wave
plate (δ = π/2) at 45° turns linear light circular, a half-wave plate (δ = π) turns the direction by 2θ. Jones and Mueller tell the same
physics in two languages; on the Poincaré sphere a retarder is a rotation.
### Numerical method and error
Products of 2×2 complex matrices (NumPy); the test checks that Jones and Mueller give the same result. No error.
### Limits of validity
Fully coherent light of one wavelength; over a wide band δ changes with wavelength. Partly polarised light needs Mueller.
### Sources
R. C. Jones, J. Opt. Soc. Am. 31, 488 (1941); E. Collett, Field Guide to Polarization (SPIE, 2005); M. Born, E. Wolf, Principles of
Optics, 7th ed. (Cambridge, 1999) ch. 1.

## Pockels cell
### Model and assumptions
The linear electro-optic effect. KDP and KD*P as longitudinal cells (field and light along z); LiNbO₃ as a transverse cell (field along z,
light across it), with the ratio length / electrode gap.
### Equations
    longitudinal: V_π = λ / (2 n_o³ r₆₃)
    transverse (LiNbO₃): V_π = λ / ((L/d)(n_e³ r₃₃ − n_o³ r₁₃));  phase modulator V_π = λ / ((L/d) n_e³ r₃₃)
    transmission between crossed polarisers T = sin²(πV/(2V_π))
    ⚠ limit: unclamped (low-frequency) r; no thermal or piezoelectric effects
### Derivation
The field distorts the index ellipsoid, Δ(1/n²) = r E; for a small change Δn = −½n³rE. When the retardation between the two axes reaches π
the intensity modulator is fully open. In a longitudinal cell the retardation depends on the voltage, not on the length.
### Numerical method and error
Closed formulas; indices from measured Sellmeier equations (KDP Zernike 1964, KD*P Kirby–DeShazer 1987, LiNbO₃ Zelmon 1997), r from the
material table. Checked against the measured r₆₃ and the 6.6 kV of a commercial KD*P cell.
### Limits of validity
Low-frequency (unclamped) r values; at high frequency (clamped crystal) r differs. No thermal or piezoelectric effects.
### Sources
A. Yariv, P. Yeh, Optical Waves in Crystals (Wiley, 1984) ch. 7; F. Zernike, J. Opt. Soc. Am. 54, 1215 (1964).

## Kerr cell
### Model and assumptions
The quadratic electro-optic effect (a liquid such as nitrobenzene, K = 2.4×10⁻¹² m/V², a typical value). Length l, electrode gap d.
### Equations
    retardation δ = 2π K l E²,  E = V/d
    half-wave voltage V_π = d / √(2Kl)
    ⚠ limit: K is a typical value; it changes with temperature and purity
### Derivation
In an insulating liquid the field lines up the molecules; Δn = λKE² (Kerr's law), with the square of the field. δ = 2πΔn l/λ.
### Numerical method and error
Closed formula. K is a typical value; enter your own.
### Limits of validity
K depends strongly on temperature and purity; at very high fields the liquid breaks down.
### Sources
J. Kerr, Phil. Mag. 50, 337 (1875); B. E. A. Saleh, M. C. Teich (2019) ch. 21.

## Faraday (TGG)
### Model and assumptions
A field B along the light, a rod of terbium gallium garnet (TGG) of length L.
### Equations
    rotation θ = V(λ) B L
    V(λ) = −134 (a − x₀)/(λ² − x₀) rad/(T·m),  a = 0.6328²,  x₀ = (134a − 40b)/94,  b = 1.064²  (λ in µm)
    ⚠ limit: one-resonance V(λ), room temperature, 0.5–1.1 µm
### Derivation
The field separates the indices of left and right circular polarisation; linear light is the sum of the two circular parts, so its
direction turns. The sense of rotation follows the field, not the direction of the light: an isolator uses this. V(λ) is the one-resonance
curve through −134 at 632.8 nm and −40 at 1064 nm.
### Numerical method and error
Closed formula; wavelengths outside 0.5–1.1 µm are refused.
### Limits of validity
Room temperature; V changes roughly as 1/T. Thermal lensing and depolarisation matter at high power.
### Sources
E. G. Villora et al., Appl. Phys. Lett. 99, 011111 (2011); M. Faraday, Phil. Trans. R. Soc. 136, 1 (1846).

## MZ modulator
### Model and assumptions
A Mach–Zehnder interferometer modulator: two arms, push-pull or single-arm drive, power splitting ratio s, a bias.
### Equations
    output field t = s e^{ia} + (1 − s) e^{ib};  push-pull a = −b = φ/2, single arm a = φ, b = 0;  φ = πV/V_π + bias
    power |t|²;  full extinction at s = 0.5;  sidebands of sinusoidal phase modulation J_n(m)²
    ⚠ limit: lossless ideal splitters; no drive bandwidth or bias drift
### Derivation
The fields of the two arms add at the output; for a phase difference φ the power goes as cos²(φ/2). Single-arm drive also changes the
common phase (chirp). Phase modulation gives sidebands through e^{im sin ωt} = Σ J_n(m)e^{inωt}.
### Numerical method and error
Closed formulas; Bessel functions from SciPy.
### Limits of validity
Lossless, ideal splitters; a real modulator has a finite extinction ratio, drive bandwidth and bias drift.
### Sources
E. L. Wooten et al., IEEE J. Sel. Top. Quantum Electron. 6, 69 (2000); A. Yariv, P. Yeh, Photonics, 6th ed. (Oxford, 2007) ch. 9.

## Reflection
### Model and assumptions
A flat surface between two media; n₂ may be complex (absorbing or metal). s and p polarisation.
### Equations
    r_s = (n₁cosθ₁ − n₂cosθ₂)/(n₁cosθ₁ + n₂cosθ₂),  r_p = (n₂cosθ₁ − n₁cosθ₂)/(n₂cosθ₁ + n₁cosθ₂)
    t_s = 2n₁cosθ₁/(n₁cosθ₁ + n₂cosθ₂),  t_p = 2n₁cosθ₁/(n₂cosθ₁ + n₁cosθ₂);  n₁ sinθ₁ = n₂ sinθ₂
    R = |r|²,  T_s = Re(n₂cosθ₂)/(n₁cosθ₁)|t_s|²;  Brewster tan θ_B = n₂/n₁;  total reflection for sinθ₁ > n₂/n₁
    ⚠ limit: a flat, smooth, infinite surface and a plane wave
### Derivation
The tangential components of E and H are continuous at the surface. For p polarisation the reflected wave vanishes at Brewster's angle,
because the dipoles of the refracted wave do not radiate in the direction of reflection.
### Numerical method and error
Closed formulas, with the complex root branch Im(n₂cosθ₂) ≥ 0 (an evanescent wave). R + T = 1 to machine precision without losses.
### Limits of validity
A flat, smooth, infinite surface and a plane wave; for a very thin metal see the Thin film tab.
### Sources
M. Born, E. Wolf (1999) §1.5; E. Hecht, Optics, 5th ed. (Pearson, 2017) ch. 4.
"""),
    "waves": ("""# Kırınım ve girişim
Düzlem dalganın bir açıklıktan kırınımı (skaler kuram) ve iki ya da çok demetli girişim. Birimler SI.

## Dairesel delik
### Model ve varsayımlar
Düzlem dalga, çapı D olan dairesel açıklık; skaler alan, açıklık dalga boyundan çok büyük. Ekran z uzaklığında ya da f odaklı merceğin
odak düzleminde.
### Denklemler
    açısal izge: U(x, y, z) = F⁻¹{F{U₀} e^{2πiz√(1/λ² − f_x² − f_y²)}}
    Fresnel (tek dönüşüm): U = (e^{iπ(x²+y²)/λz}/(iλz)) F{U₀ e^{iπ(x'²+y'²)/λz}}
    Fresnel sayısı N_F = (D/2)²/(λz);  uzak alan (Airy): I = I₀[2J₁(v)/v]²,  v = πD x/(λz);  ilk karanlık halka 1,2197 λz/D
    ⚠ sınır: skaler kırınım, açıklık ≫ λ; kutuplanma ve 3B Maxwell yok
### Türetme
Helmholtz denkleminin düzlem dalga açılımı açısal izge yöntemini verir; paraksiyel yaklaşımda Fresnel tümlevi, N_F ≪ 1'de Fraunhofer
(uzak alan) açıklığın Fourier dönüşümüdür. Dairesel açıklığın dönüşümü J₁ içerir.
### Sayısal yöntem ve hata
512×512 ızgarada FFT. z ≤ L²/(Nλ) (L pencere, N nokta) iken açısal izge, ötesinde ikinci dereceden fazlı tek dönüşüm: her yöntem öbür
yanda yanlış saçaklar verirdi. Kenar pikselleri kısmen aydınlatılır (açıklık boyu kaba ızgarada da doğru kalır). Eksen üzerinde kapalı
formül ve Airy formülüyle karşılaştırılır; toplam güç korunur.
### Geçerlilik sınırı
Skaler kırınım: dalga boyu düzeyinde açıklıklarda ve kutuplanma etkilerinde vektör çözüm gerekir (3B Maxwell yok). Pencere sınırlıdır.
### Kaynaklar
J. W. Goodman, Introduction to Fourier Optics, 4. bs. (W. H. Freeman, 2017) bölüm 3–4; M. Born, E. Wolf (1999) bölüm 8.

## Tek yarık
### Model ve varsayımlar
Genişliği a olan uzun yarık (yüksekliği pencerenin 0,6'sı); yöntem dairesel delikteki gibi.
### Denklemler
    uzak alan I = I₀ sinc²(a x/(λz)),  sinc u = sin(πu)/(πu);  karanlıklar x = mλz/a
    ⚠ sınır: uzak alan formülü yalnız N_F ≪ 1'de; skaler, a ≫ λ
### Türetme
Bir boyutlu dikdörtgen açıklığın Fourier dönüşümü sinc işlevidir.
### Sayısal yöntem ve hata
Dairesel delikteki FFT yöntemleri; sinc² formülüyle karşılaştırma.
### Geçerlilik sınırı
Skaler, a ≫ λ; yakın alanda (N_F büyük) Fresnel saçakları uzak alan formülüne uymaz.
### Kaynaklar
J. W. Goodman (2017) §4.4; E. Hecht (2017) bölüm 10.

## Çift yarık
### Model ve varsayımlar
Merkezleri d uzaklıkta iki eşit yarık (genişlik a).
### Denklemler
    I = I₀ sinc²(a x/(λz)) cos²(π d x/(λz));  saçak aralığı λz/d
    ⚠ sınır: tam tutarlı tek renk ışık; skaler
### Türetme
İki kaydırılmış yarığın dönüşümü, tek yarık dönüşümünün e^{±iπdx/λz} çarpanlarıyla toplamıdır: zarf sinc², saçaklar cos².
### Sayısal yöntem ve hata
FFT; kapalı formülle karşılaştırma.
### Geçerlilik sınırı
Tam tutarlı tek renk ışık; gerçek kaynağın uzaysal ve zamansal tutarlılığı saçak karşıtlığını düşürür.
### Kaynaklar
T. Young, Phil. Trans. R. Soc. 94, 1 (1804); E. Hecht (2017) bölüm 9.

## Kırınım ağı
### Model ve varsayımlar
Aralığı d olan N eşit yarık.
### Denklemler
    I = I₀ sinc²(a x/(λz)) [sin(Nπdx/λz)/(N sin(πdx/λz))]²
    ağ denklemi d sinθ = mλ;  çözme gücü λ/Δλ = mN;  Talbot uzaklığı 2d²/λ
    ⚠ sınır: ince genlik ağı, skaler; parlatılmış ve hacim ağları değil
### Türetme
N özdeş yarığın fazlarının geometrik toplamı. Ana tepeler fazlar 2π'nin katı olduğunda; tepe genişliği 1/N ile daralır.
### Sayısal yöntem ve hata
FFT; ağ formülüyle karşılaştırma. Talbot uzaklığında yakın alan açıklığın kendi resmini yineler.
### Geçerlilik sınırı
Skaler, ince genlik ağı; parlatılmış (blaze) ve hacim ağları başka verim verir.
### Kaynaklar
E. G. Loewen, E. Popov, Diffraction Gratings and Applications (Dekker, 1997); H. F. Talbot, Phil. Mag. 9, 401 (1836).

## Kare delik
### Model ve varsayımlar
Kenarı a olan kare açıklık.
### Denklemler
    I = I₀ sinc²(a x/(λz)) sinc²(a y/(λz))
    ⚠ sınır: skaler, a ≫ λ
### Türetme
İki boyutlu dikdörtgenin dönüşümü iki sinc'in çarpımıdır; eksenler boyunca karanlıklar mλz/a.
### Sayısal yöntem ve hata
FFT; formülle karşılaştırma.
### Geçerlilik sınırı
Skaler, a ≫ λ.
### Kaynaklar
J. W. Goodman (2017) §4.4.

## Gauss demeti
### Model ve varsayımlar
1/e² yarıçapı w olan Gauss genlikli açıklık (kesik kenar yok).
### Denklemler
    uzak alan I = I₀ exp(−2(πw x/(λz))²);  ıraksama açısı θ = λ/(πw)
    ⚠ sınır: paraksiyel, w ≫ λ
### Türetme
Gauss işlevinin Fourier dönüşümü yine Gauss'tur: Gauss demeti kırınımda biçimini korur, yalnız genişler (Işın sekmesindeki ABCD
sonucuyla aynı).
### Sayısal yöntem ve hata
FFT; kapalı formülle karşılaştırma.
### Geçerlilik sınırı
Paraksiyel; w ~ λ'da vektör etkiler.
### Kaynaklar
A. E. Siegman (1986) bölüm 17.

## Michelson
### Model ve varsayımlar
İki kollu girişimölçer; yol farkı Δ, bölücü oranı s, kaynağın Gauss çizgi genişliği (tutarlılık uzunluğu l_c).
### Denklemler
    parlak çıkış I = 2s(1 − s)[1 + V cos(2πΔ/λ)],  V = e^{−(Δ/l_c)²};  karanlık çıkış 1 − I
    l_c = (2√ln2/π) λ²/Δλ  (Δλ yarı yükseklikte tam genişlik)
    eşit eğim halkaları cos²(2π(g + Δ)cosθ/λ)
    ⚠ sınır: ideal bölücü ve aynalar; Gauss çizgi biçimi
### Türetme
İki alanın toplamının yoğunluğunda çapraz terim faz farkıyla salınır. Gauss çizgisinin tutarlılık işlevi Gauss'tur (Wiener–Khinchin);
karşıtlık yol farkıyla söner. Enerji korunumu iki çıkışın toplamını 1 yapar.
### Sayısal yöntem ve hata
Kapalı formüller.
### Geçerlilik sınırı
İdeal bölücü ve aynalar; gerçek düzende eğiklik ve dalga cephesi bozuklukları karşıtlığı düşürür.
### Kaynaklar
A. A. Michelson, E. W. Morley, Am. J. Sci. 34, 333 (1887); M. Born, E. Wolf (1999) bölüm 7, 10.

## Fabry–Pérot
### Model ve varsayımlar
Yansıtıcılığı R olan iki eş ayna, aralık d, aradaki indis n, ayna başına kayıp A.
### Denklemler
    T = T_max / [1 + F sin²(2πνnd cosθ/c)],  F = 4R/(1 − R)²  (inceliğin kendisi değil)
    T_max = ((1 − R − A)/(1 − R))²;  incelik ℱ = π√R/(1 − R);  FSR = c/(2nd cosθ);  foton ömrü τ = nd/(c(−ln R))
    ⚠ sınır: düz, paralel, sonsuz aynalar ve düzlem dalga
### Türetme
Aynalar arasında çok kez yansıyan dalgaların geometrik toplamı Airy işlevini verir. Tepeler gidiş dönüş fazı 2π'nin katı olunca; genişlik
1/ℱ kadar FSR.
### Sayısal yöntem ve hata
Kapalı formüller.
### Geçerlilik sınırı
Düz, paralel, sonsuz aynalar ve düzlem dalga; gerçekte ayna düzlüğü ve demet ıraksaması inceliği sınırlar.
### Kaynaklar
C. Fabry, A. Pérot, Ann. Chim. Phys. 16, 115 (1899); G. Hernandez, Fabry–Perot Interferometers (Cambridge, 1986).
""", """# Diffraction
Diffraction of a plane wave by an aperture (scalar theory) and interference of two or many beams. SI units.

## Round hole
### Model and assumptions
A plane wave, a circular aperture of diameter D; a scalar field, the aperture much larger than the wavelength. The screen at a distance z or
in the focal plane of a lens of focal length f.
### Equations
    angular spectrum: U(x, y, z) = F⁻¹{F{U₀} e^{2πiz√(1/λ² − f_x² − f_y²)}}
    Fresnel (one transform): U = (e^{iπ(x²+y²)/λz}/(iλz)) F{U₀ e^{iπ(x'²+y'²)/λz}}
    Fresnel number N_F = (D/2)²/(λz);  far field (Airy): I = I₀[2J₁(v)/v]²,  v = πD x/(λz);  first dark ring at 1.2197 λz/D
    ⚠ limit: scalar diffraction, aperture ≫ λ; no polarisation, no 3D Maxwell
### Derivation
The plane-wave expansion of the Helmholtz equation gives the angular spectrum method; in the paraxial approximation the Fresnel integral,
and for N_F ≪ 1 Fraunhofer's far field, the Fourier transform of the aperture. The transform of a circle contains J₁.
### Numerical method and error
FFT on a 512×512 grid. The angular spectrum for z ≤ L²/(Nλ) (L the window, N the points), beyond that the single transform with a
quadratic phase: each method would give false fringes on the other side. Edge pixels are lit in part (the aperture size stays right on a
coarse grid too). Compared with the closed formula on the axis and with Airy's formula; the total power is kept.
### Limits of validity
Scalar diffraction: apertures of the order of the wavelength and polarisation effects need a vector solution (no 3D Maxwell). The window is
finite.
### Sources
J. W. Goodman, Introduction to Fourier Optics, 4th ed. (W. H. Freeman, 2017) ch. 3–4; M. Born, E. Wolf (1999) ch. 8.

## Single slit
### Model and assumptions
A long slit of width a (0.6 of the window high); the method as for the round hole.
### Equations
    far field I = I₀ sinc²(a x/(λz)),  sinc u = sin(πu)/(πu);  dark fringes at x = mλz/a
    ⚠ limit: the far-field formula holds for N_F ≪ 1 only; scalar, a ≫ λ
### Derivation
The Fourier transform of a one-dimensional rectangle is the sinc function.
### Numerical method and error
The FFT methods of the round hole; compared with the sinc² formula.
### Limits of validity
Scalar, a ≫ λ; in the near field (large N_F) the Fresnel fringes do not follow the far-field formula.
### Sources
J. W. Goodman (2017) §4.4; E. Hecht (2017) ch. 10.

## Double slit
### Model and assumptions
Two equal slits (width a) with centres a distance d apart.
### Equations
    I = I₀ sinc²(a x/(λz)) cos²(π d x/(λz));  fringe spacing λz/d
    ⚠ limit: fully coherent light of one colour; scalar
### Derivation
The transform of two shifted slits is the transform of one slit times the factors e^{±iπdx/λz}, added: the envelope is sinc², the fringes
cos².
### Numerical method and error
FFT; compared with the closed formula.
### Limits of validity
Fully coherent light of one colour; the spatial and temporal coherence of a real source lower the fringe contrast.
### Sources
T. Young, Phil. Trans. R. Soc. 94, 1 (1804); E. Hecht (2017) ch. 9.

## Grating
### Model and assumptions
N equal slits with spacing d.
### Equations
    I = I₀ sinc²(a x/(λz)) [sin(Nπdx/λz)/(N sin(πdx/λz))]²
    grating equation d sinθ = mλ;  resolving power λ/Δλ = mN;  Talbot distance 2d²/λ
    ⚠ limit: a thin amplitude grating, scalar; not blazed or volume gratings
### Derivation
The geometric sum of the phases of N identical slits. The main peaks come where the phases are multiples of 2π; their width narrows as 1/N.
### Numerical method and error
FFT; compared with the grating formula. At the Talbot distance the near field repeats the image of the aperture.
### Limits of validity
Scalar, a thin amplitude grating; blazed and volume gratings give other efficiencies.
### Sources
E. G. Loewen, E. Popov, Diffraction Gratings and Applications (Dekker, 1997); H. F. Talbot, Phil. Mag. 9, 401 (1836).

## Square hole
### Model and assumptions
A square aperture of side a.
### Equations
    I = I₀ sinc²(a x/(λz)) sinc²(a y/(λz))
    ⚠ limit: scalar, a ≫ λ
### Derivation
The transform of a two-dimensional rectangle is the product of two sincs; along the axes the dark fringes are at mλz/a.
### Numerical method and error
FFT; compared with the formula.
### Limits of validity
Scalar, a ≫ λ.
### Sources
J. W. Goodman (2017) §4.4.

## Gaussian beam
### Model and assumptions
An aperture with Gaussian amplitude of 1/e² radius w (no hard edge).
### Equations
    far field I = I₀ exp(−2(πw x/(λz))²);  divergence θ = λ/(πw)
    ⚠ limit: paraxial, w ≫ λ
### Derivation
The Fourier transform of a Gaussian is a Gaussian: a Gaussian beam keeps its shape in diffraction and only widens (the same result as the
ABCD calculation of the Beam tab).
### Numerical method and error
FFT; compared with the closed formula.
### Limits of validity
Paraxial; vector effects for w ~ λ.
### Sources
A. E. Siegman (1986) ch. 17.

## Michelson
### Model and assumptions
A two-arm interferometer; path difference Δ, splitting ratio s, a Gaussian line width of the source (coherence length l_c).
### Equations
    bright output I = 2s(1 − s)[1 + V cos(2πΔ/λ)],  V = e^{−(Δ/l_c)²};  dark output 1 − I
    l_c = (2√ln2/π) λ²/Δλ  (Δλ the full width at half maximum)
    rings of equal inclination cos²(2π(g + Δ)cosθ/λ)
    ⚠ limit: an ideal splitter and mirrors; a Gaussian line shape
### Derivation
In the intensity of the sum of two fields the cross term oscillates with the phase difference. The coherence function of a Gaussian line is
Gaussian (Wiener–Khinchin); the contrast fades with the path difference. Energy conservation makes the two outputs add up to 1.
### Numerical method and error
Closed formulas.
### Limits of validity
An ideal splitter and mirrors; in a real set-up tilt and wavefront errors lower the contrast.
### Sources
A. A. Michelson, E. W. Morley, Am. J. Sci. 34, 333 (1887); M. Born, E. Wolf (1999) ch. 7, 10.

## Fabry–Pérot
### Model and assumptions
Two equal mirrors of reflectance R, spacing d, index n between them, loss A per mirror.
### Equations
    T = T_max / [1 + F sin²(2πνnd cosθ/c)],  F = 4R/(1 − R)²  (not the finesse itself)
    T_max = ((1 − R − A)/(1 − R))²;  finesse ℱ = π√R/(1 − R);  FSR = c/(2nd cosθ);  photon lifetime τ = nd/(c(−ln R))
    ⚠ limit: flat, parallel, infinite mirrors and a plane wave
### Derivation
The geometric sum of the waves reflected many times between the mirrors gives the Airy function. Peaks come when the round-trip phase is a
multiple of 2π; their width is FSR/ℱ.
### Numerical method and error
Closed formulas.
### Limits of validity
Flat, parallel, infinite mirrors and a plane wave; in practice mirror flatness and beam divergence limit the finesse.
### Sources
C. Fabry, A. Pérot, Ann. Chim. Phys. 16, 115 (1899); G. Hernandez, Fabry–Perot Interferometers (Cambridge, 1986).
"""),
    "film": ("""# İnce film
Katmanlı filmlerde yansıma, geçiş ve soğurma; her açı, s ve p, soğuran ve metal katmanlar. İndisler ölçülmüş Sellmeier ya da tablo
verisinden; ölçüm aralığı dışı reddedilir.

## Yansıma önleyici
### Model ve varsayımlar
Alttaş üzerinde tek katman (çeyrek dalga kalınlığında MgF₂ gibi); düzlem dalga, düz yüzeyler, tutarlı ışık.
### Denklemler
    yüzey katsayıları r_ij = (a_i − a_j)/(a_i + a_j),  a = n cosθ (s),  cosθ/n (p)
    katmanın fazı φ = 2π n d cosθ/λ;  yukarıdan görünen yansıma Γ_i = (r_i + Γ_{i+1}e^{2iφ}) / (1 + r_iΓ_{i+1}e^{2iφ})
    çeyrek dalga, sıfır yansıma koşulu: n_film = √(n₀ n_alttaş);  R + T + A = 1
    ⚠ sınır: tutarlı ışık; kalın alttaşın arka yüzeyi ve pürüz yok
### Türetme
Her arayüzde Fresnel katsayıları; katmanın içinde ileri ve geri dalgalar fazla ilerler. Alttaştan yukarı özyineleme (Airy toplamı)
toplam yansımayı verir; karakteristik matris yöntemiyle aynıdır. Çeyrek dalgada iki yüzeyin yansımaları zıt fazda toplanır.
### Sayısal yöntem ve hata
Özyineleme alttaştan yukarı yalnız |e^{iφ}| ≤ 1 çarpanlarla yürür: kalın soğuran katmanlarda bile taşma yok. Her katmanın soğurması
akı farklarından. Elle yazılmış karakteristik matrisle ve tek yüzeyde Fresnel ile karşılaştırılır; R + T + A = 1 makine duyarlığında.
### Geçerlilik sınırı
Tutarlı ışık: alttaş kalınsa (mm) arka yüzeyin tutarsız yansıması ayrıca eklenmelidir. Pürüz ve arayüz karışması yok.
### Kaynaklar
H. A. Macleod, Thin-Film Optical Filters, 5. bs. (CRC, 2018) bölüm 2–4; M. Born, E. Wolf (1999) §1.6.

## Üç katlı AR
### Model ve varsayımlar
Çeyrek–yarım–çeyrek dalga (QHQ) türü üç katmanlı geniş bant yansıma önleyici; yöntem tek katmandaki gibi.
### Denklemler
    aynı özyineleme;  orta yarım dalga katmanı tasarım dalga boyunda "yok" gibidir, kenarlarda bandı genişletir
    ⚠ sınır: tutarlı ışık; katman kalınlıkları tam
### Türetme
Yarım dalga katmanı tasarım dalga boyunda birim matristir; ondan uzakta fazı iki çeyrek dalganın sapmasını dengeler.
### Sayısal yöntem ve hata
Tek katmandaki gibi.
### Geçerlilik sınırı
Tek katmandaki gibi; gerçek kaplamada kalınlık hataları bandı daraltır.
### Kaynaklar
H. A. Macleod (2018) bölüm 4.

## Çok katlı ayna
### Model ve varsayımlar
Yüksek ve düşük indisli çeyrek dalga çiftleri (Bragg aynası, örneğin (TiO₂ SiO₂)ⁿ).
### Denklemler
    (HL)ᴺ yığını: Y = n_s (n_H/n_L)^{2N},  tepe yansıması R = ((n₀ − Y)/(n₀ + Y))²
    yasak bant genişliği Δλ/λ₀ ≈ (4/π) arcsin((n_H − n_L)/(n_H + n_L))
    ⚠ sınır: kayıpsız katmanlarda R → 1; gerçek aynada ppm düzeyinde soğurma ve saçılma vardır
### Türetme
Her çiftin yansımaları tasarım dalga boyunda aynı fazda toplanır; sonsuz yığında Bloch dalgasının sönümlü olduğu aralık yasak banttır
(fotonik kristalin bir boyutlu örneği).
### Sayısal yöntem ve hata
Özyineleme; kapalı formülle karşılaştırma.
### Geçerlilik sınırı
Kayıpsız katmanlar varsayılırsa R → 1; gerçek aynada soğurma ve saçılma ppm düzeyinde sınır koyar.
### Kaynaklar
H. A. Macleod (2018) bölüm 6; P. Yeh, Optical Waves in Layered Media (Wiley, 1988).

## Dar bant süzgeci
### Model ve varsayımlar
İki Bragg aynası arasında yarım dalga boşluk (tek kovuklu Fabry–Pérot süzgeci).
### Denklemler
    geçiş tepesi boşluğun yarım dalga koşulunda; genişlik aynaların yansımasıyla daralır (Fabry–Pérot inceliği)
    ⚠ sınır: düzlem dalga: demet ıraksaması yok
### Türetme
Aynalar arasında tutarlı çok yansıma; tasarım dalga boyunda iki ayna birbirini sıfırlar ve T → 1 (kayıpsız, simetrik).
### Sayısal yöntem ve hata
Özyineleme.
### Geçerlilik sınırı
Eğik gelişte tepe kısa dalga boyuna kayar; açı ve s/p farkı hesapta vardır, demet ıraksaması yoktur.
### Kaynaklar
H. A. Macleod (2018) bölüm 8.

## Altın film
### Model ve varsayımlar
Metal (altın) ince katman, karmaşık indis n + ik ölçülmüş tablodan.
### Denklemler
    aynı özyineleme, karmaşık n ile;  sönüm derinliği δ = λ/(4πk)
    soğurulan kesir A = 1 − R − T, katman katman
    ⚠ sınır: yığın (bulk) indis; birkaç nm'den ince filmde geçerli değil
### Türetme
Karmaşık indis, katmanın içinde dalganın üstel sönmesi demektir; çok ince metal yarı saydamdır.
### Sayısal yöntem ve hata
Özyineleme; taşmasız. İçerideki alan |E|² E ve H sürekliliğiyle katman katman.
### Geçerlilik sınırı
Çok ince (birkaç nm) metalde indis yığın değerden ayrılır ve film adacıklıdır.
### Kaynaklar
P. B. Johnson, R. W. Christy, Phys. Rev. B 6, 4370 (1972); H. A. Macleod (2018) bölüm 2.

## Kendi yığınım
### Model ve varsayımlar
Kullanıcının yazdığı yığın, örneğin "(TiO2 q; SiO2 q)x8; TiO2 q": q çeyrek, h yarım dalga ya da nm. Kendi n, k dosyası (dalga boyu ya da
enerji ile n, k ya da ε₁, ε₂) yüklenebilir.
### Denklemler
    aynı özyineleme;  ε = ε₁ + iε₂ → n + ik = √ε
    ⚠ sınır: n, k verisi yalnız ölçüm aralığında; tutarlı ışık
### Türetme
Tek katmandaki gibi.
### Sayısal yöntem ve hata
Tek katmandaki gibi; dosya verisi ölçüm aralığında ara değerlenir, dışarısı reddedilir.
### Geçerlilik sınırı
Verinin doğruluğu kullanıcınındır; kırılma indisi programın kendisinden (MLIP) çıkmaz.
### Kaynaklar
H. A. Macleod (2018).
""", """# Thin film
Reflection, transmission and absorption of layered films; any angle, s and p, absorbing and metal layers. Indices from measured Sellmeier
equations or tables; wavelengths outside the measured range are refused.

## Antireflection
### Model and assumptions
One layer on a substrate (MgF₂ a quarter wave thick, for example); a plane wave, flat surfaces, coherent light.
### Equations
    surface coefficients r_ij = (a_i − a_j)/(a_i + a_j),  a = n cosθ (s),  cosθ/n (p)
    phase of a layer φ = 2π n d cosθ/λ;  reflection seen from above Γ_i = (r_i + Γ_{i+1}e^{2iφ}) / (1 + r_iΓ_{i+1}e^{2iφ})
    quarter-wave condition for zero reflection: n_film = √(n₀ n_substrate);  R + T + A = 1
    ⚠ limit: coherent light; no back surface of a thick substrate, no roughness
### Derivation
Fresnel coefficients at each interface; inside a layer the forward and backward waves gain phase. The recursion upward from the substrate
(Airy sum) gives the total reflection; it is the same as the characteristic-matrix method. At a quarter wave the reflections of the two
surfaces add in opposite phase.
### Numerical method and error
The recursion runs upward from the substrate with factors |e^{iφ}| ≤ 1 only: no overflow even for thick absorbing layers. The absorption of
each layer from differences of the fluxes. Compared with a hand-written characteristic matrix and with Fresnel at one surface;
R + T + A = 1 to machine precision.
### Limits of validity
Coherent light: for a thick substrate (mm) the incoherent reflection of the back surface must be added separately. No roughness or
interface mixing.
### Sources
H. A. Macleod, Thin-Film Optical Filters, 5th ed. (CRC, 2018) ch. 2–4; M. Born, E. Wolf (1999) §1.6.

## Three-layer AR
### Model and assumptions
A broadband antireflection coating of three layers, quarter–half–quarter wave (QHQ); the method as for one layer.
### Equations
    the same recursion;  the middle half-wave layer is "absent" at the design wavelength and widens the band at its edges
    ⚠ limit: coherent light; layer thicknesses exact
### Derivation
A half-wave layer is the unit matrix at the design wavelength; away from it its phase makes up for the error of the two quarter waves.
### Numerical method and error
As for one layer.
### Limits of validity
As for one layer; in a real coating thickness errors narrow the band.
### Sources
H. A. Macleod (2018) ch. 4.

## Dielectric mirror
### Model and assumptions
Quarter-wave pairs of high and low index (a Bragg mirror, for example (TiO₂ SiO₂)ⁿ).
### Equations
    (HL)ᴺ stack: Y = n_s (n_H/n_L)^{2N},  peak reflection R = ((n₀ − Y)/(n₀ + Y))²
    width of the stop band Δλ/λ₀ ≈ (4/π) arcsin((n_H − n_L)/(n_H + n_L))
    ⚠ limit: with lossless layers R → 1; a real mirror has absorption and scattering at the ppm level
### Derivation
The reflections of all pairs add in phase at the design wavelength; for an infinite stack the stop band is where the Bloch wave is damped
(the one-dimensional photonic crystal).
### Numerical method and error
Recursion; compared with the closed formula.
### Limits of validity
With lossless layers R → 1; in a real mirror absorption and scattering set a limit at the ppm level.
### Sources
H. A. Macleod (2018) ch. 6; P. Yeh, Optical Waves in Layered Media (Wiley, 1988).

## Band-pass filter
### Model and assumptions
A half-wave spacer between two Bragg mirrors (a single-cavity Fabry–Pérot filter).
### Equations
    the transmission peak at the half-wave condition of the spacer; its width narrows with the reflectance of the mirrors (Fabry–Pérot finesse)
    ⚠ limit: a plane wave: no beam divergence
### Derivation
Coherent multiple reflections between the mirrors; at the design wavelength the two mirrors cancel each other and T → 1 (lossless,
symmetric).
### Numerical method and error
Recursion.
### Limits of validity
At oblique incidence the peak moves to shorter wavelength; the angle and the s/p difference are in the calculation, beam divergence is not.
### Sources
H. A. Macleod (2018) ch. 8.

## Gold film
### Model and assumptions
A thin metal (gold) layer, complex index n + ik from a measured table.
### Equations
    the same recursion, with complex n;  decay depth δ = λ/(4πk)
    absorbed fraction A = 1 − R − T, layer by layer
    ⚠ limit: the bulk index; not valid for films thinner than a few nm
### Derivation
A complex index means the wave decays exponentially inside the layer; a very thin metal is semi-transparent.
### Numerical method and error
Recursion, without overflow. The field |E|² inside, layer by layer from the continuity of E and H.
### Limits of validity
In a very thin metal (a few nm) the index departs from the bulk value and the film forms islands.
### Sources
P. B. Johnson, R. W. Christy, Phys. Rev. B 6, 4370 (1972); H. A. Macleod (2018) ch. 2.

## My own stack
### Model and assumptions
A stack written by the user, for example "(TiO2 q; SiO2 q)x8; TiO2 q": q a quarter, h a half wave, or nm. Your own n, k file (n, k or
ε₁, ε₂ against wavelength or energy) can be loaded.
### Equations
    the same recursion;  ε = ε₁ + iε₂ → n + ik = √ε
    ⚠ limit: n, k data within their measured range only; coherent light
### Derivation
As for one layer.
### Numerical method and error
As for one layer; file data are interpolated within their measured range, outside it they are refused.
### Limits of validity
The accuracy of the data is the user's; the refractive index does not come from the program itself (MLIP).
### Sources
H. A. Macleod (2018).
"""),
    "laser": ("""# Lazer
Üç ve dört düzeyli ortamların hız denklemleri: eşik, sürekli çıkış, açılış salınımları, etkin ve edilgen Q-anahtar, mod kilitleme. Kip
hacmindeki toplam atom ve foton sayıları; ortam verileri (σ, τ, pompa dalga boyu) National Academies (2014) ve Koechner'den.

## Açılış ve sürekli çıkış
### Model ve varsayımlar
Nokta model: kip ve pompa aynı 1/e² yarıçapında, alan A = πw²/2; tek kip, düzgün kazanç. Dört düzeyde alt düzey hemen boşalır; üç düzeyde
(yakut) taban durum alt düzeydir.
### Denklemler
    dört düzey: dN/dt = R_p − N/τ − κNφ,  dφ/dt = κNφ − φ/τ_c (+ kendiliğinden ışıma tohumu)
    κ = 2σ/(A t_rt),  t_rt = 2L/c,  γ = −ln(1 − T_out) + L_diğer,  τ_c = t_rt/γ,  N_eş = γA/(2σ)
    eşik pompası P_eş = N_eş hν_p/(τ η)  (üç düzeyde (N_top + N_eş)/2 kaldırılmalı)
    çıkış P = η_s (P_p − P_eş),  η_s = η (hν/hν_p)(−ln(1 − T_out))/γ
    gevşeme salınımı ω_r² = (r − 1)/(ττ_c) − (r/(2τ))²,  r = P_p/P_eş
    en iyi çıkış aynası T_opt = 1 − exp(−(√(g₀L) − L)),  g₀ ışıksız tur kazancı
    ⚠ sınır: nokta model: uzaysal yapı ve ısıl etki yok, tek kip
### Türetme
Kazanç kayıpları dengelediğinde terslenme N_eş'e kilitlenir; fazla pompa fotona dönüşür (eğim verimi). Küçük tedirgemede N ve φ
birbirine bağlı sönümlü salınıcı gibi davranır: gevşeme frekansı.
### Sayısal yöntem ve hata
Hız denklemleri SciPy solve_ivp (Radau, sert sistem; bağıl 10⁻⁶). Foton sayısı logaritmasıyla izlenir: on beş mertebe değişir ve hiç eksi
olamaz. Sürekli çıkış ve gevşeme frekansı kapalı formüllerle karşılaştırılır.
### Geçerlilik sınırı
Uzaysal yapı yok (uzaysal delik yanması, ısıl mercek yok), tek kip; gerçek lazerde çok kip ve ısıl etkiler çıkışı değiştirir.
**Lazer güvenlik sınıfı ya da güvenli uzaklık hesaplanmaz.**
### Kaynaklar
A. E. Siegman (1986) bölüm 24–25; W. Koechner, Solid-State Laser Engineering, 6. bs. (Springer, 2006) bölüm 3; O. Svelto, Principles of
Lasers, 5. bs. (Springer, 2010).

## Etkin Q-anahtar
### Model ve varsayımlar
Kovuk kapalıyken t_bekle süresi pompalanır, sonra bir anda açılır.
### Denklemler
    biriken terslenme (eşik biriminde) x₀ = r(1 − e^{−t_bekle/τ})
    dN/dt = −g φN,  dφ/dt = (x − 1)φ/τ_c  (g = 1 dört düzey, 2 üç düzey)
    kalan terslenme x_f: x₀ − x_f = ln(x₀/x_f);  en çok foton (N_eş biriminde) x₀ − 1 − ln x₀
    darbe enerjisi E = hν (x₀ − x_f) N_eş/g · (−ln(1 − T_out))/γ
    ⚠ sınır: anında açılan ideal anahtar; darbe sırasında pompa ve kendiliğinden ışıma yok
### Türetme
Darbe, pompalamadan çok kısa sürer: pompa ve kendiliğinden ışıma ihmal edilir. dφ/dN = −(x − 1)/(g x) tümlenince en büyük foton sayısı ve
kalan terslenme kapalı çıkar (Wagner–Lengyel).
### Sayısal yöntem ve hata
Radau (bağıl 10⁻⁸); bir fotondan başlar. Çıkan foton sayısının harcanan terslenmeye eşitliği ve kapalı formüller testte sınanır. Darbe
genişliği yarı yükseklikten.
### Geçerlilik sınırı
Anlık açılan ideal anahtar; gerçek anahtarın açılma süresi darbeyi uzatır.
### Kaynaklar
W. G. Wagner, B. A. Lengyel, J. Appl. Phys. 34, 2040 (1963); W. Koechner (2006) bölüm 8.

## Edilgen Q-anahtar
### Model ve varsayımlar
Küçük sinyal geçişi T₀ olan doyurulabilir soğurucu (örneğin Cr⁴⁺:YAG); kesit oranı (alan oranıyla) ve doyunca kalan soğurma payı tipik
değerlerdir.
### Denklemler
    soğurucu kaybı (γ biriminde) q₀ = −2 ln T₀/γ;  eşik x₀ = 1 + q₀
    q(x) = q₀[(1 − e)(x/x_baş)^{c/g} + e]  (c kesit oranı, e uyarılmış durum payı)
    tekrar süresi (dört düzey) T = −τ ln(1 − (x₀ − x_f)/(r − x_f))
    ⚠ sınır: soğurucunun toparlanması ve uyarılmış durum soğurması yalınlaştırılmış
### Türetme
Soğurucu da foton akısıyla doyar; ortamın kazancından daha kolay doyması (c > 1) darbeyi başlatır. Soğurucunun ve kazancın doyumu aynı
foton sayısına bağlı olduğundan kayıp terslenmenin kuvveti olarak yazılır.
### Sayısal yöntem ve hata
Etkin Q-anahtardaki gibi Radau.
### Geçerlilik sınırı
Soğurucunun toparlanma süresi ve uyarılmış durum soğurması yalınlaştırılmıştır.
### Kaynaklar
A. E. Siegman (1986) bölüm 26; J. J. Degnan, IEEE J. Quantum Electron. 31, 1890 (1995).

## Mod kilitleme
### Model ve varsayımlar
N boyuna kip, eşit (düz) ya da Gauss genlikli; fazlar kilitli ya da rastgele.
### Denklemler
    I(t) = |Σ_m a_m e^{i(2πm t/t_rt + φ_m)}|² / Σ a_m²
    kilitli düz kiplerde tepe N kat ortalama, genişlik ≈ t_rt/N
    zaman–bant çarpımı Δt Δν: Gauss 2ln2/π = 0,441,  sech² 0,315
    ⚠ sınır: kilitleme mekanizması ve dağınım modellenmez
### Türetme
Kipler eşit aralıklı frekanslardadır (FSR); fazlar eşitken toplam, tur süresiyle yinelenen kısa darbe olur (Fourier serisi). Rastgele
fazlarda yoğunluk gürültülü ve ortalamada sabittir.
### Sayısal yöntem ve hata
Toplam doğrudan; darbe genişliği yarı yükseklikten. Rastgele fazlar tohumdan.
### Geçerlilik sınırı
Kilitlenmeyi sağlayan mekanizma (Kerr merceği, doyurulabilir soğurucu) ve dağınım modellenmez.
### Kaynaklar
H. A. Haus, IEEE J. Sel. Top. Quantum Electron. 6, 1173 (2000); A. E. Siegman (1986) bölüm 27.
""", """# Laser
Rate equations of three- and four-level media: threshold, continuous output, switch-on oscillations, active and passive Q-switching, mode
locking. Total numbers of atoms and photons in the mode volume; data of the media (σ, τ, pump wavelength) from National Academies (2014)
and Koechner.

## Switching on
### Model and assumptions
A point model: mode and pump of the same 1/e² radius, area A = πw²/2; one mode, uniform gain. In a four-level medium the lower level
empties at once; in a three-level medium (ruby) the ground state is the lower level.
### Equations
    four levels: dN/dt = R_p − N/τ − κNφ,  dφ/dt = κNφ − φ/τ_c (+ a seed of spontaneous emission)
    κ = 2σ/(A t_rt),  t_rt = 2L/c,  γ = −ln(1 − T_out) + L_other,  τ_c = t_rt/γ,  N_th = γA/(2σ)
    threshold pump P_th = N_th hν_p/(τ η)  (three levels: (N_tot + N_th)/2 must be raised)
    output P = η_s (P_p − P_th),  η_s = η (hν/hν_p)(−ln(1 − T_out))/γ
    relaxation oscillation ω_r² = (r − 1)/(ττ_c) − (r/(2τ))²,  r = P_p/P_th
    best output coupler T_opt = 1 − exp(−(√(g₀L) − L)),  g₀ the small-signal round-trip gain
    ⚠ limit: a point model: no spatial structure or thermal effects, one mode
### Derivation
When gain balances losses the inversion is clamped at N_th; the extra pump turns into photons (slope efficiency). For a small disturbance N
and φ behave like a pair of damped coupled oscillators: the relaxation frequency.
### Numerical method and error
The rate equations with SciPy solve_ivp (Radau, a stiff system; relative 10⁻⁶). The photon number is followed through its logarithm: it
changes by fifteen orders and can never become negative. Continuous output and relaxation frequency are compared with the closed formulas.
### Limits of validity
No spatial structure (no spatial hole burning, no thermal lens), one mode; in a real laser many modes and thermal effects change the output.
**No laser safety class or safe distance is calculated.**
### Sources
A. E. Siegman (1986) ch. 24–25; W. Koechner, Solid-State Laser Engineering, 6th ed. (Springer, 2006) ch. 3; O. Svelto, Principles of
Lasers, 5th ed. (Springer, 2010).

## Active Q-switch
### Model and assumptions
The cavity is pumped closed for a time t_hold, then opened at once.
### Equations
    stored inversion (in units of threshold) x₀ = r(1 − e^{−t_hold/τ})
    dN/dt = −g φN,  dφ/dt = (x − 1)φ/τ_c  (g = 1 four levels, 2 three levels)
    remaining inversion x_f: x₀ − x_f = ln(x₀/x_f);  largest photon number (in units of N_th) x₀ − 1 − ln x₀
    pulse energy E = hν (x₀ − x_f) N_th/g · (−ln(1 − T_out))/γ
    ⚠ limit: an ideal switch that opens at once; no pump or spontaneous emission during the pulse
### Derivation
The pulse is much shorter than the pumping: pump and spontaneous emission are neglected. Integrating dφ/dN = −(x − 1)/(g x) gives the
largest photon number and the remaining inversion in closed form (Wagner–Lengyel).
### Numerical method and error
Radau (relative 10⁻⁸), starting from one photon. The test checks that the photons that leave equal the inversion spent, and the closed
formulas. The pulse width at half height.
### Limits of validity
An ideal switch that opens at once; the opening time of a real switch lengthens the pulse.
### Sources
W. G. Wagner, B. A. Lengyel, J. Appl. Phys. 34, 2040 (1963); W. Koechner (2006) ch. 8.

## Passive Q-switch
### Model and assumptions
A saturable absorber of small-signal transmission T₀ (for example Cr⁴⁺:YAG); the ratio of cross sections (with the ratio of areas) and the
absorption left when saturated are typical values.
### Equations
    absorber loss (in units of γ) q₀ = −2 ln T₀/γ;  threshold x₀ = 1 + q₀
    q(x) = q₀[(1 − e)(x/x_start)^{c/g} + e]  (c the cross-section ratio, e the excited-state part)
    repetition time (four levels) T = −τ ln(1 − (x₀ − x_f)/(r − x_f))
    ⚠ limit: recovery of the absorber and excited-state absorption simplified
### Derivation
The absorber saturates with the photon flux too; that it saturates more easily than the gain (c > 1) starts the pulse. The saturation of
absorber and gain depends on the same photon number, so the loss is written as a power of the inversion.
### Numerical method and error
Radau, as for the active Q-switch.
### Limits of validity
The recovery time of the absorber and excited-state absorption are simplified.
### Sources
A. E. Siegman (1986) ch. 26; J. J. Degnan, IEEE J. Quantum Electron. 31, 1890 (1995).

## Mode locking
### Model and assumptions
N longitudinal modes of equal (flat) or Gaussian amplitude; phases locked or random.
### Equations
    I(t) = |Σ_m a_m e^{i(2πm t/t_rt + φ_m)}|² / Σ a_m²
    for locked flat modes the peak is N times the mean, the width ≈ t_rt/N
    time–bandwidth product Δt Δν: Gaussian 2ln2/π = 0.441,  sech² 0.315
    ⚠ limit: the locking mechanism and dispersion are not modelled
### Derivation
The modes lie at equally spaced frequencies (FSR); with equal phases their sum is a short pulse repeating with the round-trip time (a
Fourier series). With random phases the intensity is noisy and constant on average.
### Numerical method and error
Direct sum; pulse width at half height. Random phases from the seed.
### Limits of validity
The mechanism that locks the modes (Kerr lens, saturable absorber) and dispersion are not modelled.
### Sources
H. A. Haus, IEEE J. Sel. Top. Quantum Electron. 6, 1173 (2000); A. E. Siegman (1986) ch. 27.
"""),
    "shg": ("""# İkinci harmonik
Tek ve iki eksenli kristalde faz eşlemeli ikinci harmonik üretimi. Her yönde hızlı (küçük indisli) ve yavaş iki dalga vardır. Tip I:
n_hızlı(2ω) = n_yavaş(ω); tip II: 2n_hızlı(2ω) = n_yavaş(ω) + n_hızlı(ω) (eksi tek eksenlide ooe ve eoe). Düzlem dalga, odaklama yok.

## BBO
### Model ve varsayımlar
Eksi tek eksenli β-BaB₂O₄; Sellmeier 0,204–1,1 µm (Kato 1986); d_eff = 2,0 pm/V (tipik değer). Düzlem dalgalar, tükenmeli dönüşüm, ısıl etki yok.
### Denklemler
    indis elipsoidi: k̂'ye dik kesitin eksenleri iki dalganın indisleri (n_x, n_y, n_z Sellmeier denklemlerinden)
    Δk = (4π/λ)[n_hızlı(2ω) − n_yavaş(ω)] (tip I);  tutarlılık uzunluğu l_c = π/|Δk|
    dA₁/dz = iΓ A₂ A₁* e^{iΔkz},  dA₂/dz = iΓ A₁² e^{−iΔkz};  Γ² = 2ω²d_eff² I/(n₁²n₂ c³ ε₀)
    eşleşmede η = tanh²(ΓL);  düşük güçte η ∝ sinc²(ΔkL/2);  kabul açısı sinc² = ½ genişliği;  ışın kayması ρ = arctan[(1/n)dn/dθ]
    ⚠ sınır: düzlem dalgalar; odaklanmış demette (Boyd–Kleinman) ya da kısa darbede (grup hızı uyumsuzluğu) dönüşüm daha düşüktür
    programın eşleşme açısı, 1064 nm: tip I θ = 22,78°, tip II θ = 32,84°
### Türetme
Doğrusal olmayan kutuplanma P(2ω) = 2ε₀d_eff E(ω)² ikinci harmoniği sürer; Δk = 0'da kuvvet yolu boyunca aynı fazda kalır. Yavaş değişen
genlik yaklaşımı yukarıdaki bağlaşık denklemleri verir; toplam güç korunur ve çözüm tanh² olur.
### Sayısal yöntem ve hata
Eşleşme açısı mismatch(θ) = 0'ın Brent kökü (10⁻¹²); kesit 3×3 indis elipsoidinden 2×2 özdeğerle. Dönüşüm bağlaşık denklemlerin DOP853 ile
tümlevi (bağıl 10⁻⁹). Kabul açısı sinc²'nin yarı değer kökleri. Satılan kristallerin kesim açılarıyla sınanır.
### Geçerlilik sınırı
Odaklanmış demette (Boyd–Kleinman) ve kısa darbede (grup hızı uyumsuzluğu) sonuç farklıdır. d_eff tipik değerdir; ısıl faz kayması yok.
### Kaynaklar
K. Kato, IEEE J. Quantum Electron. 22, 1013 (1986); R. W. Boyd, Nonlinear Optics, 4. bs. (Academic Press, 2020) bölüm 2; V. G. Dmitriev, G. G. Gurzadyan, D. N. Nikogosyan, Handbook of
Nonlinear Optical Crystals, 3. bs. (Springer, 1999).

## KTP
### Model ve varsayımlar
İki eksenli KTiOPO₄; Sellmeier 0,43–3,54 µm (Kato–Takaoka 2002); d_eff = 3,4 pm/V (tipik değer). Kesit her yönde 3×3 indis elipsoidinden. Düzlem dalgalar, tükenmeli dönüşüm, ısıl etki yok.
### Denklemler
    indis elipsoidi: k̂'ye dik kesitin eksenleri iki dalganın indisleri (n_x, n_y, n_z Sellmeier denklemlerinden)
    Δk = (4π/λ)[n_hızlı(2ω) − n_yavaş(ω)] (tip I);  tutarlılık uzunluğu l_c = π/|Δk|
    dA₁/dz = iΓ A₂ A₁* e^{iΔkz},  dA₂/dz = iΓ A₁² e^{−iΔkz};  Γ² = 2ω²d_eff² I/(n₁²n₂ c³ ε₀)
    eşleşmede η = tanh²(ΓL);  düşük güçte η ∝ sinc²(ΔkL/2);  kabul açısı sinc² = ½ genişliği;  ışın kayması ρ = arctan[(1/n)dn/dθ]
    ⚠ sınır: düzlem dalgalar; odaklanmış demette (Boyd–Kleinman) ya da kısa darbede (grup hızı uyumsuzluğu) dönüşüm daha düşüktür
    programın kesimi, 1064 nm: tip II xy düzleminde θ = 90°, φ = 23,58°; tip I xz düzleminde θ = 49,16°
### Türetme
Doğrusal olmayan kutuplanma P(2ω) = 2ε₀d_eff E(ω)² ikinci harmoniği sürer; Δk = 0'da kuvvet yolu boyunca aynı fazda kalır. Yavaş değişen
genlik yaklaşımı yukarıdaki bağlaşık denklemleri verir; toplam güç korunur ve çözüm tanh² olur.
### Sayısal yöntem ve hata
Eşleşme açısı mismatch(θ) = 0'ın Brent kökü (10⁻¹²); kesit 3×3 indis elipsoidinden 2×2 özdeğerle. Dönüşüm bağlaşık denklemlerin DOP853 ile
tümlevi (bağıl 10⁻⁹). Kabul açısı sinc²'nin yarı değer kökleri. Satılan kristallerin kesim açılarıyla sınanır.
### Geçerlilik sınırı
Odaklanmış demette (Boyd–Kleinman) ve kısa darbede (grup hızı uyumsuzluğu) sonuç farklıdır. d_eff tipik değerdir; ısıl faz kayması yok.
### Kaynaklar
K. Kato, E. Takaoka, Appl. Opt. 41, 5040 (2002); R. W. Boyd, Nonlinear Optics, 4. bs. (Academic Press, 2020) bölüm 2; V. G. Dmitriev, G. G. Gurzadyan, D. N. Nikogosyan, Handbook of
Nonlinear Optical Crystals, 3. bs. (Springer, 1999).

## LiNbO₃
### Model ve varsayımlar
Eksi tek eksenli konguran LiNbO₃; Sellmeier 0,4–5,0 µm, 21 °C (Zelmon 1997); d_eff = 4,7 pm/V (tipik değer). Düzlem dalgalar, tükenmeli dönüşüm, ısıl etki yok.
### Denklemler
    indis elipsoidi: k̂'ye dik kesitin eksenleri iki dalganın indisleri (n_x, n_y, n_z Sellmeier denklemlerinden)
    Δk = (4π/λ)[n_hızlı(2ω) − n_yavaş(ω)] (tip I);  tutarlılık uzunluğu l_c = π/|Δk|
    dA₁/dz = iΓ A₂ A₁* e^{iΔkz},  dA₂/dz = iΓ A₁² e^{−iΔkz};  Γ² = 2ω²d_eff² I/(n₁²n₂ c³ ε₀)
    eşleşmede η = tanh²(ΓL);  düşük güçte η ∝ sinc²(ΔkL/2);  kabul açısı sinc² = ½ genişliği;  ışın kayması ρ = arctan[(1/n)dn/dθ]
    ⚠ sınır: düzlem dalgalar; odaklanmış demette (Boyd–Kleinman) ya da kısa darbede (grup hızı uyumsuzluğu) dönüşüm daha düşüktür
    program: 1064 nm'de 21 °C'ta açı eşlemesi yok; 1550 nm tip I θ = 49,55°; 2000 nm tip I θ = 45,01°, tip II θ = 77,4°
### Türetme
Doğrusal olmayan kutuplanma P(2ω) = 2ε₀d_eff E(ω)² ikinci harmoniği sürer; Δk = 0'da kuvvet yolu boyunca aynı fazda kalır. Yavaş değişen
genlik yaklaşımı yukarıdaki bağlaşık denklemleri verir; toplam güç korunur ve çözüm tanh² olur.
### Sayısal yöntem ve hata
Eşleşme açısı mismatch(θ) = 0'ın Brent kökü (10⁻¹²); kesit 3×3 indis elipsoidinden 2×2 özdeğerle. Dönüşüm bağlaşık denklemlerin DOP853 ile
tümlevi (bağıl 10⁻⁹). Kabul açısı sinc²'nin yarı değer kökleri. Satılan kristallerin kesim açılarıyla sınanır.
### Geçerlilik sınırı
Odaklanmış demette (Boyd–Kleinman) ve kısa darbede (grup hızı uyumsuzluğu) sonuç farklıdır. d_eff tipik değerdir; ısıl faz kayması yok.
### Kaynaklar
D. E. Zelmon, D. L. Small, D. Jundt, J. Opt. Soc. Am. B 14, 3319 (1997); R. W. Boyd, Nonlinear Optics, 4. bs. (Academic Press, 2020) bölüm 2; V. G. Dmitriev, G. G. Gurzadyan, D. N. Nikogosyan, Handbook of
Nonlinear Optical Crystals, 3. bs. (Springer, 1999).

## KDP
### Model ve varsayımlar
Eksi tek eksenli KH₂PO₄; Sellmeier 0,214–1,53 µm (Zernike 1964); d_eff = 0,28 pm/V (tipik değer). Düzlem dalgalar, tükenmeli dönüşüm, ısıl etki yok.
### Denklemler
    indis elipsoidi: k̂'ye dik kesitin eksenleri iki dalganın indisleri (n_x, n_y, n_z Sellmeier denklemlerinden)
    Δk = (4π/λ)[n_hızlı(2ω) − n_yavaş(ω)] (tip I);  tutarlılık uzunluğu l_c = π/|Δk|
    dA₁/dz = iΓ A₂ A₁* e^{iΔkz},  dA₂/dz = iΓ A₁² e^{−iΔkz};  Γ² = 2ω²d_eff² I/(n₁²n₂ c³ ε₀)
    eşleşmede η = tanh²(ΓL);  düşük güçte η ∝ sinc²(ΔkL/2);  kabul açısı sinc² = ½ genişliği;  ışın kayması ρ = arctan[(1/n)dn/dθ]
    ⚠ sınır: düzlem dalgalar; odaklanmış demette (Boyd–Kleinman) ya da kısa darbede (grup hızı uyumsuzluğu) dönüşüm daha düşüktür
    programın eşleşme açısı, 1064 nm: tip I θ = 41,21°, tip II θ = 59,13°
### Türetme
Doğrusal olmayan kutuplanma P(2ω) = 2ε₀d_eff E(ω)² ikinci harmoniği sürer; Δk = 0'da kuvvet yolu boyunca aynı fazda kalır. Yavaş değişen
genlik yaklaşımı yukarıdaki bağlaşık denklemleri verir; toplam güç korunur ve çözüm tanh² olur.
### Sayısal yöntem ve hata
Eşleşme açısı mismatch(θ) = 0'ın Brent kökü (10⁻¹²); kesit 3×3 indis elipsoidinden 2×2 özdeğerle. Dönüşüm bağlaşık denklemlerin DOP853 ile
tümlevi (bağıl 10⁻⁹). Kabul açısı sinc²'nin yarı değer kökleri. Satılan kristallerin kesim açılarıyla sınanır.
### Geçerlilik sınırı
Odaklanmış demette (Boyd–Kleinman) ve kısa darbede (grup hızı uyumsuzluğu) sonuç farklıdır. d_eff tipik değerdir; ısıl faz kayması yok.
### Kaynaklar
F. Zernike, J. Opt. Soc. Am. 54, 1215 (1964); R. W. Boyd, Nonlinear Optics, 4. bs. (Academic Press, 2020) bölüm 2; V. G. Dmitriev, G. G. Gurzadyan, D. N. Nikogosyan, Handbook of
Nonlinear Optical Crystals, 3. bs. (Springer, 1999).

## KD*P
### Model ve varsayımlar
Eksi tek eksenli KD₂PO₄; Sellmeier 0,4–1,07 µm (Kirby–DeShazer 1987); d_eff = 0,24 pm/V (tipik değer). Düzlem dalgalar, tükenmeli dönüşüm, ısıl etki yok.
### Denklemler
    indis elipsoidi: k̂'ye dik kesitin eksenleri iki dalganın indisleri (n_x, n_y, n_z Sellmeier denklemlerinden)
    Δk = (4π/λ)[n_hızlı(2ω) − n_yavaş(ω)] (tip I);  tutarlılık uzunluğu l_c = π/|Δk|
    dA₁/dz = iΓ A₂ A₁* e^{iΔkz},  dA₂/dz = iΓ A₁² e^{−iΔkz};  Γ² = 2ω²d_eff² I/(n₁²n₂ c³ ε₀)
    eşleşmede η = tanh²(ΓL);  düşük güçte η ∝ sinc²(ΔkL/2);  kabul açısı sinc² = ½ genişliği;  ışın kayması ρ = arctan[(1/n)dn/dθ]
    ⚠ sınır: düzlem dalgalar; odaklanmış demette (Boyd–Kleinman) ya da kısa darbede (grup hızı uyumsuzluğu) dönüşüm daha düşüktür
    programın eşleşme açısı, 1064 nm: tip I θ = 36,63°, tip II θ = 53,73°
### Türetme
Doğrusal olmayan kutuplanma P(2ω) = 2ε₀d_eff E(ω)² ikinci harmoniği sürer; Δk = 0'da kuvvet yolu boyunca aynı fazda kalır. Yavaş değişen
genlik yaklaşımı yukarıdaki bağlaşık denklemleri verir; toplam güç korunur ve çözüm tanh² olur.
### Sayısal yöntem ve hata
Eşleşme açısı mismatch(θ) = 0'ın Brent kökü (10⁻¹²); kesit 3×3 indis elipsoidinden 2×2 özdeğerle. Dönüşüm bağlaşık denklemlerin DOP853 ile
tümlevi (bağıl 10⁻⁹). Kabul açısı sinc²'nin yarı değer kökleri. Satılan kristallerin kesim açılarıyla sınanır.
### Geçerlilik sınırı
Odaklanmış demette (Boyd–Kleinman) ve kısa darbede (grup hızı uyumsuzluğu) sonuç farklıdır. d_eff tipik değerdir; ısıl faz kayması yok.
### Kaynaklar
K. W. Kirby, L. G. DeShazer, J. Opt. Soc. Am. B 4, 1072 (1987); R. W. Boyd, Nonlinear Optics, 4. bs. (Academic Press, 2020) bölüm 2; V. G. Dmitriev, G. G. Gurzadyan, D. N. Nikogosyan, Handbook of
Nonlinear Optical Crystals, 3. bs. (Springer, 1999).
""", """# Second harmonic
Phase-matched second-harmonic generation in uniaxial and biaxial crystals. In every direction there are a fast (smaller index) and a slow
wave. Type I: n_fast(2ω) = n_slow(ω); type II: 2n_fast(2ω) = n_slow(ω) + n_fast(ω) (in a negative uniaxial crystal ooe and eoe). Plane
waves, no focusing.

## BBO
### Model and assumptions
Negative uniaxial β-BaB₂O₄; Sellmeier 0.204–1.1 µm (Kato 1986); d_eff = 2.0 pm/V (a typical value). Plane waves, depleted pump, no thermal effects.
### Equations
    index ellipsoid: the axes of the section normal to k̂ are the indices of the two waves (n_x, n_y, n_z from Sellmeier equations)
    Δk = (4π/λ)[n_fast(2ω) − n_slow(ω)] (type I);  coherence length l_c = π/|Δk|
    dA₁/dz = iΓ A₂ A₁* e^{iΔkz},  dA₂/dz = iΓ A₁² e^{−iΔkz};  Γ² = 2ω²d_eff² I/(n₁²n₂ c³ ε₀)
    at phase matching η = tanh²(ΓL);  at low power η ∝ sinc²(ΔkL/2);  acceptance angle at sinc² = ½;  walk-off ρ = arctan[(1/n)dn/dθ]
    ⚠ limit: plane waves; with a focused beam (Boyd–Kleinman) or a short pulse (group-velocity mismatch) the conversion is lower
    phase-matching angle of the program, 1064 nm: type I θ = 22.78°, type II θ = 32.84°
### Derivation
The nonlinear polarisation P(2ω) = 2ε₀d_eff E(ω)² drives the second harmonic; for Δk = 0 the drive stays in phase along the path. The
slowly varying amplitude approximation gives the coupled equations above; the total power is kept and the solution is tanh².
### Numerical method and error
The phase-matching angle is the Brent root of mismatch(θ) = 0 (10⁻¹²); the section from the 3×3 index ellipsoid by a 2×2 eigenvalue
problem. The conversion is the integral of the coupled equations with DOP853 (relative 10⁻⁹). The acceptance angle from the half-value
roots of sinc². Checked against the cut angles of crystals on sale.
### Limits of validity
For a focused beam (Boyd–Kleinman) and a short pulse (group-velocity mismatch) the result differs. d_eff is a typical value; no thermal
phase shift.
### Sources
K. Kato, IEEE J. Quantum Electron. 22, 1013 (1986); R. W. Boyd, Nonlinear Optics, 4th ed. (Academic Press, 2020) ch. 2; V. G. Dmitriev, G. G. Gurzadyan, D. N. Nikogosyan, Handbook of
Nonlinear Optical Crystals, 3rd ed. (Springer, 1999).

## KTP
### Model and assumptions
Biaxial KTiOPO₄; Sellmeier 0.43–3.54 µm (Kato–Takaoka 2002); d_eff = 3.4 pm/V (a typical value). The section in every direction from the 3×3 index ellipsoid. Plane waves, depleted pump, no thermal effects.
### Equations
    index ellipsoid: the axes of the section normal to k̂ are the indices of the two waves (n_x, n_y, n_z from Sellmeier equations)
    Δk = (4π/λ)[n_fast(2ω) − n_slow(ω)] (type I);  coherence length l_c = π/|Δk|
    dA₁/dz = iΓ A₂ A₁* e^{iΔkz},  dA₂/dz = iΓ A₁² e^{−iΔkz};  Γ² = 2ω²d_eff² I/(n₁²n₂ c³ ε₀)
    at phase matching η = tanh²(ΓL);  at low power η ∝ sinc²(ΔkL/2);  acceptance angle at sinc² = ½;  walk-off ρ = arctan[(1/n)dn/dθ]
    ⚠ limit: plane waves; with a focused beam (Boyd–Kleinman) or a short pulse (group-velocity mismatch) the conversion is lower
    cut of the program, 1064 nm: type II in the xy plane θ = 90°, φ = 23.58°; type I in the xz plane θ = 49.16°
### Derivation
The nonlinear polarisation P(2ω) = 2ε₀d_eff E(ω)² drives the second harmonic; for Δk = 0 the drive stays in phase along the path. The
slowly varying amplitude approximation gives the coupled equations above; the total power is kept and the solution is tanh².
### Numerical method and error
The phase-matching angle is the Brent root of mismatch(θ) = 0 (10⁻¹²); the section from the 3×3 index ellipsoid by a 2×2 eigenvalue
problem. The conversion is the integral of the coupled equations with DOP853 (relative 10⁻⁹). The acceptance angle from the half-value
roots of sinc². Checked against the cut angles of crystals on sale.
### Limits of validity
For a focused beam (Boyd–Kleinman) and a short pulse (group-velocity mismatch) the result differs. d_eff is a typical value; no thermal
phase shift.
### Sources
K. Kato, E. Takaoka, Appl. Opt. 41, 5040 (2002); R. W. Boyd, Nonlinear Optics, 4th ed. (Academic Press, 2020) ch. 2; V. G. Dmitriev, G. G. Gurzadyan, D. N. Nikogosyan, Handbook of
Nonlinear Optical Crystals, 3rd ed. (Springer, 1999).

## LiNbO₃
### Model and assumptions
Negative uniaxial congruent LiNbO₃; Sellmeier 0.4–5.0 µm, 21 °C (Zelmon 1997); d_eff = 4.7 pm/V (a typical value). Plane waves, depleted pump, no thermal effects.
### Equations
    index ellipsoid: the axes of the section normal to k̂ are the indices of the two waves (n_x, n_y, n_z from Sellmeier equations)
    Δk = (4π/λ)[n_fast(2ω) − n_slow(ω)] (type I);  coherence length l_c = π/|Δk|
    dA₁/dz = iΓ A₂ A₁* e^{iΔkz},  dA₂/dz = iΓ A₁² e^{−iΔkz};  Γ² = 2ω²d_eff² I/(n₁²n₂ c³ ε₀)
    at phase matching η = tanh²(ΓL);  at low power η ∝ sinc²(ΔkL/2);  acceptance angle at sinc² = ½;  walk-off ρ = arctan[(1/n)dn/dθ]
    ⚠ limit: plane waves; with a focused beam (Boyd–Kleinman) or a short pulse (group-velocity mismatch) the conversion is lower
    program: no angle phase matching at 1064 nm and 21 °C; 1550 nm type I θ = 49.55°; 2000 nm type I θ = 45.01°, type II θ = 77.4°
### Derivation
The nonlinear polarisation P(2ω) = 2ε₀d_eff E(ω)² drives the second harmonic; for Δk = 0 the drive stays in phase along the path. The
slowly varying amplitude approximation gives the coupled equations above; the total power is kept and the solution is tanh².
### Numerical method and error
The phase-matching angle is the Brent root of mismatch(θ) = 0 (10⁻¹²); the section from the 3×3 index ellipsoid by a 2×2 eigenvalue
problem. The conversion is the integral of the coupled equations with DOP853 (relative 10⁻⁹). The acceptance angle from the half-value
roots of sinc². Checked against the cut angles of crystals on sale.
### Limits of validity
For a focused beam (Boyd–Kleinman) and a short pulse (group-velocity mismatch) the result differs. d_eff is a typical value; no thermal
phase shift.
### Sources
D. E. Zelmon, D. L. Small, D. Jundt, J. Opt. Soc. Am. B 14, 3319 (1997); R. W. Boyd, Nonlinear Optics, 4th ed. (Academic Press, 2020) ch. 2; V. G. Dmitriev, G. G. Gurzadyan, D. N. Nikogosyan, Handbook of
Nonlinear Optical Crystals, 3rd ed. (Springer, 1999).

## KDP
### Model and assumptions
Negative uniaxial KH₂PO₄; Sellmeier 0.214–1.53 µm (Zernike 1964); d_eff = 0.28 pm/V (a typical value). Plane waves, depleted pump, no thermal effects.
### Equations
    index ellipsoid: the axes of the section normal to k̂ are the indices of the two waves (n_x, n_y, n_z from Sellmeier equations)
    Δk = (4π/λ)[n_fast(2ω) − n_slow(ω)] (type I);  coherence length l_c = π/|Δk|
    dA₁/dz = iΓ A₂ A₁* e^{iΔkz},  dA₂/dz = iΓ A₁² e^{−iΔkz};  Γ² = 2ω²d_eff² I/(n₁²n₂ c³ ε₀)
    at phase matching η = tanh²(ΓL);  at low power η ∝ sinc²(ΔkL/2);  acceptance angle at sinc² = ½;  walk-off ρ = arctan[(1/n)dn/dθ]
    ⚠ limit: plane waves; with a focused beam (Boyd–Kleinman) or a short pulse (group-velocity mismatch) the conversion is lower
    phase-matching angle of the program, 1064 nm: type I θ = 41.21°, type II θ = 59.13°
### Derivation
The nonlinear polarisation P(2ω) = 2ε₀d_eff E(ω)² drives the second harmonic; for Δk = 0 the drive stays in phase along the path. The
slowly varying amplitude approximation gives the coupled equations above; the total power is kept and the solution is tanh².
### Numerical method and error
The phase-matching angle is the Brent root of mismatch(θ) = 0 (10⁻¹²); the section from the 3×3 index ellipsoid by a 2×2 eigenvalue
problem. The conversion is the integral of the coupled equations with DOP853 (relative 10⁻⁹). The acceptance angle from the half-value
roots of sinc². Checked against the cut angles of crystals on sale.
### Limits of validity
For a focused beam (Boyd–Kleinman) and a short pulse (group-velocity mismatch) the result differs. d_eff is a typical value; no thermal
phase shift.
### Sources
F. Zernike, J. Opt. Soc. Am. 54, 1215 (1964); R. W. Boyd, Nonlinear Optics, 4th ed. (Academic Press, 2020) ch. 2; V. G. Dmitriev, G. G. Gurzadyan, D. N. Nikogosyan, Handbook of
Nonlinear Optical Crystals, 3rd ed. (Springer, 1999).

## KD*P
### Model and assumptions
Negative uniaxial KD₂PO₄; Sellmeier 0.4–1.07 µm (Kirby–DeShazer 1987); d_eff = 0.24 pm/V (a typical value). Plane waves, depleted pump, no thermal effects.
### Equations
    index ellipsoid: the axes of the section normal to k̂ are the indices of the two waves (n_x, n_y, n_z from Sellmeier equations)
    Δk = (4π/λ)[n_fast(2ω) − n_slow(ω)] (type I);  coherence length l_c = π/|Δk|
    dA₁/dz = iΓ A₂ A₁* e^{iΔkz},  dA₂/dz = iΓ A₁² e^{−iΔkz};  Γ² = 2ω²d_eff² I/(n₁²n₂ c³ ε₀)
    at phase matching η = tanh²(ΓL);  at low power η ∝ sinc²(ΔkL/2);  acceptance angle at sinc² = ½;  walk-off ρ = arctan[(1/n)dn/dθ]
    ⚠ limit: plane waves; with a focused beam (Boyd–Kleinman) or a short pulse (group-velocity mismatch) the conversion is lower
    phase-matching angle of the program, 1064 nm: type I θ = 36.63°, type II θ = 53.73°
### Derivation
The nonlinear polarisation P(2ω) = 2ε₀d_eff E(ω)² drives the second harmonic; for Δk = 0 the drive stays in phase along the path. The
slowly varying amplitude approximation gives the coupled equations above; the total power is kept and the solution is tanh².
### Numerical method and error
The phase-matching angle is the Brent root of mismatch(θ) = 0 (10⁻¹²); the section from the 3×3 index ellipsoid by a 2×2 eigenvalue
problem. The conversion is the integral of the coupled equations with DOP853 (relative 10⁻⁹). The acceptance angle from the half-value
roots of sinc². Checked against the cut angles of crystals on sale.
### Limits of validity
For a focused beam (Boyd–Kleinman) and a short pulse (group-velocity mismatch) the result differs. d_eff is a typical value; no thermal
phase shift.
### Sources
K. W. Kirby, L. G. DeShazer, J. Opt. Soc. Am. B 4, 1072 (1987); R. W. Boyd, Nonlinear Optics, 4th ed. (Academic Press, 2020) ch. 2; V. G. Dmitriev, G. G. Gurzadyan, D. N. Nikogosyan, Handbook of
Nonlinear Optical Crystals, 3rd ed. (Springer, 1999).
"""),
    "photon": ("""# Fotonik
Kılavuzlanan ve hapsedilen ışık, kaynaklar ve algılayıcılar. Birimler SI.

## Optik fiber
### Model ve varsayımlar
Basamak indisli fiber, kılıf saf kuvars (Malitson Sellmeier), göreli indis farkı Δ = (n₁² − n₂²)/(2n₁²) her dalga boyunda aynı; zayıf
kılavuzlama: LP kipleri. Varsayılan Corning SMF-28 benzeri (çekirdek 8,2 µm, Δ = %0,36).
### Denklemler
    NA = √(n₁² − n₂²),  V = π a_çap NA/λ;  tek kip V < 2,4048
    LP_lm: u J_{l+1}(u) K_l(w) − w K_{l+1}(w) J_l(u) = 0,  u² + w² = V²;  n_eff = √(n₁² − (uλ/(πa_çap))²)
    kip alan çapı (Petermann II) MFD = 2√(2∫f²r dr / ∫f'²r dr);  Marcuse: MFD ≈ a_çap(0,65 + 1,619V^{−3/2} + 2,879V^{−6})
    dağınım D = −(λ/c) d²n_eff/dλ²  (cam + kılavuz);  ek kaybı iki Gauss kipinin örtüşme tümlevinden
    ⚠ sınır: zayıf kılavuzlama, basamak indis; bükülme kaybı ve kutuplanma kip dağınımı yok
### Türetme
Zayıf kılavuzlamada skaler dalga denklemi çekirdekte Bessel J, kılıfta K çözümleri verir; ψ ve ψ' sürekliliği karakteristik denklemi
kurar. Grup indisi n_g = n − λ dn/dλ, dağınım bunun dalga boyuna türevinden.
### Sayısal yöntem ve hata
Kökler Brent ile (kutupsuz karakteristik işlev, 10⁻¹⁴); dağınım beş noktalı sonlu farkla (adım 10 nm). Bağımsız sonlu fark çözümüyle ve
SMF-28 veri sayfasıyla sınanır: sıfır dağınım 1297 nm çıkar (veri sayfası 1304–1324 nm), fark katkı maddeli çekirdek indisinin dağınımından.
### Geçerlilik sınırı
Basamak indisli, bükülme kaybı yok, kutuplanma kip dağınımı yok, Rayleigh saçılması ve soğurma yok.
### Kaynaklar
D. Gloge, Appl. Opt. 10, 2252 (1971); D. Marcuse, Bell Syst. Tech. J. 56, 703 (1977); A. W. Snyder, J. D. Love, Optical Waveguide Theory
(Chapman & Hall, 1983); Corning SMF-28 veri sayfası.

## Dalga kılavuzu
### Model ve varsayımlar
Düzlemsel (2B) levha kılavuz: kalınlık d, çekirdek indisi, altında ve üstünde iki ortam; TE ve TM.
### Denklemler
    k d − mπ − arctan(c₁γ₁/k) − arctan(c₂γ₂/k) = 0
    k = k₀√(n_ç² − n²),  γ_i = k₀√(n² − n_i²);  TE c = 1, TM c_i = (n_ç/n_i)²
    ⚠ sınır: düzlemsel levha: yanlardan sınırlama yok
### Türetme
Çekirdekte kosinüs, dışarıda sönen üstel; arayüzlerde E_y (TE) ya da H_y ve H_y'/ε (TM) sürekli. Gidiş dönüşte faz 2π'nin katı (enine
rezonans).
### Sayısal yöntem ve hata
Her kip için Brent kökü (10⁻¹⁵); alan biçimi kapalı. Bağımsız sonlu fark çözümüyle sınanır.
### Geçerlilik sınırı
Yanlardan sınırlama yok: gerçek çipte (şerit kılavuz) etkin indis daha düşüktür. Bükülme ve pürüz kaybı yok.
### Kaynaklar
D. Marcuse, Theory of Dielectric Optical Waveguides, 2. bs. (Academic Press, 1991); K. Okamoto, Fundamentals of Optical Waveguides, 2. bs.
(Elsevier, 2006) bölüm 2.

## Bağlaştırıcı
### Model ve varsayımlar
Aralarında g boşluk olan iki eş levha kılavuz (TE); çift ve tek süper kipler.
### Denklemler
    κ = π(n_çift − n_tek)/λ;  ikinci kılavuzdaki güç P₂ = (κ/s)² sin²(sz),  s = √(κ² + δ²)
    tam aktarım uzunluğu L_c = π/(2κ)
    ⚠ sınır: düzlemsel, kayıpsız, eş kılavuzlar
### Türetme
İki kılavuzun alanı çift ve tek süper kiplerin toplamıdır; yayılım sabitleri farklı olduğundan aralarındaki faz farkı z boyunca döner ve
güç kılavuzlar arasında gidip gelir. Bağlaşık kip kuramıyla aynı sonuç.
### Sayısal yöntem ve hata
Süper kip indisleri Brent kökleriyle (10⁻¹⁶); P₂ kapalı.
### Geçerlilik sınırı
Düzlemsel, kayıpsız, eş kılavuzlar.
### Kaynaklar
A. Yariv, IEEE J. Quantum Electron. 9, 919 (1973); K. Okamoto (2006) bölüm 4.

## Halka rezonatör
### Model ve varsayımlar
Yarıçapı R olan halka, bir ya da iki düz kılavuz yanında; güç bağlaşım payları k₁, k₂, kayıp dB/cm, grup indisi n_g.
### Denklemler
    r_i = √(1 − k_i),  a = 10^{−kayıp·L/20},  L = 2πR,  faz φ = 2πLn_g(1/λ − 1/λ_r)
    geçen T = |(r₁ − r₂a e^{iφ})/(1 − r₁r₂a e^{iφ})|²;  düşen D = (1 − r₁²)(1 − r₂²)a/|1 − r₁r₂a e^{iφ}|²
    FSR = λ²/(n_gL);  incelik ℱ = π/(2 arcsin((1 − x)/(2√x))),  x = r₁r₂a;  Q = ℱλ/FSR;  kritik bağlaşım k₁ = 1 − (r₂a)²
    ⚠ sınır: tek kip, dalga boyundan bağımsız bağlaşım, geri saçılma yok
### Türetme
Halkada dolaşan alanın tur başına geometrik toplamı (Fabry–Pérot gibi). Kritik bağlaşımda dışarı sızan ve halkada kaybolan eşittir:
rezonansta geçen ışık sıfırlanır.
### Sayısal yöntem ve hata
Kapalı formüller.
### Geçerlilik sınırı
Tek kip, dalga boyundan bağımsız bağlaşım; geri saçılma (saat yönünde ve tersine kiplerin bağlaşımı) ve ısıl kayma yok.
### Kaynaklar
A. Yariv, Electron. Lett. 36, 321 (2000); W. Bogaerts ve ark., Laser Photon. Rev. 6, 47 (2012).

## LED ve lazer
### Model ve varsayımlar
LED: yığın yarı iletkende kendiliğinden ışıma; diyot lazer: eşik akımı, eğim verimi, karakteristik sıcaklık T₀, doğrudan kipleme
(D ve K katsayıları tipik değerler).
### Denklemler
    LED tayfı ∝ √(E − E_g) e^{−(E − E_g)/kT};  yarı yükseklik genişliği 1,795 kT;  λ_g = hc/E_g
    eşik I_eş(T) = I_eş(300 K) e^{(T − 300)/T₀};  güç P = η_d (I − I_eş) hc/(λe)
    gevşeme f_r = D√(I − I_eş);  |H(f)|² = f_r⁴ / [(f_r² − f²)² + (γf/2π)²],  γ = K f_r² + γ₀
    ⚠ sınır: yığın yarı iletken; kipleme katsayıları tipik değerdir, ısınma yok
### Türetme
Kendiliğinden ışıma, eklem durum yoğunluğu √(E − E_g) ile Boltzmann doluluğunun çarpımıdır. Lazerde taşıyıcı ve foton hız denklemlerinin
küçük sinyal çözümü ikinci derece sönümlü yanıt verir.
### Sayısal yöntem ve hata
Kapalı formüller; bant genişliği |H|² = ½ kökü Brent ile.
### Geçerlilik sınırı
Yığın LED (kuantum kuyusu değil); kipleme katsayıları tipik değerdir. Isınma ve öz ısınma yok.
### Kaynaklar
L. A. Coldren, S. W. Corzine, M. L. Mašanović, Diode Lasers and Photonic Integrated Circuits, 2. bs. (Wiley, 2012) bölüm 2, 5; E. F. Schubert,
Light-Emitting Diodes, 2. bs. (Cambridge, 2006).

## Fotodiyot
### Model ve varsayımlar
PIN ya da çığ fotodiyot, yük direnci (ya da yükselteç) ve bant genişliği; açık–kapalı kipleme; Gauss gürültü.
### Denklemler
    duyarlılık ℛ = ηeλ/(hc);  akım I = Mℛ P
    atış gürültüsü i_s² = 2e(ℛP + I_k)M^{2+x}B;  ısıl gürültü i_t² = 4kTB/R_y
    Q = (I₁ − I₀)/(σ₁ + σ₀);  bit hata oranı BER = ½ erfc(Q/√2);  kuantum sınırı ½e^{−2n̄} = BER
    ⚠ sınır: Gauss gürültü yaklaşımı; dağınım ve girişim yok
### Türetme
Fotonların gelişi Poisson'dur (atış gürültüsü); direnç ısıl gürültü verir (Johnson–Nyquist). İki düzeyin Gauss dağılımları arasında en iyi
karar eşiği Q'yu verir.
### Sayısal yöntem ve hata
Kapalı formüller; göz diyagramı tohumlu rastgele bit dizisi, Gauss alıcı süzgeci ve gürültüyle. Hata sayımıyla sınanır.
### Geçerlilik sınırı
Gauss gürültü yaklaşımı (çığ diyotta dağılım gerçekte Gauss değildir), girişim ve dağınım yok.
### Kaynaklar
G. P. Agrawal, Fiber-Optic Communication Systems, 4. bs. (Wiley, 2010) bölüm 4; S. D. Personick, Bell Syst. Tech. J. 52, 843 (1973).

## Fotonik kristal
### Model ve varsayımlar
1B: iki katmanlı sonsuz yığın. 2B: kare ya da üçgen örgüde dielektrik çubuklar (ε) art alanda; TM (E çubuklar boyunca) ve TE.
### Denklemler
    1B: cos(Kd) = cos a cos b − ½(n₁/n₂ + n₂/n₁) sin a sin b,  a = ωn₁d₁/c, b = ωn₂d₂/c;  |cos Kd| > 1 yasak bant
    çeyrek dalga yığını: Δω/ω₀ = (4/π) arcsin(|n₁ − n₂|/(n₁ + n₂))
    2B TM: |k + G|² e_G = (ω/c)² Σ ε(G − G') e_G'
    ε(G) = f ε_ç + (1 − f) ε_a (G = 0),  2f(ε_ç − ε_a) J₁(|G|r)/(|G|r) (G ≠ 0)
    ⚠ sınır: sonsuz, kusursuz kristal; 2B'de düzlem dalga kesimi yüzde düzeyinde hata verir
### Türetme
Periyodik ortamda Maxwell denklemleri Bloch dalgaları verir; bir boyutta hücrenin aktarım matrisinin izi, iki boyutta düzlem dalga açılımı
özdeğer problemi kurar. Yasak bant, hiçbir k'de çözümün olmadığı frekanslardır.
### Sayısal yöntem ve hata
2B: |G| ≤ 7,2·2π içindeki düzlem dalgalar, SciPy eigh; TE'de ters ε matrisi (Ho–Chan–Soukoulis). MIT MPB'nin bant aralıklarıyla
sınanır; keskin dielektrik kenarı yüzünden yakınsama yavaştır (yüzde altı düzeyinde).
### Geçerlilik sınırı
Sonsuz, kusursuz kristal; gerçek levha kristalde dikey sızıntı ve üretim düzensizliği vardır.
### Kaynaklar
J. D. Joannopoulos ve ark., Photonic Crystals: Molding the Flow of Light, 2. bs. (Princeton, 2008); S. G. Johnson, J. D. Joannopoulos,
Opt. Express 8, 173 (2001); E. Yablonovitch, Phys. Rev. Lett. 58, 2059 (1987).
""", """# Photonics
Guided and trapped light, sources and detectors. SI units.

## Optical fibre
### Model and assumptions
A step-index fibre, cladding of pure silica (Malitson's Sellmeier), relative index difference Δ = (n₁² − n₂²)/(2n₁²) the same at every
wavelength; weak guidance: LP modes. The default is like Corning SMF-28 (core 8.2 µm, Δ = 0.36 %).
### Equations
    NA = √(n₁² − n₂²),  V = π d_core NA/λ;  single mode for V < 2.4048
    LP_lm: u J_{l+1}(u) K_l(w) − w K_{l+1}(w) J_l(u) = 0,  u² + w² = V²;  n_eff = √(n₁² − (uλ/(πd_core))²)
    mode field diameter (Petermann II) MFD = 2√(2∫f²r dr / ∫f'²r dr);  Marcuse: MFD ≈ d_core(0.65 + 1.619V^{−3/2} + 2.879V^{−6})
    dispersion D = −(λ/c) d²n_eff/dλ²  (glass + guide);  splice loss from the overlap integral of two Gaussian modes
    ⚠ limit: weak guidance, step index; no bending loss, no polarisation-mode dispersion
### Derivation
In weak guidance the scalar wave equation gives Bessel J solutions in the core and K in the cladding; continuity of ψ and ψ' sets the
characteristic equation. Group index n_g = n − λ dn/dλ; the dispersion from its derivative with wavelength.
### Numerical method and error
Roots by Brent (a characteristic function without poles, 10⁻¹⁴); dispersion by a five-point finite difference (step 10 nm). Checked against
an independent finite-difference solution and the SMF-28 data sheet: zero dispersion comes out at 1297 nm (data sheet 1304–1324 nm); the
difference is the dispersion of the doped core index.
### Limits of validity
Step index, no bending loss, no polarisation-mode dispersion, no Rayleigh scattering or absorption.
### Sources
D. Gloge, Appl. Opt. 10, 2252 (1971); D. Marcuse, Bell Syst. Tech. J. 56, 703 (1977); A. W. Snyder, J. D. Love, Optical Waveguide Theory
(Chapman & Hall, 1983); Corning SMF-28 data sheet.

## Waveguide
### Model and assumptions
A planar (2D) slab guide: thickness d, core index, two media below and above; TE and TM.
### Equations
    k d − mπ − arctan(c₁γ₁/k) − arctan(c₂γ₂/k) = 0
    k = k₀√(n_c² − n²),  γ_i = k₀√(n² − n_i²);  TE c = 1, TM c_i = (n_c/n_i)²
    ⚠ limit: a planar slab: no confinement from the sides
### Derivation
A cosine in the core, a decaying exponential outside; at the interfaces E_y (TE), or H_y and H_y'/ε (TM), are continuous. The round-trip
phase is a multiple of 2π (transverse resonance).
### Numerical method and error
A Brent root for each mode (10⁻¹⁵); the field shape in closed form. Checked against an independent finite-difference solution.
### Limits of validity
No confinement from the sides: on a real chip (a strip guide) the effective index is lower. No bending or roughness loss.
### Sources
D. Marcuse, Theory of Dielectric Optical Waveguides, 2nd ed. (Academic Press, 1991); K. Okamoto, Fundamentals of Optical Waveguides, 2nd ed.
(Elsevier, 2006) ch. 2.

## Coupler
### Model and assumptions
Two equal slab guides (TE) with a gap g between them; even and odd supermodes.
### Equations
    κ = π(n_even − n_odd)/λ;  power in the second guide P₂ = (κ/s)² sin²(sz),  s = √(κ² + δ²)
    full transfer length L_c = π/(2κ)
    ⚠ limit: planar, lossless, equal guides
### Derivation
The field of the two guides is the sum of the even and odd supermodes; their propagation constants differ, so their phase difference turns
along z and the power goes back and forth between the guides. The same result as coupled-mode theory.
### Numerical method and error
Supermode indices from Brent roots (10⁻¹⁶); P₂ in closed form.
### Limits of validity
Planar, lossless, equal guides.
### Sources
A. Yariv, IEEE J. Quantum Electron. 9, 919 (1973); K. Okamoto (2006) ch. 4.

## Ring resonator
### Model and assumptions
A ring of radius R next to one or two straight guides; power coupling k₁, k₂, loss in dB/cm, group index n_g.
### Equations
    r_i = √(1 − k_i),  a = 10^{−loss·L/20},  L = 2πR,  phase φ = 2πLn_g(1/λ − 1/λ_r)
    through T = |(r₁ − r₂a e^{iφ})/(1 − r₁r₂a e^{iφ})|²;  drop D = (1 − r₁²)(1 − r₂²)a/|1 − r₁r₂a e^{iφ}|²
    FSR = λ²/(n_gL);  finesse ℱ = π/(2 arcsin((1 − x)/(2√x))),  x = r₁r₂a;  Q = ℱλ/FSR;  critical coupling k₁ = 1 − (r₂a)²
    ⚠ limit: one mode, coupling independent of wavelength, no backscattering
### Derivation
The geometric sum of the field circulating in the ring, turn by turn (as in a Fabry–Pérot). At critical coupling what leaks out equals what
is lost in the ring: at resonance the through light vanishes.
### Numerical method and error
Closed formulas.
### Limits of validity
One mode, coupling independent of wavelength; no backscattering (coupling of clockwise and anticlockwise modes) and no thermal shift.
### Sources
A. Yariv, Electron. Lett. 36, 321 (2000); W. Bogaerts et al., Laser Photon. Rev. 6, 47 (2012).

## LED and laser
### Model and assumptions
LED: spontaneous emission in a bulk semiconductor; diode laser: threshold current, slope efficiency, characteristic temperature T₀, direct
modulation (D and K coefficients typical values).
### Equations
    LED spectrum ∝ √(E − E_g) e^{−(E − E_g)/kT};  full width at half maximum 1.795 kT;  λ_g = hc/E_g
    threshold I_th(T) = I_th(300 K) e^{(T − 300)/T₀};  power P = η_d (I − I_th) hc/(λe)
    relaxation f_r = D√(I − I_th);  |H(f)|² = f_r⁴ / [(f_r² − f²)² + (γf/2π)²],  γ = K f_r² + γ₀
    ⚠ limit: a bulk semiconductor; the modulation coefficients are typical values, no heating
### Derivation
Spontaneous emission is the joint density of states √(E − E_g) times the Boltzmann occupation. In a laser the small-signal solution of the
carrier and photon rate equations gives a damped second-order response.
### Numerical method and error
Closed formulas; the bandwidth, the root of |H|² = ½, by Brent.
### Limits of validity
A bulk LED (not a quantum well); the modulation coefficients are typical values. No heating or self-heating.
### Sources
L. A. Coldren, S. W. Corzine, M. L. Mašanović, Diode Lasers and Photonic Integrated Circuits, 2nd ed. (Wiley, 2012) ch. 2, 5; E. F. Schubert,
Light-Emitting Diodes, 2nd ed. (Cambridge, 2006).

## Photodiode
### Model and assumptions
A PIN or avalanche photodiode, a load resistor (or amplifier) and a bandwidth; on–off keying; Gaussian noise.
### Equations
    responsivity ℛ = ηeλ/(hc);  current I = Mℛ P
    shot noise i_s² = 2e(ℛP + I_d)M^{2+x}B;  thermal noise i_t² = 4kTB/R_L
    Q = (I₁ − I₀)/(σ₁ + σ₀);  bit error rate BER = ½ erfc(Q/√2);  quantum limit ½e^{−2n̄} = BER
    ⚠ limit: the Gaussian-noise approximation; no dispersion or interference
### Derivation
Photons arrive as a Poisson process (shot noise); the resistor gives thermal noise (Johnson–Nyquist). The best decision threshold between
the Gaussian distributions of the two levels gives Q.
### Numerical method and error
Closed formulas; the eye diagram from a seeded random bit sequence, a Gaussian receiver filter and noise. Checked by counting errors.
### Limits of validity
The Gaussian-noise approximation (in an avalanche diode the distribution is really not Gaussian); no interference or dispersion.
### Sources
G. P. Agrawal, Fiber-Optic Communication Systems, 4th ed. (Wiley, 2010) ch. 4; S. D. Personick, Bell Syst. Tech. J. 52, 843 (1973).

## Photonic crystal
### Model and assumptions
1D: an infinite stack of two layers. 2D: dielectric rods (ε) on a square or triangular lattice in a background; TM (E along the rods) and TE.
### Equations
    1D: cos(Kd) = cos a cos b − ½(n₁/n₂ + n₂/n₁) sin a sin b,  a = ωn₁d₁/c, b = ωn₂d₂/c;  |cos Kd| > 1 stop band
    quarter-wave stack: Δω/ω₀ = (4/π) arcsin(|n₁ − n₂|/(n₁ + n₂))
    2D TM: |k + G|² e_G = (ω/c)² Σ ε(G − G') e_G'
    ε(G) = f ε_rod + (1 − f) ε_b (G = 0),  2f(ε_rod − ε_b) J₁(|G|r)/(|G|r) (G ≠ 0)
    ⚠ limit: an infinite, perfect crystal; in 2D the plane-wave cut-off gives an error of a few per cent
### Derivation
In a periodic medium Maxwell's equations give Bloch waves; in one dimension the trace of the transfer matrix of a cell, in two dimensions a
plane-wave expansion set up an eigenvalue problem. A stop band is a range of frequencies with no solution at any k.
### Numerical method and error
2D: plane waves with |G| ≤ 7.2·2π, SciPy eigh; for TE the inverse ε matrix (Ho–Chan–Soukoulis). Checked against the band gaps of MIT
MPB; convergence is slow because of the sharp dielectric edge (a level of a few per cent).
### Limits of validity
An infinite, perfect crystal; a real slab crystal has vertical leakage and fabrication disorder.
### Sources
J. D. Joannopoulos et al., Photonic Crystals: Molding the Flow of Light, 2nd ed. (Princeton, 2008); S. G. Johnson, J. D. Joannopoulos,
Opt. Express 8, 173 (2001); E. Yablonovitch, Phys. Rev. Lett. 58, 2059 (1987).
"""),
}
