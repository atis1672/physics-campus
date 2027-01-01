"""Levels 2 and 3 of the guided experiments of the Statistical Physics Lab (lab_common.guided): going deeper (master's:
derivation, systematic errors, settings of the student's own) and research (doctorate: own or published data, compared with a
published value and its source). Level 1 is the question of each experiment in guided.py. Turkish and English."""
from __future__ import annotations

DEEPER = {
    "order": (
        "Ortalama alan yaklaşımında m = tanh(4m/T) denkleminden T_c^OA = 4'ü türetin ve Onsager'in 2,269'uyla karşılaştırın; farkın nedeni "
        "olarak dalgalanmaları tartışın. Sıcaklık taramasıyla L = 8, 16 ve 32 için c'nin tepesinin yerini okuyup Ölçüm tablosunda 1/L'ye karşı "
        "çizin. Sistematik hata: denge için atılan taramalar (ölçülenlerin beşte biri) T_c yakınında yeter mi? Seriyi Tarama başına e ve |m| "
        "grafiğinde inceleyip ilk kısmı atmanın ⟨|m|⟩'yi nasıl değiştirdiğini gösterin.",
        "Derive T_c^MF = 4 from the mean-field equation m = tanh(4m/T) and compare with Onsager's 2.269; discuss fluctuations as the reason for "
        "the difference. With the temperature scan, read where c peaks for L = 8, 16 and 32 and plot it against 1/L in the Measurement table. "
        "Systematic error: are the sweeps thrown away for equilibrium (a fifth of the measured ones) enough near T_c? Study the series in the e "
        "and |m| per sweep graph and show how dropping its first part changes ⟨|m|⟩."),
    "exact4": (
        "Bölüşüm fonksiyonunu Z = Σ exp(−E/T) olarak yazıp ⟨E⟩ = −∂ln Z/∂β ve c = β²(⟨E²⟩ − ⟨E⟩²)/N bağıntılarını türetin. 2×2 örgünün 16 "
        "durumunu elle sayıp ⟨e⟩'yi kapalı biçimde yazın. Ayrıntılı denge koşulundan Metropolis kabul olasılığını min(1, e^(−ΔE/T)) türetin. "
        "Sistematik hata: bilgi kutusundaki özilinti süresi τ ile ⟨e⟩'nin hatasını √(2τ·var(e)/n) olarak elle hesaplayın ve τ'yu yok sayan "
        "σ/√n ile karşılaştırın; ilintili örneklerde hatanın neden olduğundan küçük görünebileceğini açıklayın.",
        "Write the partition function Z = Σ exp(−E/T) and derive ⟨E⟩ = −∂ln Z/∂β and c = β²(⟨E²⟩ − ⟨E⟩²)/N. Count the 16 states of the 2×2 "
        "lattice by hand and write ⟨e⟩ in closed form. Derive the Metropolis acceptance min(1, e^(−ΔE/T)) from detailed balance. Systematic "
        "error: with the autocorrelation time τ from the info box, work out the error of ⟨e⟩ by hand as √(2τ·var(e)/n) and compare it with σ/√n, "
        "which ignores τ; explain why correlated samples can make the error look smaller than it is."),
    "msd": (
        "Merkezî limit teoremiyle n adımdan sonra bir koordinatın dağılımının Gauss olduğunu, varyansının n/d olduğunu türetin. 1B örgüde "
        "⟨x⁴⟩ = 3n² − 2n'yi adımların bağımsızlığından hesaplayıp ⟨x⁴⟩/⟨x²⟩² = 3 − 2/n'yi bulun ve grafikteki kesin eğriyle karşılaştırın. "
        "Einstein bağıntısı ⟨r²⟩ = 2dDt'den D'yi adım uzunluğu a ve adım süresi τ ile yazın (D = a²/(2dτ)). Sistematik hata: ⟨r²⟩'nin "
        "farklı zamanlardaki değerleri aynı yürüyücülerden geldiği için ilintilidir; bütün eğriye bir doğru uyarlamak yerine D'yi neden son "
        "zamandan aldığımızı ve hatanın nasıl yanlış küçük çıkabileceğini açıklayın.",
        "With the central limit theorem derive that after n steps one coordinate is Gaussian with variance n/d. On the 1D lattice work out "
        "⟨x⁴⟩ = 3n² − 2n from the independence of the steps, find ⟨x⁴⟩/⟨x²⟩² = 3 − 2/n and compare with the exact curve in the graph. From "
        "Einstein's relation ⟨r²⟩ = 2dDt write D with the step length a and the step time τ (D = a²/(2dτ)). Systematic error: the values of "
        "⟨r²⟩ at different times come from the same walkers and are correlated; explain why D is taken from the last time instead of a "
        "straight line fitted to the whole curve, and how such a fit can give too small an error."),
    "polya": (
        "u_2m = C(2m, m)/4^m'yi (1B) sayarak türetin ve Stirling'le u_2m ≈ 1/√(πm) bulun; Σu = ∞ olduğundan dönüşün kesin olduğunu "
        "gösterin. Yenileme denklemi u_n = Σ f_k u_(n−k)'dan dönme olasılığı F = 1 − 1/Σu'yu türetin. 2B'de u_2m ≈ 1/(πm) ile "
        "1 − F(n) ≈ π/ln n'yi kestirip sağdaki grafikle karşılaştırın. Sistematik hata: Monte Carlo oranının hatası √(F(1−F)/N); 20 000 "
        "yürüyücüyle 3B'de 0,331 ile sonsuz adım değeri 0,3405'i ayırabilir misiniz?",
        "Derive u_2m = C(2m, m)/4^m (1D) by counting and find u_2m ≈ 1/√(πm) with Stirling; since Σu = ∞ the return is certain. From the "
        "renewal equation u_n = Σ f_k u_(n−k) derive the probability of return F = 1 − 1/Σu. In 2D estimate 1 − F(n) ≈ π/ln n from "
        "u_2m ≈ 1/(πm) and compare with the right-hand graph. Systematic error: the Monte Carlo fraction has the error √(F(1−F)/N); with "
        "20 000 walkers in 3D, can you tell 0.331 from the infinite-step value 0.3405?"),
    "fermi": (
        "Durum yoğunluğu g(ε) ∝ √ε ile N = ∫g f dε ve E = ∫ε g f dε yazıp T = 0'da E/N = 3E_F/5 ve P = 2nE_F/5'i türetin. Sommerfeld "
        "açılımıyla μ = E_F[1 − (π²/12)(T/T_F)²] ve C = (π²/2)Nk T/T_F'yi bulun; programın μ ve C eğrisiyle 0,05–0,3 T_F arasında "
        "karşılaştırın ve açılımın nerede bozulduğunu gösterin. Sistematik hata: spinsiz gaz varsayımı; g = 2 alınca T_F nasıl değişir?",
        "With the density of states g(ε) ∝ √ε write N = ∫g f dε and E = ∫ε g f dε and derive E/N = 3E_F/5 and P = 2nE_F/5 at T = 0. With "
        "the Sommerfeld expansion find μ = E_F[1 − (π²/12)(T/T_F)²] and C = (π²/2)Nk T/T_F; compare them with the program's μ and C curves "
        "between 0.05 and 0.3 T_F and show where the expansion fails. Systematic error: the gas is taken spinless; how does T_F change "
        "with g = 2?"),
    "bec": (
        "Harmonik tuzakta düzeylerin katlılığını (n+1)(n+2)/2 olarak sayıp N = ζ(3)(kT/ħω)³ ile T_c'yi türetin; 1 − t³ formülünü bulun. "
        "Sıfır noktası enerjisinden gelen düzeltmeyi açarak N₀/N ≈ 1 − t³ − (3ζ(2)/(2ζ(3)^(2/3))) t² N^(−1/3) terimini türetin ve katsayının "
        "2,18 olduğunu gösterin. Sistematik hata: büyük kanonik toplam T_c altında N₀'ın dalgalanmasını ⟨N₀⟩ mertebesinde verir; bunu "
        "kanonik hesapla karşılaştırın.",
        "Count the degeneracy of the levels in a harmonic trap as (n+1)(n+2)/2 and derive T_c from N = ζ(3)(kT/ħω)³; find the formula "
        "1 − t³. Expanding the correction from the zero-point energy, derive N₀/N ≈ 1 − t³ − (3ζ(2)/(2ζ(3)^(2/3))) t² N^(−1/3) and show that "
        "the coefficient is 2.18. Systematic error: below T_c the grand canonical sum gives fluctuations of N₀ of the order of ⟨N₀⟩; compare "
        "with the canonical calculation."),
    "planck": (
        "Planck yasasını B_λ biçiminden B_ν biçimine dλ = −c dν/ν² ile geçirin ve iki tepenin aynı yerde olmadığını gösterin. Tepe "
        "koşulundan x = 5(1 − e^(−x)) denklemini türetip Lambert W ile çözün (x = 4,965). Toplam ışınımı ∫x³/(eˣ−1) dx = π⁴/15 ile "
        "hesaplayıp σ = 2π⁵k⁴/(15h³c²)'yi bulun. Sistematik hata: Güneş'in tayfını kara cisim saymanın sınırlarını tartışın.",
        "Turn Planck's law from B_λ into B_ν with dλ = −c dν/ν² and show that the two peaks are not in the same place. From the peak "
        "condition derive x = 5(1 − e^(−x)) and solve it with Lambert W (x = 4.965). Work out the total exitance with ∫x³/(eˣ−1) dx = π⁴/15 "
        "and find σ = 2π⁵k⁴/(15h³c²). Systematic error: discuss the limits of treating the Sun's spectrum as a black body."),
    "debye": (
        "Debye modelinde durum yoğunluğunu g(ω) ∝ ω² olarak ω_D'ye kadar alıp C = 9Nk (T/θ_D)³ ∫ x⁴eˣ/(eˣ−1)² dx'i türetin; T ≪ θ_D'de "
        "∫₀^∞ = 4π⁴/15 ile T³ yasasını, T ≫ θ_D'de C → 3Nk[1 − (θ_D/T)²/20]'yi bulun. Einstein modelinde C'nin düşük T'de neden üstel "
        "düştüğünü açıklayın. Sistematik hata: θ_E = √(3/5) θ_D seçiminin yüksek T'de iki modeli nasıl eşitlediğini gösterin.",
        "In the Debye model take the density of states g(ω) ∝ ω² up to ω_D and derive C = 9Nk (T/θ_D)³ ∫ x⁴eˣ/(eˣ−1)² dx; for T ≪ θ_D find "
        "the T³ law with ∫₀^∞ = 4π⁴/15, for T ≫ θ_D C → 3Nk[1 − (θ_D/T)²/20]. Explain why C of the Einstein model falls exponentially at "
        "low T. Systematic error: show how the choice θ_E = √(3/5) θ_D makes the two models agree at high T."),
    "cfit": (
        "C/T = γ + βT² doğrusunun ağırlıklı en küçük kareler çözümünü ve kovaryansını yazın; θ_D'nin hatasını σ_θ = θ σ_β/(3β) olarak "
        "türetin. Düşük T sınırını 8'den 40 K'e tarayıp θ_D ve χ²/sd'nin değişimini çizin; istatistik ve sistematik hatanın dengelendiği "
        "aralığı seçin. χ²/sd < 1 iken hataların neden büyütülmediğini tartışın.",
        "Write the weighted least-squares solution of the line C/T = γ + βT² and its covariance; derive the error of θ_D as σ_θ = θ σ_β/(3β). "
        "Sweep the low-T limit from 8 to 40 K and plot θ_D and χ²/dof; choose the range where statistical and systematic errors balance. "
        "Discuss why the errors are not widened when χ²/dof < 1."),
    "schottky": (
        "Z = g₀ + g₁e^(−Δ/kT) ile E, C ve S'yi türetin; g₀ = g₁ için tepenin x = Δ/kT'de x tanh(x/2) = 2 koşulundan geldiğini gösterin ve "
        "x ≈ 2,40 bulun. ∫ C/T dT = k ln(1 + g₁/g₀) olduğunu gösterin. Sistematik hata: bir ölçümde Schottky katkısını örgü ve elektron "
        "katkısından nasıl ayırırsınız?",
        "Derive E, C and S from Z = g₀ + g₁e^(−Δ/kT); for g₀ = g₁ show that the peak follows from x tanh(x/2) = 2 with x = Δ/kT and find "
        "x ≈ 2.40. Show that ∫ C/T dT = k ln(1 + g₁/g₀). Systematic error: how would you separate the Schottky part of a measurement from "
        "the lattice and electron parts?"),
    "eos": (
        "İki diskin çarpışma koşulunu (|r + vt| = σ) çözüp çarpışma zamanını türetin; esnek çarpışmada yalnız bağlantı doğrultusundaki hız "
        "bileşeninin değiştiğini gösterin. Virial teoreminden PA = NkT + (1/2t) Σ σ|Δp| bağıntısını yazın. Z − 1 = 2η g(σ) ile temas "
        "olasılığı g(σ)'yı ölçülen Z'den bulun ve Enskog çarpışma sıklığıyla karşılaştırın. Sistematik hata: duvarların ve sonlu N'nin "
        "Z'ye etkisini N = 50, 100, 200, 400 ile tarayıp 1/N'ye karşı çizin.",
        "Solve the condition for two disks to touch (|r + vt| = σ) and derive the collision time; show that in an elastic collision only the "
        "velocity component along the line of centres changes. Write PA = NkT + (1/2t) Σ σ|Δp| from the virial theorem. Find the contact "
        "value g(σ) from the measured Z with Z − 1 = 2η g(σ) and compare with the Enskog collision rate. Systematic error: sweep N = 50, 100, "
        "200, 400 and plot the effect of the walls and finite N on Z against 1/N."),
    "otto": (
        "Adyabatik süreç için TV^(γ−1) = sabit bağıntısını birinci yasadan türetin; Otto verimini 1 − r^(1−γ) ve Diesel verimini kesme oranı "
        "r_c ile türetin. Aynı sıkıştırma oranında hangisinin verimi büyüktür, neden? T–S çiziminde çevrimin alanının net işe eşit olduğunu "
        "gösterin. Sayısal integralin hatasını nokta sayısını değiştirerek tahmin edin.",
        "Derive TV^(γ−1) = constant for an adiabatic process from the first law; derive the Otto efficiency 1 − r^(1−γ) and the Diesel "
        "efficiency with the cut-off ratio r_c. At the same compression ratio which is more efficient, and why? Show that the area of the "
        "cycle in the T–S diagram equals the net work. Estimate the error of the numerical integral by changing the number of points."),
}

