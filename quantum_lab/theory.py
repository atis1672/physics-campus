"""Help → Physics and mathematics of the Quantum Physics Laboratory (lab_common.help_window). The equations are those of
quantum_lab/schro.py."""

TOPICS = {
    "bound": ("""# Bağlı durumlar
Bir boyutlu zamandan bağımsız Schrödinger denklemi, tek parçacık. Birimler: x nm, E eV, kütle elektron kütlesi;
ħ²/(2mₑ) = 0.0380998 eV·nm², ħ = 0.658212 eV·fs (CODATA 2018). Bütün potansiyeller aynı sonlu fark çözücüsüyle çözülür.

## Sonsuz kuyu
### Model ve varsayımlar
0 < x < L aralığında V = 0, dışarıda sonsuz duvar (ψ = 0). Kütle m.
### Denklemler
    −(ħ²/2m) ψ'' + V(x) ψ = E ψ
    E_n = (ħ²/2m)(nπ/L)²,  ψ_n = √(2/L) sin(nπx/L),  n = 1, 2, …
    üst üste binme Ψ = (ψ₁ + ψ₂)/√2:  ⟨x⟩(t) = ½(x₁₁ + x₂₂) + x₁₂ cos((E₂ − E₁)t/ħ)
    ⚠ sınır: sonsuz yüksek duvarlar ideal bir sınırdır; gerçek kuyuda dalga işlevi duvara sızar ve düzeyler biraz aşağıdadır
### Türetme
Kuyuda ψ = A sin kx + B cos kx; ψ(0) = 0 B = 0'ı, ψ(L) = 0 kL = nπ'yi verir. Enerji ħ²k²/2m. Durağan durumların toplamında her terim
e^{−iE_nt/ħ} ile döner; ⟨x⟩'teki çapraz terim fark frekansıyla salınır.
### Sayısal yöntem ve hata
Pencere içinde 3000 iç nokta, uçlarda ψ = 0; ψ'' üç noktalı farkla, böylece Hamiltonyen üç köşegenli simetrik matris olur ve en
alttaki n özdeğer SciPy eigh_tridiagonal (LAPACK) ile bulunur. Her noktanın potansiyeli hücresi üzerinden ortalanır (16 örnek).
Hata h² ile düşer; N ve 2N + 1 noktalı iki ızgaranın enerjileri Richardson ile birleştirilir: E = (4E_{h/2} − E_h)/3, kalan hata
h⁴ mertebesi (kesin sonuçtan ~10⁻⁹ bağıl). Yumuşak uçlu potansiyellerde pencere, gösterilen durumların kuyruğu 10⁻⁷'nin altına
inene kadar genişletilir. ⟨x⟩(t) kapalı biçimde ve ayrıca Crank–Nicolson ile zamanda ilerletilerek bağımsız sınanır.
### Geçerlilik sınırı
Tek parçacık, göreli olmayan, spin yok; sonsuz duvar bir idealleştirmedir (gerçek kuyunun derinliği sonludur: sonraki deney).
### Kaynaklar
D. J. Griffiths, D. F. Schroeter, Introduction to Quantum Mechanics, 3. bs. (Cambridge, 2018) bölüm 2; L. F. Richardson,
Phil. Trans. R. Soc. A 226, 299 (1927).

## Sonlu kare kuyu
### Model ve varsayımlar
|x| ≤ a/2'de V = 0, dışarıda V = V₀ (genişlik a, derinlik V₀). E < V₀ olan durumlar bağlıdır.
### Denklemler
    k = √(2mE)/ħ,  κ = √(2m(V₀ − E))/ħ,  z = ka/2,  z₀ = (a/2)√(2mV₀)/ħ
    çift durumlar: z tan z = √(z₀² − z²);   tek durumlar: −z cot z = √(z₀² − z²)
    bağlı durum sayısı = ⌈2z₀/π⌉ (en az bir)
    ⚠ sınır: tek parçacık, sabit etkin kütle; heteroyapıda kütle katmandan katmana değişir (BenDaniel–Duke koşulu burada yok)
### Türetme
İçeride kosinüs/sinüs, dışarıda e^{−κ|x|}; x = a/2'de ψ ve ψ' sürekli. Oran ψ'/ψ eşitlenince k tan(ka/2) = κ (çift) ve −k cot(ka/2) = κ
(tek) çıkar; k² + κ² = 2mV₀/ħ² ile birlikte transandantal denklemler. Her çözüm z'nin kendi π/2 aralığında bir köktür.
### Sayısal yöntem ve hata
Sonlu farklar (sonsuz kuyudaki gibi); kuyu kenarları iki ızgaranın da noktalarına denk getirilir ve oradaki hücre ortalaması V₀/2
olur, böylece hata h² ile düşer ve Richardson işe yarar. Kesin enerjiler transandantal denklemlerin kökleri, Brent yöntemiyle (10⁻¹⁴).
### Geçerlilik sınırı
Keskin basamaklı potansiyel; gerçek yarı iletken kuantum kuyusunda kenarlar yumuşaktır ve etkin kütle iki tarafta farklıdır.
### Kaynaklar
D. J. Griffiths, D. F. Schroeter (2018) §2.6; C. Cohen-Tannoudji, B. Diu, F. Laloë, Quantum Mechanics (Wiley, 1977) bölüm I.

## Harmonik salınıcı
### Model ve varsayımlar
V = ½mω²x², ħω verilir (eV).
### Denklemler
    E_n = ħω(n + ½),   ψ_n ∝ H_n(x/x₀) e^{−x²/(2x₀²)},  x₀ = √(ħ/(mω))
    kodda V = k x², k = (ħω)²/(4 ħ²/2m)
    ⚠ sınır: x² potansiyeli her yerde geçerlidir; gerçek bağlarda büyük genlikte anharmonik terimler başlar
### Türetme
Merdiven işlemcileri a = (x/x₀ + i x₀ p/ħ)/√2 ile H = ħω(a†a + ½); a ψ₀ = 0 Gauss taban durumunu, a† uygulamak üst düzeyleri verir.
Düzeyler eşit aralıklıdır.
### Sayısal yöntem ve hata
Sonlu farklar ve Richardson (sonsuz kuyudaki gibi); pencere en üst gösterilen düzeyin dönüm noktasının 1.8 katı artı altı x₀.
Kesin sonuçtan bağıl fark ~10⁻⁹.
### Geçerlilik sınırı
Gerçek bağlar anharmoniktir: yüksek düzeylerde aralık daralır (Morse deneyine bakın).
### Kaynaklar
D. J. Griffiths, D. F. Schroeter (2018) §2.3; P. A. M. Dirac, The Principles of Quantum Mechanics (Oxford, 1930).

## Çift kuyu
### Model ve varsayımlar
V = V₀((x/b)² − 1)²: minimumlar x = ±b'de, ortada V₀ yüksekliğinde engel.
### Denklemler
    düzeyler çiftler hâlinde: ΔE = E₁ − E₀ (tünelleme yarılması)
    bir kuyudan ötekine geçiş süresi τ = h/(2ΔE)
    (ψ₀ + ψ₁)/√2 soldaki kuyuda yerelleşir, ⟨x⟩(t) = ½(x₀₀ + x₁₁) + x₀₁ cos(ΔE t/ħ)
    ⚠ sınır: iki düzey yaklaşımı yalnız ΔE ≪ engel yüksekliğinde; üst düzeyler çift oluşturmaz
### Türetme
Engel yüksekken her kuyunun taban durumu φ_L, φ_R neredeyse aynı enerjidedir; tünelleme onları bağlar ve simetrik
(φ_L + φ_R)/√2 ile antisimetrik (φ_L − φ_R)/√2 durumlara ΔE kadar ayırır. φ_L = (ψ₀ + ψ₁)/√2 durağan değildir; parçacık τ = πħ/ΔE
sürede öteki kuyuya geçer. ΔE engelin altında WKB ile ~ e^{−∫κ dx} gibi üstel küçülür.
### Sayısal yöntem ve hata
Sonlu farklar ve Richardson. Bu potansiyelin kapalı çözümü yoktur; program kesin değer göstermez, ızgara iki katına çıkınca
değişmeyen basamakları raporlar. Çok yüksek engelde ΔE makine duyarlığına yaklaşabilir.
### Geçerlilik sınırı
Bir boyut; amonyak molekülünün azot devinimi gibi gerçek örnekler çok boyutludur ve titreşimle bağlaşır.
### Kaynaklar
E. Merzbacher, Quantum Mechanics, 3. bs. (Wiley, 1998) bölüm 8; R. P. Feynman, Lectures on Physics III bölüm 8–9.

## Morse salınıcısı (H₂)
### Model ve varsayımlar
V = D(1 − e^{−αx})², x bağ uzunluğunun dengeden sapması. H₂ için D = 4.7446 eV (D_e), α = 19.449 nm⁻¹, indirgenmiş kütle
μ = 918.58 mₑ (hidrojen atomunun yarısı). Dönme yok.
### Denklemler
    ħω = αħ√(2D/μ),   E_n = ħω(n + ½) − [ħω(n + ½)]²/(4D)
    bağlı düzeyler n < λ − ½,  λ = √(2μD)/(αħ)
    ayrışma enerjisi D₀ = D − E₀
    ⚠ sınır: tek boyutlu titreşim, dönme ve Born–Oppenheimer düzeltmeleri yok; ölçülen H₂ düzeyleriyle fark üst düzeylerde büyür
### Türetme
Morse potansiyeli için Schrödinger denklemi y = 2λe^{−αx} değişkeniyle Laguerre denklemine dönüşür; düzeyler kesin olarak ikinci
derece polinom çıkar. Küçük x'te V ≈ Dα²x², yani harmonik sınır ħω = αħ√(2D/μ).
### Sayısal yöntem ve hata
Sonlu farklar ve Richardson; pencere dik tarafta V = 25D'ye, uzakta 30/α'ya kadar. Kesin sonuçtan bağıl fark ~10⁻⁹.
### Geçerlilik sınırı
Gerçek H₂ potansiyeli Morse değildir; ölçülmüş düzeylerden (ω_e, ω_ex_e) sapmalar üst düzeylerde büyür. Born–Oppenheimer
yaklaşıklığı, dönme ve göreli düzeltmeler yok.
### Kaynaklar
P. M. Morse, Phys. Rev. 34, 57 (1929); K. P. Huber, G. Herzberg, Constants of Diatomic Molecules (Van Nostrand, 1979);
NIST Chemistry WebBook, H₂.

## Doğrusal potansiyel (duvar + alan)
### Model ve varsayımlar
x < 0'da sonsuz duvar, x > 0'da V = F x (düzgün kuvvet F, eV/nm): yerçekiminde zıplayan nötron ya da yüzeye bastırılan elektron.
### Denklemler
    ψ_n(x) ∝ Ai(x/ℓ − a_n),  ℓ = (ħ²/(2mF))^{1/3}
    E_n = (ħ²F²/2m)^{1/3} a_n,  a_n Airy işlevinin n. sıfırının mutlak değeri (2.338, 4.088, 5.521, …)
    WKB: E_n ≈ (ħ²F²/2m)^{1/3} [3π(n − ¼)/2]^{2/3}
    ⚠ sınır: sonsuz duvar ve düzgün alan; WKB formülü n = 1'de %1'e yakın sapar
### Türetme
ξ = x/ℓ − E/(Fℓ) değişkeniyle denklem ψ'' = ξψ, Airy denklemi olur; sonsuzda sönen çözüm Ai(ξ). Duvarda ψ(0) = 0 koşulu E'yi Ai'nin
sıfırlarına bağlar.
### Sayısal yöntem ve hata
Sonlu farklar ve Richardson; duvar sert uç, sağ uç dönüm noktasının ötesine yeterince uzak. Airy sıfırları SciPy ai_zeros ile.
Bağıl fark ~10⁻⁹.
### Geçerlilik sınırı
Mükemmel duvar ve düzgün alan; gerçek yüzeyde görüntü yükü potansiyeli ve pürüz vardır.
### Kaynaklar
D. J. Griffiths, D. F. Schroeter (2018) problem 2.63 ve §9; V. V. Nesvizhevsky ve ark., Nature 415, 297 (2002); M. Abramowitz,
I. A. Stegun, Handbook of Mathematical Functions (1964) §10.4.
""", """# Bound states
The one-dimensional time-independent Schrödinger equation, one particle. Units: x in nm, E in eV, mass in electron masses;
ħ²/(2mₑ) = 0.0380998 eV·nm², ħ = 0.658212 eV·fs (CODATA 2018). All potentials are solved with the same finite-difference solver.

## Infinite well
### Model and assumptions
V = 0 for 0 < x < L, infinite walls outside (ψ = 0). Mass m.
### Equations
    −(ħ²/2m) ψ'' + V(x) ψ = E ψ
    E_n = (ħ²/2m)(nπ/L)²,  ψ_n = √(2/L) sin(nπx/L),  n = 1, 2, …
    superposition Ψ = (ψ₁ + ψ₂)/√2:  ⟨x⟩(t) = ½(x₁₁ + x₂₂) + x₁₂ cos((E₂ − E₁)t/ħ)
    ⚠ limit: infinitely high walls are an ideal limit; in a real well the wave function leaks into the wall and the levels lie a little lower
### Derivation
Inside the well ψ = A sin kx + B cos kx; ψ(0) = 0 gives B = 0, ψ(L) = 0 gives kL = nπ. The energy is ħ²k²/2m. In a sum of stationary
states each term turns as e^{−iE_nt/ħ}; the cross term in ⟨x⟩ oscillates at the difference frequency.
### Numerical method and error
3000 inner points in the window, ψ = 0 at the ends; ψ'' by the three-point difference, so the Hamiltonian is a symmetric
tridiagonal matrix whose lowest n eigenvalues come from SciPy's eigh_tridiagonal (LAPACK). Each point's potential is averaged over
its cell (16 samples). The error falls as h²; the energies of two grids of N and 2N + 1 points are combined by Richardson:
E = (4E_{h/2} − E_h)/3, leaving an error of order h⁴ (about 10⁻⁹ relative to the exact results). For soft potentials the window is
widened until the tails of the states shown are below 10⁻⁷. ⟨x⟩(t) is given in closed form and checked independently by
Crank–Nicolson time stepping.
### Limits of validity
One particle, non-relativistic, no spin; an infinite wall is an idealisation (a real well has a finite depth: the next experiment).
### Sources
D. J. Griffiths, D. F. Schroeter, Introduction to Quantum Mechanics, 3rd ed. (Cambridge, 2018) ch. 2; L. F. Richardson, Phil. Trans.
R. Soc. A 226, 299 (1927).

## Finite square well
### Model and assumptions
V = 0 for |x| ≤ a/2, V = V₀ outside (width a, depth V₀). States with E < V₀ are bound.
### Equations
    k = √(2mE)/ħ,  κ = √(2m(V₀ − E))/ħ,  z = ka/2,  z₀ = (a/2)√(2mV₀)/ħ
    even states: z tan z = √(z₀² − z²);   odd states: −z cot z = √(z₀² − z²)
    number of bound states = ⌈2z₀/π⌉ (at least one)
    ⚠ limit: one particle, a fixed effective mass; in a heterostructure the mass changes from layer to layer (no BenDaniel–Duke condition here)
### Derivation
Cosine or sine inside, e^{−κ|x|} outside; ψ and ψ' continuous at x = a/2. Equating ψ'/ψ gives k tan(ka/2) = κ (even) and
−k cot(ka/2) = κ (odd); with k² + κ² = 2mV₀/ħ² these are transcendental equations. Each solution is a root in its own π/2 interval
of z.
### Numerical method and error
Finite differences (as for the infinite well); the edges of the well are put on points of both grids, where the cell average is V₀/2,
so the error falls as h² and Richardson works. The exact energies are the roots of the transcendental equations by Brent's
method (10⁻¹⁴).
### Limits of validity
A sharp step; in a real semiconductor quantum well the edges are soft and the effective mass differs on the two sides.
### Sources
D. J. Griffiths, D. F. Schroeter (2018) §2.6; C. Cohen-Tannoudji, B. Diu, F. Laloë, Quantum Mechanics (Wiley, 1977) ch. I.

## Harmonic oscillator
### Model and assumptions
V = ½mω²x², with ħω given (eV).
### Equations
    E_n = ħω(n + ½),   ψ_n ∝ H_n(x/x₀) e^{−x²/(2x₀²)},  x₀ = √(ħ/(mω))
    in the code V = k x², k = (ħω)²/(4 ħ²/2m)
    ⚠ limit: the x² potential holds everywhere; in real bonds anharmonic terms set in at large amplitude
### Derivation
With the ladder operators a = (x/x₀ + i x₀ p/ħ)/√2, H = ħω(a†a + ½); a ψ₀ = 0 gives the Gaussian ground state, applying a† gives the
higher levels. The levels are equally spaced.
### Numerical method and error
Finite differences and Richardson (as for the infinite well); the window is 1.8 times the turning point of the highest level shown
plus six x₀. Relative difference from the exact results about 10⁻⁹.
### Limits of validity
Real bonds are anharmonic: the spacing narrows at high levels (see the Morse experiment).
### Sources
D. J. Griffiths, D. F. Schroeter (2018) §2.3; P. A. M. Dirac, The Principles of Quantum Mechanics (Oxford, 1930).

## Double well
### Model and assumptions
V = V₀((x/b)² − 1)²: minima at x = ±b, a barrier of height V₀ in the middle.
### Equations
    levels in pairs: ΔE = E₁ − E₀ (tunnel splitting)
    time to pass from one well to the other τ = h/(2ΔE)
    (ψ₀ + ψ₁)/√2 sits in the left well, ⟨x⟩(t) = ½(x₀₀ + x₁₁) + x₀₁ cos(ΔE t/ħ)
    ⚠ limit: the two-level picture holds only for ΔE ≪ the barrier height; higher levels do not form pairs
### Derivation
With a high barrier, the ground states φ_L, φ_R of each well have nearly the same energy; tunnelling couples them and splits them into
the symmetric (φ_L + φ_R)/√2 and the antisymmetric (φ_L − φ_R)/√2 states, ΔE apart. φ_L = (ψ₀ + ψ₁)/√2 is not stationary; the particle
passes to the other well in τ = πħ/ΔE. Under the barrier ΔE falls exponentially, ~ e^{−∫κ dx} by WKB.
### Numerical method and error
Finite differences and Richardson. This potential has no closed-form solution; the program shows no exact value and reports the
digits that do not change when the grid is doubled. For a very high barrier ΔE can approach machine precision.
### Limits of validity
One dimension; real examples, such as the inversion of the nitrogen in ammonia, are many-dimensional and couple to vibrations.
### Sources
E. Merzbacher, Quantum Mechanics, 3rd ed. (Wiley, 1998) ch. 8; R. P. Feynman, Lectures on Physics III ch. 8–9.

## Morse oscillator (H₂)
### Model and assumptions
V = D(1 − e^{−αx})², x the departure of the bond length from equilibrium. For H₂, D = 4.7446 eV (D_e), α = 19.449 nm⁻¹, reduced mass
μ = 918.58 mₑ (half a hydrogen atom). No rotation.
### Equations
    ħω = αħ√(2D/μ),   E_n = ħω(n + ½) − [ħω(n + ½)]²/(4D)
    bound levels n < λ − ½,  λ = √(2μD)/(αħ)
    dissociation energy D₀ = D − E₀
    ⚠ limit: a one-dimensional vibration, no rotation and no Born–Oppenheimer corrections; the difference from measured H₂ levels grows for high levels
### Derivation
With the variable y = 2λe^{−αx} the Schrödinger equation of the Morse potential becomes the Laguerre equation; the levels come out
exactly as a quadratic polynomial. For small x, V ≈ Dα²x²: the harmonic limit ħω = αħ√(2D/μ).
### Numerical method and error
Finite differences and Richardson; the window reaches V = 25D on the steep side and 30/α on the far side. Relative difference from
the exact results about 10⁻⁹.
### Limits of validity
The real H₂ potential is not Morse; the departures from the measured levels (ω_e, ω_ex_e) grow at the top. No Born–Oppenheimer
corrections, rotation or relativistic terms.
### Sources
P. M. Morse, Phys. Rev. 34, 57 (1929); K. P. Huber, G. Herzberg, Constants of Diatomic Molecules (Van Nostrand, 1979); NIST
Chemistry WebBook, H₂.

## Linear potential (wall + field)
### Model and assumptions
An infinite wall for x < 0, V = F x for x > 0 (a uniform force F, eV/nm): a neutron bouncing in gravity or an electron pressed onto a
surface.
### Equations
    ψ_n(x) ∝ Ai(x/ℓ − a_n),  ℓ = (ħ²/(2mF))^{1/3}
    E_n = (ħ²F²/2m)^{1/3} a_n,  a_n the absolute value of the n-th zero of the Airy function (2.338, 4.088, 5.521, …)
    WKB: E_n ≈ (ħ²F²/2m)^{1/3} [3π(n − ¼)/2]^{2/3}
    ⚠ limit: an infinite wall and a uniform field; the WKB formula is off by about 1 % at n = 1
### Derivation
With ξ = x/ℓ − E/(Fℓ) the equation becomes ψ'' = ξψ, the Airy equation; the solution that vanishes far away is Ai(ξ). ψ(0) = 0 at the
wall ties E to the zeros of Ai.
### Numerical method and error
Finite differences and Richardson; the wall is a hard end, the right end far enough beyond the turning point. Airy zeros from
SciPy's ai_zeros. Relative difference about 10⁻⁹.
### Limits of validity
A perfect wall and a uniform field; a real surface has an image-charge potential and roughness.
### Sources
D. J. Griffiths, D. F. Schroeter (2018) problem 2.63 and §9; V. V. Nesvizhevsky et al., Nature 415, 297 (2002); M. Abramowitz, I. A.
Stegun, Handbook of Mathematical Functions (1964) §10.4.
"""),
    "tunnel": ("""# Tünelleme
Parça parça sabit potansiyellerden geçiş: düzlem dalganın geçiş olasılığı T(E) ve zamanda bir dalga paketi. Birimler bağlı durumlar
sekmesindeki gibi.

## Dikdörtgen engel
### Model ve varsayımlar
0 ≤ x ≤ a'da V = V₀, iki yanda V = 0. Soldan gelen E enerjili düzlem dalga; sağdan gelen yok.
### Denklemler
    E < V₀:  T = 1 / [1 + V₀² sinh²(κa) / (4E(V₀ − E))],  κ = √(2m(V₀ − E))/ħ
    E > V₀:  T = 1 / [1 + V₀² sin²(k'a) / (4E(E − V₀))],  k' = √(2m(E − V₀))/ħ
    E = V₀:  T = 1 / [1 + mV₀a²/(2ħ²)]
    kalın engel (κa ≫ 1):  T ≈ 16 (E/V₀)(1 − E/V₀) e^{−2κa}
    ⚠ sınır: keskin kenarlı engel ve tek boyut; gerçek engelde (STM, oksit) yüzey biçimi ve imge kuvvetleri T'yi değiştirir
### Türetme
Her bölgede ψ = A e^{ikx} + B e^{−ikx} (engelin altında k sanal). Sınırlarda ψ ve ψ' sürekli: her sınır 2×2 aktarım matrisi verir,
çarpımları sol ve sağ genlikleri bağlar. Sağda yalnız giden dalga koşuluyla t = 1/A_sol, T = (k_sağ/k_sol)|t|². E > V₀'da k'a = nπ
olduğunda engel saydamdır (T = 1, geçiş rezonansı).
### Sayısal yöntem ve hata
Aktarım matrisleri karmaşık sayılarla sağdan sola; kapalı formülle fark makine duyarlığında. E = V tam eşitliğinde k = 0 tekilliği
k, yapı boyunun tersinin 10⁻⁴ katında tutularak aşılır (o sınırın hatası ~10⁻⁸). Genişliğe karşı grafik aynı yolla.
### Geçerlilik sınırı
Keskin basamaklar ve sabit etkin kütle; gerçek yapıda (örneğin taramalı tünelleme mikroskobu, Fowler–Nordheim) engel eğimli ve
yumuşaktır, görüntü yükü onu alçaltır.
### Kaynaklar
D. J. Griffiths, D. F. Schroeter (2018) §2.6; E. Merzbacher (1998) bölüm 6.

## Çift engel (rezonans)
### Model ve varsayımlar
Aralarında w genişliğinde kuyu olan, her biri a genişliğinde ve V₀ yüksekliğinde iki dikdörtgen engel (rezonanslı tünelleme diyotu).
### Denklemler
    T(E) beş bölgenin aktarım matrisleriyle (yukarıdaki gibi)
    rezonans yakınında Breit–Wigner: T(E) ≈ T_max (Γ/2)² / [(E − E_r)² + (Γ/2)²]
    kuyudaki ömür τ = ħ/Γ;  E_r kabaca w genişliğinde, V₀ derinliğinde sonlu kuyunun düzeyine yakın
    ⚠ sınır: tutarlı geçiş: kuyuda saçılma ya da faz bozulması yok; gerçek rezonans daha geniş ve alçaktır
### Türetme
Kuyuda ileri geri yansıyan dalga, gidiş dönüşte faz 2π'nin katı olunca kendisiyle aynı fazda toplanır (Fabry–Pérot gibi): T keskin
tepe yapar. Simetrik engellerde tepede T_max = 1. Tepe yakınında genlik bir kutup gibi davranır; bu Lorentz biçimini ve Γ'yı verir.
### Sayısal yöntem ve hata
T(E), 1.5V₀'a kadar 8000 noktalı ızgarada; tepeler önce ızgarada bulunur, sonra sınırlı skaler en büyütme (10⁻¹³) ile inceltilir.
Γ yarı yükseklikteki iki enerjiden (Brent) bulunur; Breit–Wigner eğrisiyle en büyük fark raporlanır. Kuyunun sonlu kuyu düzeyleri
karşılaştırma için gösterilir.
### Geçerlilik sınırı
Tutarlı (koherent) geçiş; gerçek diyotta saçılma, uygulanan gerilimle eğilen bantlar ve yük birikmesi tepeyi genişletir.
### Kaynaklar
L. L. Chang, L. Esaki, R. Tsu, Appl. Phys. Lett. 24, 593 (1974); G. Breit, E. Wigner, Phys. Rev. 49, 519 (1936).

## Dalga paketi
### Model ve varsayımlar
Ortalama enerjisi E₀, genişliği σ olan Gauss paketi soldan bir (ya da iki) engele gelir. ψ(x, 0) ∝ exp(−(x − x₀)²/(4σ²) + ik₀x), σ
|ψ|²'nin kök ortalama kare genişliği.
### Denklemler
    iħ ∂ψ/∂t = −(ħ²/2m) ∂²ψ/∂x² + V(x) ψ
    Crank–Nicolson: (1 + iHΔt/(2ħ)) ψⁿ⁺¹ = (1 − iHΔt/(2ħ)) ψⁿ
    grup hızı v_g = ħk₀/m;  paketin enerji dağılımı |φ(k)|² ∝ exp(−2σ²(k − k₀)²)
    beklenen geçiş P_T = ∫ T(E(k)) |φ(k)|² dk / ∫ |φ(k)|² dk
    ⚠ sınır: ızgara ve zaman adımı sonludur; dalga ızgara kenarına varınca yansır (soğurucu kenar yok)
### Türetme
Paket düzlem dalgaların üst üste binmesidir; her bileşen engelden kendi T(E)'siyle geçer, bu yüzden geçen toplam olasılık T'nin
paketin enerji dağılımı üzerinden ortalamasıdır, tek bir T(E₀) değil. Crank–Nicolson üniter bir Cayley yaklaşıklığıdır:
e^{−iHΔt/ħ} ≈ (1 + iHΔt/2ħ)⁻¹(1 − iHΔt/2ħ).
### Sayısal yöntem ve hata
Uçlarda ψ = 0 olan ızgarada üç köşegenli sistem her adımda SciPy solve_banded ile çözülür. Izgara adımı 0.1/k₀, engel genişliğinin
ve σ'nın onda birinden küçük; k₀h > 0.6 ise program reddeder. Δt ≤ 0.25ħ/max(E₀, V₀). Yöntem üniterdir (norm 10⁻¹² düzeyinde
korunur) ve Δt'de ikinci mertebedir; uzaysal hata h² ile. Engel potansiyeli hücre ortalamasıyla (genişlik ve alan korunur). Sonuçta
sağda kalan olasılık P_T ile karşılaştırılır.
### Geçerlilik sınırı
Kutunun uçları paketin geri yansımasına yol açar; program paket uçlara ulaşmadan durur. Tek parçacık, göreli olmayan.
### Kaynaklar
J. Crank, P. Nicolson, Proc. Camb. Phil. Soc. 43, 50 (1947); A. Goldberg, H. M. Schey, J. L. Schwartz, Am. J. Phys. 35, 177 (1967).
""", """# Tunnelling
Passage through piecewise constant potentials: the transmission probability T(E) of a plane wave, and a wave packet in time. Units
as in the bound states tab.

## Rectangular barrier
### Model and assumptions
V = V₀ for 0 ≤ x ≤ a, V = 0 on both sides. A plane wave of energy E comes from the left; nothing comes from the right.
### Equations
    E < V₀:  T = 1 / [1 + V₀² sinh²(κa) / (4E(V₀ − E))],  κ = √(2m(V₀ − E))/ħ
    E > V₀:  T = 1 / [1 + V₀² sin²(k'a) / (4E(E − V₀))],  k' = √(2m(E − V₀))/ħ
    E = V₀:  T = 1 / [1 + mV₀a²/(2ħ²)]
    thick barrier (κa ≫ 1):  T ≈ 16 (E/V₀)(1 − E/V₀) e^{−2κa}
    ⚠ limit: a sharp-edged barrier in one dimension; in a real barrier (STM, oxide) the shape and image forces change T
### Derivation
In each region ψ = A e^{ikx} + B e^{−ikx} (k imaginary under the barrier). ψ and ψ' are continuous at the boundaries: each boundary gives
a 2×2 transfer matrix, and their product links the amplitudes on the left and the right. With only an outgoing wave on the right,
t = 1/A_left and T = (k_right/k_left)|t|². Above the barrier, when k'a = nπ, the barrier is transparent (T = 1, a transmission resonance).
### Numerical method and error
Transfer matrices in complex arithmetic from right to left; agreement with the closed formula to machine precision. At E = V exactly,
the k = 0 singularity is avoided by holding k at 10⁻⁴ of the inverse length of the structure (the error of that limit is about
10⁻⁸). The plot against width uses the same route.
### Limits of validity
Sharp steps and a constant effective mass; in a real structure (for example a scanning tunnelling microscope, Fowler–Nordheim) the
barrier is sloped and soft, and the image charge lowers it.
### Sources
D. J. Griffiths, D. F. Schroeter (2018) §2.6; E. Merzbacher (1998) ch. 6.

## Double barrier (resonance)
### Model and assumptions
Two rectangular barriers of width a and height V₀ with a well of width w between them (a resonant tunnelling diode).
### Equations
    T(E) from the transfer matrices of five regions (as above)
    near a resonance, Breit–Wigner: T(E) ≈ T_max (Γ/2)² / [(E − E_r)² + (Γ/2)²]
    lifetime in the well τ = ħ/Γ;  E_r roughly near a level of a finite well of width w and depth V₀
    ⚠ limit: coherent transport: no scattering or dephasing in the well; a real resonance is wider and lower
### Derivation
The wave reflected back and forth in the well adds up in phase with itself when the round-trip phase is a multiple of 2π (like a
Fabry–Pérot): T peaks sharply. For symmetric barriers T_max = 1 at the peak. Near the peak the amplitude behaves like a pole; this
gives the Lorentzian shape and Γ.
### Numerical method and error
T(E) on an 8000-point grid up to 1.5V₀; peaks are first found on the grid, then refined by bounded scalar maximisation (10⁻¹³). Γ from
the two half-height energies (Brent); the largest difference from the Breit–Wigner curve is reported. The finite-well levels of the
well are shown for comparison.
### Limits of validity
Coherent transport; in a real diode scattering, bands bent by the applied voltage and charge build-up broaden the peak.
### Sources
L. L. Chang, L. Esaki, R. Tsu, Appl. Phys. Lett. 24, 593 (1974); G. Breit, E. Wigner, Phys. Rev. 49, 519 (1936).

## Wave packet
### Model and assumptions
A Gaussian packet of mean energy E₀ and width σ comes from the left onto one (or two) barriers. ψ(x, 0) ∝ exp(−(x − x₀)²/(4σ²) + ik₀x),
σ the rms width of |ψ|².
### Equations
    iħ ∂ψ/∂t = −(ħ²/2m) ∂²ψ/∂x² + V(x) ψ
    Crank–Nicolson: (1 + iHΔt/(2ħ)) ψⁿ⁺¹ = (1 − iHΔt/(2ħ)) ψⁿ
    group velocity v_g = ħk₀/m;  energy distribution of the packet |φ(k)|² ∝ exp(−2σ²(k − k₀)²)
    expected transmission P_T = ∫ T(E(k)) |φ(k)|² dk / ∫ |φ(k)|² dk
    ⚠ limit: the grid and the time step are finite; the wave reflects when it reaches the edge of the grid (no absorbing edge)
### Derivation
The packet is a superposition of plane waves; each component crosses the barrier with its own T(E), so the total transmitted
probability is T averaged over the energy distribution of the packet, not a single T(E₀). Crank–Nicolson is a unitary Cayley
approximation: e^{−iHΔt/ħ} ≈ (1 + iHΔt/2ħ)⁻¹(1 − iHΔt/2ħ).
### Numerical method and error
On a grid with ψ = 0 at both ends, the tridiagonal system is solved at each step with SciPy's solve_banded. The grid step is 0.1/k₀,
less than a tenth of the barrier width and of σ; the program refuses k₀h > 0.6. Δt ≤ 0.25ħ/max(E₀, V₀). The scheme is unitary (the norm
is kept to about 10⁻¹²) and second order in Δt; the spatial error goes as h². The barrier potential is cell averaged (width and area
kept). At the end the probability on the right is compared with P_T.
### Limits of validity
The ends of the box would reflect the packet; the program stops before the packet reaches them. One particle, non-relativistic.
### Sources
J. Crank, P. Nicolson, Proc. Camb. Phil. Soc. 43, 50 (1947); A. Goldberg, H. M. Schey, J. L. Schwartz, Am. J. Phys. 35, 177 (1967).
"""),
}
