"""Levels 2 and 3 of the guided experiments of the Optics Lab (lab_common.guided): going deeper (master's: derivation,
systematic errors, settings of the student's own) and research (doctorate: own or published data, compared with a published
value and its source). Level 1 is the question of each experiment in guided.py. Turkish and English."""
from __future__ import annotations

DEEPER = {
    "cavity": (
        "Bir gidiş-dönüşün ABCD matrisini yazıp kararlılık koşulu 0 ≤ g₁g₂ ≤ 1'i türetin. Bel boyutunu w₀² = (λL/π)·√(g₁g₂(1 − g₁g₂))/|g₁ + g₂ − "
        "2g₁g₂| ile hesaplayıp programın değeriyle karşılaştırın. Sistematik hata: ayna eğrilik yarıçaplarının %1'lik üretim toleransı kararlılık "
        "sınırlarını kaç mm kaydırır?",
        "Write the ABCD matrix of one round trip and derive the stability condition 0 ≤ g₁g₂ ≤ 1. Work out the waist from w₀² = (λL/π)·√(g₁g₂(1 − "
        "g₁g₂))/|g₁ + g₂ − 2g₁g₂| and compare with the program's value. Systematic error: by how many mm does a manufacturing tolerance of 1 % in the "
        "radii of curvature of the mirrors move the stability limits?"),
    "pockels": (
        "Boyuna Pockels hücresinde gecikmeyi indis elipsoidinden türetin: Γ = 2π·n_o³·r₆₃·V/λ, dolayısıyla V_π = λ/(2n_o³r₆₃). Çapraz analizörde "
        "geçirgenliğin sin²(Γ/2) olduğunu gösterin; 0 ile V_π arasında beş gerilimde geçen ışığı Ölçüm tablosuna yazıp x = sin²(πV/2V_π)'ye karşı "
        "orijinden geçen bir doğru uyarlayın. Sistematik hata: r₆₃'ün sıcaklıkla değişimi ve indisin dalga boyuna bağlılığı V_π'yi nasıl etkiler?",
        "Derive the retardance of a longitudinal Pockels cell from the index ellipsoid: Γ = 2π·n_o³·r₆₃·V/λ, hence V_π = λ/(2n_o³r₆₃). Show that the "
        "transmission through a crossed analyser is sin²(Γ/2); write the transmitted light at five voltages between 0 and V_π into the Measurement "
        "table and fit a line through the origin against x = sin²(πV/2V_π). Systematic error: how do the temperature dependence of r₆₃ and the "
        "wavelength dependence of the index affect V_π?"),
    "airy": (
        "Dairesel açıklığın Fraunhofer kırınımını türetip yoğunluğun [2J₁(x)/x]² olduğunu ve ilk sıfırın x = 3,8317'de, yani sin θ = 1,22·λ/D'de "
        "olduğunu gösterin. Beş çapta karanlık halkanın yarıçapını okuyup Ölçüm tablosunda 1/D'ye karşı orijinden geçen bir doğru uyarlayın; eğimi 1,22·λ·z ile "
        "karşılaştırın. Sistematik hata: ekranı “belli uzaklıkta” seçip z'yi 0,2 ile 5 m arasında değiştirin; Fresnel sayısı N_F = a²/(λz) (a "
        "yarıçap) 1'in altına indikçe desenin mercek odağındaki Airy desenine yaklaştığını gösterin. 1 mm çapta 1 m'de N_F ≈ 0,4: merceksiz uzak "
        "alan için ne kadar uzağa gitmek gerekir?",
        "Derive the Fraunhofer diffraction of a circular opening, show that the intensity is [2J₁(x)/x]² and that the first zero lies at x = 3.8317, "
        "that is at sin θ = 1.22·λ/D. Read the radius of the dark ring for five diameters and fit a line through the origin against 1/D in the "
        "Measurement table; compare the slope with 1.22·λ·z. Systematic error: set the screen “at a distance” and change z between 0.2 and 5 m; show that the "
        "pattern comes close to the Airy pattern of the lens focus as the Fresnel number N_F = a²/(λz) (a the radius) falls below 1. For 1 mm "
        "diameter at 1 m, N_F ≈ 0.4: how far must you go for the far field without a lens?"),
    "ar": (
        "Tek katmanlı kaplamanın yansımasını karakteristik matris yönteminden türetin: çeyrek dalga kalınlığında R = ((n₀n_s − n₁²)/(n₀n_s + n₁²))². "
        "MgF2 ve BK7'nin 550 nm'deki indisleriyle R'yi elle hesaplayıp programın değeriyle karşılaştırın. Sistematik hata: katman kalınlığının %2 "
        "hatası ve 30°'lik gelme açısı en düşük yansımayı hangi dalga boyuna kaydırır?",
        "Derive the reflectance of a single-layer coating with the characteristic matrix method: at quarter-wave thickness R = ((n₀n_s − n₁²)/(n₀n_s + "
        "n₁²))². Work out R by hand with the indices of MgF2 and BK7 at 550 nm and compare with the program's value. Systematic error: to which "
        "wavelength do a 2 % error in the layer thickness and an angle of incidence of 30° move the lowest reflectance?"),
    "threshold": (
        "Dört düzeyli lazerin hız denklemlerinden eşik pompa gücünün P_th ∝ (−ln(1 − T) + L) ve eğim veriminin ∝ −ln(1 − T)/(−ln(1 − T) + L) "
        "olduğunu türetin (T çıkış aynasının geçirgenliği, L gidiş-dönüş iç kaybı). Çıkış aynasını %1 ile %20 arasında beş değerde değiştirip eşiği "
        "Ölçüm tablosuna yazın; x = −ln(1 − T)'ye karşı bir doğru uyarlayın ve L'yi kesişim/eğim oranından bulup programa girdiğiniz %2 ile karşılaştırın "
        "(Findlay–Clay yöntemi). Sistematik hata: pompa ışığının kristalde soğurulmayan kısmı eşiği nasıl değiştirir?",
        "Derive from the rate equations of a four-level laser that the threshold pump power goes as P_th ∝ (−ln(1 − T) + L) and the slope efficiency "
        "as −ln(1 − T)/(−ln(1 − T) + L) (T the transmission of the output mirror, L the round-trip internal loss). Change the output mirror to five "
        "values between 1 % and 20 %, write the threshold into the Measurement table, fit a line against x = −ln(1 − T), find L from the ratio of "
        "intercept to slope and compare it with the 2 % you entered (Findlay–Clay method). Systematic error: how does pump light that the crystal "
        "does not absorb change the threshold?"),
    "bbo": (
        "Tip I faz eşleme koşulunu n_e(2ω, θ) = n_o(ω)'dan türetip θ'yı Sellmeier denklemleriyle hesaplayın. Δk'nın açıyla değişimini yazarak "
        "dönüşümün sinc²(ΔkL/2) gibi düştüğünü gösterin; eğimi 0–1,5 mrad arasında beş değerde okuyup bu eğriyle karşılaştırın ve kabul açısının "
        "1/L ile ölçeklendiğini 2,5 mm ve 10 mm'lik kristallerle sınayın. Sistematik hata: farklı Sellmeier katsayıları (Kato, IEEE J. Quantum "
        "Electron. 22, 1013, 1986; Eimerl ve ark., J. Appl. Phys. 62, 1968, 1987) açıyı kaç derece değiştirir?",
        "Derive the type I phase-matching condition from n_e(2ω, θ) = n_o(ω) and work out θ with the Sellmeier equations. Write how Δk changes with "
        "the angle and show that the conversion falls as sinc²(ΔkL/2); read the tilt at five values between 0 and 1.5 mrad, compare with this curve "
        "and test with 2.5 mm and 10 mm crystals that the acceptance scales as 1/L. Systematic error: by how many degrees do different Sellmeier "
        "coefficients (Kato, IEEE J. Quantum Electron. 22, 1013, 1986; Eimerl et al., J. Appl. Phys. 62, 1968, 1987) change the angle?"),
    "fiber": (
        "Basamak profilli fiberde V = (2πa/λ)·NA ile tek mod koşulu V < 2,405'i türetin ve kesme dalga boyunu hesaplayın. Toplam dağılımı malzeme "
        "dağılımı (silika, Malitson, J. Opt. Soc. Am. 55, 1205, 1965) ile dalga kılavuzu dağılımının toplamı olarak yazın; çekirdek çapını 7 ile "
        "10 µm arasında değiştirip sıfır dağılım dalga boyunun nasıl kaydığını Ölçüm tablosunda inceleyin. Sistematik hata: Δ'yı dalga boyundan "
        "bağımsız almak sıfırı yaklaşık kaç nm kaydırabilir?",
        "Derive the single-mode condition V < 2.405 for a step-index fibre with V = (2πa/λ)·NA and work out the cut-off wavelength. Write the total "
        "dispersion as the sum of the material dispersion (silica, Malitson, J. Opt. Soc. Am. 55, 1205, 1965) and the waveguide dispersion; change "
        "the core diameter between 7 and 10 µm and study in the Measurement table how the zero-dispersion wavelength moves. Systematic error: by "
        "about how many nm can taking Δ independent of wavelength move the zero?"),
}

