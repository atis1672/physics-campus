"""Help → Physics and mathematics of the Statistical Physics and Thermodynamics Laboratory (lab_common.help_window). The
equations are those of stat_lab/ising.py, walk.py, qstat.py, heat.py and ideal.py."""

_ISING_TR = """# Ising modeli
Kare örgüde ±1 spinler, en yakın komşu etkileşmesi. Birimler: J = 1, k_B = 1; sıcaklık J/k_B, alan J biriminde, sayılar boyutsuz.

## Tek sıcaklıkta örgü
### Model ve varsayımlar
Kenarları dolanan (periyodik) L×L kare örgü, sᵢ = ±1, dış alan H. Kanonik topluluk: bir durumun olasılığı e^{−E/T}/Z.
### Denklemler
    E = −J Σ_⟨ij⟩ sᵢsⱼ − H Σᵢ sᵢ,   e = ⟨E⟩/N,   m = ⟨|M|⟩/N
    c = (⟨E²⟩ − ⟨E⟩²)/(N T²),   χ = (⟨M²⟩ − ⟨|M|⟩²)/(N T),   U₄ = 1 − ⟨M⁴⟩/(3⟨M²⟩²)
    T_c = 2/ln(1 + √2) = 2,269185;  Onsager: e(T) = −coth(2K)[1 + (2/π)(2tanh²(2K) − 1) K₁(κ)],  κ = 2 sinh(2K)/cosh²(2K),  K = J/T
    Yang: m = (1 − sinh⁻⁴(2K))^{1/8} (T < T_c), 0 üstünde
    Metropolis kabul olasılığı min(1, e^{−ΔE/T});  Wolff/Swendsen–Wang bağ olasılığı p = 1 − e^{−2J/T}
    özilinti süresi τ = ½ + Σ_t ρ(t);  ortalamanın hatası √(2τ var/n)
    ⚠ sınır: sonlu L×L periyodik örgü; T_c yakınında sonlu boyut etkileri ve kritik yavaşlama hatayı büyütür
### Türetme
Monte Carlo, ayrıntılı denge P(a)W(a→b) = P(b)W(b→a) sağlayan bir Markov zinciriyle Boltzmann dağılımından örnek çeker; Metropolis
kuralı bunu sağlar. Wolff ve Swendsen–Wang eşit komşuları p olasılığıyla bağlayıp kümeleri birlikte çevirir (Fortuin–Kasteleyn);
kritik noktada yavaşlamazlar. c ve χ dalgalanma–tepki bağıntılarından gelir (∂⟨E⟩/∂T = var(E)/T²). Onsager çözümü aktarım
matrisinin en büyük özdeğerini köşegenleştirir; tam eliptik integrallerle yazılır.
### Sayısal yöntem ve hata
Metropolis dama tahtası güncellemesiyle (çift L; tek L'de komşusuz sınıflar), NumPy; Wolff saf Python (L ≤ 96), Swendsen–Wang NumPy ve
SciPy bağlı bileşenler. Isınma taramaları (varsayılan toplamın beşte biri) atılır. Değerler bütün seriden; c, χ ve U₄'ün hatası
20 blokla jackknife, ⟨e⟩ ve ⟨|m|⟩'nin hatası en az √(2τ var/n) (Sokal penceresi). Seri 50τ'dan kısaysa program uyarır. Aynı tohum
aynı seriyi verir.
### Geçerlilik sınırı
Sonlu örgü: T_c yakınında sonsuz örgüden ayrılır (c ve χ tepeleri L ile kayar ve büyür). Kesin sonuçlar H = 0 ve sonsuz örgü içindir.
Gerçek mıknatısta spin her yöne döner (Heisenberg), dipol etkileşmesi ve kusurlar vardır.
### Kaynaklar
L. Onsager, Phys. Rev. 65, 117 (1944); C. N. Yang, Phys. Rev. 85, 808 (1952); N. Metropolis ve ark., J. Chem. Phys. 21, 1087 (1953);
U. Wolff, Phys. Rev. Lett. 62, 361 (1989); R. H. Swendsen, J.-S. Wang, Phys. Rev. Lett. 58, 86 (1987); A. Sokal, Cargèse dersleri
(1996); R. J. Baxter, Exactly Solved Models in Statistical Mechanics (1982) bölüm 7; K. Binder, Z. Phys. B 43, 119 (1981).

## Sıcaklık taraması
### Model ve varsayımlar
Tek sıcaklıktaki örgü, bir dizi sıcaklıkta; sıcaktan soğuğa, her sıcaklık bir öncekinin son örgüsünden başlar (yavaş soğutma).
### Denklemler
    ⟨|m|⟩(T), e(T), c(T), χ(T) Monte Carlo'dan;  kesin eğriler Onsager ve Yang (yukarıda)
    Onsager ısı sığası: c = (4/π)(K coth 2K)² [K₁ − E₁ − (1 − tanh²2K)(π/2 + (2tanh²2K − 1)K₁)]  (T_c'de ln|T − T_c| ıraksar)
    sonlu boyutta tepenin yeri: T_c(L) − T_c ∝ L^{−1/ν},  ν = 1
    ⚠ sınır: sonlu örgüde tepe T_c'nin biraz üstünde ve sonludur; ıraksama yalnız L → ∞'da
### Türetme
Isı sığası enerjinin sıcaklığa türevidir; Onsager enerjisinin türevi kapalı biçimi verir. Sonlu örgüde ilinti uzunluğu L'yi geçemez;
ölçekleme kuramı tepe yerinin ve yüksekliğinin L ile nasıl değiştiğini söyler (2B Ising'de ν = 1, γ/ν = 7/4).
### Sayısal yöntem ve hata
Her sıcaklıkta tek sıcaklık deneyindeki yöntem ve hatalar. Tepeler, ölçülen noktalar arasında aranır; tarama aralığı sonlu olduğundan
tepe yerinin belirsizliği en az bir aralıktır.
### Geçerlilik sınırı
T_c yakınında Metropolis yavaşlar (L = 48'de τ ≈ 30–45 tarama): orada küme yöntemi ya da daha çok tarama gerekir. Kesin eğriler
sonsuz örgünündür.
### Kaynaklar
L. Onsager (1944); A. E. Ferdinand, M. E. Fisher, Phys. Rev. 185, 832 (1969); D. P. Landau, K. Binder, A Guide to Monte Carlo
Simulations in Statistical Physics (Cambridge, 2015).

## 4×4 örgü: tam sayım
### Model ve varsayımlar
Periyodik 4×4 örgünün 2¹⁶ = 65 536 durumunun hepsi; aynı örgüde Monte Carlo karşılaştırma için.
### Denklemler
    Z = Σ_s e^{−E(s)/T},  ⟨A⟩ = Σ_s A(s) e^{−E(s)/T} / Z
    c = (⟨E²⟩ − ⟨E⟩²)/(N T²),   χ = (⟨M²⟩ − ⟨|M|⟩²)/(N T)
    fark σ biriminde: (MC − kesin)/hata
    ⚠ sınır: tam sayım yalnız 2¹⁶ durumlu 4×4 örgüde; daha büyük örgüde olanaksız
### Türetme
Sonlu bir örgüde ortalamalar tanım gereği sonlu toplamlardır; hiçbir yaklaşıklık yoktur. Bu, Monte Carlo'nun ve hata tahminlerinin
doğrudan sınanmasıdır: doğru hatalarla fark çoğunlukla ±2σ içinde kalır.
### Sayısal yöntem ve hata
Bütün durumlar bit dizileri olarak NumPy'de üretilir; enerjiler kaydırılmış üstellerle (taşma yok) toplanır. Yuvarlama dışında hata
yoktur.
### Geçerlilik sınırı
Yalnız çok küçük örgü (en çok 20 spin): sonsuz örgüden çok uzaktır, T_c tanımlı değildir.
### Kaynaklar
D. P. Landau, K. Binder (2015) bölüm 4; K. Binder, Z. Phys. B 43, 119 (1981).

## 1B zincir: aktarım matrisi
### Model ve varsayımlar
Sonsuz Ising zinciri, dış alan H; resimdeki zincirler aynı olasılıklarla çekilir.
### Denklemler
    T = [[e^{K+h}, e^{−K}], [e^{−K}, e^{K−h}]],  K = J/T,  h = H/T
    λ₊ = e^K cosh h + √(e^{2K} sinh²h + e^{−2K}),   f = −T ln λ₊
    m = sinh h / √(sinh²h + e^{−4K});   H = 0'da e = −tanh(1/T),  c = (1/T)²/cosh²(1/T),  χ = e^{2/T}/T
    komşu ilintisi ⟨sᵢsᵢ₊₁⟩ = tanh(1/T),  ilinti uzunluğu ξ = −1/ln tanh(1/T)
    ⚠ sınır: 1B zincirde T > 0'da faz geçişi yoktur; uzun erimli düzen yalnız T = 0'da
### Türetme
Z = iz(Tᴺ) = λ₊ᴺ + λ₋ᴺ; N → ∞'da en büyük özdeğer baskındır. m = −∂f/∂H, χ = ∂m/∂H. İlinti işlevi (λ₋/λ₊)^r ile söner. Bir boyutta
T > 0'da düzen yoktur: T_c = 0.
### Sayısal yöntem ve hata
m ve χ kapalı biçimde; entropi ve ısı sığası f'nin sayısal türevleriyle (merkezî fark, adım 10⁻⁴T, hata ~10⁻⁸). 10 spinlik kapalı
zincirin bütün durumlarıyla ayrıca sınanır.
### Geçerlilik sınırı
Bir boyut, en yakın komşu; gerçek tek boyutlu mıknatıslarda zincirler arası küçük etkileşme düşük T'de düzen getirir.
### Kaynaklar
E. Ising, Z. Phys. 31, 253 (1925); H. A. Kramers, G. H. Wannier, Phys. Rev. 60, 252 (1941); K. Huang, Statistical Mechanics, 2. bs.
(Wiley, 1987) bölüm 14.
"""

