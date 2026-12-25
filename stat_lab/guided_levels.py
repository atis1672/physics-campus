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
}
