"""Levels 2 and 3 of the guided experiments of the Quantum Physics Lab (lab_common.guided): going deeper (master's: derivation,
systematic errors, settings of the student's own) and research (doctorate: own or published data, compared with a published value
and its source). Level 1 is the question of each experiment in guided.py. Turkish and English."""
from __future__ import annotations

DEEPER = {
    "finite": (
        "Kuyunun içinde ψ = cos(kx), dışında e^(−κ|x|) yazıp ψ ve ψ′'nin sürekliliğinden çift durumlar için k·tan(ka/2) = κ koşulunu türetin; "
        "z = ka/2 ile z·tan z = √(z₀² − z²) biçimine getirip kökleri çizimle bulun. Sistematik hata: sonlu farklar ızgara adımı h ile h² gibi "
        "hata yapar; Ölçüm tablosunda nokta sayısını değiştiremezsiniz ama Araştırma modunda a'yı tarayıp sayısal ve kesin değerin farkının "
        "bilgi kutusunda 10⁻⁹ düzeyinde kaldığını gösterin. Kuyunun ortasında ψ'nin bulunma olasılığını kuyunun dışındaki payla karşılaştırın.",
        "Write ψ = cos(kx) inside the well and e^(−κ|x|) outside, and derive k·tan(ka/2) = κ for the even states from the continuity of ψ "
        "and ψ′; with z = ka/2 bring it to z·tan z = √(z₀² − z²) and find the roots graphically. Systematic error: finite differences make an "
        "error that goes as h²; you cannot change the number of points, but in research mode sweep a and show that the difference between "
        "the numerical and the exact value stays near 10⁻⁹ in the info box. Compare the probability inside the well with the share outside."),
    "dwell": (
        "ψ± = (ψ_L ± ψ_R)/√2 iki kuyulu yaklaşımında ΔE = 2|⟨ψ_L|H|ψ_R⟩| olduğunu ve Ψ(0) = ψ_L'nin ⟨x⟩(t) = x₀cos(ΔEt/ħ) verdiğini "
        "türetin. WKB ile ΔE ∝ exp(−∫κdx) yazıp V₀ = 0,2, 0,3, 0,4, 0,5 eV için ln ΔE'yi ∫κdx'e karşı çizin. Sistematik hata: ⟨x⟩(t)'nin "
        "kapalı biçimi ile Crank–Nicolson farkı Δt² ile küçülür; bilgi kutusundaki farkın neden 10⁻⁴ nm düzeyinde olduğunu açıklayın.",
        "In the two-well picture ψ± = (ψ_L ± ψ_R)/√2 derive ΔE = 2|⟨ψ_L|H|ψ_R⟩| and that Ψ(0) = ψ_L gives ⟨x⟩(t) = x₀cos(ΔEt/ħ). With WKB "
        "write ΔE ∝ exp(−∫κdx) and plot ln ΔE against ∫κdx for V₀ = 0.2, 0.3, 0.4, 0.5 eV. Systematic error: the difference between the "
        "closed form of ⟨x⟩(t) and Crank–Nicolson shrinks with Δt²; explain why the difference in the info box is about 10⁻⁴ nm."),
    "barrier": (
        "Her bölgede ψ = Ae^(ikx) + Be^(−ikx) yazıp ψ ve ψ′'nin sürekliliğinden 2×2 aktarım matrisini kurun ve dikdörtgen engel için T'yi "
        "türetin; E → V₀ limitinde T = [1 + mV₀a²/(2ħ²)]⁻¹ olduğunu gösterin. Olasılık akımı j = (ħ/m)Im(ψ*ψ′)'nin her bölgede aynı "
        "olduğunu kullanarak R + T = 1'i kanıtlayın. Sistematik hata: kalın engel formülünün hatasını a'ya karşı (T ve a grafiği) okuyun.",
        "Write ψ = Ae^(ikx) + Be^(−ikx) in each region, build the 2×2 transfer matrix from the continuity of ψ and ψ′ and derive T for the "
        "rectangular barrier; show that T = [1 + mV₀a²/(2ħ²)]⁻¹ in the limit E → V₀. Using that the probability current j = (ħ/m)Im(ψ*ψ′) "
        "is the same in every region, prove R + T = 1. Systematic error: read the error of the thick-barrier formula against a (the T "
        "against a graph)."),
    "packet": (
        "Gauss paketinin momentum dağılımını |φ(k)|² ∝ exp(−2σ²(k − k₀)²) olarak türetin ve geçen payın ∫T(E(k))|φ(k)|²dk olması gerektiğini "
        "açıklayın. Crank–Nicolson'un birim dönüşümlü olduğunu (norm korunur) (1 + iHΔt/2ħ)⁻¹(1 − iHΔt/2ħ) matrisinin özdeğerlerinden "
        "gösterin. Sistematik hata: ızgara adımı h ile sayısal T(E) değişir; bilgi kutusundaki farkın (10⁻⁴) nereden geldiğini tartışın.",
        "Derive the momentum distribution of the Gaussian packet |φ(k)|² ∝ exp(−2σ²(k − k₀)²) and explain why the transmitted part should "
        "be ∫T(E(k))|φ(k)|²dk. Show from the eigenvalues of (1 + iHΔt/2ħ)⁻¹(1 − iHΔt/2ħ) that Crank–Nicolson is unitary (the norm is kept). "
        "Systematic error: the numerical T(E) changes with the grid step h; discuss where the difference in the info box (10⁻⁴) comes from."),
}