_ISING_EN = """# Ising model
±1 spins on a square lattice with nearest-neighbour interaction. Units: J = 1, k_B = 1; temperature in J/k_B, field in J, numbers
are dimensionless.

## Lattice at one temperature
### Model and assumptions
A periodic L×L square lattice, sᵢ = ±1, outer field H. Canonical ensemble: a state has probability e^{−E/T}/Z.
### Equations
    E = −J Σ_⟨ij⟩ sᵢsⱼ − H Σᵢ sᵢ,   e = ⟨E⟩/N,   m = ⟨|M|⟩/N
    c = (⟨E²⟩ − ⟨E⟩²)/(N T²),   χ = (⟨M²⟩ − ⟨|M|⟩²)/(N T),   U₄ = 1 − ⟨M⁴⟩/(3⟨M²⟩²)
    T_c = 2/ln(1 + √2) = 2.269185;  Onsager: e(T) = −coth(2K)[1 + (2/π)(2tanh²(2K) − 1) K₁(κ)],  κ = 2 sinh(2K)/cosh²(2K),  K = J/T
    Yang: m = (1 − sinh⁻⁴(2K))^{1/8} (T < T_c), 0 above
    Metropolis acceptance min(1, e^{−ΔE/T});  Wolff/Swendsen–Wang bond probability p = 1 − e^{−2J/T}
    autocorrelation time τ = ½ + Σ_t ρ(t);  error of a mean √(2τ var/n)
    ⚠ limit: a finite periodic L×L lattice; near T_c finite-size effects and critical slowing down make the error grow
### Derivation
Monte Carlo samples the Boltzmann distribution with a Markov chain obeying detailed balance P(a)W(a→b) = P(b)W(b→a); the Metropolis
rule does. Wolff and Swendsen–Wang bond equal neighbours with probability p and flip clusters together (Fortuin–Kasteleyn); they do
not slow down at the critical point. c and χ come from the fluctuation–response relations (∂⟨E⟩/∂T = var(E)/T²). Onsager's solution
diagonalises the transfer matrix; it is written with complete elliptic integrals.
### Numerical method and error
Metropolis with a checkerboard update (even L; classes without neighbours for odd L) in NumPy; Wolff in pure Python (L ≤ 96),
Swendsen–Wang with NumPy and SciPy's connected components. Equilibration sweeps (by default a fifth of the total) are discarded.
Values from the whole series; errors of c, χ and U₄ by a jackknife over 20 blocks, the error of ⟨e⟩ and ⟨|m|⟩ at least √(2τ var/n)
(Sokal window). The program warns when the series is shorter than 50τ. The same seed gives the same series.
### Limits of validity
A finite lattice departs from the infinite one near T_c (the peaks of c and χ move and grow with L). The exact results are for H = 0
and the infinite lattice. In a real magnet the spin points in any direction (Heisenberg), with dipole interactions and defects.
### Sources
L. Onsager, Phys. Rev. 65, 117 (1944); C. N. Yang, Phys. Rev. 85, 808 (1952); N. Metropolis et al., J. Chem. Phys. 21, 1087 (1953);
U. Wolff, Phys. Rev. Lett. 62, 361 (1989); R. H. Swendsen, J.-S. Wang, Phys. Rev. Lett. 58, 86 (1987); A. Sokal, Cargèse lectures
(1996); R. J. Baxter, Exactly Solved Models in Statistical Mechanics (1982) ch. 7; K. Binder, Z. Phys. B 43, 119 (1981).

## Temperature scan
### Model and assumptions
The lattice at one temperature, over a series of temperatures; from hot to cold, each starting from the last lattice of the one
before (slow cooling).
### Equations
    ⟨|m|⟩(T), e(T), c(T), χ(T) from Monte Carlo;  exact curves of Onsager and Yang (above)
    Onsager heat capacity: c = (4/π)(K coth 2K)² [K₁ − E₁ − (1 − tanh²2K)(π/2 + (2tanh²2K − 1)K₁)]  (diverging as ln|T − T_c| at T_c)
    position of the peak at finite size: T_c(L) − T_c ∝ L^{−1/ν},  ν = 1
    ⚠ limit: on a finite lattice the peak sits a little above T_c and is finite; it diverges only as L → ∞
### Derivation
The heat capacity is the temperature derivative of the energy; differentiating Onsager's energy gives the closed form. In a finite
lattice the correlation length cannot exceed L; scaling theory says how the position and height of the peak change with L (in the
2D Ising model ν = 1, γ/ν = 7/4).
### Numerical method and error
At each temperature the method and errors of the one-temperature experiment. Peaks are located among the measured points; with a
finite spacing the uncertainty of the peak position is at least one interval.
### Limits of validity
Metropolis slows down near T_c (τ ≈ 30–45 sweeps at L = 48): there a cluster method or more sweeps are needed. The exact curves are
those of the infinite lattice.
### Sources
L. Onsager (1944); A. E. Ferdinand, M. E. Fisher, Phys. Rev. 185, 832 (1969); D. P. Landau, K. Binder, A Guide to Monte Carlo
Simulations in Statistical Physics (Cambridge, 2015).

## 4×4 lattice: every state
### Model and assumptions
All 2¹⁶ = 65 536 states of the periodic 4×4 lattice; Monte Carlo on the same lattice for comparison.
### Equations
    Z = Σ_s e^{−E(s)/T},  ⟨A⟩ = Σ_s A(s) e^{−E(s)/T} / Z
    c = (⟨E²⟩ − ⟨E⟩²)/(N T²),   χ = (⟨M²⟩ − ⟨|M|⟩²)/(N T)
    difference in σ: (MC − exact)/error
    ⚠ limit: exact counting only on the 4×4 lattice with 2¹⁶ states; impossible for larger lattices
### Derivation
On a finite lattice the averages are finite sums by definition; there is no approximation. This is a direct test of Monte Carlo and
of its error estimates: with correct errors the difference mostly stays within ±2σ.
### Numerical method and error
All states are generated as bit strings in NumPy; the energies are summed with shifted exponentials (no overflow). No error but
rounding.
### Limits of validity
Only a very small lattice (at most 20 spins): far from the infinite lattice, with no defined T_c.
### Sources
D. P. Landau, K. Binder (2015) ch. 4; K. Binder, Z. Phys. B 43, 119 (1981).

## 1D chain: transfer matrix
### Model and assumptions
The infinite Ising chain in an outer field H; the chains in the picture are drawn with the same probabilities.
### Equations
    T = [[e^{K+h}, e^{−K}], [e^{−K}, e^{K−h}]],  K = J/T,  h = H/T
    λ₊ = e^K cosh h + √(e^{2K} sinh²h + e^{−2K}),   f = −T ln λ₊
    m = sinh h / √(sinh²h + e^{−4K});   at H = 0: e = −tanh(1/T),  c = (1/T)²/cosh²(1/T),  χ = e^{2/T}/T
    neighbour correlation ⟨sᵢsᵢ₊₁⟩ = tanh(1/T),  correlation length ξ = −1/ln tanh(1/T)
    ⚠ limit: a 1D chain has no phase transition at T > 0; long-range order only at T = 0
### Derivation
Z = tr(Tᴺ) = λ₊ᴺ + λ₋ᴺ; for N → ∞ the largest eigenvalue dominates. m = −∂f/∂H, χ = ∂m/∂H. The correlation function decays as (λ₋/λ₊)^r.
In one dimension there is no order at T > 0: T_c = 0.
### Numerical method and error
m and χ in closed form; entropy and heat capacity by numerical derivatives of f (central differences, step 10⁻⁴T, error about 10⁻⁸).
Also checked against every state of a closed chain of 10 spins.
### Limits of validity
One dimension, nearest neighbours; in real one-dimensional magnets a weak coupling between chains brings order at low T.
### Sources
E. Ising, Z. Phys. 31, 253 (1925); H. A. Kramers, G. H. Wannier, Phys. Rev. 60, 252 (1941); K. Huang, Statistical Mechanics, 2nd ed.
(Wiley, 1987) ch. 14.
"""

