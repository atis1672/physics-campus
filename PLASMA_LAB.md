# Plazma Fiziği Laboratuvarı / Plasma Physics Laboratory

*Türkçe:* Physics Campus başlangıç ekranındaki **Plazma Fiziği Laboratuvarı** kartı ya da `Plasma_Physics_Lab.bat` (Linux/macOS: `./Plasma_Physics_Lab.sh`). / *English:* the **Plasma Physics Laboratory** card on the Physics Campus start screen, or `Plasma_Physics_Lab.bat` (Linux/macOS: `./Plasma_Physics_Lab.sh`).

Bu sürümde Yörüngeler ve Dalgalar ve perdeleme sekmeleri ve araştırma modu var. Birimler SI; enerji ve sıcaklık eV, alan T; PIC kodunda ω_p, v₀ ve v₀/ω_p birimleri (CODATA 2018, SciPy). / This version has the Particle orbits and Waves and shielding tabs and research mode. SI units; energy and temperature in eV, field in T; in the PIC code units of ω_p, v₀ and v₀/ω_p (CODATA 2018, SciPy).

## Türkçe

**Yörüngeler** (`tests/test_plasma.py`): göreli Boris itici

| Deney | Ne hesaplanır | Neyle sınandı |
|---|---|---|
| **Düzgün alanda dönme** | Sarmal yörünge; adım küçüldükçe hata | Kesin sarmal; f_c = \|q\|B/(2πγm), r_L = γmv⊥/(\|q\|B); hata N⁻² ile düşer; Boris'in dönme açısı 2 atan(ωΔt/2); SciPy solve_ivp (DOP853) ile bağımsız tümlev |
| **E×B sürüklenmesi** | Kılavuz merkezin hızı (bir tur üzerinden ortalama) | E/B; göreli olmayan kesin trokoid; v_d'nin E'ye doğrusal bağlılığı |
| **∇B sürüklenmesi** | B = B₀(1 + y/L) içinde kılavuz merkezin hızı | Birinci mertebe kuram γmv⊥²/(2qB₀L); r_L/L → 0'da oran → 1 |
| **Manyetik ayna** | B_z = B₀(1 + z²/L²) şişesinde yörünge, μ, zıplama, kaçış | Kılavuz merkez kuramı: zıplama süresi 2πL/v⊥₀, dönüş noktası L cot α; kayıp konisi sin²α = 1/R_m; μ'nün adyabatik değişmezliği |

**Dalgalar ve perdeleme**

| Deney | Ne hesaplanır | Neyle sınandı |
|---|---|---|
| **Debye perdelemesi** | ψ'' = sinh ψ, plakada sıklaşan ızgarada sonlu farklar ve Newton; yoğunluklar; perdeleyen yük | Kesin Gouy–Chapman çözümü; Grahame bağıntısı 2 sinh(ψ₀/2); küçük ψ₀'da Debye–Hückel; ikinci mertebe yakınsama |
| **Soğuk plazmada dalgalar** | Dielektrik tensörün genelleştirilmiş özdeğer problemiyle iki dalganın n²'si; dağınım, kesilmeler ve rezonanslar | Appleton–Hartree formülü; Booker denklemi; θ = 0'da R ve L, θ = 90°'de O ve X dalgaları; ω_L, ω_R, ω_UH |
| **İki akım kararsızlığı (PIC)** | Bir boyutlu elektrostatik PIC (bulut-hücre, FFT ile Poisson, sıçramalı adım, sessiz başlangıç); birinci kipin büyümesi, enerjiler | Doğrusal kuram γ = √{[√(8κ² + 1) − 2κ² − 1]/2}, en büyük 1/(2√2) ω_p; dördüncü derece denklemin kökleri; toplam enerjinin korunumu |