RESEARCH = {
    "finite": (
        "Araştırma modunda GaAs/AlGaAs kuantum kuyusu için (m = 0,067 mₑ, V₀ = 0,3 eV) a'yı 3'ten 15 nm'ye tarayın ve E₀'ın a'ya bağlılığını "
        "çıkarın. Yayımlanmış bir fotolüminesans ölçümüyle (ör. R. Dingle, W. Wiegmann, C.H. Henry, Phys. Rev. Lett. 33, 827 (1974)) "
        "karşılaştırın; boşlukların katkısını ve etkin kütle farkını sistematik hata olarak tartışın.",
        "In research mode sweep a from 3 to 15 nm for a GaAs/AlGaAs quantum well (m = 0.067 mₑ, V₀ = 0.3 eV) and get how E₀ depends on a. "
        "Compare with a published photoluminescence measurement (for example R. Dingle, W. Wiegmann, C.H. Henry, Phys. Rev. Lett. 33, 827 "
        "(1974)); discuss the contribution of the holes and the difference of the effective mass as systematic errors."),
    "dwell": (
        "Amonyak molekülünün eğilme koordinatı için yayımlanmış bir çift kuyu potansiyeli (ör. J.D. Swalen, J.A. Ibers, J. Chem. Phys. 36, "
        "1914 (1962)) uygun V₀, b ve indirgenmiş kütleyle buraya yaklaştırın; ΔE'yi ölçülen 0,796 cm⁻¹ (23,87 GHz) ile karşılaştırın. "
        "Potansiyelin biçiminin ve tek boyut yaklaşımının sistematik hatasını tartışın.",
        "Fit a published double-well potential for the bending coordinate of ammonia (for example J.D. Swalen, J.A. Ibers, J. Chem. Phys. "
        "36, 1914 (1962)) here with suitable V₀, b and reduced mass; compare ΔE with the measured 0.796 cm⁻¹ (23.87 GHz). Discuss the "
        "systematic error of the shape of the potential and of the one-dimensional picture."),
    "barrier": (
        "Araştırma modunda a'yı tarayıp ln T'nin eğiminden κ'yı çıkarın ve bir taramalı tünelleme mikroskobu ölçümündeki akım–uzaklık "
        "eğrisiyle (ör. G. Binnig, H. Rohrer et al., Phys. Rev. Lett. 49, 57 (1982)) karşılaştırarak etkin engel yüksekliğini bulun. "
        "İş fonksiyonunu ve görüntü kuvvetini sistematik hata olarak tartışın.",
        "In research mode sweep a, get κ from the slope of ln T, and find the effective barrier height by comparing with the current against "
        "distance curve of a scanning tunnelling microscope (for example G. Binnig, H. Rohrer et al., Phys. Rev. Lett. 49, 57 (1982)). "
        "Discuss the work function and the image force as systematic errors."),
    "packet": (
        "Araştırma modunda σ'yı tarayıp geçen payın T(E₀)'a yaklaşmasını ölçün ve 1/σ² ile beklenen düzeltmeyle karşılaştırın "
        "(T(E)'nin ikinci türevinden). Sonucunuzu A. Goldberg, H.M. Schey, J.L. Schwartz, Am. J. Phys. 35, 177 (1967)'nin paket "
        "simülasyonlarıyla karşılaştırın.",
        "In research mode sweep σ, measure how the transmitted part approaches T(E₀), and compare with the 1/σ² correction expected from "
        "the second derivative of T(E). Compare your result with the packet simulations of A. Goldberg, H.M. Schey, J.L. Schwartz, Am. J. "
        "Phys. 35, 177 (1967)."),
}