_WALK_TR = """# Rastgele yürüyüş ve difüzyon
Bağımsız yürüyücüler ve onların sürekli sınırı olan difüzyon denklemi. Adım uzunluğu ve süresi 1.

## Yürüyücüler: ⟨r²⟩ ve D
### Model ve varsayımlar
d = 1, 2, 3 boyutlu basit kübik örgüde birim adımlar (2d komşudan biri, eşit olasılıkla) ya da bileşenleri bağımsız, birim varyanslı
Gauss adımları. Yürüyücüler birbirini görmez.
### Denklemler
    ⟨r²⟩ = n (örgü),  d·n (Gauss);   D = ⟨r²⟩/(2dn) = 1/(2d) (örgü), 1/2 (Gauss)
    1B son nokta: P(x) = C(n, (n + x)/2)/2ⁿ (ikiterimli)
    bir koordinatta ⟨x⁴⟩/⟨x²⟩² = E[3K² − 2K]/(E K)²,  K ~ İkiterimli(n, 1/d)  (1B'de 3 − 2/n; Gauss'ta 3)
    ⚠ sınır: bağımsız adımlar, sınırsız örgü; kendini kesmeyen yürüyüş (polimer) ve engeller yok
### Türetme
r = Σ aᵢ, adımlar bağımsız ve ortalaması sıfır: ⟨r²⟩ = Σ⟨aᵢ²⟩ (çapraz terimler sıfır). Merkezî limit teoremi büyük n'de Gauss dağılımı
verir; ⟨r²⟩ = 2dDt Einstein bağıntısıdır.
### Sayısal yöntem ve hata
Bütün yürüyücüler NumPy ile birlikte ilerletilir; ⟨r²⟩'nin hatası r²'nin yayılımı/√N. D son zamandaki ⟨r²⟩'den alınır (farklı
zamanlardaki değerler aynı yürüyücülerden gelir, ilintilidir). ⟨x⁴⟩/⟨x²⟩²'nin hatası 100 grupla jackknife.
### Geçerlilik sınırı
Bağımsız adımlar, bellek ve dışlanma yok (polimerin kendini kesmeyen yürüyüşü başkadır: ⟨r²⟩ ∝ n^{2ν}).
### Kaynaklar
A. Einstein, Ann. Phys. 17, 549 (1905); W. Feller, An Introduction to Probability Theory and Its Applications, cilt 1 (Wiley, 1968)
bölüm III, XIV.

## Başlangıca dönüş (Pólya)
### Model ve varsayımlar
Örgü yürüyüşü, başlangıçtan çıkar; her yürüyücünün başlangıca ilk dönüş adımı kaydedilir.
### Denklemler
    u₂ₘ (2m adımda başlangıçta olma): 1B C(2m, m)/4ᵐ;  2B [C(2m, m)/4ᵐ]²;  3B C(2m, m)/36ᵐ · Σₖ C(m, k)² C(2k, k)
    yenileme denklemi uₙ = Σₖ fₖ uₙ₋ₖ  (fₖ ilk dönüş olasılığı)
    dönme olasılığı F = 1 − 1/u(1):  1B ve 2B'de 1,  3B'de 0,340537  (Watson: u(1) = 1,516386059)
    1B'de 2m adım içinde dönmüş olma: 1 − C(2m, m)/4ᵐ
    ⚠ sınır: F sonsuz sayıda adımın limitidir; sonlu benzetim 2B'de F'yi düşük bulur (yakınsama logaritmik)
### Türetme
Her dönüş yeni bir başlangıçtır: başlangıçta olma, ilk dönüş ile ondan sonra yeniden başlangıçta olmanın toplamıdır (yenileme).
Üreteç fonksiyonlarıyla U(s) = 1/(1 − F(s)). Toplam beklenen ziyaret Σuₙ, d ≤ 2'de ıraksar (uₙ ~ n^{−d/2}) ve dönüş kesindir; d = 3'te
yakınsar.
### Sayısal yöntem ve hata
uₙ kesin, özyinelemeyle; fₙ yenileme denkleminin seri tersiyle. Monte Carlo oranının hatası ikiterimli: √(p(1 − p)/N); kesinle 4σ
içinde olmalıdır. 3B toplamı Watson değerine 10⁻⁷ içinde.
### Geçerlilik sınırı
Sonlu adım sayısında 2B'de dönüş çok yavaş (logaritmik) yaklaşır; kesin "1" ancak sonsuzda.
### Kaynaklar
G. Pólya, Math. Ann. 84, 149 (1921); G. N. Watson, Q. J. Math. 10, 266 (1939); W. Feller (1968) bölüm XIII.

## Difüzyon denklemi
### Model ve varsayımlar
[0, L] aralığında sabit D ile difüzyon; uçlar soğuran (u = 0) ya da yansıtan (∂u/∂x = 0); başlangıç dar bir Gauss tepesi ya da basamak.
### Denklemler
    ∂u/∂t = D ∂²u/∂x²
    serbest Gauss: u = (w/√(w² + 2Dt)) exp(−(x − x₀)²/(2(w² + 2Dt)))  türü çözümler;  görüntüler yöntemiyle sınırlı aralık
    Crank–Nicolson: (I − ½ΔtDΔ) uⁿ⁺¹ = (I + ½ΔtDΔ) uⁿ
    yansıtan uçta ∫u dx korunur
    ⚠ sınır: D sabit; yoğunluğa bağlı D ve sürüklenme yok
### Türetme
Yürüyücülerin yoğunluğu, adım uzunluğu ve süresi sıfıra giderken a²/(2dτ) = D sabit tutulunca bu denkleme uyar (sürekli sınır).
Soğuran uç için başlangıcın uca göre ters işaretli, yansıtan uç için aynı işaretli görüntüsü eklenir; iki uçta sonsuz dizi oluşur.
### Sayısal yöntem ve hata
Düzgün ızgarada üç köşegenli sistem (SciPy solve_banded). İlk adım dört örtük Euler çeyrek adımıyla değiştirilir: basamak başlangıcı
büyük Δt'de dalgalanmaz (Rannacher). Uzayda ve zamanda ikinci mertebe: h ve Δt yarıya inince hata 4 kat düşer. Kesin çözüm
görüntüler toplamı, terimler ihmal edilecek kadar küçülünce kesilir; ayrıca sinüs/kosinüs serisiyle sınanır.
### Geçerlilik sınırı
Sabit D, bir boyut; difüzyon denklemi sonsuz hızda yayılır (her t > 0'da her yerde u > 0), yürüyücülerin sınırlı hızı bunu yalnız
uzun zamanda haklı çıkarır.
### Kaynaklar
J. Crank, P. Nicolson, Proc. Camb. Phil. Soc. 43, 50 (1947); R. Rannacher, Numer. Math. 43, 309 (1984); J. Crank, The Mathematics of
Diffusion, 2. bs. (Oxford, 1975).
"""