RESEARCH = {
    "order": (
        "Sıcaklık taramasını L = 8, 16, 32 ve 64 için yapıp verileri kaydedin. Binder kümülantı U₄'ün eğrilerinin kesiştiği sıcaklıktan T_c'yi, "
        "⟨|m|⟩'nin T_c'deki L'ye bağlılığından (m ∝ L^(−β/ν)) β/ν'yü bulun ve hatalarıyla verin. Onsager'in T_c'si ve β/ν = 1/8 ile karşılaştırın. "
        "Kaynak: K. Binder, Z. Phys. B 43, 119 (1981); kesişim değeri U₄* ≈ 0,611 için G. Kamieniarz, H.W.J. Blöte, J. Phys. A 26, 201 (1993).",
        "Run the temperature scan for L = 8, 16, 32 and 64 and save the data. Find T_c from the temperature where the curves of the Binder "
        "cumulant U₄ cross, and β/ν from how ⟨|m|⟩ at T_c depends on L (m ∝ L^(−β/ν)), with their errors. Compare with Onsager's T_c and β/ν "
        "= 1/8. Source: K. Binder, Z. Phys. B 43, 119 (1981); for the crossing value U₄* ≈ 0.611 G. Kamieniarz, H.W.J. Blöte, J. Phys. A 26, "
        "201 (1993)."),
    "exact4": (
        "Ferdinand ve Fisher'ın sonlu kare örgünün bölüşüm fonksiyonu için verdiği kesin sonucu (A.E. Ferdinand, M.E. Fisher, Phys. Rev. 185, "
        "832, 1969) 4×4 ve 8×8 için yazıp programın tam sayımıyla ve Monte Carlo ile karşılaştırın. Isı sığası tepesinin yerinin ve yüksekliğinin "
        "L ile değişimini (tepe ∝ ln L) inceleyin.",
        "Write Ferdinand and Fisher's exact result for the partition function of a finite square lattice (A.E. Ferdinand, M.E. Fisher, Phys. "
        "Rev. 185, 832, 1969) for 4×4 and 8×8, and compare with the program's count of every state and with the Monte Carlo. Study how the "
        "position and height of the heat capacity peak change with L (peak ∝ ln L)."),
    "msd": (
        "Araştırma modunda adım sayısını 100'den 10 000'e tarayıp boyutu seri yapın (d = 1, 2, 3) ve log ⟨r²⟩'ye karşı log n eğiminden "
        "difüzyon üssünü (kesin 1) ve D'yi hatalarıyla verin. Kendi verinizle (örneğin bir parçacık izleme deneyinden ya da bir MD "
        "yörüngesinden ⟨r²⟩) karşılaştırın; normal difüzyondan sapmayı (alt-difüzyon, üs < 1) tartışın. Kaynak: A. Einstein, Ann. Phys. "
        "17, 549 (1905); J. Perrin, Ann. Chim. Phys. 18, 5 (1909) (Brown hareketinden Avogadro sayısı).",
        "In research mode sweep the number of steps from 100 to 10 000 with the dimension as a series (d = 1, 2, 3) and give the diffusion "
        "exponent (exactly 1) from the slope of log ⟨r²⟩ against log n, and D, with their errors. Compare with your own data (for example "
        "⟨r²⟩ from a particle-tracking experiment or an MD trajectory); discuss departures from normal diffusion (subdiffusion, exponent < 1). "
        "Sources: A. Einstein, Ann. Phys. 17, 549 (1905); J. Perrin, Ann. Chim. Phys. 18, 5 (1909) (Avogadro's number from Brownian motion)."),
    "polya": (
        "Araştırma modunda 3B'de adım sayısını tarayıp dönme oranının Monte Carlo değerlerini yenileme denkleminin kesin değerleriyle "
        "σ biriminde karşılaştırın; büyük n'de 1 − F(n) − (1 − F(∞)) ∝ n^(−1/2) yaklaşımını uyarlayarak F(∞)'u kestirin ve Watson'ın "
        "0,340537'siyle karşılaştırın. Kaynak: G. Pólya, Math. Ann. 84, 149 (1921); G.N. Watson, Q. J. Math. 10, 266 (1939); "
        "B.D. Hughes, Random Walks and Random Environments, vol. 1 (1995).",
        "In research mode sweep the number of steps in 3D and compare the Monte Carlo fractions of returns with the exact values of the "
        "renewal equation in units of σ; at large n fit F(∞) − F(n) ∝ n^(−1/2) to estimate F(∞) and compare it with Watson's 0.340537. "
        "Sources: G. Pólya, Math. Ann. 84, 149 (1921); G.N. Watson, Q. J. Math. 10, 266 (1939); B.D. Hughes, Random Walks and Random "
        "Environments, vol. 1 (1995)."),
    "fermi": (
        "Araştırma modunda sıcaklığı 0,02'den 0,4 T_F'ye tarayıp düşük sıcaklıkta C/(NkT/T_F) eğimini uyarlamayla bulup π²/2'yi hatasıyla "
        "kestirin. Bir metalin ölçülmüş elektronik ısı sığası katsayısı γ ile (C = γT) serbest elektron değerini karşılaştırıp etkin kütle "
        "oranını m*/m = γ_ölçülen/γ_serbest olarak verin. Kaynak: N.W. Ashcroft, N.D. Mermin, Solid State Physics (1976), bölüm 2 ve tablo 2.3; "
        "C. Kittel, Introduction to Solid State Physics, 8. baskı (2005), tablo 6.3.",
        "In research mode sweep the temperature from 0.02 to 0.4 T_F and estimate π²/2, with its error, by fitting the low-temperature slope of "
        "C/(Nk T/T_F). Compare the measured electronic heat capacity coefficient γ of a metal (C = γT) with the free-electron value and give "
        "the effective mass ratio m*/m = γ_measured/γ_free. Sources: N.W. Ashcroft, N.D. Mermin, Solid State Physics (1976), ch. 2 and table "
        "2.3; C. Kittel, Introduction to Solid State Physics, 8th ed. (2005), table 6.3."),
    "bec": (
        "Araştırma modunda N = 125, 1000, 8000 için sıcaklığı tarayıp 1 − t³ − N₀/N farkını N'ye karşı çizin; üssü (−1/3) ve katsayıyı "
        "hatalarıyla birlikte uyarlamayla bulup 2,18 t² ile karşılaştırın. Ensher ve arkadaşlarının ölçtüğü yoğuşan oranları ve T_c kaymasını ideal gaz "
        "öngörüsüyle karşılaştırın. Kaynak: S. Grossmann, M. Holthaus, Phys. Lett. A 208, 188 (1995); W. Ketterle, N.J. van Druten, "
        "Phys. Rev. A 54, 656 (1996); J.R. Ensher ve ark., Phys. Rev. Lett. 77, 4984 (1996).",
        "In research mode sweep the temperature for N = 125, 1000 and 8000 and plot 1 − t³ − N₀/N against N; fit the exponent (−1/3) and the "
        "coefficient with their errors and compare with 2.18 t². Compare the condensed fractions and the shift of T_c measured by Ensher et "
        "al. with the ideal-gas prediction. Sources: S. Grossmann, M. Holthaus, Phys. Lett. A 208, 188 (1995); W. Ketterle, N.J. van Druten, "
        "Phys. Rev. A 54, 656 (1996); J.R. Ensher et al., Phys. Rev. Lett. 77, 4984 (1996)."),
    "planck": (
        "Araştırma modunda sıcaklığı 300'den 30 000 K'e tarayıp log M'ye karşı log T eğiminden Stefan–Boltzmann üssünü (4) ve σ'yı hatalarıyla "
        "verin. Kendi ölçtüğünüz ya da yayımlanmış bir tayfa (örneğin COBE/FIRAS kozmik mikrodalga arka planı) Planck eğrisini uyarlayıp "
        "sıcaklığı bulun ve 2,72548 ± 0,00057 K ile karşılaştırın. Kaynak: M. Planck, Ann. Phys. 4, 553 (1901); D.J. Fixsen, Astrophys. J. "
        "707, 916 (2009); CODATA 2018.",
        "In research mode sweep the temperature from 300 to 30 000 K and give the Stefan–Boltzmann exponent (4) and σ with their errors from "
        "the slope of log M against log T. Fit a spectrum you measured or a published one (for example the cosmic microwave background from "
        "COBE/FIRAS) with the Planck curve, find its temperature and compare it with 2.72548 ± 0.00057 K. Sources: M. Planck, Ann. Phys. 4, "
        "553 (1901); D.J. Fixsen, Astrophys. J. 707, 916 (2009); CODATA 2018."),
    "debye": (
        "Araştırma modunda sıcaklığı θ_D/200'den 2θ_D'ye tarayıp düşük T'de log C ile log T'nin eğiminden üssü (3) ve β'dan θ_D'yi verin. "
        "Bir elementin yayımlanmış ısı sığası verisini dosya olarak yükleyip (örneğin bakır için NIST ya da Kittel'in kaynakları) "
        "Debye + γT eğrisini uyarlayın ve θ_D'yi tablo değeriyle karşılaştırın. Kaynak: P. Debye, Ann. Phys. 39, 789 (1912); C. Kittel, "
        "Introduction to Solid State Physics (2005), bölüm 5 ve 6.",
        "In research mode sweep the temperature from θ_D/200 to 2θ_D and give the exponent (3) from the slope of log C against log T at "
        "low T, and θ_D from β. Load a published heat-capacity data set of an element as a file (for example for copper from NIST or "
        "Kittel's sources), fit Debye + γT and compare θ_D with the tabulated value. Sources: P. Debye, Ann. Phys. 39, 789 (1912); "
        "C. Kittel, Introduction to Solid State Physics (2005), ch. 5 and 6."),
    "cfit": (
        "Kendi ölçtüğünüz ya da yayımlanmış bir düşük sıcaklık ısı sığası verisini (T, C, hata) dosya olarak yükleyin; araştırma modunda "
        "düşük T sınırını tarayıp γ ve θ_D'nin aralığa bağlılığını hatalarıyla verin ve en iyi aralığı gerekçelendirin. Sonucu metal için "
        "serbest elektron γ'sıyla karşılaştırıp etkin kütle oranını hesaplayın. Kaynak: N.W. Ashcroft, N.D. Mermin, Solid State Physics "
        "(1976), bölüm 2 ve 23.",
        "Load your own or a published low-temperature heat-capacity data set (T, C, error) as a file; in research mode sweep the low-T "
        "limit and give how γ and θ_D depend on the range, with their errors, and justify the best range. For a metal compare the result "
        "with the free-electron γ and compute the effective mass ratio. Source: N.W. Ashcroft, N.D. Mermin, Solid State Physics (1976), "
        "ch. 2 and 23."),
    "schottky": (
        "Araştırma modunda sıcaklığı tarayıp tepenin yerini ve yüksekliğini g₁ = 1, 2, 3 için hatasız hesapla bulun ve analitik "
        "koşulla karşılaştırın. Bir paramanyetik tuzun ya da bir camın düşük sıcaklık ısı sığasında Schottky tepesini yayımlanmış bir "
        "veriyle tartışın. Kaynak: W. Schottky, Phys. Z. 23, 448 (1922); E.S.R. Gopal, Specific Heats at Low Temperatures (1966).",
        "In research mode sweep the temperature and find where the peak is and how high, for g₁ = 1, 2, 3, and compare with the analytic "
        "condition. Discuss the Schottky peak in the low-temperature heat capacity of a paramagnetic salt or a glass with published data. "
        "Sources: W. Schottky, Phys. Z. 23, 448 (1922); E.S.R. Gopal, Specific Heats at Low Temperatures (1966)."),
    "eos": (
        "Araştırma modunda η'yı 0,05'ten 0,5'e tarayıp her noktada birkaç tohumla Z'yi hatasıyla bulun; Henderson ve virial serisiyle "
        "karşılaştırın ve sapmanın η ile nasıl büyüdüğünü verin. η ≈ 0,7 yakınındaki sıvı–katı geçişini yayımlanmış simülasyonla tartışın. "
        "Kaynaklar: B.J. Alder, T.E. Wainwright, Phys. Rev. 127, 359 (1962); D. Henderson, Mol. Phys. 30, 971 (1975); E.P. Bernard, W. Krauth, "
        "Phys. Rev. Lett. 107, 155704 (2011).",
        "In research mode sweep η from 0.05 to 0.5 and find Z with its error at each point from a few seeds; compare with Henderson and the "
        "virial series and give how the difference grows with η. Discuss the liquid–solid transition near η ≈ 0.7 with a published simulation. "
        "Sources: B.J. Alder, T.E. Wainwright, Phys. Rev. 127, 359 (1962); D. Henderson, Mol. Phys. 30, 971 (1975); E.P. Bernard, W. Krauth, "
        "Phys. Rev. Lett. 107, 155704 (2011)."),
    "otto": (
        "Araştırma modunda hacim oranını 4'ten 20'ye tarayıp Otto ve Diesel verimlerini aynı sıcaklıklarla karşılaştırın; gerçek bir motorun "
        "yayımlanmış verimini (fren ısıl verimi) ideal çevrimle karşılaştırıp farkın nedenlerini sıralayın. Kaynak: J.B. Heywood, Internal "
        "Combustion Engine Fundamentals, 2nd ed. (2018), bölüm 5.",
        "In research mode sweep the volume ratio from 4 to 20 and compare the Otto and Diesel efficiencies at the same temperatures; compare a "
        "real engine's published efficiency (brake thermal efficiency) with the ideal cycle and list the reasons for the difference. Source: "
        "J.B. Heywood, Internal Combustion Engine Fundamentals, 2nd ed. (2018), ch. 5."),
}
