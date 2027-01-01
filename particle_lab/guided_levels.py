"""Levels 2 and 3 of the guided experiments of the Particle Lab (lab_common.guided): going deeper (master's: derivation,
systematic errors, settings of the student's own) and research (doctorate: own or published data, compared with a published
value and its source). Level 1 is the question of each experiment in guided.py. Turkish and English."""
from __future__ import annotations

DEEPER = {
    "rutherford": (
        "En yakın yaklaşmayı enerji korunumundan türetin: d = zZe²/(4πε₀·E_km), E_km = E_lab·M/(m + M). Altında ve bakırda E_lab yerine E_km "
        "kullanmanın d'yi yüzde kaç değiştirdiğini hesaplayın. Çarpma parametresi ile saçılma açısı arasındaki b = (d/2)·cot(θ/2) bağıntısını türetip "
        "çizilen yörüngelerden birkaçıyla sınayın. Sistematik hata: alfa hedef folyoda enerji kaybeder; Maddeden geçiş sekmesinde 5 MeV alfanın "
        "1 µm kurşunda (altına en yakın malzeme) bıraktığı enerjiyi bulun ve d'ye etkisini hesaplayın.",
        "Derive the closest approach from energy conservation: d = zZe²/(4πε₀·E_cm), E_cm = E_lab·M/(m + M). Work out by how many per cent using E_lab "
        "instead of E_cm changes d for gold and for copper. Derive the relation b = (d/2)·cot(θ/2) between impact parameter and scattering angle and "
        "test it on a few of the drawn orbits. Systematic error: the alpha loses energy in the target foil; on the Through matter tab find the energy a "
        "5 MeV alpha leaves in 1 µm of lead (the material closest to gold) and work out its effect on d."),
    "bragg": (
        "Bethe formülünden menzilin enerjiyle yaklaşık R ∝ E^p gittiğini gösterin (Bragg–Kleeman kuralı, p ≈ 1,75–1,8). 70, 100, 150, 200 ve 230 MeV "
        "için CSDA menzilini okuyun, Ölçüm tablosunda kuvvet yasasını uyarlayıp p'yi ± hatasıyla bulun. Sistematik hata: Bethe formülündeki "
        "ln(2mc²β²γ²/I) teriminden, suyun ortalama uyarılma enerjisi I'nın 75 eV'tan (ICRU 49) 78 eV'a (ICRU 90) çıkmasının 150 MeV'de menzili "
        "yaklaşık yüzde kaç değiştirdiğini kestirin.",
        "Show from the Bethe formula that the range goes roughly as R ∝ E^p (Bragg–Kleeman rule, p ≈ 1.75–1.8). Read the CSDA range at 70, 100, 150, "
        "200 and 230 MeV, fit a power law in the Measurement table and give p with its error. Systematic error: from the term ln(2mc²β²γ²/I) of the "
        "Bethe formula, estimate by about how many per cent the range at 150 MeV changes when the mean excitation energy I of water goes from 75 eV "
        "(ICRU 49) to 78 eV (ICRU 90)."),
    "zpeak": (
        "Kütle çözünürlüğünü türetin: kütlesi küçük iki parçacık için m² ≈ 2p₁p₂(1 − cos θ₁₂); açı hatası ihmal edilirse σ_m/m = ½·√((σ₁/p₁)² + "
        "(σ₂/p₂)²). Programın iz çözünürlüğüyle (2 T'da σ_pT/pT = 3·10⁻⁴·pT ⊕ 0,008, alanla ters orantılı; PARTICLE_LAB.md) 45 GeV'lik müonlar "
        "için beklenen genişliği hesaplayın, Z'nin doğal genişliğiyle (Γ = 2,4952 GeV, PDG) birleştirip tepenin yarı yükseklikteki tam genişliğiyle "
        "karşılaştırın. Sistematik hata: manyetik alanın ölçeği %0,1 hatalıysa tepe kaç MeV kayar?",
        "Derive the mass resolution: for two light particles m² ≈ 2p₁p₂(1 − cos θ₁₂); neglecting the angle error, σ_m/m = ½·√((σ₁/p₁)² + (σ₂/p₂)²). "
        "With the track resolution of the program (σ_pT/pT = 3·10⁻⁴·pT ⊕ 0.008 at 2 T, inversely proportional to the field; PARTICLE_LAB.md) work out "
        "the width expected for 45 GeV muons, combine it with the natural width of the Z (Γ = 2.4952 GeV, PDG) and compare with the full width at "
        "half maximum of the peak. Systematic error: if the scale of the magnetic field is wrong by 0.1 %, by how many MeV does the peak move?"),
    "tof": (
        "Δt ≈ L(m_K² − m_π²)/(2p²c) yaklaşımını β = p/√(p² + m²)'den türetin ve 1 GeV/c'de kesin formülle farkını hesaplayın. Ayırma gücünü "
        "n_σ = Δt/σ_t olarak yazıp ayrımın bittiği momentumun 1/√σ_t ve √L ile ölçeklendiğini gösterin; 50 ps ve 120 ps için hesaplayın. "
        "Sistematik hata: uçuş yolunun 1 cm belirsizliği ve çarpışma anının 30 ps belirsizliği σ_t'ye nasıl eklenir?",
        "Derive the approximation Δt ≈ L(m_K² − m_π²)/(2p²c) from β = p/√(p² + m²) and work out its difference from the exact formula at 1 GeV/c. "
        "Write the separation as n_σ = Δt/σ_t and show that the momentum where separation ends scales as 1/√σ_t and as √L; work it out for 50 ps "
        "and 120 ps. Systematic error: how do an uncertainty of 1 cm in the flight path and of 30 ps in the collision time add to σ_t?"),
    "fodo": (
        "İnce mercek matrisleriyle bir FODO hücresinin transfer matrisini yazın ve cos μ = 1 − L²/(8f²) bağıntısını türetin (L hücre boyu, f her "
        "merceğin odak uzaklığı); |cos μ| ≤ 1'den kararlılık sınırı f ≥ L/4'ü gösterin. β_max = L(1 + sin(μ/2))/sin μ'yu türetip programın β "
        "grafiğiyle karşılaştırın. Halkanın ayarını Q = N·μ/2π'den hesaplayın; tam ve yarım sayılara yakın ayarın neden tehlikeli olduğunu "
        "(rezonans) açıklayın. Sistematik hata: odak uzaklığındaki %1 hata ayarı ne kadar kaydırır?",
        "Write the transfer matrix of one FODO cell with thin-lens matrices and derive cos μ = 1 − L²/(8f²) (L the cell length, f the focal length of "
        "each lens); show from |cos μ| ≤ 1 that stability needs f ≥ L/4. Derive β_max = L(1 + sin(μ/2))/sin μ and compare with the program's β "
        "graph. Work out the tune of the ring from Q = N·μ/2π and explain why a tune near an integer or a half integer is dangerous (resonance). "
        "Systematic error: how far does a 1 % error in the focal length move the tune?"),
    "linac": (
        "Kazancı türetin: β = 1 elektron için ∫E₀ sin(kz) sin(kz + φ) dz = E_acc·L·cos φ, k = π/d, z iristen ölçülür. Gauss demette ⟨cos(φ + ωt)⟩ = cos φ·e^(−σφ²/2) ile enerji "
        "yayılımının φ'ye bağlılığını bulun ve fazı −40°'den +20°'ye değiştirerek programın yayılımıyla Ölçüm tablosunda karşılaştırın. Sonra giriş "
        "enerjisini 0,25 ile 30 MeV arasında değiştirip birinci kovuğun tepe kaymasını β'ya karşı çizin. Sistematik hata: makroparçacık sayısı; σ/√(2N) "
        "ile yayılımın istatistik hatasını tahmin edin.",
        "Derive the gain: for an electron with β = 1, ∫E₀ sin(kz) sin(kz + φ) dz = E_acc·L·cos φ, k = π/d, z measured from the iris. With ⟨cos(φ + ωt)⟩ = cos φ·e^(−σφ²/2) for a "
        "Gaussian bunch find how the energy spread depends on φ, and compare with the program's spread in the Measurement table while changing the "
        "phase from −40° to +20°. Then change the energy in between 0.25 and 30 MeV and plot the crest shift of the first cavity against β. Systematic "
        "error: the number of macroparticles; estimate the statistical error of the spread with σ/√(2N)."),
    "undulator": (
        "Ondülatör denklemini türetin: λ₁ = λ_u/(2γ²)·(1 + K²/2 + γ²θ²). K = 0,934·B[T]·λ_u[cm] ile K = 1,8'in kaç tesla demek olduğunu bulun. "
        "Elektron enerjisini ve K'yı değiştirip birinci harmoniğin enerjisini Ölçüm tablosuna yazın; E₁·(1 + K²/2)'nin γ²'ye karşı orijinden doğru "
        "olduğunu sınayın. Sistematik hata: elektron enerjisinin %0,1 yayılması harmoniği yaklaşık ne kadar genişletir; bunu doğal genişlikle "
        "(yaklaşık 1/N, N periyot sayısı) karşılaştırın.",
        "Derive the undulator equation λ₁ = λ_u/(2γ²)·(1 + K²/2 + γ²θ²). Use K = 0.934·B[T]·λ_u[cm] to find how many tesla K = 1.8 means. Change "
        "the electron energy and K, write the energy of the first harmonic into the Measurement table and test that E₁·(1 + K²/2) against γ² is a "
        "line through the origin. Systematic error: by about how much does a 0.1 % spread of the electron energy widen the harmonic; compare it "
        "with the natural width (about 1/N, N the number of periods)."),
    "knock": (
        "Göreli iki cisim çarpışmasından en büyük enerji aktarımını türetin: T_max = 2E(E + 2mc²)/(Mc²), M ≫ m. Bakırın eşiği 19 eV (<100>) ile "
        "30 eV (yön ortalaması) arasında değişince gereken en düşük elektron enerjisinin nasıl değiştiğini hesaplayın. Aynı hesabı nikel ve altın "
        "için yapıp atom kütlesiyle nasıl ölçeklendiğini gösterin. Sistematik hata: eşik yöne ve sıcaklığa bağlıdır; en düşük enerjiyi bir aralık "
        "olarak verin.",
        "Derive the largest energy transfer in a relativistic two-body collision: T_max = 2E(E + 2mc²)/(Mc²), M ≫ m. Work out how the least electron "
        "energy needed changes when the threshold of copper goes from 19 eV (<100>) to 30 eV (average over directions). Do the same for nickel and "
        "gold and show how it scales with the atomic mass. Systematic error: the threshold depends on direction and temperature; give the least "
        "energy as a range."),
    "kurie": (
        "Fermi'nin altın kuralından izinli spektrumun N(p) ∝ F(Z, E)·p²·(Q − T)² şeklini türetin ve Kurie çiziminin neden doğru olduğunu gösterin. "
        "Fermi fonksiyonunu göreli yerine göreli olmayan (Fermi 1934) seçip log ft'nin ne kadar değiştiğini P-32 ve ağır bir çekirdek için "
        "karşılaştırın. Sistematik hata: Kurie aralığını 0–1800 keV yapın, çözünürlüğü 50 keV ve eşiği 100 keV seçin; χ²/sd ve Q nasıl değişir? "
        "Uç noktayı yanlı bulmamak için aralığı nasıl seçersiniz?",
        "Derive the allowed shape N(p) ∝ F(Z, E)·p²·(Q − T)² from Fermi's golden rule and show why the Kurie plot is a straight line. Switch the Fermi "
        "function from relativistic to non-relativistic (Fermi 1934) and compare how much log ft changes for P-32 and for a heavy nucleus. "
        "Systematic error: set the Kurie range to 0–1800 keV, the resolution to 50 keV and the threshold to 100 keV; how do χ²/dof and Q change? How "
        "do you choose the range so that the end point is not biased?"),
    "gspec": (
        "Compton kenarını ve geri saçılma enerjisini Compton bağıntısından türetin; 1332 keV için tek ve çift kaçış tepelerinin yerini gösterin. HPGe "
        "çözünürlüğünü FWHM² = W_e² + 2,355²·F·ε·E + (cE)² olarak yazın; F = 0,1 ve ε = 2,96 eV ile istatistik payının 122 ve 1332 keV'de ne kadar "
        "olduğunu hesaplayın. Sistematik hata: Co-60'ı 1, 5 ve 25 cm'ye koyup 1332 keV verimini ve 2505 keV toplam tepesini karşılaştırın; toplam "
        "tepesinin alanının yaklaşık A·t·ε₁·ε₂ olduğunu ve yakın ölçümde tepelerden sayım kaybettirdiğini (toplama düzeltmesi) gösterin.",
        "Derive the Compton edge and the backscatter energy from the Compton formula; show where the single and double escape peaks of 1332 keV lie. "
        "Write the HPGe resolution as FWHM² = W_e² + 2.355²·F·ε·E + (cE)²; with F = 0.1 and ε = 2.96 eV work out how large the statistical part is at "
        "122 and 1332 keV. Systematic error: put Co-60 at 1, 5 and 25 cm and compare the 1332 keV efficiency and the 2505 keV sum peak; show that the "
        "area of the sum peak is about A·t·ε₁·ε₂ and that at close distance it takes counts out of the peaks (summing correction)."),
    "weisskopf": (
        "Weisskopf tahmininin E2 ve M1 için A ve E'ye bağımlılığını yazın (λ(E2) ∝ A^(4/3)·E⁵, λ(M1) ∝ E³) ve Krane'in 10. bölümündeki formüllerle sınayın. "
        "Kısmi γ yarı ömrünün düzey yarı ömründen T½(γ) = T½·(1 + α)/dal ile neden geldiğini açıklayın. Sistematik hata: R = 1,2 A^(1/3) fm "
        "yerine 1,4 A^(1/3) fm almak E2 tahminini kaç kat değiştirir? Karışık M1 + E2 geçişinde karışım oranı δ'nın bilinmemesi B'yi nasıl etkiler?",
        "Write the dependence of the Weisskopf estimate on A and E for E2 and M1 (λ(E2) ∝ A^(4/3)·E⁵, λ(M1) ∝ E³) and test it against the formulas of Krane's "
        "chapter 10. Explain why the partial γ half-life follows from the level half-life as T½(γ) = T½·(1 + α)/branch. Systematic error: by what factor "
        "does R = 1.4 A^(1/3) fm instead of 1.2 A^(1/3) fm change the E2 estimate? How does an unknown mixing ratio δ of a mixed M1 + E2 transition "
        "affect B?"),
    "turna": (
        "Eşit aralıklı N noktaya parabol uyarlamanın eğrilik hatasını en küçük kareler yöntemiyle türetin ve Gluckstern'in formülünü "
        "(σκ = σ/L²·√(720(N−1)³/((N−2)N(N+1)(N+2)))) elde edin; programın 10 noktalık sonucuyla karşılaştırın. Çoklu saçılma teriminin neden "
        "momentumdan bağımsız olduğunu θ₀ ∝ 1/p'den gösterin. Katman başına malzemeyi %0,5 ile %2 arasında değiştirip b'nin √x ile büyüdüğünü "
        "doğrulayın. Sistematik hata: θ₀ formülündeki logaritmayı her katmana ayrı uygulamak b'yi ne kadar değiştirir?",
        "Derive the curvature error of a parabola fitted to N equally spaced points by least squares and obtain Gluckstern's formula "
        "(σκ = σ/L²·√(720(N−1)³/((N−2)N(N+1)(N+2)))); compare with the program's result for 10 points. Show from θ₀ ∝ 1/p why the multiple "
        "scattering term does not depend on the momentum. Vary the material per layer between 0.5 % and 2 % and check that b grows as √x. "
        "Systematic error: by how much does applying the logarithm of the θ₀ formula to each layer separately change b?"),
    "dune": (
        "İki tat için P = sin²2θ·sin²(1,267·Δm²·L/E) bağıntısını Schrödinger denkleminden türetin; ilk doruğun 1,267·Δm²·L/E = π/2'de olduğunu "
        "gösterin. Maddede elektron nötrinosunun potansiyelini V = √2·G_F·N_e olarak yazıp 2,848 g/cm³ için rezonans enerjisini hesaplayın ve "
        "programın sonucuyla karşılaştırın. δ'yı −90°, 0°, 90° ve 180° yapıp 2,5 GeV'de ν ve anti-ν olasılıklarını bir tabloya yazın; sıralama ile CP "
        "fazının etkilerinin hangi enerjilerde birbirine karıştığını tartışın. Sistematik hata: yoğunluğu ±%5 değiştirip P(νμ→νe)'nin ne kadar "
        "oynadığını bulun.",
        "Derive P = sin²2θ·sin²(1.267·Δm²·L/E) for two flavours from the Schrödinger equation; show that the first maximum is at 1.267·Δm²·L/E = π/2. "
        "Write the potential of the electron neutrino in matter as V = √2·G_F·N_e, work out the resonance energy for 2.848 g/cm³ and compare it with "
        "the program. Set δ to −90°, 0°, 90° and 180° and put the ν and anti-ν probabilities at 2.5 GeV in a table; discuss at which energies the effects "
        "of the ordering and of the CP phase get mixed up. Systematic error: change the density by ±5 % and find how much P(νμ→νe) moves."),
    "carbon": (
        "Birinci Born yaklaşımında form faktörünün yük yoğunluğunun Fourier dönüşümü olduğunu türetin; düzgün küre için F(q) = 3(sin x − x cos x)/x³ "
        "(x = qR) bağıntısını çıkarın ve küçük q'da F ≈ 1 − q²⟨r²⟩/6 olduğunu gösterin. Programın üç dağılımında (küre, Fermi, salınıcı) C-12 için "
        "ilk sıfırı karşılaştırın; aynı rms yarıçapla neden farklı yerlere düştüklerini yüzey kalınlığıyla açıklayın. Sistematik hata: rms yarıçapı "
        "±0,0022 fm (ölçüm belirsizliği) değiştirip çukurun açısının ne kadar oynadığını bulun.",
        "Derive that in the first Born approximation the form factor is the Fourier transform of the charge density; work out F(q) = 3(sin x − x cos x)/x³ "
        "(x = qR) for a uniform sphere and show that F ≈ 1 − q²⟨r²⟩/6 at small q. Compare the first zero for C-12 in the program's three distributions "
        "(sphere, Fermi, oscillator); explain with the surface thickness why they fall at different places for the same rms radius. Systematic error: "
        "change the rms radius by ±0.0022 fm (its measured uncertainty) and find how much the angle of the minimum moves."),
}