**Araştırma modu:** yedi deneyin hepsi (adım/tur ile hata eğimi −2, v_d'nin E/B'ye eğimi, ∇B oranı, zıplama süresi ve dönüş noktası, λ_D ∝ n₀^(−1/2), n²'ler, PIC büyüme hızları).

**Ne gerçek, ne yalınlaştırılmış:** yörüngeler verilmiş alanlarda (parçacık alanı değiştirmez, ışıma yok); şişe paraksiyel; Debye perdelemesinde iki tür aynı sıcaklıkta Boltzmann dağılımında, kılıf yok; soğuk plazmada yalnız elektronlar; PIC bir boyutlu, iyonlar hareketsiz.

**Gösterim:** yörüngeler fareyle döndürülen 3B sahnedir: bütün yol soluk, o ana kadarki yol parlak (zaman sırasıyla), parçacık ucunda; B, E ve ∇B okları; şişede alan çizgileri ve bobinler. Şişede yarıçap, uzun sarmalda B boyu ölçeklenir; alt yazı bunu söyler.

## English

**Particle orbits** (`tests/test_plasma.py`): relativistic Boris push

| Experiment | What is calculated | Checked against |
|---|---|---|
| **Gyration in a uniform field** | The helix; the error as the step shrinks | The exact helix; f_c = \|q\|B/(2πγm), r_L = γmv⊥/(\|q\|B); the error falls as N⁻²; Boris turns by 2 atan(ωΔt/2); an independent integration with SciPy's solve_ivp (DOP853) |
| **E×B drift** | The speed of the guiding centre (averaged over a turn) | E/B; the non-relativistic exact trochoid; v_d linear in E |
| **Grad-B drift** | The speed of the guiding centre in B = B₀(1 + y/L) | First-order theory γmv⊥²/(2qB₀L); the ratio → 1 as r_L/L → 0 |
| **Magnetic mirror** | Path, μ, bounce and escape in the bottle B_z = B₀(1 + z²/L²) | Guiding-centre theory: bounce period 2πL/v⊥₀, turning point L cot α; loss cone sin²α = 1/R_m; μ as an adiabatic invariant |

**Waves and shielding**

| Experiment | What is calculated | Checked against |
|---|---|---|
| **Debye shielding** | ψ'' = sinh ψ by finite differences on a grid dense at the plate, and Newton; densities; the shielding charge | The exact Gouy–Chapman solution; the Grahame equation 2 sinh(ψ₀/2); Debye–Hückel for small ψ₀; second-order convergence |
| **Waves in a cold plasma** | n² of the two waves from the generalised eigenproblem of the dielectric tensor; dispersion, cutoffs and resonances | The Appleton–Hartree formula; the Booker equation; R and L waves at θ = 0, O and X at θ = 90°; ω_L, ω_R, ω_UH |
| **Two-stream instability (PIC)** | One-dimensional electrostatic PIC (cloud in cell, Poisson by FFT, leapfrog, quiet start); growth of the first mode, energies | Linear theory γ = √{[√(8κ² + 1) − 2κ² − 1]/2}, largest 1/(2√2) ω_p; roots of the quartic; conservation of the total energy |

**Research mode:** all seven experiments (the error slope −2 against steps per turn, the slope of v_d against E, the grad-B ratio, the bounce period and turning point, λ_D ∝ n₀^(−1/2), the n², the PIC growth rates).

**What is real and what is simplified:** the orbits are in given fields (the particle does not change them and does not radiate); the bottle is paraxial; Debye shielding has both species in Boltzmann equilibrium at one temperature and no sheath; the cold plasma has electrons only; the PIC code is one-dimensional with ions at rest.

**Pictures:** the orbits are a 3D scene turned with the mouse: the whole path faint, the path so far bright (in the order of time), the particle at its head; arrows for B, E and grad B; in the bottle the field lines and coils. In the bottle the radius, on a long helix the length along B, is rescaled; the caption says so.

## Kaynaklar / Sources

- F.F. Chen, *Introduction to Plasma Physics and Controlled Fusion*, 3rd ed. (2016), ch. 1, 2, 4, 6.
- J.P. Boris, Proc. 4th Conf. Numerical Simulation of Plasmas (1970); H. Qin et al., *Phys. Plasmas* 20, 084503 (2013).
- C.K. Birdsall, A.B. Langdon, *Plasma Physics via Computer Simulation* (1991), ch. 2–5.
- T.H. Stix, *Waves in Plasmas* (1992), ch. 1–2.
- G. Gouy, *J. Phys. Theor. Appl.* 9, 457 (1910); D.L. Chapman, *Phil. Mag.* 25, 475 (1913); D.C. Grahame, *Chem. Rev.* 41, 441 (1947).
