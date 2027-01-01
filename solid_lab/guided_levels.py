"""Levels 2 and 3 of the guided experiments of the Solid State Physics Lab (lab_common.guided): going deeper (master's:
derivation, systematic errors, settings of the student's own) and research (doctorate: own or published data, compared with a
published value and its source). Level 1 is the question of each experiment in guided.py. Turkish and English."""
from __future__ import annotations

DEEPER = {
    "mono": (
        "Mu″_n = K(u_(n+1) − 2u_n + u_(n−1)) denklemine u_n = A e^(i(kna − ωt)) koyarak ω = 2√(K/M)|sin(ka/2)| bağıntısını türetin; grup "
        "hızını dω/dk olarak yazın ve k = π/a'da sıfır olduğunu gösterin. Durum yoğunluğunu g(ω) = (L/π)/|dω/dk| ile türetip grafikteki "
        "sayısal histogramla karşılaştırın. Sistematik hata: histogramın kutu genişliği ν_max'taki sonsuzluğu nasıl yuvarlıyor?",
        "Put u_n = A e^(i(kna − ωt)) into Mu″_n = K(u_(n+1) − 2u_n + u_(n−1)) and derive ω = 2√(K/M)|sin(ka/2)|; write the group velocity as "
        "dω/dk and show that it vanishes at k = π/a. Derive the density of states from g(ω) = (L/π)/|dω/dk| and compare with the numerical "
        "histogram in the graph. Systematic error: how does the bin width round off the divergence at ν_max?"),
    "diatomic": (
        "İki atomlu zincirin 2×2 hareket denklemini kurup ω²'nin iki kökünü türetin; k = 0 ve k = π/a'daki değerleri elle bulun. Optik dalda "
        "k = 0'da iki atomun genliklerinin oranının −M₂/M₁ olduğunu gösterin. Ayarlar: M₂'yi 25'ten 80 u'ya değiştirip aralığın M₂'ye "
        "bağlılığını Ölçüm tablosunda çizin.",
        "Set up the 2×2 equations of motion of the diatomic chain and derive the two roots of ω²; find the values at k = 0 and k = π/a by "
        "hand. Show that in the optical branch at k = 0 the amplitudes of the two atoms have the ratio −M₂/M₁. Settings: change M₂ from 25 to "
        "80 u and plot the gap against M₂ in the Measurement table."),
    "kp": (
        "Bloch kuramı ve aktarım matrisiyle cos(ka) = f(E) koşulunu türetin. Zayıf potansiyelde ikinci mertebe pertürbasyonla bölge kenarındaki "
        "aralığın 2|V_G| olduğunu gösterin ve V_G'yi kare engelin Fourier katsayısı olarak hesaplayın. Sistematik hata: düzlem dalga sayısı "
        "azaldıkça (kodda 161) bantlar nasıl değişir? b → 0, V₀b sabit limitinde Dirac tarağına geçin.",
        "Derive the condition cos(ka) = f(E) with Bloch's theorem and transfer matrices. Show with perturbation theory that for a weak "
        "potential the gap at the zone edge is 2|V_G|, and work out V_G as the Fourier coefficient of the square barrier. Systematic error: "
        "how do the bands change with fewer plane waves (161 in the code)? Take the limit b → 0 with V₀b fixed: the Dirac comb."),
    "graphene": (
        "Bal peteği örgüsünde A ve B alt örgüleriyle 2×2 Hamilton matrisini kurup E = ±t|f(k)| bağıntısını türetin; K çevresinde açarak "
        "E = ±(3ta/2)|q| bulun. Durum yoğunluğunun sıfır yakınında |E| ile doğrusal olduğunu ve katsayısını türetip bilgi kutusundaki oranla "
        "karşılaştırın. Sistematik hata: ızgara durum yoğunluğunu |E| → 0'da nasıl bozar?",
        "Set up the 2×2 Hamiltonian of the honeycomb lattice with sublattices A and B and derive E = ±t|f(k)|; expand around K to find "
        "E = ±(3ta/2)|q|. Derive that the density of states is linear in |E| near zero, with its coefficient, and compare with the ratio in "
        "the info box. Systematic error: how does the grid spoil the density of states as |E| → 0?"),
}

RESEARCH = {
    "mono": (
        "Araştırma modunda M'yi tarayıp en yüksek frekansın M^(−1/2) ile değiştiğini gösterin. Bir elementin ölçülmüş fonon dağınımına "
        "(ör. bakır için E.C. Svensson, B.N. Brockhouse, J.M. Rowe, Phys. Rev. 155, 619 (1967)) [100] yönünde zincir modelini uyarlayıp K'yı "
        "çıkarın ve uyarlamanın neden bölge kenarında bozulduğunu tartışın.",
        "In research mode sweep M and show that the highest frequency goes as M^(−1/2). Fit the chain model to a measured phonon dispersion "
        "of an element along [100] (for example copper: E.C. Svensson, B.N. Brockhouse, J.M. Rowe, Phys. Rev. 155, 619 (1967)), get K, and "
        "discuss why the fit fails near the zone edge."),
    "diatomic": (
        "NaCl'nin ölçülmüş fonon dağınımıyla (ör. G. Raunio, L. Almqvist, R. Stedman, Phys. Rev. 178, 1496 (1969)) karşılaştırarak K'yı "
        "uyarlayın; optik dalın LO ve TO olarak ayrılmasını bu modelin neden veremediğini tartışın ve Lyddane–Sachs–Teller bağıntısıyla "
        "ilişkilendirin.",
        "Fit K by comparing with the measured phonon dispersion of NaCl (for example G. Raunio, L. Almqvist, R. Stedman, Phys. Rev. 178, "
        "1496 (1969)); discuss why this model cannot give the splitting of the optical branch into LO and TO, and relate it to the "
        "Lyddane–Sachs–Teller relation."),
    "kp": (
        "Araştırma modunda V₀'ı tarayıp ilk aralığın V₀'a bağlılığını çıkarın; zayıf potansiyelde doğrusal (2|V_G|), güçlü potansiyelde "
        "sıkı bağ sınırına geçişi gösterin. Bir yarı iletken üstörgüsü ölçümüyle (ör. L. Esaki, R. Tsu, IBM J. Res. Dev. 14, 61 (1970)) "
        "minibant genişliklerini karşılaştırın.",
        "In research mode sweep V₀ and get how the first gap depends on it; show the linear law (2|V_G|) for a weak potential and the "
        "approach to the tight-binding limit for a strong one. Compare the miniband widths with a semiconductor superlattice measurement "
        "(for example L. Esaki, R. Tsu, IBM J. Res. Dev. 14, 61 (1970))."),
    "graphene": (
        "Araştırma modunda t'yi tarayıp v_F'nin t ile doğrusal olduğunu gösterin. Ölçülen Fermi hızını (ör. K.S. Novoselov et al., Nature "
        "438, 197 (2005)) kullanarak t'yi çıkarın ve DFT ile verilen değerle (A.H. Castro Neto et al., Rev. Mod. Phys. 81, 109 (2009)) "
        "karşılaştırın; elektron–elektron etkileşmesinin v_F'yi artırmasını tartışın.",
        "In research mode sweep t and show that v_F is linear in t. Get t from the measured Fermi velocity (for example K.S. Novoselov et "
        "al., Nature 438, 197 (2005)) and compare with the value from DFT (A.H. Castro Neto et al., Rev. Mod. Phys. 81, 109 (2009)); "
        "discuss how the electron–electron interaction raises v_F."),
}