RESEARCH = {
    "rutherford": (
        "Geiger ve Marsden'in altın ölçümlerini (Phil. Mag. 25, 604, 1913; açı ve sayım tablosu) Ölçüm tablosuna girin: x = 1/sin⁴(θ/2), "
        "y = sayım. Orijinden doğru modelini uyarlayın; χ²/sd ve p değerinden Rutherford yasasının verilere uyup uymadığını söyleyin. Sonra "
        "Farwell ve Wegner'in kurşun ölçümünde (Phys. Rev. 95, 1212, 1954) Rutherford'dan sapmanın başladığı alfa enerjisinden temas uzaklığını "
        "bulun ve programın 1,2·(A₁^⅓ + A₂^⅓) + 2 fm değeriyle karşılaştırın.",
        "Enter Geiger and Marsden's measurements on gold (Phil. Mag. 25, 604, 1913; table of angle and counts) into the Measurement table: "
        "x = 1/sin⁴(θ/2), y = counts. Fit a line through the origin and say from χ²/dof and the p value whether the Rutherford law fits the data. "
        "Then take the alpha energy at which Farwell and Wegner's measurement on lead (Phys. Rev. 95, 1212, 1954) departs from Rutherford, work out "
        "the contact distance and compare it with the program's 1.2·(A₁^⅓ + A₂^⅓) + 2 fm."),
    "bragg": (
        "NIST PSTAR'dan (physics.nist.gov) suda 50–250 MeV proton CSDA menzillerini alın, aynı enerjilerde programın değerleriyle karşılaştırıp bağıl "
        "farkı enerjiye göre çizin. Yayımlanmış bir su fantomu derinlik-doz eğrisini Ölçüm tablosuna girip R80'i (tepenin arkasında dozun %80'e "
        "düştüğü derinlik) bulun; R80'in CSDA menziline yakın olduğu bilinir (Paganetti, Phys. Med. Biol. 57, R99, 2012). Farkın nedenlerini "
        "(menzil yayılması, nükleer etkileşimler, I değeri) tartışın.",
        "Take the CSDA ranges of 50–250 MeV protons in water from NIST PSTAR (physics.nist.gov), compare them with the program's values at the same "
        "energies and plot the relative difference against energy. Enter a published depth-dose curve in a water phantom into the Measurement table "
        "and find R80 (the depth behind the peak where the dose falls to 80 %); R80 is known to lie close to the CSDA range (Paganetti, Phys. Med. "
        "Biol. 57, R99, 2012). Discuss the causes of the difference (range straggling, nuclear interactions, the value of I)."),
    "zpeak": (
        "Açık veriden (ör. CMS ya da ATLAS, opendata.cern.ch) Z → μμ olaylarının değişmez kütle dağılımını alın ve kendi koşunuzun CSV'siyle yan yana "
        "koyun. Breit–Wigner ile Gauss'un katlamasını (Voigt) kendi kodunuzla (ör. scipy) iki veriye de uyarlayın; kütleyi ve deneysel çözünürlüğü "
        "bulun, kütleyi LEP sonucuyla (m_Z = 91,1876 ± 0,0021 GeV, PDG) karşılaştırın. Farkı neyin açıkladığını (alan ölçeği, malzeme, son durum "
        "ışıması) yazın.",
        "Take the invariant-mass distribution of Z → μμ events from open data (for example CMS or ATLAS, opendata.cern.ch) and put it beside the CSV "
        "of your own run. Fit a convolution of a Breit–Wigner and a Gaussian (Voigt) to both with your own code (for example scipy); find the mass "
        "and the experimental resolution and compare the mass with the LEP result (m_Z = 91.1876 ± 0.0021 GeV, PDG). Write what explains the "
        "difference (field scale, material, final-state radiation)."),
    "tof": (
        "Yayımlanmış bir uçuş süresi sisteminin başarımını okuyun (ör. ALICE TOF, çözünürlük yaklaşık 80 ps; Eur. Phys. J. Plus 128, 44, 2013). "
        "Makaledeki β–p dağılımından π/K ayrımının bittiği momentumu çıkarın, ALICE'in yaklaşık 3,7 m'lik uçuş yoluna göre ölçekleyip programın "
        "80 ps ve 1,1 m için verdiği değerle karşılaştırın.",
        "Read the performance of a published time-of-flight system (for example ALICE TOF, resolution about 80 ps; Eur. Phys. J. Plus 128, 44, "
        "2013). Take the momentum where π/K separation ends from the paper's β–p distribution, scale it to ALICE's flight path of about 3.7 m and "
        "compare it with the program's value for 80 ps and 1.1 m."),
    "fodo": (
        "Gerçek bir halkanın ark hücresini kurun: LHC Design Report Cilt 1 (CERN-2004-003) hücre boyunu yaklaşık 106,9 m, hücre başına faz "
        "ilerlemesini yaklaşık 90° verir. Odak uzaklığını bu faz ilerlemesini verecek şekilde seçin; programın β grafiğinden β_max'ı okuyup ince "
        "mercek formülüyle ve rapordaki yaklaşık 180 m ile karşılaştırın. Farkın nedenini (kalın mercekler, dipoller, yerleşim) yazın.",
        "Set up the arc cell of a real ring: the LHC Design Report Vol. 1 (CERN-2004-003) gives a cell length of about 106.9 m and a phase advance of "
        "about 90° per cell. Choose the focal length that gives this phase advance; read β_max from the program's β graph and compare it with the "
        "thin-lens formula and with the report's roughly 180 m. Write the cause of the difference (thick lenses, dipoles, layout)."),
    "linac": (
        "Yayımlanmış bir süperiletken linakın değerlerini girin (TARLA: 4 TESLA kovuğu, en çok 10 MV/m, 250 keV tabanca, 15–40 MeV; A. Aksoy ve "
        "ark., IPAC2019, TUPMP048 ve tarla-fel.org) ve en yüksek çıkış enerjisini yayımlanan 40 MeV ile karşılaştırın; farkı kovukların gerçekte "
        "farklı alanlarda çalışmasıyla ve sonraki demetleyicilerle tartışın. Araştırma modunda fazı tarayıp en küçük enerji yayılımının fazını ve "
        "değerini yayımlanan rms 100 keV sınırıyla karşılaştırın; kaynakları belirtin.",
        "Enter the values of a published superconducting linac (TARLA: 4 TESLA cavities, at most 10 MV/m, 250 keV gun, 15–40 MeV; A. Aksoy et al., "
        "IPAC2019, TUPMP048, and tarla-fel.org) and compare the highest energy out with the published 40 MeV; discuss the difference with the "
        "cavities really running at different fields and with the bunchers. In research mode sweep the phase, and compare the phase and value of the "
        "smallest energy spread with the published rms limit of 100 keV; name your sources."),
    "undulator": (
        "Gerçek bir ondülatör hattının yayımlanmış değerlerini (elektron enerjisi, periyot, K aralığı; tesisin veri sayfası) programa girin, birinci "
        "harmoniğin ayar aralığını hesaplayın ve hattın yayımlanmış foton enerjisi aralığıyla karşılaştırın. Aynı değerlerle SPECTRA'da (Tanaka ve "
        "Kitamura, J. Synchrotron Rad. 8, 1221, 2001) hesap yapıp tepe enerjisini ve genişliği karşılaştırın; farkı (emitans, enerji yayılması, "
        "sonlu periyot sayısı) tartışın.",
        "Enter the published values of a real undulator beamline (electron energy, period, range of K; the facility's data sheet), work out the "
        "tuning range of the first harmonic and compare it with the beamline's published photon energy range. Run SPECTRA (Tanaka and Kitamura, "
        "J. Synchrotron Rad. 8, 1221, 2001) with the same values and compare the peak energy and width; discuss the difference (emittance, energy "
        "spread, finite number of periods)."),
    "knock": (
        "Bakırda elektron mikroskobunda ölçülmüş eşik yüzeyini okuyun (King, Merkle ve Meshii, Phys. Rev. B 23, 6319, 1981). Yayımlanmış eşiklerden "
        "en düşük elektron enerjilerini hesaplayın ve makalenin hızlandırma gerilimleriyle karşılaştırın. Programın kristal benzetimini "
        "farklı yönlerde ve enerjilerde çalıştırıp atomun yerinden çıktığı en düşük aktarımı bulun, yayımlanmış değerle karşılaştırın ve EMT "
        "potansiyelinin sınırını tartışın.",
        "Read the threshold surface of copper measured in an electron microscope (King, Merkle and Meshii, Phys. Rev. B 23, 6319, 1981). Work out the "
        "least electron energies from the published thresholds and compare them with the accelerating voltages of the paper. Run "
        "the program's crystal simulation in different directions and at different energies, find the least transfer that moves the atom, "
        "compare it with the published value and discuss the limits of the EMT potential."),
    "kurie": (
        "Kendi ölçtüğünüz ya da yayımlanmış bir beta spektrumunu (enerji ve sayım, CSV) Kendi spektrumun türüne yükleyin; Z, A ve şekli seçip Kurie "
        "doğrusundan Q'yu ± hatasıyla bulun ve AME2020/NUBASE2020 kütlelerinden gelen değerle karşılaştırın. Dedektör yanıtının (çözünürlük, geri "
        "saçılma, eşik) etkisini tartışın. Bir ölçüm grubunun log ft değerlerini ENSDF (nndc.bnl.gov) ile karşılaştırıp ağır çekirdeklerde sonlu "
        "boyut ve perdeleme düzeltmelerinin büyüklüğünü (Huber 2011; Hayen ve ark., Rev. Mod. Phys. 90, 015008, 2018) kestirin.",
        "Load a beta spectrum you measured or a published one (energy and counts, CSV) into the Own spectrum kind; choose Z, A and the shape, find Q "
        "with its error from the Kurie line and compare it with the value from the AME2020/NUBASE2020 masses. Discuss the effect of the detector "
        "response (resolution, backscattering, threshold). Compare the log ft values of a group of decays with ENSDF (nndc.bnl.gov) and estimate the "
        "size of the finite-size and screening corrections in heavy nuclei (Huber 2011; Hayen et al., Rev. Mod. Phys. 90, 015008, 2018)."),
    "gspec": (
        "Kendi ölçtüğünüz (ya da yayımlanmış) bir NaI veya HPGe spektrumunu Kendi gama spektrumun türüne yükleyin; Cs-137 ve Co-60 çizgileriyle enerji "
        "kalibrasyonu yapın, tepelere Gauss eğrisi uyarlayıp FWHM'yi enerjiye karşı çizin ve tam enerji verim eğrisini çıkarın. HPGe'nin bağıl verimini 25 cm'de 1332 keV "
        "için IEEE Std 325-1996'nın tanımıyla hesaplayıp üreticinin değeriyle karşılaştırın; programın çıplak kristal modeliyle farkı (ölü katman, kutu, "
        "iç boşluk) tartışın. Kaynaklar: G.F. Knoll, Radiation Detection and Measurement, 4. baskı (2010); G. Gilmore, Practical Gamma-ray Spectrometry, "
        "2. baskı (2008).",
        "Load a NaI or HPGe spectrum you measured (or a published one) into the Own gamma spectrum kind; calibrate the energy with the lines of Cs-137 "
        "and Co-60, fit the peaks, plot FWHM against energy and work out the full-energy efficiency curve. Work out the relative efficiency of the HPGe "
        "for 1332 keV at 25 cm with the definition of IEEE Std 325-1996 and compare it with the manufacturer's value; discuss the difference from the "
        "program's bare-crystal model (dead layer, can, core hole). Sources: G.F. Knoll, Radiation Detection and Measurement, 4th edition (2010); "
        "G. Gilmore, Practical Gamma-ray Spectrometry, 2nd edition (2008)."),
    "weisskopf": (
        "Bir bölgedeki çift-çift çekirdeklerin ilk 2⁺ düzeylerinin enerjisini, yarı ömrünü ve iç dönüşüm katsayısını ENSDF'den (nndc.bnl.gov) alın; "
        "programla B(E2)'yi Weisskopf biriminde hesaplayın ve Pritychenko ve ark.'nın derlemesiyle (At. Data Nucl. Data Tables 107, 1, 2016) "
        "karşılaştırın. B(E2)'yi nötron sayısına karşı çizip kapalı kabuklarda küçük, deforme bölgede büyük olduğunu gösterin.",
        "Take the energy, half-life and internal conversion coefficient of the first 2⁺ levels of the even-even nuclei of a region from ENSDF "
        "(nndc.bnl.gov); work out B(E2) in Weisskopf units with the program and compare with the compilation of Pritychenko et al. (At. Data Nucl. "
        "Data Tables 107, 1, 2016). Plot B(E2) against the neutron number and show that it is small at closed shells and large in the deformed "
        "region."),
    "turna": (
        "CMS ve ATLAS'ın dedektör makalelerindeki (CMS Collaboration, JINST 3 (2008) S08004; ATLAS Collaboration, JINST 3 (2008) S08003) "
        "momentum ve çarpma parametresi çözünürlüklerini okuyun; TURNA'yı onların alanı, yarıçapı ve malzemesiyle yeniden kurup sonuçları "
        "karşılaştırın. Farkların (uç kapaklar, servis malzemesi, alan, nokta çözünürlüğü) hangisinden geldiğini tartışın. Kalorimetre sekmesinde "
        "hadron sağanağı modelinin sızmasını ATLAS Tile ölçümüyle (arXiv:1604.01415) karşılaştırın.",
        "Read the momentum and impact parameter resolutions in the detector papers of CMS and ATLAS (CMS Collaboration, JINST 3 (2008) S08004; "
        "ATLAS Collaboration, JINST 3 (2008) S08003); rebuild TURNA with their field, radius and material and compare. Discuss which of the "
        "differences (end caps, service material, field, point resolution) causes what. In the calorimeter experiment compare the leakage of the "
        "hadron shower model with the ATLAS Tile measurement (arXiv:1604.01415)."),
    "dune": (
        "DUNE'un Teknik Tasarım Raporundaki (DUNE Collaboration, arXiv:2002.03005) νe görünme spektrumunu okuyun; programın P(νμ→νe) eğrisini "
        "aynı sıralama ve δ değerleri için çizip doruğun yerini ve yüksekliğini karşılaştırın. Farkı (demet spektrumu, tesir kesiti, yoğunluk profili) "
        "tartışın. NuFIT 6.0'ın 1σ aralıklarıyla (JHEP 12 (2024) 216, tablo 1) sin²θ₂₃ ve δ'yı değiştirip 2,5 GeV'deki olasılığın belirsizliğini "
        "kestirin; sonuçları T2K ve NOvA'nın yayımlanmış ölçümleriyle karşılaştırın.",
        "Read the νe appearance spectrum in DUNE's Technical Design Report (DUNE Collaboration, arXiv:2002.03005); plot the program's P(νμ→νe) for "
        "the same ordering and δ and compare the position and height of the maximum. Discuss the difference (beam spectrum, cross section, density "
        "profile). With the 1σ ranges of NuFIT 6.0 (JHEP 12 (2024) 216, table 1) vary sin²θ₂₃ and δ and estimate the uncertainty of the probability "
        "at 2.5 GeV; compare the results with the published measurements of T2K and NOvA."),
    "carbon": (
        "Hofstadter'in elektron saçılması ölçümlerini (R. Hofstadter, Rev. Mod. Phys. 28, 214 (1956)) okuyun; 420 MeV'de karbonun tesir kesitini "
        "programınkiyle aynı grafikte karşılaştırın, çukurun yerinden rms yarıçapı çıkarın ve Angeli ve Marinova'nın (At. Data Nucl. Data Tables 99, "
        "69 (2013)) değeriyle karşılaştırın. Pb-208 için de Vries ve arkadaşlarının (At. Data Nucl. Data Tables 36, 495 (1987)) Fermi parametrelerini "
        "programın c ve a değerleriyle karşılaştırın; Born yaklaşımının ağır çekirdekte neden yetmediğini (Coulomb bozulması) tartışın.",
        "Read Hofstadter's electron scattering measurements (R. Hofstadter, Rev. Mod. Phys. 28, 214 (1956)); compare the cross section of carbon at "
        "420 MeV with the program's on one graph, work out the rms radius from the position of the minimum and compare it with the value of Angeli "
        "and Marinova (At. Data Nucl. Data Tables 99, 69 (2013)). For Pb-208 compare the Fermi parameters of de Vries et al. (At. Data Nucl. Data "
        "Tables 36, 495 (1987)) with the program's c and a; discuss why the Born approximation is not enough for a heavy nucleus (Coulomb distortion)."),
}