_WALK_EN = """# Random walk and diffusion
Independent walkers and their continuous limit, the diffusion equation. Step length and step time 1.

## Walkers: ⟨r²⟩ and D
### Model and assumptions
Unit steps on the simple cubic lattice in d = 1, 2, 3 (one of the 2d neighbours, equally likely) or steps whose components are
independent Gaussians of unit variance. The walkers do not see each other.
### Equations
    ⟨r²⟩ = n (lattice),  d·n (Gaussian);   D = ⟨r²⟩/(2dn) = 1/(2d) (lattice), 1/2 (Gaussian)
    1D end point: P(x) = C(n, (n + x)/2)/2ⁿ (binomial)
    one coordinate ⟨x⁴⟩/⟨x²⟩² = E[3K² − 2K]/(E K)²,  K ~ Binomial(n, 1/d)  (3 − 2/n in 1D; 3 for Gaussian steps)
    ⚠ limit: independent steps on an unbounded lattice; no self-avoiding walk (polymer) and no obstacles
### Derivation
r = Σ aᵢ with independent steps of zero mean: ⟨r²⟩ = Σ⟨aᵢ²⟩ (the cross terms vanish). The central limit theorem gives a Gaussian for
large n; ⟨r²⟩ = 2dDt is the Einstein relation.
### Numerical method and error
All walkers are moved together with NumPy; the error of ⟨r²⟩ is the spread of r² over √N. D is taken from ⟨r²⟩ at the last time
(values at different times come from the same walkers and are correlated). The error of ⟨x⁴⟩/⟨x²⟩² by a jackknife over 100 groups.
### Limits of validity
Independent steps, no memory and no exclusion (a polymer's self-avoiding walk differs: ⟨r²⟩ ∝ n^{2ν}).
### Sources
A. Einstein, Ann. Phys. 17, 549 (1905); W. Feller, An Introduction to Probability Theory and Its Applications, vol. 1 (Wiley, 1968)
ch. III, XIV.

## Return to the origin (Pólya)
### Model and assumptions
Lattice walks from the origin; the step of each walker's first return is recorded.
### Equations
    u₂ₘ (at the origin after 2m steps): 1D C(2m, m)/4ᵐ;  2D [C(2m, m)/4ᵐ]²;  3D C(2m, m)/36ᵐ · Σₖ C(m, k)² C(2k, k)
    renewal equation uₙ = Σₖ fₖ uₙ₋ₖ  (fₖ the first-return probability)
    probability of return F = 1 − 1/u(1):  1 in 1D and 2D,  0.340537 in 3D  (Watson: u(1) = 1.516386059)
    returned within 2m steps in 1D: 1 − C(2m, m)/4ᵐ
    ⚠ limit: F is a limit for infinitely many steps; a finite simulation finds F too low in 2D (logarithmic convergence)
### Derivation
Each return is a new start: being at the origin is the sum over a first return followed by being there again (renewal). With
generating functions U(s) = 1/(1 − F(s)). The expected number of visits Σuₙ diverges for d ≤ 2 (uₙ ~ n^{−d/2}) and return is certain;
for d = 3 it converges.
### Numerical method and error
uₙ exact by recurrence; fₙ by the series inverse of the renewal equation. The Monte Carlo fraction has the binomial error
√(p(1 − p)/N) and should lie within 4σ of the exact value. The 3D sum matches Watson's value within 10⁻⁷.
### Limits of validity
With a finite number of steps, return in 2D approaches 1 very slowly (logarithmically); the exact "1" holds only at infinity.
### Sources
G. Pólya, Math. Ann. 84, 149 (1921); G. N. Watson, Q. J. Math. 10, 266 (1939); W. Feller (1968) ch. XIII.

## Diffusion equation
### Model and assumptions
Diffusion with constant D on [0, L]; absorbing (u = 0) or reflecting (∂u/∂x = 0) ends; a narrow Gaussian peak or a step to start.
### Equations
    ∂u/∂t = D ∂²u/∂x²
    free Gaussian: solutions of the form u = (w/√(w² + 2Dt)) exp(−(x − x₀)²/(2(w² + 2Dt)));  the bounded interval by images
    Crank–Nicolson: (I − ½ΔtDΔ) uⁿ⁺¹ = (I + ½ΔtDΔ) uⁿ
    with reflecting ends ∫u dx is conserved
    ⚠ limit: D is constant; no density-dependent D and no drift
### Derivation
The density of walkers obeys this equation as step length and time go to zero with a²/(2dτ) = D held fixed (continuum limit). For an
absorbing end the start is mirrored at the end with the opposite sign, for a reflecting end with the same sign; two ends give an
infinite series of images.
### Numerical method and error
A tridiagonal system on a uniform grid (SciPy's solve_banded). The first step is replaced by four implicit Euler quarter steps, so a
step start gives no wiggles with a large Δt (Rannacher). Second order in space and time: halving h and Δt lowers the error four times.
The exact solution is the image sum, cut where the terms are negligible; it is also checked against the sine/cosine series.
### Limits of validity
Constant D, one dimension; the diffusion equation spreads at infinite speed (u > 0 everywhere for t > 0), which the finite speed of
walkers justifies only at long times.
### Sources
J. Crank, P. Nicolson, Proc. Camb. Phil. Soc. 43, 50 (1947); R. Rannacher, Numer. Math. 43, 309 (1984); J. Crank, The Mathematics of
Diffusion, 2nd ed. (Oxford, 1975).
"""

