# İstatistiksel Fizik ve Termodinamik Laboratuvarı / Statistical Physics and Thermodynamics Laboratory

*Türkçe:* Physics Campus başlangıç ekranındaki **İstatistiksel Fizik ve Termodinamik Laboratuvarı** kartı ya da `Statistical_Physics_Lab.bat` (Linux/macOS: `./Statistical_Physics_Lab.sh`). / *English:* the **Statistical Physics and Thermodynamics Laboratory** card on the Physics Campus start screen, or `Statistical_Physics_Lab.bat` (Linux/macOS: `./Statistical_Physics_Lab.sh`).

Bu sürümde Ising sekmesi, Rastgele yürüyüş ve difüzyon sekmesi ve araştırma modu var; kuantum dağılımları, ısı sığası ve ideal gaz sonraki yamalarla gelir. / This version has the Ising tab, the Random walk and diffusion tab and research mode; quantum distributions, heat capacity and the ideal gas come with the next patches.

## Türkçe

| Deney | Ne hesaplanır | Neyle sınandı (`tests/test_stat_lab.py`) |
|---|---|---|
| **Tek sıcaklıkta örgü** | Kenarları dolanan L×L kare örgüde Metropolis (çift L'de dama tahtası, tek L'de komşusuz sınıflar), Wolff ya da Swendsen–Wang kümesi Monte Carlo; ⟨e⟩, ⟨\|m\|⟩, c, χ, Binder kümülantı U₄ bütün seriden, hataları 20 blokla jackknife ve özilinti süresinden; özilinti süresi τ ve seri kısaysa uyarı; dış alan H (Metropolis) | Onsager'in enerjisi ve Yang'ın mıknatıslanması (T_c'den uzakta, 32×32); tek L (5×5, 7×7) satır aktarım matrisiyle; T_c yakınında (L = 16, T = 2,3) kısa Metropolis koşuları uzun Wolff referansıyla 4σ içinde; aynı tohum aynı seri |
| **Sıcaklık taraması** | Sıcaktan soğuğa, her sıcaklık bir öncekinin son örgüsünden başlayarak; ⟨\|m\|⟩, ⟨e⟩, c eğrileri sonsuz örgünün kesin eğrileriyle yan yana; c ve χ tepelerinin yeri | Kesin eğriler: Onsager (1944), Yang (1952) |
| **4×4 örgü: tam sayım** | 65 536 durumun hepsinden kesin ⟨e⟩, ⟨\|m\|⟩, c, χ; aynı örgüde Monte Carlo ve farkı σ biriminde | 2×2 örgü elle sayıldı; Metropolis ve Wolff sayımla 4σ içinde |
| **1B zincir: aktarım matrisi** | Sonsuz zincirde m(H), e, c, χ, ilinti uzunluğu ξ; resim aynı olasılıklarla çekilmiş zincirler | 10 spinlik kapalı zincirin bütün durumları (Z = λ₊¹⁰ + λ₋¹⁰); e = −tanh(1/T), c = (1/T)²/cosh²(1/T), χ = e^(2/T)/T; komşu spinlerin ilintisi tanh(1/T) |

**Rastgele yürüyüş ve difüzyon** (`tests/test_walk.py`)

| Deney | Ne hesaplanır | Neyle sınandı |
|---|---|---|
| **Yürüyücüler: ⟨r²⟩ ve D** | 1B, 2B, 3B örgüde birim adımlı ya da Gauss adımlı bağımsız yürüyücüler; ⟨r²⟩(t) ve hatası (r²'nin yayılımı / √N), D = ⟨r²⟩/(2dn), bir koordinatın dağılımı ve ⟨x⁴⟩/⟨x²⟩² (hatası 100 grupla jackknife) | ⟨r²⟩ = n (örgü), d·n (Gauss); D = 1/(2d); 1B'de son nokta dağılımı ikiterimli; ⟨x⁴⟩/⟨x²⟩² kesin (1B'de 3 − 2/n); 30 tohumda sapmaların ortalaması ve yayılımı (hatalar ne küçük ne büyük) |
| **Başlangıca dönüş (Pólya)** | Her yürüyücünün ilk dönüş adımı; n adım içinde dönenlerin oranı ve ilk dönüş dağılımı; kesin eğriler | u_2m (1B: C(2m,m)/4^m, 2B: karesi, 3B: Σ C(m,k)² C(2k,k) özyinelemesi, çok terimlilerle ayrıca sayıldı); yenileme denklemi düz toplamla; 1B'de 1 − C(2m,m)/4^m; 3B toplamı Watson'ın u(1) = 1,516386059'u 1e−7 içinde; Monte Carlo kesin değerlerle 4σ içinde |
| **Difüzyon denklemi** | ∂u/∂t = D ∂²u/∂x², Crank–Nicolson (ilk adım dört örtük Euler çeyrek adımı), soğuran ya da yansıtan uçlar, dar tepe ya da basamak başlangıcı; u(x, t), kesin çözümden sapma, ∫u dx | Kesin çözüm görüntüler yöntemiyle, ayrıca sinüs/kosinüs serisiyle; h ve Δt yarıya inince hata 4 kat düşer (derece 2); yansıtan uçta ∫u dx yuvarlama içinde korunur; büyük adımda basamak başlangıcı dalgalanmaz |

Onsager'in enerji formülü ayrıca onun çift katlı serbest enerji integralinin türeviyle, ısı sığası enerjinin türeviyle sınanır; T_c = 2/ln(1+√2) ve T_c'de e = −√2.

**Bilmeniz gerekenler**
- Birimler: sıcaklık J/k_B, alan J; J = 1, k_B = 1. Sayılar boyutsuzdur.
- Model en yakın komşuları ve ±1 spinleri alır; gerçek mıknatısta spin her yöne dönebilir (Heisenberg), dipol etkileşmesi ve kusurlar vardır.
- Kesin sonuçlar sonsuz örgü ve H = 0 içindir; alanda kesin çözüm yoktur. T_c yakınında sonlu örgü sonsuz örgüden ayrılır.
- c, χ ve U₄ bütün seriden hesaplanır, hataları 20 blokla jackknife'tan; ⟨e⟩ ve ⟨|m|⟩'nin hatası en az √(2τ·var/n). Seri 50τ'dan kısaysa c, χ ve U₄ güvenilmez, bloklar 5τ'dan kısaysa hataları küçük görünebilir; program ikisini de yazar. T_c yakınında Metropolis yavaşlar (L = 48'de τ ≈ 30–45 tarama): orada bir küme yöntemi (Wolff ya da Swendsen–Wang) seçin ya da tarama sayısını artırın.
- Rastgele yürüyüşte adımlar bağımsızdır ve yürüyücüler birbirini görmez; D adım uzunluğu ve süresi 1 alınarak verilir (D = a²/(2dτ)). D son zamandaki ⟨r²⟩'den alınır, çünkü farklı zamanlardaki ⟨r²⟩ aynı yürüyücülerden gelir ve ilintilidir.
- Difüzyon denklemi sabit D ile çözülür; kesin çözüm görüntüler yöntemiyle sonsuz bir toplamdır (terimler ihmal edilecek kadar küçülünce kesilir). Crank–Nicolson her Δt'de kararlıdır ama doğruluğu h ve Δt'ye bağlıdır; sapma grafiği bunu gösterir.
- Wolff kümesi burada saf Python'dur: L ≤ 96. Swendsen–Wang NumPy/SciPy ile hızlıdır. İki küme yöntemi de yalnız H = 0'da çalışır. Hesap çok uzun sürecekse (L² × tarama × sıcaklık sayısı > 1,2·10⁸) başlamadan reddedilir.

## English

| Experiment | What is calculated | Checked against (`tests/test_stat_lab.py`) |
|---|---|---|
| **Lattice at one temperature** | Metropolis (checkerboard for even L, classes without neighbours for odd L), Wolff or Swendsen–Wang cluster Monte Carlo on a periodic L×L square lattice; ⟨e⟩, ⟨\|m\|⟩, c, χ, Binder cumulant U₄ from the whole series, errors from a jackknife over 20 blocks and the autocorrelation time; the autocorrelation time τ and a warning when the series is short; an outer field H (Metropolis) | Onsager's energy and Yang's magnetisation (away from T_c, 32×32); odd L (5×5, 7×7) against the row transfer matrix; near T_c (L = 16, T = 2.3) short Metropolis runs within 4σ of a long Wolff reference; the same seed gives the same series |
| **Temperature scan** | From hot to cold, each temperature starting from the last lattice of the one before; ⟨\|m\|⟩, ⟨e⟩, c next to the exact curves of the infinite lattice; where c and χ peak | Exact curves: Onsager (1944), Yang (1952) |
| **4×4 lattice: every state** | Exact ⟨e⟩, ⟨\|m\|⟩, c, χ from all 65 536 states; Monte Carlo on the same lattice and the difference in σ | 2×2 lattice counted by hand; Metropolis and Wolff within 4σ of the count |
| **1D chain: transfer matrix** | m(H), e, c, χ and the correlation length ξ of the infinite chain; the picture shows chains drawn with the same probabilities | Every state of a closed chain of 10 spins (Z = λ₊¹⁰ + λ₋¹⁰); e = −tanh(1/T), c = (1/T)²/cosh²(1/T), χ = e^(2/T)/T; neighbour correlation tanh(1/T) |

**Random walk and diffusion** (`tests/test_walk.py`)

| Experiment | What is calculated | Checked against |
|---|---|---|
| **Walkers: ⟨r²⟩ and D** | Independent walkers with unit lattice steps or Gaussian steps in 1D, 2D, 3D; ⟨r²⟩(t) and its error (spread of r² / √N), D = ⟨r²⟩/(2dn), the distribution of one coordinate and ⟨x⁴⟩/⟨x²⟩² (error by a jackknife over 100 groups) | ⟨r²⟩ = n (lattice), d·n (Gaussian); D = 1/(2d); in 1D the end distribution is binomial; ⟨x⁴⟩/⟨x²⟩² exact (3 − 2/n in 1D); over 30 seeds the mean and spread of the pulls (errors neither too small nor too large) |
| **Return to the origin (Pólya)** | The step of each walker's first return; the fraction returned within n steps and the distribution of the first return; the exact curves | u_2m (1D: C(2m,m)/4^m, 2D: its square, 3D: the recurrence for Σ C(m,k)² C(2k,k), also counted from the multinomials); the renewal equation by the plain sum; 1 − C(2m,m)/4^m in 1D; the 3D sum equals Watson's u(1) = 1.516386059 within 1e−7; Monte Carlo within 4σ of the exact values |
| **Diffusion equation** | ∂u/∂t = D ∂²u/∂x² by Crank–Nicolson (the first step four implicit Euler quarter steps), absorbing or reflecting ends, a narrow peak or a step to start; u(x, t), the deviation from the exact solution, ∫u dx | The exact solution by the method of images, also as a sine/cosine series; halving h and Δt lowers the error four times (order 2); with reflecting ends ∫u dx is kept to rounding; a step start gives no wiggles with a large time step |

Onsager's energy formula is also checked against the derivative of his double-integral free energy, the heat capacity against the derivative of the energy; T_c = 2/ln(1+√2) and e = −√2 at T_c.

**Good to know**
- Units: temperature in J/k_B, field in J; J = 1, k_B = 1. The numbers are dimensionless.
- The model has nearest neighbours and ±1 spins; in a real magnet a spin can point anywhere (Heisenberg), and there are dipole interactions and defects.
- The exact results are for the infinite lattice at H = 0; there is no exact solution in a field. Near T_c a finite lattice differs from the infinite one.
- c, χ and U₄ are computed from the whole series, their errors from a jackknife over 20 blocks; the error of ⟨e⟩ and ⟨|m|⟩ is at least √(2τ·var/n). When the series is shorter than 50τ, c, χ and U₄ cannot be trusted, and when the blocks are shorter than 5τ their errors may look too small; the program says both. Near T_c Metropolis slows down (τ ≈ 30–45 sweeps at L = 48): choose a cluster method (Wolff or Swendsen–Wang) there, or use more sweeps.
- In the random walk the steps are independent and the walkers do not see each other; D is given with a step length and a step time of 1 (D = a²/(2dτ)). D is taken from ⟨r²⟩ at the last time, since ⟨r²⟩ at different times comes from the same walkers and is correlated.
- The diffusion equation is solved with a constant D; the exact solution by the method of images is an infinite sum (cut where the terms are negligible). Crank–Nicolson is stable for every Δt, but its accuracy depends on h and Δt; the deviation graph shows it.
- The Wolff cluster algorithm is pure Python here: L ≤ 96. Swendsen–Wang is fast with NumPy/SciPy. Both cluster methods work only at H = 0. A run that would take too long (L² × sweeps × temperatures > 1.2·10⁸) is refused before it starts.

## Araştırma modu / Research mode

*Türkçe:* **Deney → Araştırma modu** pencerenin hesabını bir alanın taraması (baş, son, adım) ve isteğe bağlı bir seri boyunca, tekrarlarla çalıştırır. Her noktanın tohumu ilk tohumdan sayılır, böylece her nokta tek başına yeniden üretilebilir. Çıktı klasörüne şunlar yazılır: `input.json` (aynı çalışmayı yeniden yapmak için), `results.csv` (her tekrar), `summary.csv` (tekrarların ortalaması ve hatası, yanında sonsuz örgünün kesin değerleri; hata, tekrarların standart hatası ile koşuların kendi hatalarının birleşiminden √Σσᵢ²/n büyük olanıdır, çünkü iki üç tekrarın yayılımı tek başına çok belirsizdir), her büyüklük için bir SVG grafik ve `methods.md` (yöntem, yalnız kullanılan algoritma ve onun kaynağıyla; ayarlar, tohumlar, program, NumPy ve SciPy sürümleri, kaynaklar). Aynı çalışma pencere açmadan da çalışır: `python launch_stat_lab.py --research input.json --out klasör --lang tr`.

Ising için T taraması ve L serisi sonlu boyut ölçeklemesi yapar: ardışık L'lerin Binder U₄ eğrilerinin kesiştiği sıcaklık (T_c tahmini, hatasıyla; farkın işaret değiştirdiği yerin çevresindeki dört sıcaklıktan ağırlıklı doğruyla), T_c'de ⟨|m|⟩ ∝ L^(−β/ν) ve χ ∝ L^(γ/ν) uydurmaları (T_c'nin tam değeri taramaya kendiliğinden ek nokta olarak girer ve `input.json`'da görünür; χ orada çok eğri olduğundan ara değer kaydırırdı, ek nokta yoksa en yakın üç sıcaklıktan ikinci dereceden ara değer alınır); kesin değerler 2,269185, 1/8 ve 7/4 ile σ biriminde karşılaştırılır. Yöntem olarak Swendsen–Wang kümeleri önerilir (NumPy/SciPy, T_c'de yavaşlamaz; L = 64'te tarama başına yaklaşık 1 ms). Sınama (`tests/test_research.py`): L = 8, 16, 32 ile Swendsen–Wang ve L = 8, 16 ile Wolff çalışmalarında kesişim ve γ/ν kesin değerlerle 3σ içinde; T_c'de U₄ evrensel 0,611 değerine yakın (Kamieniarz ve Blöte 1993). Kapsama sınaması: bilinen bir kuvvet yasası ve bilinen U₄ doğruları gürültüyle 1500 kez çözümlendiğinde 2, 3, 4 ve 8 tekrarda 3σ dışı oranı %1'in, sapmaların yayılımı 1,1'in altında.

*English:* **Experiment → Research mode** runs the window's calculation over a sweep of a field (from, to, step) and an optional series, with repeats. The seed of each point counts up from the first seed, so any point can be repeated alone. The output folder gets `input.json` (to repeat the study), `results.csv` (every repeat), `summary.csv` (the mean of the repeats and its error, next to the exact values of the infinite lattice; the error is the larger of the standard error of the repeats and the runs' own errors joined, √Σσᵢ²/n, since the spread of two or three repeats is itself very uncertain), one SVG chart per quantity and `methods.md` (the method, naming only the algorithm used, with its reference; settings, seeds, program, NumPy and SciPy versions, references). The same study runs without the window: `python launch_stat_lab.py --research input.json --out folder --lang en`.

For Ising, a sweep of T with a series of L does finite-size scaling: the temperature where the Binder U₄ curves of successive L cross (an estimate of T_c, with its error; from a weighted straight line through the difference at the four temperatures around its change of sign), and fits of ⟨|m|⟩ ∝ L^(−β/ν) and χ ∝ L^(γ/ν) at T_c (the exact T_c is added to the sweep as an extra point and shows in `input.json`, since χ is strongly curved there and interpolation would shift it; without that point a quadratic through the three nearest temperatures is used), compared in units of σ with the exact 2.269185, 1/8 and 7/4. Swendsen–Wang clusters are the recommended method (NumPy/SciPy, no slowing down at T_c; about 1 ms per sweep at L = 64). Check (`tests/test_research.py`): in Swendsen–Wang studies with L = 8, 16, 32 and Wolff studies with L = 8, 16 the crossing and γ/ν agree with the exact values within 3σ; U₄ at T_c is close to the universal 0.611 (Kamieniarz and Blöte 1993). Coverage check: a known power law and known U₄ lines with noise, analysed 1500 times with 2, 3, 4 and 8 repeats, fall beyond 3σ in less than 1 % of cases, with a spread of the pulls below 1.1.

## Kaynaklar / Sources

- L. Onsager, *Phys. Rev.* 65, 117 (1944); C.N. Yang, *Phys. Rev.* 85, 808 (1952); R.J. Baxter, *Exactly Solved Models in Statistical Mechanics* (Academic Press, 1982), ch. 7.
- N. Metropolis, A.W. Rosenbluth, M.N. Rosenbluth, A.H. Teller, E. Teller, *J. Chem. Phys.* 21, 1087 (1953); U. Wolff, *Phys. Rev. Lett.* 62, 361 (1989); R.H. Swendsen, J.-S. Wang, *Phys. Rev. Lett.* 58, 86 (1987).
- H.A. Kramers, G.H. Wannier, *Phys. Rev.* 60, 252 (1941); E. Ising, *Z. Phys.* 31, 253 (1925).
- A.D. Sokal, *Monte Carlo methods in statistical mechanics: foundations and new algorithms*, Cargèse lectures (1996): integrated autocorrelation time.
- R.H. Swendsen, J.-S. Wang, *Phys. Rev. Lett.* 58, 86 (1987) (Swendsen–Wang clusters).
- A. Einstein, *Ann. Phys.* 17, 549 (1905); G. Pólya, *Math. Ann.* 84, 149 (1921); G.N. Watson, *Q. J. Math.* 10, 266 (1939); W. Feller, *An Introduction to Probability Theory and Its Applications*, vol. 1, 3rd ed. (Wiley, 1968), ch. III and XIII; OEIS A002893 (the recurrence for Σ C(m,k)² C(2k,k)).
- J. Crank, P. Nicolson, *Proc. Camb. Phil. Soc.* 43, 50 (1947); R. Rannacher, *Numer. Math.* 43, 309 (1984); J. Crank, *The Mathematics of Diffusion*, 2nd ed. (Oxford, 1975).
- K. Binder, *Z. Phys. B* 43, 119 (1981); G. Kamieniarz, H.W.J. Blöte, *J. Phys. A* 26, 201 (1993); A.E. Ferdinand, M.E. Fisher, *Phys. Rev.* 185, 832 (1969) (in the guided experiments' research level).
