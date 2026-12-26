"""Levels 2 and 3 of the guided experiments of the Plasma Physics Lab (lab_common.guided): going deeper (master's: derivation,
systematic errors, settings of the student's own) and research (doctorate: own or published data, compared with a published value
and its source). Level 1 is the question of each experiment in guided.py. Turkish and English."""
from __future__ import annotations

DEEPER = {
    "gyro": (
        "Lorentz kuvvetinden göreli dönme frekansını ω_c = |q|B/(γm) türetin. Boris yönteminin bir adımda hızı 2 atan(ω_cΔt/2) kadar "
        "döndürdüğünü gösterin ve bunun frekans hatasını (ω_cΔt)²/12 olarak açın; bilgi kutusundaki değerle karşılaştırın. Ayarlar: "
        "Ölçüm tablosunda adım/tur'u 16'dan 256'ya değiştirip hatanın N⁻² ile düştüğünü çizin.",
        "Derive the relativistic cyclotron frequency ω_c = |q|B/(γm) from the Lorentz force. Show that the Boris method turns the velocity "
        "by 2 atan(ω_cΔt/2) in one step and expand the resulting frequency error as (ω_cΔt)²/12; compare with the info box. Settings: change "
        "the steps per turn from 16 to 256 in the Measurement table and plot the error falling as N⁻²."),
    "mirror": (
        "Manyetik momentin adyabatik değişmez olduğunu gösterin ve kılavuz merkez denklemi m z'' = −μ ∂B/∂z'den B = B₀(1 + z²/L²) için "
        "zıplama frekansını ω_b = v⊥₀/L olarak türetin. Kayıp konisi koşulunu sin²α = B₀/B_max olarak bulun. Sistematik hata: r_L/L büyüdükçe "
        "μ'nün değişimi ve zıplama süresinin kuramdan sapması nasıl büyür?",
        "Show that the magnetic moment is an adiabatic invariant and derive the bounce frequency ω_b = v⊥₀/L for B = B₀(1 + z²/L²) from the "
        "guiding-centre equation m z'' = −μ ∂B/∂z. Find the loss-cone condition sin²α = B₀/B_max. Systematic error: how do the change of μ "
        "and the departure of the bounce period from theory grow with r_L/L?"),
    "debye": (
        "Poisson–Boltzmann denklemini iki tür için kurup ψ'' = sinh ψ/λ_D² biçimine getirin; birinci integrali alarak Gouy–Chapman çözümünü ve "
        "Grahame bağıntısını türetin. Doğrusal yasanın hangi eφ₀/kT değerinde %10 yanıldığını bulun. Sistematik hata: kutunun sonlu uzunluğu "
        "ve ızgaranın sıklaşması sonucu nasıl değiştirir?",
        "Set up the Poisson–Boltzmann equation for two species and bring it to ψ'' = sinh ψ/λ_D²; with the first integral derive the "
        "Gouy–Chapman solution and the Grahame equation. Find the eφ₀/kT at which the linear law is 10 % off. Systematic error: how do the "
        "finite length of the box and the grid refinement change the result?"),
    "twostream": (
        "Soğuk akışkan denklemlerinden iki simetrik demet için dağınım bağıntısını türetin ve en büyük büyüme hızını 1/(2√2) ω_p olarak "
        "bulun. Sistematik hata: hücre sayısı, zaman adımı ve parçacık sayısı ölçülen γ'yı nasıl değiştirir? Hücre sayısını 32'den 256'ya "
        "değiştirip sonucu çizin; ızgara ısınmasını tartışın.",
        "Derive the dispersion relation of two symmetric beams from the cold-fluid equations and find the largest growth rate 1/(2√2) ω_p. "
        "Systematic error: how do the number of cells, the time step and the number of particles change the measured γ? Change the cells from "
        "32 to 256 and plot the result; discuss grid heating."),
}

RESEARCH = {
    "gyro": (
        "Araştırma modunda B'yi tarayıp f_c'nin B ile doğrusal olduğunu gösterin. Bir siklotron rezonans ölçümünü (ör. elektron siklotron "
        "rezonans ısıtması, ITER için 170 GHz jirotronlar: T. Omori et al., Fusion Eng. Des. 96–97, 547 (2015)) kullanarak gereken alanı "
        "hesaplayın ve kaynaktaki değerle karşılaştırın.",
        "In research mode sweep B and show that f_c is linear in B. Use a cyclotron-resonance application (for example electron cyclotron "
        "resonance heating, the 170 GHz gyrotrons of ITER: T. Omori et al., Fusion Eng. Des. 96–97, 547 (2015)) to work out the field needed, "
        "and compare with the value in the source."),
    "mirror": (
        "Araştırma modunda eğim açısını tarayıp tutulan/kaçan sınırının sin²α = 1/R_m olduğunu gösterin. Dünya'nın radyasyon kuşaklarındaki "
        "protonların zıplama süresini dipol alan için yayımlanmış değerlerle (ör. M. Walt, Introduction to Geomagnetically Trapped "
        "Radiation (1994), ch. 4) karşılaştırın ve paraksiyel şişenin nerede yetersiz kaldığını tartışın.",
        "In research mode sweep the pitch angle and show that the boundary between trapped and escaping is sin²α = 1/R_m. Compare the bounce "
        "periods of protons in the Earth's radiation belts with published values for a dipole field (for example M. Walt, Introduction to "
        "Geomagnetically Trapped Radiation (1994), ch. 4), and discuss where the paraxial bottle falls short."),
    "debye": (
        "Araştırma modunda n₀'ı tarayıp λ_D ∝ n₀^(−1/2) olduğunu gösterin. Bir Langmuir sondası ölçümünden (ör. I.H. Hutchinson, Principles "
        "of Plasma Diagnostics, 2nd ed. (2002), ch. 3) n₀ ve kT'yi alıp λ_D'yi hesaplayın; sondanın boyutunun λ_D'ye göre neden önemli "
        "olduğunu tartışın.",
        "In research mode sweep n₀ and show that λ_D ∝ n₀^(−1/2). Take n₀ and kT from a Langmuir probe measurement (for example I.H. "
        "Hutchinson, Principles of Plasma Diagnostics, 2nd ed. (2002), ch. 3), work out λ_D, and discuss why the size of the probe compared "
        "with λ_D matters."),
    "twostream": (
        "Araştırma modunda kv₀/ω_p'yi 0,3'ten 0,95'e tarayıp PIC büyüme hızlarını kuramsal eğriyle karşılaştırın. Yayımlanmış bir PIC "
        "karşılaştırmasıyla (ör. C.K. Birdsall, A.B. Langdon, Plasma Physics via Computer Simulation (1991), §5-10) farkları tartışın ve "
        "doyumdaki alan enerjisini tuzaklama kestirimiyle karşılaştırın.",
        "In research mode sweep kv₀/ω_p from 0.3 to 0.95 and compare the PIC growth rates with the theoretical curve. Discuss the differences "
        "with a published PIC comparison (for example C.K. Birdsall, A.B. Langdon, Plasma Physics via Computer Simulation (1991), §5-10) and "
        "compare the field energy at saturation with the trapping estimate."),
}
