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
        "Merkezi limit teoremiyle n adımdan sonra bir koordinatın dağılımının Gauss olduğunu, varyansının n/d olduğunu türetin. 1B örgüde "
        "⟨x⁴⟩ = 3n² − 2n'yi adımların bağımsızlığından hesaplayıp ⟨x⁴⟩/⟨x²⟩² = 3 − 2/n'yi bulun ve grafikteki kesin eğriyle karşılaştırın. "
        "Einstein bağıntısı ⟨r²⟩ = 2dDt'den D'yi adım uzunluğu a ve adım süresi τ ile yazın (D = a²/(2dτ)). Sistematik hata: ⟨r²⟩'nin "
        "farklı zamanlardaki değerleri aynı yürüyücülerden geldiği için ilintilidir; bütün eğriye doğru uydurmak yerine D'yi neden son "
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
        "σ biriminde karşılaştırın; büyük n'de 1 − F(n) − (1 − F(∞)) ∝ n^(−1/2) yaklaşımını uydurarak F(∞)'u kestirin ve Watson'ın "
        "0,340537'siyle karşılaştırın. Kaynak: G. Pólya, Math. Ann. 84, 149 (1921); G.N. Watson, Q. J. Math. 10, 266 (1939); "
        "B.D. Hughes, Random Walks and Random Environments, vol. 1 (1995).",
        "In research mode sweep the number of steps in 3D and compare the Monte Carlo fractions of returns with the exact values of the "
        "renewal equation in units of σ; at large n fit F(∞) − F(n) ∝ n^(−1/2) to estimate F(∞) and compare it with Watson's 0.340537. "
        "Sources: G. Pólya, Math. Ann. 84, 149 (1921); G.N. Watson, Q. J. Math. 10, 266 (1939); B.D. Hughes, Random Walks and Random "
        "Environments, vol. 1 (1995)."),
}
