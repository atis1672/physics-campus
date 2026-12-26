"""Help → Physics and mathematics of the Solid State Physics Laboratory (lab_common.help_window). The equations are those of
solid_lab/phonon.py and solid_lab/bands.py."""

TOPICS = {
    "phonon": ("""# Fononlar
Bir boyutlu zincirde örgü titreşimleri: atomlar yaylarla bağlı, harmonik yaklaşıklık, periyodik sınır (sonsuz zincir) ya da iki
sabit duvar (sonlu zincir). Birimler: yay sabiti K (N/m), kütleler u, örgü sabiti a (nm); ω rad/ps, ν = ω/2π THz.

## Tek atomlu zincir
### Model ve varsayımlar
Eşit M kütleleri, aralarında eşit K yayları, en yakın komşu etkileşimi, küçük titreşim (harmonik). Sıcaklıkta yalnız
fononların ısı sığası (elektron yok).
### Denklemler
    M üₙ = K(uₙ₊₁ − 2uₙ + uₙ₋₁)
    ω(k) = 2√(K/M) |sin(ka/2)|,   −π/a < k ≤ π/a
    ses hızı v = a√(K/M);  grup hızı dω/dk = a√(K/M) cos(ka/2)
    durum yoğunluğu g(ν) = (2/π)/√(ν_max² − ν²),  ν_max = 2√(K/M)/2π  (THz başına, atom başına)
    ısı sığası C/k_B = (1/N) Σ_k x²eˣ/(eˣ − 1)²,  x = ħω(k)/(k_BT);   1B Debye: C/k_B = (T/θ_D)∫₀^{θ_D/T} x²eˣ/(eˣ − 1)² dx
    θ_D = (π/2) ħω_max/k_B
    ⚠ sınır: yalnız en yakın komşu, harmonik yay; gerçek kristalde uzak komşular ve anharmonik terimler dalı değiştirir
Simgeler: uₙ n. atomun yer değiştirmesi (m), k dalga sayısı (1/nm), θ_D Debye sıcaklığı (K).
### Türetme
uₙ = A e^{i(kna − ωt)} denemesi hareket denklemine konunca Mω² = 2K(1 − cos ka) = 4K sin²(ka/2) çıkar. k ve k + 2π/a aynı titreşimi
verdiğinden k birinci Brillouin bölgesinde alınır. Her kip bir kuantum salınıcısıdır; ortalama enerjisinin T'ye türevi Einstein
terimi x²eˣ/(eˣ − 1)²'dir. 1B Debye modeli dağınımı ω = vk ile değiştirir, kesim k_D = π/a: ω_D = vπ/a = (π/2)ω_max.
### Sayısal yöntem ve hata
Her k'de dinamik matris kurulur ve özdeğerleri ω² (NumPy eigvalsh) hesaplanır; kapalı formülle fark makine duyarlığındadır.
g(ν), 20000 noktalı k ızgarasının histogramından; ısı sığası 4000 noktalı ızgarada Einstein terimlerinin toplamıyla. Histogramın
1/√ kenar tekilliği (van Hove) yakınında kutu genişliği kadar sapma olur.
### Geçerlilik sınırı
Harmonik yaklaşıklık: ısıl genleşme, fonon–fonon saçılması ve ısı iletkenliği yok. Yalnız boyuna titreşim, en yakın komşu.
Gerçek katı üç boyutludur; düşük T'de C ∝ T³ olur, burada (1B) C ∝ T.
### Kaynaklar
C. Kittel, Introduction to Solid State Physics, 8. bs. (Wiley, 2005) bölüm 4–5; N. W. Ashcroft, N. D. Mermin, Solid State Physics
(1976) bölüm 22–23; P. Debye, Ann. Phys. 344, 789 (1912).

## İki atomlu zincir
### Model ve varsayımlar
Hücrede M₁ ve M₂ kütleli iki atom, aralarında hep aynı K yayı (örneğin NaCl zinciri: 22.99 u ve 35.45 u). Harmonik, en yakın komşu.
### Denklemler
    M₁ üₙ = K(vₙ + vₙ₋₁ − 2uₙ),   M₂ v̈ₙ = K(uₙ₊₁ + uₙ − 2vₙ)
    ω² = K(1/M₁ + 1/M₂) ∓ K √[(1/M₁ + 1/M₂)² − 4 sin²(ka/2)/(M₁M₂)]
    k = π/a'da aralık: ω_akustik = √(2K/M_büyük),  ω_optik = √(2K/M_küçük);  k = 0'da ω_optik = √(2K(1/M₁ + 1/M₂))
    ⚠ sınır: tek yay sabiti K; gerçek iki atomlu kristalde iki farklı bağ ve üç boyut vardır
### Türetme
uₙ = A e^{i(kna − ωt)}, vₙ = B e^{i(kna − ωt)} konunca A, B için 2×2 doğrusal sistem çıkar; belirleyicinin sıfır olması ω² için ikinci
derece denklemi verir. Eksi kök akustik dal (k → 0'da ω → 0, atomlar aynı yönde), artı kök optik dal (atomlar zıt yönde, iyonik
kristalde ışıkla etkileşir).
### Sayısal yöntem ve hata
2×2 dinamik matris (kütleyle ağırlıklandırılmış, Hermitsel) her k'de NumPy ile köşegenleştirilir; kapalı formülle fark makine
duyarlığında. Durum yoğunluğu ve ısı sığası tek atomlu zincirdeki gibi; hücre başına iki dal.
### Geçerlilik sınırı
Tek yay sabiti; gerçek iyonik kristalde uzun erimli Coulomb etkileşimi ve kutuplanma optik dalı değiştirir (LO–TO ayrılması).
Boyuna titreşim, bir boyut.
### Kaynaklar
C. Kittel (2005) bölüm 4; M. Born, K. Huang, Dynamical Theory of Crystal Lattices (Oxford, 1954).

## Sonlu zincir: kipler
### Model ve varsayımlar
n eşit kütle iki sabit duvar arasında, n + 1 eşit K yayı. Duran dalgalar (normal kipler).
### Denklemler
    M ü = −K T u,   T = üç köşegenli (2 köşegende, −1 yanlarda)
    ω_j = 2√(K/M) sin(jπ / (2(n + 1))),   j = 1 … n
    kip biçimi u_l ∝ sin(jπl/(n + 1)),   l = 1 … n
    ⚠ sınır: sabit uçlar; serbest uçta kipler ve frekanslar farklıdır
### Türetme
Duvarlar u₀ = u_{n+1} = 0 koşulunu koyar; sonsuz zincirin dalgaları bu koşulu yalnız k_j = jπ/((n + 1)a)'da sağlar. Tek atomlu
dağınım bu k'lerde örneklenince ω_j çıkar. n → ∞'da kipler sürekli dağınım eğrisine yerleşir.
### Sayısal yöntem ve hata
Üç köşegenli simetrik matrisin özdeğer ve özvektörleri SciPy eigh_tridiagonal (LAPACK) ile; kesin formülle fark makine
duyarlığında. Animasyon her kipi kendi ω_j'si ile salındırır.
### Geçerlilik sınırı
Harmonik, sönümsüz; gerçek bir nanoyapıda yüzey atomlarının yay sabitleri farklıdır.
### Kaynaklar
A. P. French, Vibrations and Waves (Norton, 1971) bölüm 5; C. Kittel (2005) bölüm 4.
""", """# Phonons
Lattice vibrations of a one-dimensional chain: atoms joined by springs, harmonic approximation, periodic boundary (an infinite
chain) or two fixed walls (a finite chain). Units: spring constant K (N/m), masses in u, lattice constant a (nm); ω in rad/ps,
ν = ω/2π in THz.

## Monatomic chain
### Model and assumptions
Equal masses M, equal springs K between them, nearest-neighbour interaction, small vibrations (harmonic). The heat capacity is
that of the phonons alone (no electrons).
### Equations
    M üₙ = K(uₙ₊₁ − 2uₙ + uₙ₋₁)
    ω(k) = 2√(K/M) |sin(ka/2)|,   −π/a < k ≤ π/a
    sound speed v = a√(K/M);  group velocity dω/dk = a√(K/M) cos(ka/2)
    density of states g(ν) = (2/π)/√(ν_max² − ν²),  ν_max = 2√(K/M)/2π  (per THz per atom)
    heat capacity C/k_B = (1/N) Σ_k x²eˣ/(eˣ − 1)²,  x = ħω(k)/(k_BT);   1D Debye: C/k_B = (T/θ_D)∫₀^{θ_D/T} x²eˣ/(eˣ − 1)² dx
    θ_D = (π/2) ħω_max/k_B
    ⚠ limit: nearest neighbours only, harmonic springs; in a real crystal distant neighbours and anharmonic terms change the branch
Symbols: uₙ displacement of atom n (m), k wavenumber (1/nm), θ_D Debye temperature (K).
### Derivation
Putting uₙ = A e^{i(kna − ωt)} into the equation of motion gives Mω² = 2K(1 − cos ka) = 4K sin²(ka/2). k and k + 2π/a describe the same
vibration, so k is taken in the first Brillouin zone. Each mode is a quantum oscillator; the temperature derivative of its mean
energy is the Einstein term x²eˣ/(eˣ − 1)². The 1D Debye model replaces the dispersion by ω = vk with the cut k_D = π/a:
ω_D = vπ/a = (π/2)ω_max.
### Numerical method and error
At each k the dynamical matrix is built and its eigenvalues ω² are computed (NumPy eigvalsh); the difference from the closed formula
is at machine precision. g(ν) from a histogram of a 20000-point k grid; the heat capacity as a sum of Einstein terms on a 4000-point
grid. Near the 1/√ edge singularity (van Hove) the histogram departs by about one bin width.
### Limits of validity
Harmonic approximation: no thermal expansion, no phonon–phonon scattering, no heat conduction. Longitudinal vibration only,
nearest neighbours. A real solid is three-dimensional; at low T, C ∝ T³ there, while here (1D) C ∝ T.
### Sources
C. Kittel, Introduction to Solid State Physics, 8th ed. (Wiley, 2005) ch. 4–5; N. W. Ashcroft, N. D. Mermin, Solid State Physics
(1976) ch. 22–23; P. Debye, Ann. Phys. 344, 789 (1912).

## Diatomic chain
### Model and assumptions
Two atoms of masses M₁ and M₂ in the cell, the same spring K everywhere (for example a NaCl chain: 22.99 u and 35.45 u). Harmonic,
nearest neighbours.
### Equations
    M₁ üₙ = K(vₙ + vₙ₋₁ − 2uₙ),   M₂ v̈ₙ = K(uₙ₊₁ + uₙ − 2vₙ)
    ω² = K(1/M₁ + 1/M₂) ∓ K √[(1/M₁ + 1/M₂)² − 4 sin²(ka/2)/(M₁M₂)]
    gap at k = π/a: ω_acoustic = √(2K/M_heavy),  ω_optical = √(2K/M_light);  at k = 0, ω_optical = √(2K(1/M₁ + 1/M₂))
    ⚠ limit: a single spring constant K; a real two-atom crystal has two different bonds and three dimensions
### Derivation
With uₙ = A e^{i(kna − ωt)}, vₙ = B e^{i(kna − ωt)} one gets a 2×2 linear system for A and B; setting its determinant to zero gives a
quadratic in ω². The minus root is the acoustic branch (ω → 0 as k → 0, atoms moving together), the plus root the optical branch
(atoms moving against each other, coupling to light in an ionic crystal).
### Numerical method and error
The 2×2 dynamical matrix (mass weighted, Hermitian) is diagonalised at each k with NumPy; it agrees with the closed formula to machine
precision. Density of states and heat capacity as for the monatomic chain, with two branches per cell.
### Limits of validity
One spring constant; in a real ionic crystal the long-range Coulomb interaction and polarisation change the optical branch (LO–TO
splitting). Longitudinal vibration, one dimension.
### Sources
C. Kittel (2005) ch. 4; M. Born, K. Huang, Dynamical Theory of Crystal Lattices (Oxford, 1954).

## Finite chain: modes
### Model and assumptions
n equal masses between two fixed walls, n + 1 equal springs K. Standing waves (normal modes).
### Equations
    M ü = −K T u,   T = tridiagonal (2 on the diagonal, −1 beside it)
    ω_j = 2√(K/M) sin(jπ / (2(n + 1))),   j = 1 … n
    mode shape u_l ∝ sin(jπl/(n + 1)),   l = 1 … n
    ⚠ limit: fixed ends; with free ends the modes and frequencies differ
### Derivation
The walls impose u₀ = u_{n+1} = 0; the waves of the infinite chain meet this only for k_j = jπ/((n + 1)a). Sampling the monatomic
dispersion at these k gives ω_j. As n → ∞ the modes fill the continuous dispersion curve.
### Numerical method and error
Eigenvalues and eigenvectors of the symmetric tridiagonal matrix with SciPy's eigh_tridiagonal (LAPACK); they agree with the exact
formula to machine precision. The animation lets each mode oscillate at its own ω_j.
### Limits of validity
Harmonic, undamped; in a real nanostructure the springs of the surface atoms differ.
### Sources
A. P. French, Vibrations and Waves (Norton, 1971) ch. 5; C. Kittel (2005) ch. 4.
"""),
    "bands": ("""# Elektron bantları
Periyodik potansiyelde bağımsız elektronlar: Bloch kuramı. Birimler: x nm, E eV, kütle elektron kütlesi; ħ²/(2mₑ) = 0.0380998 eV·nm²
(CODATA 2018).

## Kronig–Penney zinciri
### Model ve varsayımlar
a periyotlu bir boyutlu zincir: her hücrede genişliği b, yüksekliği V₀ olan dikdörtgen engel, aradaki kuyuda V = 0. Elektronlar
etkileşmez, etkin kütle m.
### Denklemler
    −(ħ²/2m) ψ'' + V(x) ψ = E ψ,   ψ_k(x + a) = e^{ika} ψ_k(x)   (Bloch)
    cos(ka) = f(E):  E < V₀:  f = cos(αw) cosh(βb) + (β² − α²)/(2αβ) sin(αw) sinh(βb)
                     E > V₀:  f = cos(αw) cos(β'b) − (α² + β'²)/(2αβ') sin(αw) sin(β'b)
    α = √(2mE)/ħ,  β = √(2m(V₀ − E))/ħ,  β' = √(2m(E − V₀))/ħ,  w = a − b
    düzlem dalga: H_GG' = (ħ²/2m)(k + G)² δ_GG' + V(G − G'),  V(G) = V₀ (b/a) sin(Gb/2)/(Gb/2),  G = 2πn/a
    neredeyse serbest elektron: n. bant aralığı ≈ 2|V(G_n)|
    ⚠ sınır: bağımsız elektronlar, keskin kenarlı engel ve tek boyut; elektron–elektron etkileşmesi ve kafes titreşimi yok
### Türetme
Kuyuda ve engelde ψ düzlem dalga ya da üstel; arayüzlerde ψ ve ψ' sürekli. Bir hücrenin aktarım matrisinin izi 2 cos(ka)'ya eşit
olmalıdır (Bloch koşulu); bu f(E)'yi verir. |f(E)| ≤ 1 olan enerjiler izinli bantlardır, |f| > 1 olanlar yasak aralıklar.
Düzlem dalga yolunda ψ = Σ_G c_G e^{i(k+G)x} Schrödinger denklemine konur; zayıf potansiyelde birinci mertebe tedirgeme bölge
kenarında 2|V(G)| aralığını verir.
### Sayısal yöntem ve hata
Bantlar iki bağımsız yolla: (1) 161 düzlem dalgalı Hermitsel matrisin özdeğerleri (NumPy eigvalsh); (2) cos(ka) = f(E)'nin kökleri
Brent yöntemiyle, bant kenarları |f| = 1 geçişlerinden. Basamaklı potansiyelin Fourier katsayıları 1/G ile azaldığından düzlem dalga
hatası dalga sayısının yaklaşık küpüyle düşer: varsayılan ayarda iki yol 10⁻⁷–10⁻⁶ eV içinde uyar. Gösterilen |ψ_k(x)|²
düzlem dalga özvektöründen, hücre başına 1'e normalize. Canlandırmada |ψ_k|² durağan durum olduğu için zamanla değişmez; yalnız
Re[ψ_k e^{−iEt/ħ}] döner (ince çizgi).
### Geçerlilik sınırı
Bir boyut, tek elektron, etkileşme yok, dikdörtgen potansiyel; gerçek kristalde potansiyel öz-uyumlu hesaplanır (DFT). Durağan
durumda |ψ|² zamanla değişmez.
### Kaynaklar
R. de L. Kronig, W. G. Penney, Proc. R. Soc. A 130, 499 (1931); N. W. Ashcroft, N. D. Mermin (1976) bölüm 8–9; C. Kittel (2005)
bölüm 7.

## Grafen (sıkı bağ)
### Model ve varsayımlar
Bal peteği örgüsü, iki alt örgü (A, B), her C atomunda bir p_z orbitali, yalnız en yakın komşu atlaması t (varsayılan 2.8 eV),
C–C uzaklığı a = 0.142 nm, örtüşme yok, spin ayrı sayılmaz.
### Denklemler
    H(k) = [[ε, −t f(k)], [−t f*(k), ε]],   f(k) = Σ_δ e^{ik·δ}  (üç komşu vektörü δ)
    E±(k) = ε ± t √(3 + 2cos(√3 k_y a) + 4cos(√3 k_y a/2) cos(3k_x a/2))
    K noktasında f = 0: Dirac konisi E ≈ ± ħv_F |q|,  v_F = 3ta/(2ħ)
    sıfır yakınında durum yoğunluğu g(E) = A_hücre |E| / (π (ħv_F)²),  A_hücre = (3√3/2) a²   (hücre başına, spin yok)
    ⚠ sınır: yalnız en yakın komşu t; ikinci komşu (t') elektron–deşik simetrisini bozar, burada yok
### Türetme
Bloch toplamlarıyla iki alt örgünün 2×2 Hamiltonyeni çıkar; |f|² açılınca kapalı formül gelir. K = (2π/3a)(1, 1/√3) çevresinde f
birinci mertebeye açılır: |f| ≈ (3a/2)|q|, buradan E = ±(3ta/2)|q|, yani v_F = 3ta/(2ħ) ≈ 9×10⁵ m/s. İki vadi (K, K') ve
doğrusal dağınım durum yoğunluğunu |E| ile orantılı yapar.
### Sayısal yöntem ve hata
Γ–M–K–Γ yolunda 2×2 matris NumPy ile köşegenleştirilir, kapalı formülle karşılaştırılır (makine duyarlığı). Durum yoğunluğu ters
örgü hücresinde 600×600 ızgaradan histogram; |E| < t'de doğrusal yasayla karşılaştırılır, van Hove tekilliği E = ±t'de. Resim: E₊ ve E₋ yüzeyleri
Brillouin bölgesinden biraz geniş bir diskte (kutupsal ızgara) 3B, fareyle döndürülür; Γ–M–K–Γ yolu yüzeylerin üstünde.
### Geçerlilik sınırı
Yalnız en yakın komşu: elektron–deşik simetrisi tam; gerçekte ikinci komşu (t' ≈ 0.1 t) ve örtüşme bunu bozar. Spin–yörünge,
etkileşme ve alttaş etkisi yok.
### Kaynaklar
P. R. Wallace, Phys. Rev. 71, 622 (1947); A. H. Castro Neto ve ark., Rev. Mod. Phys. 81, 109 (2009).

## İki atlamalı zincir (SSH)
### Model ve varsayımlar
Hücrede iki site; hücre içi atlama t₁, hücreler arası t₂ (Su–Schrieffer–Heeger), yerinde enerji sıfır, spin yok. Sonsuz zincir
(bantlar) ve n hücreli açık zincir (uç durumları).
### Denklemler
    H(k) = [[0, −q(k)], [−q*(k), 0]],  q(k) = t₁ + t₂ e^{−ika}
    E±(k) = ± √(t₁² + t₂² + 2t₁t₂ cos ka);   aralık 2|t₁ − t₂|
    sarım sayısı ν = (1/2π) ∮ d arg q(k):  t₁ < t₂ ise 1 (topolojik), t₁ > t₂ ise 0
    uç durumu: E ≈ 0, genliği hücre başına (t₁/t₂) oranıyla azalır, |ψ|² ∝ (t₁/t₂)^{2j}
    ⚠ sınır: tek parçacık, düzensizlik yok; uç durumu yalnız kiral simetri (yerinde enerji sıfır) korunurken sıfır enerjidedir
### Türetme
Bloch dönüşümüyle 2×2 Hamiltonyen; özdeğerleri ±|q|. Kiral simetri (alt örgüler arası yalnız atlama) özdeğerleri ± çiftler; açık
zincirde t₁ < t₂ iken E = 0'da iki çözüm vardır: bir alt örgüde, uçtan içeri (−t₁/t₂)^j ile sönen durum. Kapalı formülle tam olarak
E = 0 sonsuz zincirde; sonlu zincirde iki uç durumu ~ (t₁/t₂)^n kadar ayrılır.
### Sayısal yöntem ve hata
Bantlar her k'de 2×2 matristen (NumPy), kapalı formülle karşılaştırılır. Açık zincirin 2n×2n üç köşegenli Hamiltonyeni SciPy
eigh_tridiagonal ile; sıfıra en yakın durum uç durumu olarak gösterilir, |ψ|² logaritmik eksende üstel sönümü gösterir.
Zaman gelişimi: ilk atoma konan elektron ψ(τ) = Σ_n e^{−iE_nτ/ħ} ⟨n|ψ₀⟩ |n⟩ ile özvektörlerden kesin (adım hatası yok);
topolojik evrede bir kısmı uç durumunda kalır, ilk dört atomdaki pay canlandırmada yazılır.
### Geçerlilik sınırı
Etkileşmeyen elektronlar; poliasetilende örgü bozulması (Peierls) ve elektron–fonon bağlaşımı modeli ilk ortaya çıkardı, burada
atlamalar sabit verilir. Düzensizlik yok.
### Kaynaklar
W. P. Su, J. R. Schrieffer, A. J. Heeger, Phys. Rev. Lett. 42, 1698 (1979); J. K. Asbóth, L. Oroszlány, A. Pályi, A Short Course on
Topological Insulators (Springer, 2016) bölüm 1.
""", """# Electron bands
Independent electrons in a periodic potential: Bloch theory. Units: x in nm, E in eV, mass in electron masses;
ħ²/(2mₑ) = 0.0380998 eV·nm² (CODATA 2018).

## Kronig–Penney chain
### Model and assumptions
A one-dimensional chain of period a: in each cell a square barrier of width b and height V₀, V = 0 in the well between. The electrons
do not interact; effective mass m.
### Equations
    −(ħ²/2m) ψ'' + V(x) ψ = E ψ,   ψ_k(x + a) = e^{ika} ψ_k(x)   (Bloch)
    cos(ka) = f(E):  E < V₀:  f = cos(αw) cosh(βb) + (β² − α²)/(2αβ) sin(αw) sinh(βb)
                     E > V₀:  f = cos(αw) cos(β'b) − (α² + β'²)/(2αβ') sin(αw) sin(β'b)
    α = √(2mE)/ħ,  β = √(2m(V₀ − E))/ħ,  β' = √(2m(E − V₀))/ħ,  w = a − b
    plane waves: H_GG' = (ħ²/2m)(k + G)² δ_GG' + V(G − G'),  V(G) = V₀ (b/a) sin(Gb/2)/(Gb/2),  G = 2πn/a
    nearly free electrons: gap n ≈ 2|V(G_n)|
    ⚠ limit: independent electrons, sharp-edged barriers and one dimension; no electron–electron interaction and no lattice vibrations
### Derivation
In the well and in the barrier ψ is a plane wave or an exponential; at the interfaces ψ and ψ' are continuous. The trace of the
transfer matrix of one cell must equal 2 cos(ka) (the Bloch condition); this gives f(E). Energies with |f(E)| ≤ 1 are allowed
bands, those with |f| > 1 gaps. On the plane-wave route ψ = Σ_G c_G e^{i(k+G)x} is put into the Schrödinger equation; in a weak
potential first-order perturbation gives the gap 2|V(G)| at the zone edge.
### Numerical method and error
The bands by two independent routes: (1) eigenvalues of the Hermitian matrix of 161 plane waves (NumPy eigvalsh); (2) roots of
cos(ka) = f(E) by Brent's method, band edges from the crossings of |f| = 1. The Fourier coefficients of a step potential fall as 1/G,
so the plane-wave error falls roughly as the cube of the number of waves: with the default settings the two routes agree within
10⁻⁷–10⁻⁶ eV. The |ψ_k(x)|² shown comes from the plane-wave eigenvector, normalised to 1 per cell. In the animation |ψ_k|² does not change with time, as it
belongs to a stationary state; only Re[ψ_k e^{−iEt/ħ}] turns (thin line).
### Limits of validity
One dimension, one electron, no interaction, a square potential; in a real crystal the potential is computed self-consistently
(DFT). In a stationary state |ψ|² does not change in time.
### Sources
R. de L. Kronig, W. G. Penney, Proc. R. Soc. A 130, 499 (1931); N. W. Ashcroft, N. D. Mermin (1976) ch. 8–9; C. Kittel (2005) ch. 7.

## Graphene (tight binding)
### Model and assumptions
Honeycomb lattice, two sublattices (A, B), one p_z orbital per C atom, nearest-neighbour hopping t only (default 2.8 eV), C–C
distance a = 0.142 nm, no overlap, spin not counted separately.
### Equations
    H(k) = [[ε, −t f(k)], [−t f*(k), ε]],   f(k) = Σ_δ e^{ik·δ}  (three neighbour vectors δ)
    E±(k) = ε ± t √(3 + 2cos(√3 k_y a) + 4cos(√3 k_y a/2) cos(3k_x a/2))
    at K, f = 0: the Dirac cone E ≈ ± ħv_F |q|,  v_F = 3ta/(2ħ)
    density of states near zero g(E) = A_cell |E| / (π (ħv_F)²),  A_cell = (3√3/2) a²   (per cell, no spin)
    ⚠ limit: nearest neighbour t only; a second neighbour (t') breaks electron–hole symmetry and is left out
### Derivation
Bloch sums over the two sublattices give the 2×2 Hamiltonian; expanding |f|² gives the closed form. Around K = (2π/3a)(1, 1/√3), f is
expanded to first order: |f| ≈ (3a/2)|q|, so E = ±(3ta/2)|q|, that is v_F = 3ta/(2ħ) ≈ 9×10⁵ m/s. Two valleys (K, K') and
the linear dispersion make the density of states proportional to |E|.
### Numerical method and error
Along Γ–M–K–Γ the 2×2 matrix is diagonalised with NumPy and compared with the closed form (machine precision). The density of states
is a histogram over a 600×600 grid in the reciprocal cell; for |E| < t it is compared with the linear law, the van Hove singularity
sits at E = ±t. Picture: the surfaces E₊ and E₋ in 3D over a disc a little larger than the Brillouin zone (a polar grid), turned
with the mouse; the path Γ–M–K–Γ lies on them.
### Limits of validity
Nearest neighbours only: exact electron–hole symmetry, which second neighbours (t' ≈ 0.1 t) and overlap break in reality. No
spin–orbit coupling, interaction or substrate.
### Sources
P. R. Wallace, Phys. Rev. 71, 622 (1947); A. H. Castro Neto et al., Rev. Mod. Phys. 81, 109 (2009).

## Chain with two hoppings (SSH)
### Model and assumptions
Two sites per cell; hopping t₁ inside the cell, t₂ between cells (Su–Schrieffer–Heeger), zero on-site energy, no spin. An infinite
chain (bands) and an open chain of n cells (end states).
### Equations
    H(k) = [[0, −q(k)], [−q*(k), 0]],  q(k) = t₁ + t₂ e^{−ika}
    E±(k) = ± √(t₁² + t₂² + 2t₁t₂ cos ka);   gap 2|t₁ − t₂|
    winding number ν = (1/2π) ∮ d arg q(k):  1 for t₁ < t₂ (topological), 0 for t₁ > t₂
    end state: E ≈ 0, amplitude falling by t₁/t₂ per cell, |ψ|² ∝ (t₁/t₂)^{2j}
    ⚠ limit: one particle, no disorder; the end state sits at zero energy only while chiral symmetry (zero on-site energy) holds
### Derivation
The Bloch transform gives a 2×2 Hamiltonian with eigenvalues ±|q|. Chiral symmetry (hopping only between the sublattices) pairs the
eigenvalues as ±; in an open chain with t₁ < t₂ there are solutions at E = 0: on one sublattice, decaying from the end inward as
(−t₁/t₂)^j. E = 0 is exact for a semi-infinite chain; in a finite chain the two end states split by about (t₁/t₂)^n.
### Numerical method and error
The bands from the 2×2 matrix at each k (NumPy), compared with the closed form. The 2n×2n tridiagonal Hamiltonian of the open chain
with SciPy's eigh_tridiagonal; the state closest to zero is shown as the end state, |ψ|² on a logarithmic axis shows its exponential
decay. Time evolution: an electron put on the first atom, ψ(τ) = Σ_n e^{−iE_nτ/ħ} ⟨n|ψ₀⟩ |n⟩, exact from the eigenvectors (no
step error); in the topological phase part of it stays in the end state, and the share on the first four atoms is written in the
animation.
### Limits of validity
Non-interacting electrons; in polyacetylene the model came from the lattice distortion (Peierls) and electron–phonon coupling, here
the hoppings are given. No disorder.
### Sources
W. P. Su, J. R. Schrieffer, A. J. Heeger, Phys. Rev. Lett. 42, 1698 (1979); J. K. Asbóth, L. Oroszlány, A. Pályi, A Short Course on
Topological Insulators (Springer, 2016) ch. 1.
"""),
}
