# Kuantum Fiziği Laboratuvarı / Quantum Physics Laboratory

*Türkçe:* Physics Campus başlangıç ekranındaki **Kuantum Fiziği Laboratuvarı** kartı ya da `Quantum_Physics_Lab.bat` (Linux/macOS: `./Quantum_Physics_Lab.sh`). / *English:* the **Quantum Physics Laboratory** card on the Physics Campus start screen, or `Quantum_Physics_Lab.bat` (Linux/macOS: `./Quantum_Physics_Lab.sh`).

Bu sürümde Bağlı durumlar ve Tünelleme sekmeleri ve araştırma modu var. Birimler: x nm, E eV, kütle elektron kütlesi; ħ²/(2mₑ) = 0,0380998 eV·nm² (CODATA 2018, SciPy). / This version has the Bound states and Tunnelling tabs and research mode. Units: x in nm, E in eV, the mass in electron masses; ħ²/(2mₑ) = 0.0380998 eV·nm² (CODATA 2018, SciPy).

## Türkçe

**Bağlı durumlar** (`tests/test_quantum.py`)

| Deney | Ne hesaplanır | Neyle sınandı |
|---|---|---|
| **Sonsuz kuyu, sonlu kare kuyu, harmonik salınıcı, çift kuyu, Morse (H₂), doğrusal duvar** | −(ħ²/2m)ψ″ + Vψ = Eψ üç noktalı sonlu farklarla, iki ızgarada (N ve 2N + 1 nokta), en düşük altı özdeğer `eigh_tridiagonal` ile, Richardson ile birleştirilir; her noktanın potansiyeli hücresinin ortalaması, sonlu kuyunun duvarları ızgara noktalarına denk getirilir. Bağlı düzeyler, dalga fonksiyonları, (ψ₀ + ψ₁)/√2'nin |Ψ(x, t)|²'si ve ⟨x⟩(t) | Kesin: n²π²ħ²/(2mL²); ħω(n + ½); sonlu kuyunun aşkın denklemleri (Brent); Morse ħω(n + ½) − [ħω(n + ½)]²/(4D); Airy sıfırları. Çift kuyu (kapalı çözümü yok) ayrı bir atış yöntemiyle (solve_ivp + Brent). ⟨x⟩(t)'nin kapalı biçimi Crank–Nicolson ile; norm korunur. Düzey sayısı ⌈2z₀/π⌉ ve λ − ½ |

H₂ ön ayarı: D_e = 4,7446 eV, ω_e = 4401,21 cm⁻¹ (Huber ve Herzberg 1979), indirgenmiş kütle 918,58 mₑ; α bunlardan, 19,449 nm⁻¹. Morse'un D₀ = D_e − E₀ değeri 4,4757 eV, ölçülen 4,4781 eV; Morse 17 bağlı düzey verir, ölçülen 15'tir (v = 0…14).

**Tünelleme**

| Deney | Ne hesaplanır | Neyle sınandı |
|---|---|---|
| **Dikdörtgen engel** | Parça parça sabit potansiyelde aktarım matrisi: T(E), R, durağan dalga, T'nin kalınlığa bağlılığı ve kalın engel yaklaşımı | Kapalı formül (E < V₀, E > V₀ ve E = V₀ limiti); R + T = 1; ayrık örgüde ayrı bir ileri yineleme h² ile aynı T'ye yakınsar |
| **Çift engel (rezonans)** | Beş bölgede aktarım matrisi; rezonanslar, ilk rezonansın genişliği Γ yarı yükseklikten, ömür ħ/Γ, Breit–Wigner eğrisi; rezonansta ve E'de |ψ|² | Simetrik çift engelde rezonansta T = 1; ayrık örgü ile; ilk rezonans kalın duvarlı kuyunun düzeyinin altında; Breit–Wigner tepeye yakın |
| **Dalga paketi** | Gauss paketi Crank–Nicolson ile (birim dönüşümlü, Δt²), ızgara adımı min(0,1/k₀, a/10, σ/10), potansiyel hücre ortalamasıyla; soldaki ve sağdaki olasılık, paketin enerji dağılımı | Norm 10⁻⁹'dan iyi korunur; geçen pay ∫T(E)|φ(E)|² ile; ızgara inceldikçe yakınsar; Δt'ye bağlı değil; V₀ = 0'da paketin hepsi geçer; aynı ızgarada expm_multiply ile kesin zaman evrimi |

**Araştırma modu:** her bağlı durum deneyi (E₀, E₁, E₁ − E₀; ln E₀'ın taranan parametreye göre eğimi kesin üsle), dikdörtgen engel (T, R; a taramasında ln T'nin eğimi −2κ ile), çift engel (E_r, Γ, rezonansta T) ve dalga paketi (geçen pay, ∫T|φ|², norm).