_QSTAT_TR = """# Kuantum dağılımları
Etkileşmeyen kuantum parçacıkları: kutuda Fermi, Bose ve klasik gaz; harmonik tuzakta sonlu sayıda bozon; foton gazı (kara cisim).

## İdeal kuantum gazı
### Model ve varsayımlar
3B kutuda spinsiz (g = 1), etkileşmeyen parçacıklar, aynı n yoğunluğunda üç istatistik; sıcaklık T_F biriminde
(E_F = ħ²(6π²n/g)^{2/3}/2m).
### Denklemler
    doluluk ⟨n(ε)⟩ = 1/(e^{(ε−μ)/kT} ± 1)  (+ Fermi–Dirac, − Bose–Einstein),  e^{−(ε−μ)/kT} (klasik)
    f_s(η) = −Li_s(−e^η),  g_s(η) = Li_s(e^η),  η = μ/kT
    fermiyon: f_{3/2}(η) = (4/(3√π))(T_F/T)^{3/2};  E/NkT = (3/2) f_{5/2}/f_{3/2};  P/nkT = f_{5/2}/f_{3/2}
              C/Nk = (15/4) f_{5/2}/f_{3/2} − (9/4) f_{3/2}/f_{1/2}
    bozon: T > T_c'de g_{3/2}(η) = ζ(3/2)(T_c/T)^{3/2};  T < T_c'de η = 0, N₀/N = 1 − (T/T_c)^{3/2},
           C/Nk = (15/4)(ζ(5/2)/ζ(3/2))(T/T_c)^{3/2}  (T_c'de 1,9257);  T_c/T_F = 4π/(6π²ζ(3/2))^{2/3}
    Sommerfeld: μ/E_F = 1 − (π²/12)t² − (π⁴/80)t⁴,  C/Nk = (π²/2)t,  t = T/T_F;  her T'de PV = (2/3)E
    ⚠ sınır: etkileşmesiz gaz, kutuda sürekli durum yoğunluğu; gerçek gazlarda etkileşme T_c'yi kaydırır
### Türetme
Büyük kanonik toplulukta her tek parçacık düzeyinin doluluğu bağımsızdır; durum yoğunluğu g(ε) ∝ √ε ile toplamlar integrallere
dönüşür ve polilogaritmalar çıkar. N sabit koşulu μ(T)'yi belirler. Bose gazında μ 0'a ulaşınca uyarılmış durumlar doyar; fazlası
taban durumunda yoğuşur (Einstein 1925).
### Sayısal yöntem ve hata
f_s ve g_s, 1/Γ(s)∫x^{s−1}/(e^{x−η} ± 1)dx olarak SciPy quad ile; f_s kısmi integrasyonla, almaşık seriyle ve (1 − 2^{1−s})ζ(s) ile 10⁻⁹
içinde, g_s 10⁻¹² içinde sınanır. μ Brent yöntemiyle. C = dE/dT sonlu farkla ayrıca sınanır.
### Geçerlilik sınırı
Etkileşme yok, spinsiz (g = 2 için T_F ve T_c aynı yoğunlukta değişir). Bose gazında T_c altında μ = 0 tam (termodinamik limit);
sonlu sistemde yoğuşma yumuşaktır (tuzak deneyi). Gerçek He-4'te güçlü etkileşme süperakışkanlığı ve λ geçişini değiştirir.
### Kaynaklar
K. Huang, Statistical Mechanics, 2. bs. (1987) bölüm 8, 11, 12; R. K. Pathria, P. D. Beale, Statistical Mechanics, 3. bs. (2011)
bölüm 7–8; A. Sommerfeld, Z. Phys. 47, 1 (1928).

## Tuzakta Bose yoğuşması
### Model ve varsayımlar
İzotropik harmonik tuzakta N etkileşmeyen bozon (ħω = 1); düzeyler n = 0, 1, 2 …, katlılık (n + 1)(n + 2)/2. Kanonik (N tam) ve büyük
kanonik topluluk.
### Denklemler
    Z₁(β) = (1 − e^{−β})^{−3},   Z_N = (1/N) Σₖ Z₁(kβ) Z_{N−k}   (Borrmann–Franke)
    ⟨N₀⟩ = Σₖ Z_{N−k}/Z_N
    termodinamik limit: kT_c = ħω (N/ζ(3))^{1/3},  N₀/N = 1 − t³;  sonlu N düzeltmesi −(3ζ(2)/(2ζ(3)^{2/3})) t² N^{−1/3} = −2,1825 t² N^{−1/3}
    C/Nk limiti: 12(ζ(4)/ζ(3)) t³ (T < T_c);  T_c'de 9ζ(3)/ζ(2) sıçrama
    ⚠ sınır: etkileşmesiz atomlar, izotrop tuzak; gerçek yoğuşukta etkileşme yoğuşuk kesrini düşürür
### Türetme
Özdeş bozonların kanonik toplamı döngü (permütasyon) açılımıyla tek parçacık toplamının kuvvetlerine bağlanır; bu özyinelemeyi verir.
Termodinamik limitte uyarılmış parçacık sayısı ∫g(ε)/(e^{βε} − 1)dε = ζ(3)(kT/ħω)³ ile doyar.
### Sayısal yöntem ve hata
Özyineleme logaritmalarla (taşma yok); N = 3, 7, 12'de özyinelemesiz üreteç fonksiyonu çarpımıyla 10⁻⁹ içinde. Isı sığası ln Z'nin
sayısal ikinci türevi (adım 2×10⁻⁴ β). Büyük kanonik fugasite düzeyler üzerinde sayısal çözülür.
### Geçerlilik sınırı
Etkileşme yok (gerçek atomik yoğuşmada etkileşme T_c'yi birkaç yüzde kaydırır ve yoğuşmanın biçimini değiştirir); izotropik tuzak.
Küçük N'de T_c yakınında C sivri değil yuvarlaktır.
### Kaynaklar
P. Borrmann, G. Franke, J. Chem. Phys. 98, 2484 (1993); S. Grossmann, M. Holthaus, Phys. Lett. A 208, 188 (1995); W. Ketterle,
N. J. van Druten, Phys. Rev. A 54, 656 (1996); M. H. Anderson ve ark., Science 269, 198 (1995).

## Kara cisim ışıması
### Model ve varsayımlar
T sıcaklığında ısıl dengede foton gazı; mükemmel soğurucu yüzey.
### Denklemler
    B_λ = (2hc²/λ⁵) / (e^{hc/λkT} − 1),   B_ν = (2hν³/c²) / (e^{hν/kT} − 1)
    tepeler: hc/(λ_max kT) = 5 + W(−5e^{−5}) = 4,9651,  hν_max/kT = 3 + W(−3e^{−3}) = 2,8214  (W: Lambert)
    çıkış M = π∫B dν = σT⁴,  σ = 2π⁵k⁴/(15h³c²);  foton yoğunluğu n = (2ζ(3)/π²)(kT/ħc)³
    ⚠ sınır: ideal kara cisim (soğurganlık 1); gerçek yüzeyin yayıcılığı dalga boyuna bağlıdır
### Türetme
Kovuktaki elektromanyetik kiplerin sayısı ν²dν ile artar; her kip Bose–Einstein ortalama enerjisi hν/(e^{hν/kT} − 1) taşır. Tepe
koşulu dB/dλ = 0, (x − 5)eˣ + 5 = 0 denklemini verir; çözümü Lambert W ile kapalıdır.
### Sayısal yöntem ve hata
Toplam çıkış Planck yasasının sayısal integraliyle (SciPy quad), σT⁴ ile 10⁻⁹ düzeyinde uyar. Sabitler CODATA 2018 (SciPy). Rengin
gösterimi CIE 1931 renk eşleme işlevlerine uyarlanmış analitik formülle sRGB'ye çevrilir: bir gösterimdir, ölçüm değildir.
### Geçerlilik sınırı
İdeal kara cisim; gerçek yüzeyin salımı ε(λ) < 1 ile çarpılır. Kırınım ve dalga boyu kovuk boyutuna yaklaşınca kip sayımı değişir.
### Kaynaklar
M. Planck, Ann. Phys. 4, 553 (1901); C. Wyman, P.-P. Sloan, P. Shirley, J. Comput. Graph. Tech. 2, 1 (2013); CODATA 2018.
"""

_QSTAT_EN = """# Quantum distributions
Non-interacting quantum particles: Fermi, Bose and classical gases in a box; a finite number of bosons in a harmonic trap; the photon
gas (black body).

## Ideal quantum gas
### Model and assumptions
Spinless (g = 1), non-interacting particles in a 3D box, the three statistics at the same density n; temperature in units of T_F
(E_F = ħ²(6π²n/g)^{2/3}/2m).
### Equations
    occupancy ⟨n(ε)⟩ = 1/(e^{(ε−μ)/kT} ± 1)  (+ Fermi–Dirac, − Bose–Einstein),  e^{−(ε−μ)/kT} (classical)
    f_s(η) = −Li_s(−e^η),  g_s(η) = Li_s(e^η),  η = μ/kT
    fermions: f_{3/2}(η) = (4/(3√π))(T_F/T)^{3/2};  E/NkT = (3/2) f_{5/2}/f_{3/2};  P/nkT = f_{5/2}/f_{3/2}
              C/Nk = (15/4) f_{5/2}/f_{3/2} − (9/4) f_{3/2}/f_{1/2}
    bosons: above T_c, g_{3/2}(η) = ζ(3/2)(T_c/T)^{3/2};  below T_c, η = 0, N₀/N = 1 − (T/T_c)^{3/2},
            C/Nk = (15/4)(ζ(5/2)/ζ(3/2))(T/T_c)^{3/2}  (1.9257 at T_c);  T_c/T_F = 4π/(6π²ζ(3/2))^{2/3}
    Sommerfeld: μ/E_F = 1 − (π²/12)t² − (π⁴/80)t⁴,  C/Nk = (π²/2)t,  t = T/T_F;  at every T, PV = (2/3)E
    ⚠ limit: a non-interacting gas, a continuous density of states in a box; in real gases interaction shifts T_c
### Derivation
In the grand canonical ensemble the occupancy of each single-particle level is independent; with the density of states g(ε) ∝ √ε the
sums become integrals and the polylogarithms appear. Fixing N determines μ(T). In the Bose gas, once μ reaches 0 the excited states
saturate; the rest condenses into the ground state (Einstein 1925).
### Numerical method and error
f_s and g_s as 1/Γ(s)∫x^{s−1}/(e^{x−η} ± 1)dx with SciPy's quad; f_s is checked by integration by parts, by the alternating series and
against (1 − 2^{1−s})ζ(s) within 10⁻⁹, g_s within 10⁻¹². μ by Brent's method. C = dE/dT is checked by finite differences.
### Limits of validity
No interaction, no spin (for g = 2, T_F and T_c change at the same density). Below T_c the Bose gas has μ = 0 exactly (thermodynamic
limit); in a finite system condensation is smooth (the trap experiment). In real He-4 strong interactions change superfluidity and the
λ transition.
### Sources
K. Huang, Statistical Mechanics, 2nd ed. (1987) ch. 8, 11, 12; R. K. Pathria, P. D. Beale, Statistical Mechanics, 3rd ed. (2011)
ch. 7–8; A. Sommerfeld, Z. Phys. 47, 1 (1928).

## Bose condensation in a trap
### Model and assumptions
N non-interacting bosons in an isotropic harmonic trap (ħω = 1); levels n = 0, 1, 2 … with degeneracy (n + 1)(n + 2)/2. Canonical
(exact N) and grand canonical ensembles.
### Equations
    Z₁(β) = (1 − e^{−β})^{−3},   Z_N = (1/N) Σₖ Z₁(kβ) Z_{N−k}   (Borrmann–Franke)
    ⟨N₀⟩ = Σₖ Z_{N−k}/Z_N
    thermodynamic limit: kT_c = ħω (N/ζ(3))^{1/3},  N₀/N = 1 − t³;  finite-N correction −(3ζ(2)/(2ζ(3)^{2/3})) t² N^{−1/3} = −2.1825 t² N^{−1/3}
    C/Nk limit: 12(ζ(4)/ζ(3)) t³ (T < T_c);  a jump of 9ζ(3)/ζ(2) at T_c
    ⚠ limit: non-interacting atoms, an isotropic trap; in a real condensate interaction lowers the condensate fraction
### Derivation
The canonical sum of identical bosons is tied to powers of the single-particle sum by the cycle (permutation) expansion; this gives
the recursion. In the thermodynamic limit the number of excited particles saturates at ∫g(ε)/(e^{βε} − 1)dε = ζ(3)(kT/ħω)³.
### Numerical method and error
The recursion in logarithms (no overflow); for N = 3, 7, 12 checked within 10⁻⁹ against the product of generating functions without
recursion. The heat capacity is the numerical second derivative of ln Z (step 2×10⁻⁴ β). The grand canonical fugacity is solved
numerically over the levels.
### Limits of validity
No interaction (in a real atomic condensate interactions shift T_c by a few per cent and change the shape of the condensate); an
isotropic trap. For small N, C is rounded rather than sharp near T_c.
### Sources
P. Borrmann, G. Franke, J. Chem. Phys. 98, 2484 (1993); S. Grossmann, M. Holthaus, Phys. Lett. A 208, 188 (1995); W. Ketterle,
N. J. van Druten, Phys. Rev. A 54, 656 (1996); M. H. Anderson et al., Science 269, 198 (1995).

## Black-body radiation
### Model and assumptions
A photon gas in thermal equilibrium at temperature T; a perfectly absorbing surface.
### Equations
    B_λ = (2hc²/λ⁵) / (e^{hc/λkT} − 1),   B_ν = (2hν³/c²) / (e^{hν/kT} − 1)
    peaks: hc/(λ_max kT) = 5 + W(−5e^{−5}) = 4.9651,  hν_max/kT = 3 + W(−3e^{−3}) = 2.8214  (W: Lambert)
    exitance M = π∫B dν = σT⁴,  σ = 2π⁵k⁴/(15h³c²);  photon density n = (2ζ(3)/π²)(kT/ħc)³
    ⚠ limit: an ideal black body (absorptivity 1); a real surface has a wavelength-dependent emissivity
### Derivation
The number of electromagnetic modes in a cavity grows as ν²dν; each mode carries the Bose–Einstein mean energy hν/(e^{hν/kT} − 1). The
peak condition dB/dλ = 0 gives (x − 5)eˣ + 5 = 0, solved in closed form by Lambert's W.
### Numerical method and error
The total exitance by numerical integration of Planck's law (SciPy's quad) agrees with σT⁴ to about 10⁻⁹. Constants from CODATA 2018
(SciPy). The colour shown uses the analytic fits of the CIE 1931 colour matching functions, converted to sRGB: an illustration, not
a measurement.
### Limits of validity
An ideal black body; the emission of a real surface is multiplied by ε(λ) < 1. When the wavelength approaches the size of the cavity,
mode counting changes.
### Sources
M. Planck, Ann. Phys. 4, 553 (1901); C. Wyman, P.-P. Sloan, P. Shirley, J. Comput. Graph. Tech. 2, 1 (2013); CODATA 2018.
"""