RESEARCH = {
    "cavity": (
        "Bir lazerin veri sayfasındaki ayna yarıçaplarını, rezonatör boyunu, çıkış demeti çapını ve ıraksamasını alın; rezonatörü programda kurup "
        "beli ve ıraksamayı (θ = λ/(πw₀)) hesaplayın, veri sayfasıyla karşılaştırıp M² ≈ 1'den sapmayı tartışın. Kaynak: Kogelnik ve Li, Appl. "
        "Opt. 5, 1550 (1966).",
        "Take the mirror radii, resonator length, output beam diameter and divergence from a laser's data sheet; set the resonator up in the program, "
        "work out the waist and the divergence (θ = λ/(πw₀)), compare with the data sheet and discuss the departure from M² ≈ 1. Source: Kogelnik "
        "and Li, Appl. Opt. 5, 1550 (1966)."),
    "pockels": (
        "Yayımlanmış KD*P sabitlerini (n_o ve r₆₃; ör. Handbook of Optics ya da bir üreticinin veri sayfası) kullanarak 532 nm ve 1064 nm için "
        "V_π'yi elle hesaplayın, programla ve veri sayfasının V_π değeriyle karşılaştırın. Döteryumlama oranının r₆₃'ü değiştirdiğini göz önüne "
        "alarak farkın kaynağını tartışın.",
        "With published constants of KD*P (n_o and r₆₃; for example the Handbook of Optics or a manufacturer's data sheet) work out V_π by hand at "
        "532 nm and 1064 nm and compare with the program and with the V_π of the data sheet. Discuss the source of the difference, keeping in mind "
        "that the degree of deuteration changes r₆₃."),
    "airy": (
        "Çapı bilinen bir iğne deliği ve bir lazerle kendi çektiğiniz (ya da yayımlanmış) bir Airy deseninin yoğunluk profilini konum–yoğunluk "
        "olarak Ölçüm tablosuna girin; ilk minimumdan çapı geri hesaplayıp bilinen değerle karşılaştırın. Hubble Uzay Teleskobu'nun (D = 2,4 m) "
        "500 nm'deki Rayleigh sınırını hesaplayıp yayımlanmış yaklaşık 0,05″ ile karşılaştırın.",
        "Enter the intensity profile of an Airy pattern you recorded with a pinhole of known diameter and a laser (or a published one) into the "
        "Measurement table as position and intensity; work the diameter back from the first minimum and compare it with the known value. Work out "
        "the Rayleigh limit of the Hubble Space Telescope (D = 2.4 m) at 500 nm and compare it with the published value of about 0.05″."),
    "ar": (
        "Bir üreticinin yayımlanmış tek katmanlı MgF2 kaplama eğrisini (dalga boyu ve R) Ölçüm tablosuna girin ya da kendi n, k dosyanızı Katalog'a "
        "ekleyin; programın eğrisiyle karşılaştırıp kaplamanın gerçek kalınlığını ve indisini (gözenekler yüzünden daha düşük olabilir) bulun. "
        "Kaynak: H.A. Macleod, Thin-Film Optical Filters, 5. baskı (2018).",
        "Enter a manufacturer's published curve of a single-layer MgF2 coating (wavelength and R) into the Measurement table, or add your own n, k "
        "file to the Catalogue; compare with the program's curve and find the real thickness and index of the coating (pores may lower it). "
        "Source: H.A. Macleod, Thin-Film Optical Filters, 5th edition (2018)."),
    "threshold": (
        "Yayımlanmış bir diyot pompalı Nd:YAG lazerin farklı çıkış aynalarıyla ölçülmüş eşiklerini Ölçüm tablosuna girin; eşiğe −ln(1 − T)'ye karşı "
        "bir doğru uyarlayıp iç kaybı L'yi ± hatasıyla bulun ve makalenin değeriyle karşılaştırın (Findlay ve Clay, Phys. Lett. 20, 277, 1966). "
        "Programın eğim veriminin ölçülenden farkını (mod örtüşmesi, kuantum verimi, ısıl mercek) tartışın.",
        "Enter the thresholds of a published diode-pumped Nd:YAG laser measured with different output mirrors into the Measurement table; fit a line "
        "against −ln(1 − T), find the internal loss L with its error and compare it with the paper's value (Findlay and Clay, Phys. Lett. 20, 277, "
        "1966). Discuss why the program's slope efficiency differs from the measured one (mode overlap, quantum efficiency, thermal lensing)."),
    "bbo": (
        "Yayımlanmış bir BBO ikinci harmonik ölçümünün dönüşüm verimi–şiddet verisini (ya da kendi ölçümünüzü) Ölçüm tablosuna girin; düşük şiddette "
        "kuvvet yasasının üssünün 1'e yakın olduğunu sınayın, d_eff'i çıkarıp yayımlanmış değerle (1064 nm, tip I için yaklaşık 2 pm/V; Nikogosyan, "
        "Nonlinear Optical Crystals, 2005) karşılaştırın.",
        "Enter the conversion efficiency against intensity of a published BBO second-harmonic measurement (or your own) into the Measurement table; "
        "test that at low intensity the exponent of the power law is close to 1, extract d_eff and compare it with the published value (about "
        "2 pm/V for type I at 1064 nm; Nikogosyan, Nonlinear Optical Crystals, 2005)."),
    "fiber": (
        "Corning SMF-28 veri sayfasının dağılım formülünden (D(λ) = (S₀/4)·(λ − λ₀⁴/λ³)) noktalar üretip Ölçüm tablosuna girin, aynı dalga boylarında "
        "programın dağılımıyla karşılaştırın; farkı Ge katkılı çekirdeğin malzeme dağılımıyla (Fleming, Appl. Opt. 23, 4486, 1984) açıklamaya "
        "çalışın.",
        "Generate points from the dispersion formula of the Corning SMF-28 data sheet (D(λ) = (S₀/4)·(λ − λ₀⁴/λ³)), enter them into the Measurement "
        "table and compare with the program's dispersion at the same wavelengths; try to explain the difference with the material dispersion of the "
        "Ge-doped core (Fleming, Appl. Opt. 23, 4486, 1984)."),
}