**Ne gerçek, ne yalınlaştırılmış:** bir boyut, tek parçacık, zamandan bağımsız potansiyel; spin ve göreli etkiler yok. Yarı iletken yapılarda etkin kütle engelde başkadır, sınırlar keskin değildir. Molekül dönmez.

## English

**Bound states** (`tests/test_quantum.py`)

| Experiment | What is calculated | Checked against |
|---|---|---|
| **Infinite well, finite square well, harmonic oscillator, double well, Morse (H₂), linear wall** | −(ħ²/2m)ψ″ + Vψ = Eψ by three-point finite differences on two grids (N and 2N + 1 points), the lowest six eigenvalues by `eigh_tridiagonal`, combined by Richardson extrapolation; the potential of each point is its cell average, the walls of the finite well fall on grid points. Bound levels, wave functions, |Ψ(x, t)|² of (ψ₀ + ψ₁)/√2 and ⟨x⟩(t) | Exact: n²π²ħ²/(2mL²); ħω(n + ½); the transcendental equations of the finite well (Brent); Morse ħω(n + ½) − [ħω(n + ½)]²/(4D); zeros of Airy. The double well (no closed solution) by a separate shooting method (solve_ivp + Brent). The closed form of ⟨x⟩(t) by Crank–Nicolson; the norm is kept. The number of levels ⌈2z₀/π⌉ and λ − ½ |

H₂ preset: D_e = 4.7446 eV, ω_e = 4401.21 cm⁻¹ (Huber and Herzberg 1979), reduced mass 918.58 mₑ; α from these, 19.449 nm⁻¹. Morse's D₀ = D_e − E₀ is 4.4757 eV, the measured value 4.4781 eV; Morse gives 17 bound levels, the molecule has 15 (v = 0…14).

**Tunnelling**

| Experiment | What is calculated | Checked against |
|---|---|---|
| **Rectangular barrier** | Transfer matrices for a piecewise constant potential: T(E), R, the stationary wave, T against the thickness and the thick-barrier approximation | The closed formula (E < V₀, E > V₀ and the limit E = V₀); R + T = 1; a separate forward recursion on a discrete lattice converges to the same T as h² |
| **Double barrier (resonance)** | Transfer matrices over five regions; the resonances, the width Γ of the first at half height, the lifetime ħ/Γ, the Breit–Wigner curve; |ψ|² at the resonance and at E | T = 1 at a resonance of a symmetric double barrier; the discrete lattice; the first resonance below the level of the well with thick walls; Breit–Wigner near the peak |
| **Wave packet** | A Gaussian packet by Crank–Nicolson (unitary, Δt²), grid step min(0.1/k₀, a/10, σ/10), the potential as cell averages; the probability left and right, the energy distribution of the packet | The norm kept to better than 10⁻⁹; the transmitted part against ∫T(E)|φ(E)|²; converges as the grid gets finer; independent of Δt; with V₀ = 0 all of it passes; exact time evolution on the same grid by expm_multiply |

**Research mode:** every bound-state experiment (E₀, E₁, E₁ − E₀; the slope of ln E₀ against the swept parameter next to the exact power), the rectangular barrier (T, R; in a sweep of a, the slope of ln T against −2κ), the double barrier (E_r, Γ, T at the resonance) and the wave packet (transmitted part, ∫T|φ|², norm).

**What is real and what is simplified:** one dimension, one particle, a potential that does not change in time; no spin, no relativity. In semiconductor structures the effective mass differs in the barrier and the interfaces are not sharp. The molecule does not rotate.

## Kaynaklar / Sources

- D.J. Griffiths, D.F. Schroeter, *Introduction to Quantum Mechanics*, 3rd ed. (2018), ch. 2.
- P.M. Morse, *Phys. Rev.* 34, 57 (1929); K.P. Huber, G. Herzberg, *Constants of Diatomic Molecules* (1979).
- M. Abramowitz, I.A. Stegun, *Handbook of Mathematical Functions* (1964), §10.4.
- E. Merzbacher, *Quantum Mechanics*, 3rd ed. (1998), ch. 6.
- R. Tsu, L. Esaki, *Appl. Phys. Lett.* 22, 562 (1973); G. Breit, E. Wigner, *Phys. Rev.* 49, 519 (1936).
- J. Crank, P. Nicolson, *Proc. Camb. Phil. Soc.* 43, 50 (1947); A. Goldberg, H.M. Schey, J.L. Schwartz, *Am. J. Phys.* 35, 177 (1967).
- L.F. Richardson, *Phil. Trans. R. Soc. A* 226, 299 (1927).
- I. Vurgaftman, J.R. Meyer, L.R. Ram-Mohan, *J. Appl. Phys.* 89, 5815 (2001): GaAs m* = 0.067 mₑ.