_HEAT_TR = """# Isı sığası
Katıların örgü ve elektron ısı sığası, ölçülmüş verilere eğri uyarlama ve iki düzeyli sistemin Schottky tepesi. C mol atom başına
(J mol⁻¹ K⁻¹), R gaz sabiti.

## Katı: Debye ve Einstein
### Model ve varsayımlar
Debye: fononlar ω = vk ile, kesim θ_D; Einstein: bütün atomlar aynı θ_E frekansında. Metalde serbest elektronların γT terimi.
### Denklemler
    Debye: C/(Nk) = 9(T/θ_D)³ ∫₀^{θ_D/T} x⁴eˣ/(eˣ − 1)² dx  → 3 (sıcak),  (12π⁴/5)(T/θ_D)³ (soğuk)
    Einstein: C/(Nk) = 3x²eˣ/(eˣ − 1)²,  x = θ_E/T;  θ_E = √(3/5) θ_D (aynı yüksek T düzeltmesi)
    toplam C = n_atom R C_lat + γT;  sıcakta Debye ≈ 3[1 − u²/20 + u⁴/560], u = θ_D/T
    ⚠ sınır: Debye: tek ses hızı ve küresel kesim; gerçek fonon durum yoğunluğu θ_D'yi sıcaklığa bağlı yapar
### Türetme
3N kipin her biri bir kuantum salınıcıdır. Debye kip yoğunluğunu ω² ile alır ve 3N kipte keser; düşük T'de yalnız ses dalgaları
uyarılır ve T³ yasası çıkar. Einstein tek frekans alır; düşük T'de üstel düşer (gerçek katıya uymaz). Elektronlarda yalnız Fermi
düzeyinin kT yakınındakiler uyarılır: C_e = (π²/2)Nk(T/T_F) = γT.
### Sayısal yöntem ve hata
Debye integrali SciPy quad (bağıl 10⁻¹²); x_D > 60'ta tam değer 4π⁴/15; çok küçük x_D'de x³/3. Kuyruk ayrı bir seriyle 10⁻¹⁰ içinde,
C = dE/dT ayrı tümlenen enerjiyle sınanır. Elementlerin θ_D ve γ değerleri Kittel (2005) tablolarından.
### Geçerlilik sınırı
Tek θ_D bütün fonon tayfını yaklaştırır; gerçek katıda θ_D sıcaklıkla değişir. Ölçüm C_p'dir, model C_v; yüksek T'de fark birkaç
yüzde. Süperiletkenlerde T_c altında elektron terimi başkadır.
### Kaynaklar
P. Debye, Ann. Phys. 39, 789 (1912); A. Einstein, Ann. Phys. 22, 180 (1907); C. Kittel (2005) bölüm 5–6; N. W. Ashcroft, N. D. Mermin
(1976) bölüm 2, 23.

## Ölçüme uyarlama
### Model ve varsayımlar
Kullanıcının (T, C, hata) dosyası ya da programın örnek verisi (bakırın Kittel değerleriyle yapılmış, ölçüm değil). Düşük T'de
C = γT + βT³; bütün eğride Debye + γT.
### Denklemler
    C/T = γ + βT²  (T ≤ T_max noktalarına ağırlıklı doğru)
    θ_D = (12π⁴ n_atom R / (5β))^{1/3},   σ_θ = θ_D σ_β/(3β)
    bütün eğri: C = n_atom R C_D(T; θ_D) + γT  (doğrusal olmayan en küçük kareler)
    χ²/sd = Σ[(C − C_model)/σ]²/(N − p)
    ⚠ sınır: γ + βT² yalnız T ≪ θ_D'de (kabaca T < θ_D/50); manyetik ve Schottky katkıları ayrıca ayrılmalı
### Türetme
Düşük T'de Debye integrali (12π⁴/5)(T/θ)³'e iner; elektron terimi γT ile birlikte C/T, T²'ye karşı doğrudur: kesişim γ, eğim β. θ_D'nin
hatası β'nın hatasından yayılımla.
### Sayısal yöntem ve hata
Doğru NumPy lstsq ile, kovaryanstan hatalar; χ²/sd > 1 ise (ya da hata verilmemişse) hatalar dağılmayla büyütülür. Bütün eğri SciPy
curve_fit (sınırlı). 200 tohumda sapmaların ortalaması 0'a, yayılımı 1'e yakın (test). Noktalı virgüllü ve ondalık virgüllü dosya
okunur.
### Geçerlilik sınırı
T_max yükseldikçe istatistik hata küçülür ama T⁵ terimi sistematik hata getirir; araştırma modu bunu tarar. Manyetik ya da Schottky
katkısı olan malzemede doğru modeli seçmek kullanıcınındır.
### Kaynaklar
C. Kittel (2005) bölüm 5–6; P. R. Bevington, D. K. Robinson, Data Reduction and Error Analysis, 3. bs. (McGraw-Hill, 2003).

## İki düzey: Schottky
### Model ve varsayımlar
Aralığı Δ (K biriminde), katlılıkları g₀ (alt) ve g₁ (üst) olan bağımsız iki düzeyli sistemler.
### Denklemler
    Z = g₀ + g₁e^{−Δ/T},   E/N = Δ r/(1 + r),  r = (g₁/g₀)e^{−Δ/T}
    C/(Nk) = x² r/(1 + r)²,  x = Δ/T
    S/(Nk) = ln Z + E/(NkT):  soğukta ln g₀, sıcakta ln(g₀ + g₁);  ∫ C/T dT = ln(1 + g₁/g₀)
    g₀ = g₁'de tepe x tanh(x/2) = 2 koşulunda: T ≈ 0,4168Δ, C_max ≈ 0,439 Nk
    ⚠ sınır: yalnız iki düzey; üst düzeyler ve düzeyler arası etkileşme yok
### Türetme
Kanonik toplamdan E = −∂ln Z/∂β, C = dE/dT. Sıcakta iki düzey eşit dolar ve C sıfıra iner; soğukta üst düzeye çıkmak için yeterli
enerji yoktur. Arada tepe olur. Entropinin artışı ısı sığasının C/T integralidir.
### Sayısal yöntem ve hata
Kapalı formüller; tepe x üzerinde sınırlı skaler en büyütmeyle (10⁻¹²). C = dE/dT ve ∫C/T dT testte sayısal olarak sınanır.
### Geçerlilik sınırı
Bağımsız iki düzey; gerçek paramanyetik tuzlarda ve kusurlarda düzeyler arası etkileşme ve daha çok düzey olabilir.
### Kaynaklar
W. Schottky, Phys. Z. 23, 448 (1922); C. Kittel, H. Kroemer, Thermal Physics, 2. bs. (Freeman, 1980) bölüm 3.
"""

