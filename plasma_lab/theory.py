"""Help → Physics and mathematics of the Plasma Physics Laboratory (lab_common.help_window). The equations are those of
plasma_lab/orbits.py, waves.py and pic.py."""

TOPICS = {
    "orbit": ("""# Yörüngeler
Verilmiş elektrik ve manyetik alanlarda tek yüklü parçacık. Parçacık alanı değiştirmez, ışıma yapmaz, çarpışma yoktur. Birimler SI;
kinetik enerji eV, alan T (ve V/m). Bütün deneyler aynı göreli Boris iticisini kullanır. Resim: yörünge döndürülebilir 3B
sahnede zaman sırasıyla çizilir; alan yönleri adlı oklarla, parçacığın o anki yeri bir noktayla gösterilir.

## Düzgün alanda dönme
### Model ve varsayımlar
B = B ẑ düzgün ve sabit, E = 0. Parçacık başlangıçta (v⊥, 0, v∥) hızıyla, eğim açısı α ile (v⊥ = v sin α).
### Denklemler
    d(γm v)/dt = q (E + v × B),   γ = 1/√(1 − v²/c²)
    ω_c = |q|B/(γm),   f_c = ω_c/2π,   r_L = γm v⊥/(|q|B)
    ⚠ sınır: tek parçacık; ışıma tepkisi ve parçacıklar arası etkileşme yok, alan parçacıktan etkilenmez
Simgeler: q yük (C), m durgun kütle (kg), v hız (m/s), B (T), ω_c dönme açısal frekansı (rad/s), r_L Larmor yarıçapı (m).
### Türetme
E = 0'da v·(v × B) = 0 olduğundan |v| ve γ sabittir; denklem doğrusal olur: dv⊥/dt = (q/γm) v⊥ × B. Çözüm ω_c ile dönen bir
çember, B boyunca v∥ ile düzgün kayma: sarmal. Merkezcil kuvvet γm v⊥²/r = |q|v⊥B'den r_L çıkar.
### Sayısal yöntem ve hata
Göreli Boris itici (u = γv): yarım elektrik itme, B etrafında dönme, yarım elektrik itme; konum ve hız yarım adım kaydırılmış
(sıçramalı). Kaydedilen hız iki yarım adımın ortalamasıdır, konumla aynı ana aittir. Dönme açısı bir adımda tam ω_cΔt değil
2 atan(ω_cΔt/2) olduğundan faz hatası ikinci mertebedir: tur başına adım sayısı N iken konum hatası N⁻² ile düşer (program
bunu kesin sarmalla ve SciPy solve_ivp (DOP853) ile karşılaştırır). |u| her adımda tam korunur, enerji kayması yoktur.
### Geçerlilik sınırı
Işıma kaybı (siklotron/sinkrotron ışıması) yok; çok yüksek enerjide ve güçlü alanda bu gerçekte önemlidir. Kuantum etkileri
(Landau düzeyleri) yok.
### Kaynaklar
J. P. Boris, Proc. 4th Conf. Numerical Simulation of Plasmas (1970) 3–67; C. K. Birdsall, A. B. Langdon, Plasma Physics via
Computer Simulation (IOP, 1991) bölüm 4; H. Qin ve ark., Phys. Plasmas 20, 084503 (2013); F. F. Chen, Introduction to Plasma
Physics and Controlled Fusion, 3. bs. (Springer, 2016) bölüm 2.

## E×B sürüklenmesi
### Model ve varsayımlar
E = E ŷ ve B = B ẑ düzgün, birbirine dik; E < cB. Parçacık başlangıçta x yönünde v hızıyla.
### Denklemler
    v_E = E × B / B²,   |v_E| = E/B   (yükten ve kütleden bağımsız)
    ⚠ sınır: E < cB; E ≥ cB'de sürüklenme formülü geçersizdir (parçacık sürekli hızlanır)
Göreli olmayan kesin çözüm (karşılaştırma için): x(t) = v_E t + ((v₀ₓ − v_E)/ω_c) sin(ω_c t), y(t) = ((v₀ₓ − v_E)/ω_c)(cos(ω_c t) − 1)·sgn q
(trokoid; ω_c = |q|B/m).
### Türetme
v = v_E + w yazılırsa q(E + v_E × B) = 0 olur ve w yalnız B etrafında döner: hareket, v_E ile kayan bir çemberdir. Kılavuz
merkezin hızı bu nedenle E/B'dir; yük işareti dönme yönünü değiştirir, sürüklenmeyi değiştirmez.
### Sayısal yöntem ve hata
Boris itici (yukarıda). Sürüklenme hızı, konumlar bir dönme süresi boyunca ortalanıp (kılavuz merkez) zamana karşı bir doğru
uyarlanarak bulunur; ortalama penceresi tam bir tur olduğu için dönme kısmı süzülür.
### Geçerlilik sınırı
E ≥ cB'de düzgün sürüklenme yoktur (parçacık sürekli hızlanır). Göreli durumda kesin çözüm trokoid değildir; program o zaman
yalnız E/B ile karşılaştırır.
### Kaynaklar
F. F. Chen (2016) §2.2; J. D. Jackson, Classical Electrodynamics, 3. bs. (Wiley, 1999) §12.3.

## ∇B sürüklenmesi
### Model ve varsayımlar
B = B₀(1 + y/L) ẑ (diverjansı sıfır, gradyan y boyunca), E = 0, v∥ = 0. Dönme çemberinin merkezi y = 0'da başlar.
### Denklemler
    v_∇B = (γm v⊥² / (2qB)) (B × ∇B)/B²   →   v_x = −γm v⊥² / (2qB₀L)
    ⚠ sınır: kılavuz merkez formülü yalnız r_L ≪ L'de; büyük r_L/L'de ikinci mertebe terimler sapma verir
Simgeler: L gradyan uzunluğu (m); işaret yükle değişir (iyon ve elektron ters yönde kayar).
### Türetme
Bir tur boyunca kuvvet ortalaması: F = −μ∇B, μ = γm v⊥²/(2B) manyetik moment. Genel sürüklenme formülü v = F × B/(qB²)
bunu verir. Birinci mertebedir: r_L/L küçükken geçerlidir.
### Sayısal yöntem ve hata
Boris itici; sürüklenme kılavuz merkezin bir tur ortalamasından. Program sayısal sürüklenmenin kurama oranını gösterir;
r_L/L → 0'da oran 1'e gider, r_L/L büyüdükçe ikinci mertebe terimler ayrılır.
### Geçerlilik sınırı
r_L ≪ L koşulu. v∥ ≠ 0 ve eğri alan çizgilerinde ek bir eğrilik sürüklenmesi gelirdi; burada alan çizgileri düz.
### Kaynaklar
F. F. Chen (2016) §2.3; T. G. Northrop, The Adiabatic Motion of Charged Particles (Interscience, 1963).

## Manyetik ayna
### Model ve varsayımlar
Paraksiyel şişe: B_z = B₀(1 + z²/L²), B_r = −B₀ r z/L² (∇·B = 0 tam). Bobinler |z| = L√(R_m − 1)'de, orada B = R_m B₀; bunu
geçen parçacık kaçar. Parçacık z = 0'da, eğim açısı α ile.
### Denklemler
    μ = γm v⊥² / (2B)   (adyabatik değişmez)
    kayıp konisi: sin² α_k = 1/R_m;   sin² α > 1/R_m ise tuzaklı
    dönüş noktası z_t = L cot α,   zıplama açısal frekansı ω_b = v⊥₀/L,   zıplama süresi T_b = 2πL/v⊥₀
    ⚠ sınır: μ yalnız alan bir dönme boyunca yavaş değişirse (r_L ≪ L) korunur; çarpışmalar kayıp konisini doldurur, burada yok
### Türetme
μ ve enerji korunursa v⊥² = v⊥₀² B/B₀ ve v∥² = v² − v⊥₀²(1 + z²/L²). Zamana göre türev alınınca z̈ = −(v⊥₀²/L²) z: kılavuz
merkez harmonik salınır, ω_b = v⊥₀/L. v∥ = 0 koşulu z_t² = L²(v²/v⊥₀² − 1) = L² cot²α verir. Dönüş noktası bobinin önündeyse
(B(z_t) < R_m B₀) parçacık tuzaklıdır: sin²α > 1/R_m.
### Sayısal yöntem ve hata
Boris itici, şişenin tam alanında (kılavuz merkez yaklaşıklığı kullanılmadan). μ yörüngenin her noktasında B'ye paralel ve dik
hız ayrılarak hesaplanır; zıplama süresi z = 0 geçişlerinden, dönüş noktası z'nin uç değerlerinden (üç noktadan parabol).
Kuramla fark r_L/L'nin mertebesindedir.
### Geçerlilik sınırı
Paraksiyel alan (r ≪ L); çarpışma yok, oysa gerçek aynada çarpışmalar parçacıkları kayıp konisine saçar. μ yalnız yavaş değişen
alanda değişmezdir (r_L ≪ L).
### Kaynaklar
F. F. Chen (2016) §2.3.3; G. Schmidt, Physics of High Temperature Plasmas, 2. bs. (Academic Press, 1979) bölüm 2.
""", """# Particle orbits
A single charged particle in given electric and magnetic fields. The particle does not change the fields, does not radiate, and
there are no collisions. SI units; kinetic energy in eV, field in T (and V/m). All experiments use the same relativistic Boris push.
Picture: the path in a rotatable 3D scene, drawn in the order of time; the field directions as named arrows, the particle's place
at the moment as a dot.

## Gyration in a uniform field
### Model and assumptions
B = B ẑ uniform and constant, E = 0. The particle starts with velocity (v⊥, 0, v∥) at pitch angle α (v⊥ = v sin α).
### Equations
    d(γm v)/dt = q (E + v × B),   γ = 1/√(1 − v²/c²)
    ω_c = |q|B/(γm),   f_c = ω_c/2π,   r_L = γm v⊥/(|q|B)
    ⚠ limit: a single particle; no radiation reaction and no interaction between particles, the field is not changed by the particle
Symbols: q charge (C), m rest mass (kg), v velocity (m/s), B (T), ω_c angular gyrofrequency (rad/s), r_L Larmor radius (m).
### Derivation
With E = 0, v·(v × B) = 0, so |v| and γ are constant and the equation is linear: dv⊥/dt = (q/γm) v⊥ × B. The solution is a circle
turning at ω_c with a uniform motion v∥ along B: a helix. The centripetal balance γm v⊥²/r = |q|v⊥B gives r_L.
### Numerical method and error
Relativistic Boris push (u = γv): half an electric kick, a rotation about B, half an electric kick; position and velocity half a step
apart (leapfrog). The recorded velocity is the mean of the two half steps, so it belongs to the time of the position. A step turns
by 2 atan(ω_cΔt/2) instead of ω_cΔt, so the phase error is second order: with N steps per turn the position error falls as N⁻² (the
program compares with the exact helix and with SciPy's solve_ivp (DOP853)). |u| is kept exactly in every step: no energy drift.
### Limits of validity
No radiation loss (cyclotron/synchrotron radiation), which matters at very high energy and strong field. No quantum effects
(Landau levels).
### Sources
J. P. Boris, Proc. 4th Conf. Numerical Simulation of Plasmas (1970) 3–67; C. K. Birdsall, A. B. Langdon, Plasma Physics via Computer
Simulation (IOP, 1991) ch. 4; H. Qin et al., Phys. Plasmas 20, 084503 (2013); F. F. Chen, Introduction to Plasma Physics and
Controlled Fusion, 3rd ed. (Springer, 2016) ch. 2.

## E×B drift
### Model and assumptions
E = E ŷ and B = B ẑ uniform and crossed; E < cB. The particle starts with speed v along x.
### Equations
    v_E = E × B / B²,   |v_E| = E/B   (independent of charge and mass)
    ⚠ limit: E < cB; for E ≥ cB the drift formula fails (the particle keeps accelerating)
Non-relativistic exact solution (for comparison): x(t) = v_E t + ((v₀ₓ − v_E)/ω_c) sin(ω_c t), y(t) = ((v₀ₓ − v_E)/ω_c)(cos(ω_c t) − 1)·sgn q
(a trochoid; ω_c = |q|B/m).
### Derivation
Writing v = v_E + w gives q(E + v_E × B) = 0, and w only turns about B: the motion is a circle sliding at v_E. The guiding centre
therefore moves at E/B; the sign of the charge reverses the sense of gyration, not the drift.
### Numerical method and error
Boris push (above). The drift is found by averaging the positions over one gyro period (the guiding centre) and fitting a straight
line against time; a window of exactly one turn filters out the gyration.
### Limits of validity
For E ≥ cB there is no steady drift (the particle keeps gaining energy). In the relativistic case the exact path is not a
trochoid; the program then compares with E/B only.
### Sources
F. F. Chen (2016) §2.2; J. D. Jackson, Classical Electrodynamics, 3rd ed. (Wiley, 1999) §12.3.

## Grad-B drift
### Model and assumptions
B = B₀(1 + y/L) ẑ (divergence free, gradient along y), E = 0, v∥ = 0. The centre of the gyration circle starts at y = 0.
### Equations
    v_∇B = (γm v⊥² / (2qB)) (B × ∇B)/B²   →   v_x = −γm v⊥² / (2qB₀L)
    ⚠ limit: the guiding-centre formula holds only for r_L ≪ L; at large r_L/L second-order terms make it deviate
Symbols: L gradient length (m); the sign changes with the charge (ions and electrons drift in opposite directions).
### Derivation
The force averaged over a turn is F = −μ∇B with the magnetic moment μ = γm v⊥²/(2B). The general drift v = F × B/(qB²) gives the
formula. It is first order: valid when r_L/L is small.
### Numerical method and error
Boris push; the drift from the one-turn average of the guiding centre. The program shows the ratio of the numerical drift to
theory; it tends to 1 as r_L/L → 0, and second-order terms separate them as r_L/L grows.
### Limits of validity
r_L ≪ L. With v∥ ≠ 0 and curved field lines a curvature drift would add; here the field lines are straight.
### Sources
F. F. Chen (2016) §2.3; T. G. Northrop, The Adiabatic Motion of Charged Particles (Interscience, 1963).

## Magnetic mirror
### Model and assumptions
Paraxial bottle: B_z = B₀(1 + z²/L²), B_r = −B₀ r z/L² (∇·B = 0 exactly). The coils sit at |z| = L√(R_m − 1), where B = R_m B₀; a
particle passing them escapes. The particle starts at z = 0 with pitch angle α.
### Equations
    μ = γm v⊥² / (2B)   (adiabatic invariant)
    loss cone: sin² α_k = 1/R_m;   trapped when sin² α > 1/R_m
    turning point z_t = L cot α,   bounce angular frequency ω_b = v⊥₀/L,   bounce period T_b = 2πL/v⊥₀
    ⚠ limit: μ is kept only if the field changes slowly over one gyration (r_L ≪ L); collisions fill the loss cone and are left out
### Derivation
With μ and the energy conserved, v⊥² = v⊥₀² B/B₀ and v∥² = v² − v⊥₀²(1 + z²/L²). Differentiating in time gives z̈ = −(v⊥₀²/L²) z: the
guiding centre oscillates harmonically with ω_b = v⊥₀/L. v∥ = 0 gives z_t² = L²(v²/v⊥₀² − 1) = L² cot²α. If the turning point lies before
the coil (B(z_t) < R_m B₀) the particle is trapped: sin²α > 1/R_m.
### Numerical method and error
Boris push in the full field of the bottle (no guiding-centre approximation). μ is computed at every point by splitting the
velocity along and across B; the bounce period from the crossings of z = 0, the turning point from the extremes of z (a parabola
through three samples). The difference from theory is of the order of r_L/L.
### Limits of validity
Paraxial field (r ≪ L); no collisions, while in a real mirror collisions scatter particles into the loss cone. μ is invariant only
in a slowly varying field (r_L ≪ L).
### Sources
F. F. Chen (2016) §2.3.3; G. Schmidt, Physics of High Temperature Plasmas, 2nd ed. (Academic Press, 1979) ch. 2.
"""),
    "waves": ("""# Dalgalar ve perdeleme
Plazmanın ortak (kolektif) davranışı: yükün perdelenmesi, soğuk mıknatıslı plazmada elektromanyetik dalgalar ve iki elektron
akımı arasındaki kararsızlık. Birimler SI; sıcaklık eV, yoğunluk m⁻³.

## Debye perdelemesi
### Model ve varsayımlar
φ₀ gerilimindeki sonsuz bir plaka; önünde elektronlar ve tek yüklü iyonlar, ikisi de aynı kT sıcaklığında Boltzmann dağılımında,
uzakta yoğunlukları n₀. Kılıf (sheath) ve plaka yüzeyinde soğurma yoktur.
### Denklemler
    ψ = eφ/kT,   ψ'' = sinh ψ / λ_D²,   λ_D² = ε₀kT/(2n₀e²)
    Gouy–Chapman (kesin): tanh(ψ/4) = tanh(ψ₀/4) e^(−x/λ_D)
    Debye–Hückel (küçük ψ₀): ψ = ψ₀ e^(−x/λ_D)
    Grahame: σ = √(8ε₀n₀kT) sinh(ψ₀/2)  (birimsiz: σ/(ε₀kT/(eλ_D)) = 2 sinh(ψ₀/2))
    ⚠ sınır: denge, tek sıcaklık, sonsuz düz levha; plazma parametresi küçükse (kuvvetli bağlaşım) ortalama alan geçersizdir
Simgeler: φ potansiyel (V), kT sıcaklık (eV ya da J), λ_D perdeleme uzunluğu (m), σ plakanın yükü (C/m²). Tek tür perdelemede
λ_De² = ε₀kT/(n₀e²); program plazma parametresini (4/3)πλ_De³n₀ olarak verir.
### Türetme
Poisson: φ'' = −ρ/ε₀, ρ = e n₀(e^(−ψ) − e^(ψ)) = −2en₀ sinh ψ. Bu ψ'' = sinh ψ/λ_D² verir. ψ' ile çarpıp tümlemek, sonsuzda ψ = 0
koşuluyla ψ' = −(2/λ_D) sinh(ψ/2) birinci integralini; bir kez daha tümlemek Gouy–Chapman çözümünü verir. Gauss yasası σ = −ε₀φ'(0)
Grahame bağıntısını verir. Küçük ψ'de sinh ψ ≈ ψ: üstel çözüm.
### Sayısal yöntem ve hata
[0, 20λ_D] aralığında, plakada sıklaşan ızgarada (x = 20(e^(sξ) − 1)/(e^s − 1), s = 6, 2000 aralık) ikinci mertebe sonlu farklar;
doğrusal olmayan sistem Newton yöntemiyle (üç köşegenli Jacobian, büyük ψ₀ için sönümlü adım), doğrusal çözümden başlayarak.
Perdeleyen yük −∫sinh ψ dx (yamuk kuralı). Kesin çözümden fark ikinci mertebe düşer; 20λ_D'de kesmenin hatası e^(−20) düzeyindedir.
### Geçerlilik sınırı
Boltzmann dengesi ve tek sıcaklık; gerçek bir duvar önünde iyonlar Bohm hızıyla gelir ve kılıf oluşur, burada yoktur. λ_D içinde
çok parçacık olmalıdır (plazma parametresi ≫ 1).
### Kaynaklar
G. Gouy, J. Phys. Theor. Appl. 9, 457 (1910); D. L. Chapman, Phil. Mag. 25, 475 (1913); D. C. Grahame, Chem. Rev. 41, 441 (1947);
F. F. Chen (2016) §1.4.

## Soğuk plazmada dalgalar
### Model ve varsayımlar
Yalnız elektronlar hareket eder (iyonlar bu frekanslarda durgun), sıcaklık ve çarpışma yok, B = B ẑ düzgün. Düzlem dalga, k̂ x–z
düzleminde B ile θ açısında.
### Denklemler
    X = ω_p²/ω²,  Y = ω_c/ω,  ω_p² = n₀e²/(ε₀mₑ),  ω_c = eB/mₑ
    R = 1 − X/(1 − Y),  L = 1 − X/(1 + Y),  P = 1 − X,  S = (R + L)/2,  D = (R − L)/2
    ε = [[S, −iD, 0], [iD, S, 0], [0, 0, P]],   n × (n × E) + ε·E = 0
    Appleton–Hartree: n² = 1 − X / (1 − a ± √(a² + Y² cos²θ)),  a = Y² sin²θ / (2(1 − X))
    Booker: A n⁴ − B n² + C = 0,  A = S sin²θ + P cos²θ,  B = RL sin²θ + PS(1 + cos²θ),  C = PRL
    kesilmeler ω_L = (√(ω_c² + 4ω_p²) − ω_c)/2, ω_p, ω_R = (√(ω_c² + 4ω_p²) + ω_c)/2;  rezonanslar ω_c (θ = 0), ω_UH = √(ω_p² + ω_c²) (θ = 90°)
    ⚠ sınır: soğuk plazma: sıcaklık, çarpışma ve iyon hareketi yok; Landau sönümü ve Bernstein dalgaları bu modelde yoktur
### Türetme
Soğuk elektron akışkanının hareket denklemi mₑ dv/dt = −e(E + v × B) frekans uzayında çözülüp J = −en₀v'den iletkenlik tensörü, oradan
ε = I + iσ/(ε₀ω) bulunur (Stix biçimi). Maxwell denklemlerinden dalga denklemi n² (I − k̂k̂)·E = ε·E çıkar. Belirleyicinin sıfır olması
Booker ikinci derece denklemini, onu n²'ye göre çözmek Appleton–Hartree formülünü verir.
### Sayısal yöntem ve hata
Her frekansta 3×3 genelleştirilmiş özdeğer problemi ε·E = n²(I − k̂k̂)·E SciPy (LAPACK) ile çözülür; (I − k̂k̂) tekil olduğundan bir
özdeğer sonsuzdur ve atılır, kalan ikisi iki dalgadır. Appleton–Hartree ve Booker bağımsız iki yol olarak karşılaştırılır; fark
makine duyarlığı düzeyindedir. θ = 0'da R ve L, θ = 90°'de O (n² = P) ve X dalgaları çıkar.
### Geçerlilik sınırı
Sıcaklık sıfır (Landau sönümü, Bernstein dalgaları yok), iyon hareketi yok (iyon siklotron ve alt melez frekanslar yok), çarpışma
yok (rezonansta n² sonsuza gider, gerçekte sönümle sınırlanır).
### Kaynaklar
T. H. Stix, Waves in Plasmas (AIP, 1992) bölüm 1–2; E. V. Appleton, J. IEE 71, 642 (1932); D. R. Hartree, Proc. Camb. Phil. Soc.
27, 143 (1931); F. F. Chen (2016) §4.18–4.20.

## İki akım kararsızlığı (PIC)
### Model ve varsayımlar
Bir boyutlu, elektrostatik, periyodik kutu; eşit yoğunlukta iki soğuk elektron demeti ±v₀ hızıyla; iyonlar düzgün durgun art alan.
Birimler: ω_p = 1, ε₀ = 1, elektronun e/m = 1, ortalama yoğunluk 1; kutu boyu bir dalga boyu 2π/k.
### Denklemler
    ∂E/∂x = ρ,  ρ = 1 − nₑ;   dx/dt = v,  dv/dt = −E
    dağınım: 1 = ½[(ω − kv₀)⁻² + (ω + kv₀)⁻²]
    ω² = [(2κ² + 1) − √(8κ² + 1)]/2,  κ = kv₀/ω_p
    büyüme hızı γ = √{[√(8κ² + 1) − 2κ² − 1]/2} (κ < 1'de), en büyüğü 1/(2√2) ω_p, κ = √(3/8)'de
    ⚠ sınır: 1B, durgun iyonlar, periyodik kutu; parçacık sayısı sonlu olduğundan gürültü büyümenin başını gizleyebilir
### Türetme
Her demetin doğrusallaştırılmış akışkan denklemlerinden yoğunluk tedirginliği n₁ = n₀ k² φ/(m(ω ∓ kv₀)²)·e bulunur; Poisson
denklemine konunca dağınım bağıntısı çıkar. ω²'ye göre ikinci derece denklemdir; kökü eksi olunca ω sanaldır ve kip üstel büyür.
### Sayısal yöntem ve hata
Parçacık-hücre (PIC): yük bulut-hücre (CIC) ağırlığıyla ızgaraya, Poisson FFT ile (ikE_k = ρ_k), alan aynı ağırlıkla parçacıklara,
zamanda sıçramalı adım (Δt = 0,05/ω_p). Sessiz başlangıç: düzgün kafeste parçacıklar, yalnız birinci kipi başlatan 10⁻⁵ genlikli
kayma. Büyüme hızı, birinci kipin genliğinin doğrusal evresinde (başlangıç geçişi bittikten sonra, doyumdan önce) ln a(t)'ye bir doğru
uyarlanarak; ayrıca dördüncü derece dağınım denkleminin kökleri NumPy ile bağımsız yol. Toplam (kinetik + alan) enerji doyumdan
sonra da 10⁻³ içinde korunur (test böyle sınar).
### Geçerlilik sınırı
Bir boyut, elektrostatik (manyetik alan ve ışık yok), iyonlar hareketsiz; doyumdan sonraki evre (parçacık tuzaklanması, faz uzayında
girdaplar) gösterilir ama doğrusal kuramın dışındadır. Parçacık sayısı sınırlıdır: sayısal gürültü başlangıç tedirginliğini örter.
### Kaynaklar
C. K. Birdsall, A. B. Langdon (1991) bölüm 2–5; O. Buneman, Phys. Rev. 115, 503 (1959); F. F. Chen (2016) §6.6.
""", """# Waves and shielding
The collective behaviour of a plasma: shielding of charge, electromagnetic waves in a cold magnetised plasma, and the instability
between two electron streams. SI units; temperature in eV, density in m⁻³.

## Debye shielding
### Model and assumptions
An infinite plate at potential φ₀; in front of it electrons and singly charged ions, both in Boltzmann equilibrium at the same kT,
with density n₀ far away. No sheath, no absorption at the plate.
### Equations
    ψ = eφ/kT,   ψ'' = sinh ψ / λ_D²,   λ_D² = ε₀kT/(2n₀e²)
    Gouy–Chapman (exact): tanh(ψ/4) = tanh(ψ₀/4) e^(−x/λ_D)
    Debye–Hückel (small ψ₀): ψ = ψ₀ e^(−x/λ_D)
    Grahame: σ = √(8ε₀n₀kT) sinh(ψ₀/2)  (dimensionless: σ/(ε₀kT/(eλ_D)) = 2 sinh(ψ₀/2))
    ⚠ limit: equilibrium, one temperature, an infinite flat plate; with a small plasma parameter (strong coupling) the mean field fails
Symbols: φ potential (V), kT temperature (eV or J), λ_D shielding length (m), σ charge of the plate (C/m²). For shielding by one
species λ_De² = ε₀kT/(n₀e²); the program gives the plasma parameter as (4/3)πλ_De³n₀.
### Derivation
Poisson: φ'' = −ρ/ε₀ with ρ = e n₀(e^(−ψ) − e^(ψ)) = −2en₀ sinh ψ gives ψ'' = sinh ψ/λ_D². Multiplying by ψ' and integrating with ψ = 0 at
infinity gives the first integral ψ' = −(2/λ_D) sinh(ψ/2); integrating once more gives the Gouy–Chapman solution. Gauss's law σ = −ε₀φ'(0)
gives the Grahame equation. For small ψ, sinh ψ ≈ ψ: the exponential.
### Numerical method and error
Second-order finite differences on [0, 20λ_D] on a grid that is fine at the plate (x = 20(e^(sξ) − 1)/(e^s − 1), s = 6, 2000 intervals);
the nonlinear system by Newton's method (tridiagonal Jacobian, damped steps for large ψ₀), starting from the linear solution. The
shielding charge is −∫sinh ψ dx (trapezoid). The difference from the exact solution falls at second order; the cut at 20λ_D costs
about e^(−20).
### Limits of validity
Boltzmann equilibrium at one temperature; in front of a real wall ions arrive at the Bohm speed and a sheath forms, not modelled
here. Many particles are needed inside λ_D (plasma parameter ≫ 1).
### Sources
G. Gouy, J. Phys. Theor. Appl. 9, 457 (1910); D. L. Chapman, Phil. Mag. 25, 475 (1913); D. C. Grahame, Chem. Rev. 41, 441 (1947);
F. F. Chen (2016) §1.4.

## Waves in a cold plasma
### Model and assumptions
Only electrons move (ions are at rest at these frequencies), no temperature, no collisions, B = B ẑ uniform. A plane wave with k̂ in
the x–z plane at angle θ to B.
### Equations
    X = ω_p²/ω²,  Y = ω_c/ω,  ω_p² = n₀e²/(ε₀mₑ),  ω_c = eB/mₑ
    R = 1 − X/(1 − Y),  L = 1 − X/(1 + Y),  P = 1 − X,  S = (R + L)/2,  D = (R − L)/2
    ε = [[S, −iD, 0], [iD, S, 0], [0, 0, P]],   n × (n × E) + ε·E = 0
    Appleton–Hartree: n² = 1 − X / (1 − a ± √(a² + Y² cos²θ)),  a = Y² sin²θ / (2(1 − X))
    Booker: A n⁴ − B n² + C = 0,  A = S sin²θ + P cos²θ,  B = RL sin²θ + PS(1 + cos²θ),  C = PRL
    cutoffs ω_L = (√(ω_c² + 4ω_p²) − ω_c)/2, ω_p, ω_R = (√(ω_c² + 4ω_p²) + ω_c)/2;  resonances ω_c (θ = 0), ω_UH = √(ω_p² + ω_c²) (θ = 90°)
    ⚠ limit: a cold plasma: no temperature, collisions or ion motion; Landau damping and Bernstein waves are not in this model
### Derivation
The equation of motion of the cold electron fluid mₑ dv/dt = −e(E + v × B), solved in frequency space, gives the conductivity tensor
through J = −en₀v, and from it ε = I + iσ/(ε₀ω) (the Stix form). Maxwell's equations give the wave equation n² (I − k̂k̂)·E = ε·E. Setting
the determinant to zero gives the Booker quadratic; solving it for n² gives the Appleton–Hartree formula.
### Numerical method and error
At each frequency the 3×3 generalised eigenproblem ε·E = n²(I − k̂k̂)·E is solved with SciPy (LAPACK); (I − k̂k̂) is singular, so one
eigenvalue is infinite and dropped, the other two are the two waves. Appleton–Hartree and Booker are compared as two independent
routes; they agree to machine precision. θ = 0 gives the R and L waves, θ = 90° the O (n² = P) and X waves.
### Limits of validity
Zero temperature (no Landau damping, no Bernstein waves), no ion motion (no ion cyclotron or lower hybrid frequencies), no
collisions (at a resonance n² goes to infinity; in reality damping limits it).
### Sources
T. H. Stix, Waves in Plasmas (AIP, 1992) ch. 1–2; E. V. Appleton, J. IEE 71, 642 (1932); D. R. Hartree, Proc. Camb. Phil. Soc. 27, 143
(1931); F. F. Chen (2016) §4.18–4.20.

## Two-stream instability (PIC)
### Model and assumptions
One-dimensional, electrostatic, periodic box; two cold electron beams of equal density at ±v₀; ions a uniform background at rest.
Units: ω_p = 1, ε₀ = 1, e/m of the electron = 1, mean density 1; the box is one wavelength 2π/k long.
### Equations
    ∂E/∂x = ρ,  ρ = 1 − nₑ;   dx/dt = v,  dv/dt = −E
    dispersion: 1 = ½[(ω − kv₀)⁻² + (ω + kv₀)⁻²]
    ω² = [(2κ² + 1) − √(8κ² + 1)]/2,  κ = kv₀/ω_p
    growth rate γ = √{[√(8κ² + 1) − 2κ² − 1]/2} (for κ < 1), largest 1/(2√2) ω_p at κ = √(3/8)
    ⚠ limit: 1D, ions at rest, a periodic box; the finite number of particles gives noise that can hide the start of the growth
### Derivation
The linearised fluid equations of each beam give the density perturbation n₁ = n₀ k² φ e/(m(ω ∓ kv₀)²); put into Poisson's equation
they give the dispersion relation. It is quadratic in ω²; when the root is negative, ω is imaginary and the mode grows exponentially.
### Numerical method and error
Particle in cell (PIC): charge to the grid by cloud-in-cell (CIC) weighting, Poisson by FFT (ikE_k = ρ_k), the field back to the
particles with the same weights, leapfrog in time (Δt = 0.05/ω_p). Quiet start: particles on a regular lattice, displaced by 10⁻⁵ in
the first mode only. The growth rate from a straight-line fit of ln a(t) of the first mode in its linear stage (after the start-up
transient, before saturation); the roots of the quartic dispersion relation by NumPy as an independent route. The total (kinetic + field)
energy is kept within 10⁻³ through saturation (as the test checks).
### Limits of validity
One dimension, electrostatic (no magnetic field, no light), ions at rest; the stage after saturation (particle trapping, vortices in
phase space) is shown but lies outside linear theory. A limited number of particles: numerical noise can hide a small start.
### Sources
C. K. Birdsall, A. B. Langdon (1991) ch. 2–5; O. Buneman, Phys. Rev. 115, 503 (1959); F. F. Chen (2016) §6.6.
"""),
}