_HEAT_EN = """# Heat capacity
The lattice and electronic heat capacity of solids, fits to measured data, and the Schottky peak of a two-level system. C per mole of
atoms (J mol⁻¹ K⁻¹), R the gas constant.

## Solid: Debye and Einstein
### Model and assumptions
Debye: phonons with ω = vk, cut at θ_D; Einstein: all atoms at the same frequency θ_E. In a metal the γT term of the free electrons.
### Equations
    Debye: C/(Nk) = 9(T/θ_D)³ ∫₀^{θ_D/T} x⁴eˣ/(eˣ − 1)² dx  → 3 (hot),  (12π⁴/5)(T/θ_D)³ (cold)
    Einstein: C/(Nk) = 3x²eˣ/(eˣ − 1)²,  x = θ_E/T;  θ_E = √(3/5) θ_D (same high-T correction)
    total C = n_atom R C_lat + γT;  when hot, Debye ≈ 3[1 − u²/20 + u⁴/560], u = θ_D/T
    ⚠ limit: Debye: one sound speed and a spherical cut-off; the real phonon density of states makes θ_D depend on temperature
### Derivation
Each of the 3N modes is a quantum oscillator. Debye takes the mode density ∝ ω² and cuts it at 3N modes; at low T only sound waves are
excited and the T³ law follows. Einstein takes one frequency; at low T it falls exponentially (not like a real solid). Of the
electrons only those within kT of the Fermi level are excited: C_e = (π²/2)Nk(T/T_F) = γT.
### Numerical method and error
The Debye integral by SciPy's quad (relative 10⁻¹²); for x_D > 60 the full value 4π⁴/15; for very small x_D, x³/3. The tail is checked
by a separate series within 10⁻¹⁰, and C = dE/dT against the separately integrated energy. θ_D and γ of the elements from Kittel
(2005) tables.
### Limits of validity
One θ_D approximates the whole phonon spectrum; in a real solid θ_D changes with temperature. A measurement gives C_p, the model C_v;
at high T they differ by a few per cent. In superconductors the electronic term differs below T_c.
### Sources
P. Debye, Ann. Phys. 39, 789 (1912); A. Einstein, Ann. Phys. 22, 180 (1907); C. Kittel (2005) ch. 5–6; N. W. Ashcroft, N. D. Mermin
(1976) ch. 2, 23.

## Fit to a measurement
### Model and assumptions
The user's (T, C, error) file or the program's example data (made with Kittel's values for copper, not a measurement). At low T,
C = γT + βT³; over the whole curve Debye + γT.
### Equations
    C/T = γ + βT²  (a weighted straight line through the points with T ≤ T_max)
    θ_D = (12π⁴ n_atom R / (5β))^{1/3},   σ_θ = θ_D σ_β/(3β)
    whole curve: C = n_atom R C_D(T; θ_D) + γT  (nonlinear least squares)
    χ²/dof = Σ[(C − C_model)/σ]²/(N − p)
    ⚠ limit: γ + βT² holds only for T ≪ θ_D (roughly T < θ_D/50); magnetic and Schottky contributions must be taken out separately
### Derivation
At low T the Debye integral reduces to (12π⁴/5)(T/θ)³; with the electronic term γT, C/T is a straight line against T²: intercept γ,
slope β. The error of θ_D follows from that of β by propagation.
### Numerical method and error
The line by NumPy's lstsq with errors from the covariance; when χ²/dof > 1 (or no errors were given) the errors are widened by the
scatter. The whole curve by SciPy's curve_fit (bounded). Over 200 seeds the pulls have mean near 0 and spread near 1 (tested). Files
with semicolons and decimal commas are read.
### Limits of validity
Raising T_max lowers the statistical error but brings a systematic error from the T⁵ term; research mode scans this. For a material
with magnetic or Schottky contributions the choice of model is the user's.
### Sources
C. Kittel (2005) ch. 5–6; P. R. Bevington, D. K. Robinson, Data Reduction and Error Analysis, 3rd ed. (McGraw-Hill, 2003).

## Two levels: Schottky
### Model and assumptions
Independent two-level systems with spacing Δ (in K) and degeneracies g₀ (lower) and g₁ (upper).
### Equations
    Z = g₀ + g₁e^{−Δ/T},   E/N = Δ r/(1 + r),  r = (g₁/g₀)e^{−Δ/T}
    C/(Nk) = x² r/(1 + r)²,  x = Δ/T
    S/(Nk) = ln Z + E/(NkT):  ln g₀ when cold, ln(g₀ + g₁) when hot;  ∫ C/T dT = ln(1 + g₁/g₀)
    for g₀ = g₁ the peak is at x tanh(x/2) = 2: T ≈ 0.4168Δ, C_max ≈ 0.439 Nk
    ⚠ limit: two levels only; no higher levels and no interaction between levels
### Derivation
From the canonical sum E = −∂ln Z/∂β and C = dE/dT. When hot the two levels are equally filled and C falls to zero; when cold there is
not enough energy to reach the upper level. In between there is a peak. The rise of the entropy is the integral of C/T.
### Numerical method and error
Closed formulas; the peak by bounded scalar maximisation over x (10⁻¹²). C = dE/dT and ∫C/T dT are checked numerically in the tests.
### Limits of validity
Independent two levels; in real paramagnetic salts and defects there can be interactions and more levels.
### Sources
W. Schottky, Phys. Z. 23, 448 (1922); C. Kittel, H. Kroemer, Thermal Physics, 2nd ed. (Freeman, 1980) ch. 3.
"""

_IDEAL_TR = """# İdeal gaz
Sert disk gazının kesin moleküler dinamiği ve ideal gazın ısı makinesi çevrimleri.

## Sert disk gazı
### Model ve varsayımlar
Birim kutuda N sert disk, sert duvarlar, çekim yok; m = 1, k = 1, kutu kenarı 1. Alan kesri η = Nπσ²/4. 2B'de kT = ⟨mv²/2⟩.
### Denklemler
    Z = PA/(NkT),  A = (1 − σ)² (disk merkezlerinin ulaşabildiği alan)
    duvar basıncı: P = Σ(2m|v⊥|)/(çevre × süre);  virial: Z = 1 + (1/(2NkT t)) Σ_çarpışma σ |Δp|
    virial açılımı Z = 1 + 2η + 3,12802η² + 4,25785η³ + …  (B₂, B₃ kesin; B₄ Clisby–McCoy)
    Henderson: Z = (1 + η²/8)/(1 − η)²  (yaklaşık, ~%1)
    2B Maxwell: f(v) = (mv/kT) e^{−mv²/2kT},  ⟨v⁴⟩/⟨v²⟩² = 2
    Enskog çarpışma sıklığı: ν = 2σ n_A g(σ) √(πkT/m),  g(σ) = (Z − 1)/(2η)
    ⚠ sınır: sert diskler: çekim yok; virial serisi yüksek yoğunlukta (η > 0,5) kırılır, katılaşma η ≈ 0,70'te
### Türetme
Duvara her çarpmada aktarılan momentumun zaman ortalaması basınçtır. Virial teoremi, çarpışmalarda aktarılan momentumu ideal gazdan
sapmaya bağlar. Düşük yoğunlukta Z → 1 (ideal gaz yasası PA = NkT). Moleküler kaos varsayımı Enskog sıklığını, enerji eşbölüşümü
Maxwell dağılımını verir.
### Sayısal yöntem ve hata
Olaya dayalı kesin moleküler dinamik: zaman adımı yok, program bir çarpışmadan ötekine atlar (disk–disk ve disk–duvar zamanları
ikinci derece denklemden). Enerji makine duyarlığında korunur, örtüşme olmaz. Z duvardan ve virialden, koşunun ikinci yarısının 10
bloğundan hatasıyla. En çok 3 000 000 olay.
### Geçerlilik sınırı
İki boyut, sert çekirdek, çekim yok (van der Waals değil); küçük kutu ve duvar etkileri yüksek η'da yüzde birkaçı bulur. Hareket
kaotiktir: başka işletim sisteminde son basamaklar ayrılabilir, istatistik sonuç değişmez.
### Kaynaklar
B. J. Alder, T. E. Wainwright, J. Chem. Phys. 31, 459 (1959); D. Henderson, Mol. Phys. 30, 971 (1975); N. Clisby, B. M. McCoy,
J. Stat. Phys. 122, 15 (2006); D. C. Rapaport, The Art of Molecular Dynamics Simulation, 2. bs. (Cambridge, 2004) bölüm 14.

## Isı makinesi çevrimi
### Model ve varsayımlar
1 mol ideal gaz (tek ya da iki atomlu, sabit γ = C_p/C_v), tersinir, sürtünmesiz çevrimler: Carnot, Otto, Diesel, Stirling; T_soğuk ve
T_sıcak arasında, hacim oranı r = V_max/V_min.
### Denklemler
    PV = nRT,  adyabat PV^γ = sabit,  W = ∮P dV,  Q = ΔU + W,  ΔU = nC_vΔT
    verim η = W/Q_alınan
    Carnot: 1 − T_s/T_h;  Otto: 1 − r^{1−γ};  Diesel: 1 − r^{1−γ}(r_c^γ − 1)/(γ(r_c − 1));  ideal rejeneratörlü Stirling = Carnot
    entropi S − S_a = nC_v ln(T/T_a) + nR ln(V/V_a);  çevrimde ΣQ/T = 0 (Clausius)
    ⚠ sınır: ideal gaz ve tersinir adımlar; sürtünme, ısı kaybı ve sonlu hız yok, gerçek makinede verim daha düşüktür
### Türetme
Birinci yasa her bacakta Q = ΔU + W; çevrimde ΔU = 0, böylece net iş alınan ve verilen ısının farkıdır. Kapalı verim formülleri
adyabatlarda TV^{γ−1} = sabit ilişkisinden gelir. İkinci yasa: tersinir çevrimde ΣQ/T = 0, iki sıcaklık arasındaki en büyük verim
Carnot'nunkidir.
### Sayısal yöntem ve hata
Her bacakta W = ∫P dV, 4000 noktada Simpson kuralıyla; ayrıca P–V çokgeninin alanı (ayakkabı bağı formülü). Kapalı verim formülleriyle
10⁻⁸ içinde; çevrimde ΣQ = W ve ΔS = 0 sınanır.
### Geçerlilik sınırı
Tersinir ve sabit ısı sığalı ideal gaz; gerçek motorda sürtünme, ısı kaçağı, sonlu hız ve yanma kimyası verimi çok düşürür.
### Kaynaklar
S. Carnot, Réflexions sur la puissance motrice du feu (1824); R. Clausius, Ann. Phys. 169, 481 (1854); H. B. Callen, Thermodynamics and
an Introduction to Thermostatistics, 2. bs. (Wiley, 1985) bölüm 4.
"""

_IDEAL_EN = """# Ideal gas
Exact molecular dynamics of a hard-disk gas, and heat-engine cycles of an ideal gas.

## Hard-disk gas
### Model and assumptions
N hard disks in the unit box, hard walls, no attraction; m = 1, k = 1, box side 1. Area fraction η = Nπσ²/4. In 2D, kT = ⟨mv²/2⟩.
### Equations
    Z = PA/(NkT),  A = (1 − σ)² (the area the disk centres can reach)
    wall pressure: P = Σ(2m|v⊥|)/(perimeter × time);  virial: Z = 1 + (1/(2NkT t)) Σ_collisions σ |Δp|
    virial series Z = 1 + 2η + 3.12802η² + 4.25785η³ + …  (B₂, B₃ exact; B₄ Clisby–McCoy)
    Henderson: Z = (1 + η²/8)/(1 − η)²  (approximate, about 1 %)
    2D Maxwell: f(v) = (mv/kT) e^{−mv²/2kT},  ⟨v⁴⟩/⟨v²⟩² = 2
    Enskog collision rate: ν = 2σ n_A g(σ) √(πkT/m),  g(σ) = (Z − 1)/(2η)
    ⚠ limit: hard disks: no attraction; the virial series breaks down at high density (η > 0.5), freezing near η ≈ 0.70
### Derivation
The pressure is the time average of the momentum given to the wall at each hit. The virial theorem ties the momentum exchanged in
collisions to the departure from the ideal gas. At low density Z → 1 (the ideal gas law PA = NkT). Molecular chaos gives the Enskog
rate, equipartition the Maxwell distribution.
### Numerical method and error
Exact event-driven molecular dynamics: no time step, the program jumps from one collision to the next (disk–disk and disk–wall times
from a quadratic equation). The energy is kept to machine precision and disks never overlap. Z from the wall and from the virial, with
an error from 10 blocks of the second half of the run. At most 3 000 000 events.
### Limits of validity
Two dimensions, hard cores, no attraction (not van der Waals); a small box and wall effects reach a few per cent at high η. The
motion is chaotic: on another operating system the last digits can differ, the statistical result does not.
### Sources
B. J. Alder, T. E. Wainwright, J. Chem. Phys. 31, 459 (1959); D. Henderson, Mol. Phys. 30, 971 (1975); N. Clisby, B. M. McCoy, J. Stat.
Phys. 122, 15 (2006); D. C. Rapaport, The Art of Molecular Dynamics Simulation, 2nd ed. (Cambridge, 2004) ch. 14.

## Heat-engine cycle
### Model and assumptions
1 mol of ideal gas (monatomic or diatomic, constant γ = C_p/C_v), reversible frictionless cycles: Carnot, Otto, Diesel, Stirling;
between T_cold and T_hot with volume ratio r = V_max/V_min.
### Equations
    PV = nRT,  adiabat PV^γ = const,  W = ∮P dV,  Q = ΔU + W,  ΔU = nC_vΔT
    efficiency η = W/Q_in
    Carnot: 1 − T_c/T_h;  Otto: 1 − r^{1−γ};  Diesel: 1 − r^{1−γ}(r_c^γ − 1)/(γ(r_c − 1));  Stirling with an ideal regenerator = Carnot
    entropy S − S_a = nC_v ln(T/T_a) + nR ln(V/V_a);  over the cycle ΣQ/T = 0 (Clausius)
    ⚠ limit: an ideal gas and reversible steps; no friction, heat loss or finite speed, a real engine has a lower efficiency
### Derivation
The first law on each leg, Q = ΔU + W; over a cycle ΔU = 0, so the net work is the heat taken in minus the heat given out. The closed
efficiency formulas follow from TV^{γ−1} = const on the adiabats. Second law: in a reversible cycle ΣQ/T = 0, and the largest
efficiency between two temperatures is Carnot's.
### Numerical method and error
On each leg W = ∫P dV by Simpson's rule on 4000 points; also as the area of the P–V polygon (shoelace formula). Within 10⁻⁸ of the
closed efficiency formulas; ΣQ = W and ΔS = 0 over the cycle are checked.
### Limits of validity
A reversible ideal gas with constant heat capacities; in a real engine friction, heat leaks, finite speed and combustion chemistry
lower the efficiency a lot.
### Sources
S. Carnot, Réflexions sur la puissance motrice du feu (1824); R. Clausius, Ann. Phys. 169, 481 (1854); H. B. Callen, Thermodynamics and
an Introduction to Thermostatistics, 2nd ed. (Wiley, 1985) ch. 4.
"""

TOPICS = {"ising": (_ISING_TR, _ISING_EN), "walk": (_WALK_TR, _WALK_EN), "qstat": (_QSTAT_TR, _QSTAT_EN), "heat": (_HEAT_TR, _HEAT_EN),
          "ideal": (_IDEAL_TR, _IDEAL_EN)}
