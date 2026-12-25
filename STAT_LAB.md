# İstatistiksel Fizik ve Termodinamik Laboratuvarı / Statistical Physics and Thermodynamics Laboratory

*Türkçe:* Physics Campus başlangıç ekranındaki **İstatistiksel Fizik ve Termodinamik Laboratuvarı** kartı ya da `Statistical_Physics_Lab.bat` (Linux/macOS: `./Statistical_Physics_Lab.sh`). / *English:* the **Statistical Physics and Thermodynamics Laboratory** card on the Physics Campus start screen, or `Statistical_Physics_Lab.bat` (Linux/macOS: `./Statistical_Physics_Lab.sh`).

Bu ilk sürümde Ising sekmesi var; rastgele yürüyüş ve difüzyon, kuantum dağılımları, ısı sığası ve ideal gaz sonraki yamalarla gelir. Araştırma modu (kendi girdi dosyası, parametre taraması, makaleye hazır çıktı) bütün sekmeler için ortak olarak bir sonraki yamada eklenir. / This first version has the Ising tab; random walk and diffusion, quantum distributions, heat capacity and the ideal gas come with the next patches. The research mode (own input file, parameter sweep, output ready for a paper) is added for all tabs in the next patch.

## Türkçe

| Deney | Ne hesaplanır | Neyle sınandı (`tests/test_stat_lab.py`) |
|---|---|---|
| **Tek sıcaklıkta örgü** | Kenarları dolanan L×L kare örgüde Metropolis (çift L'de dama tahtası, tek L'de komşusuz sınıflar) ya da Wolff kümesi Monte Carlo; ⟨e⟩, ⟨\|m\|⟩, c, χ, Binder kümülantı U₄ bütün seriden, hataları 20 blokla jackknife ve özilinti süresinden; özilinti süresi τ ve seri kısaysa uyarı; dış alan H (Metropolis) | Onsager'in enerjisi ve Yang'ın mıknatıslanması (T_c'den uzakta, 32×32); tek L (5×5, 7×7) satır aktarım matrisiyle; T_c yakınında (L = 16, T = 2,3) kısa Metropolis koşuları uzun Wolff referansıyla 4σ içinde; aynı tohum aynı seri |
| **Sıcaklık taraması** | Sıcaktan soğuğa, her sıcaklık bir öncekinin son örgüsünden başlayarak; ⟨\|m\|⟩, ⟨e⟩, c eğrileri sonsuz örgünün kesin eğrileriyle yan yana; c ve χ tepelerinin yeri | Kesin eğriler: Onsager (1944), Yang (1952) |
| **4×4 örgü: tam sayım** | 65 536 durumun hepsinden kesin ⟨e⟩, ⟨\|m\|⟩, c, χ; aynı örgüde Monte Carlo ve farkı σ biriminde | 2×2 örgü elle sayıldı; Metropolis ve Wolff sayımla 4σ içinde |
| **1B zincir: aktarım matrisi** | Sonsuz zincirde m(H), e, c, χ, ilinti uzunluğu ξ; resim aynı olasılıklarla çekilmiş zincirler | 10 spinlik kapalı zincirin bütün durumları (Z = λ₊¹⁰ + λ₋¹⁰); e = −tanh(1/T), c = (1/T)²/cosh²(1/T), χ = e^(2/T)/T; komşu spinlerin ilintisi tanh(1/T) |

Onsager'in enerji formülü ayrıca onun çift katlı serbest enerji integralinin türeviyle, ısı sığası enerjinin türeviyle sınanır; T_c = 2/ln(1+√2) ve T_c'de e = −√2.

**Bilmeniz gerekenler**
- Birimler: sıcaklık J/k_B, alan J; J = 1, k_B = 1. Sayılar boyutsuzdur.
- Model en yakın komşuları ve ±1 spinleri alır; gerçek mıknatısta spin her yöne dönebilir (Heisenberg), dipol etkileşmesi ve kusurlar vardır.
- Kesin sonuçlar sonsuz örgü ve H = 0 içindir; alanda kesin çözüm yoktur. T_c yakınında sonlu örgü sonsuz örgüden ayrılır.
- c, χ ve U₄ bütün seriden hesaplanır, hataları 20 blokla jackknife'tan; ⟨e⟩ ve ⟨|m|⟩'nin hatası en az √(2τ·var/n). Seri 50τ'dan kısaysa c, χ ve U₄ güvenilmez, bloklar 5τ'dan kısaysa hataları küçük görünebilir; program ikisini de yazar. T_c yakınında Metropolis yavaşlar (L = 48'de τ ≈ 30–45 tarama): orada Wolff kümesini seçin ya da tarama sayısını artırın.
- Wolff kümesi burada saf Python'dur: L ≤ 96 ve yalnız H = 0. Hesap çok uzun sürecekse (L² × tarama × sıcaklık sayısı > 1,2·10⁸) başlamadan reddedilir.

## English

| Experiment | What is calculated | Checked against (`tests/test_stat_lab.py`) |
|---|---|---|
| **Lattice at one temperature** | Metropolis (checkerboard for even L, classes without neighbours for odd L) or Wolff cluster Monte Carlo on a periodic L×L square lattice; ⟨e⟩, ⟨\|m\|⟩, c, χ, Binder cumulant U₄ from the whole series, errors from a jackknife over 20 blocks and the autocorrelation time; the autocorrelation time τ and a warning when the series is short; an outer field H (Metropolis) | Onsager's energy and Yang's magnetisation (away from T_c, 32×32); odd L (5×5, 7×7) against the row transfer matrix; near T_c (L = 16, T = 2.3) short Metropolis runs within 4σ of a long Wolff reference; the same seed gives the same series |
| **Temperature scan** | From hot to cold, each temperature starting from the last lattice of the one before; ⟨\|m\|⟩, ⟨e⟩, c next to the exact curves of the infinite lattice; where c and χ peak | Exact curves: Onsager (1944), Yang (1952) |
| **4×4 lattice: every state** | Exact ⟨e⟩, ⟨\|m\|⟩, c, χ from all 65 536 states; Monte Carlo on the same lattice and the difference in σ | 2×2 lattice counted by hand; Metropolis and Wolff within 4σ of the count |
| **1D chain: transfer matrix** | m(H), e, c, χ and the correlation length ξ of the infinite chain; the picture shows chains drawn with the same probabilities | Every state of a closed chain of 10 spins (Z = λ₊¹⁰ + λ₋¹⁰); e = −tanh(1/T), c = (1/T)²/cosh²(1/T), χ = e^(2/T)/T; neighbour correlation tanh(1/T) |

Onsager's energy formula is also checked against the derivative of his double-integral free energy, the heat capacity against the derivative of the energy; T_c = 2/ln(1+√2) and e = −√2 at T_c.

**Good to know**
- Units: temperature in J/k_B, field in J; J = 1, k_B = 1. The numbers are dimensionless.
- The model has nearest neighbours and ±1 spins; in a real magnet a spin can point anywhere (Heisenberg), and there are dipole interactions and defects.
- The exact results are for the infinite lattice at H = 0; there is no exact solution in a field. Near T_c a finite lattice differs from the infinite one.
- c, χ and U₄ are computed from the whole series, their errors from a jackknife over 20 blocks; the error of ⟨e⟩ and ⟨|m|⟩ is at least √(2τ·var/n). When the series is shorter than 50τ, c, χ and U₄ cannot be trusted, and when the blocks are shorter than 5τ their errors may look too small; the program says both. Near T_c Metropolis slows down (τ ≈ 30–45 sweeps at L = 48): choose the Wolff cluster method there, or use more sweeps.
- The Wolff cluster algorithm is pure Python here: L ≤ 96 and H = 0 only. A run that would take too long (L² × sweeps × temperatures > 1.2·10⁸) is refused before it starts.

## Kaynaklar / Sources

- L. Onsager, *Phys. Rev.* 65, 117 (1944); C.N. Yang, *Phys. Rev.* 85, 808 (1952); R.J. Baxter, *Exactly Solved Models in Statistical Mechanics* (Academic Press, 1982), ch. 7.
- N. Metropolis, A.W. Rosenbluth, M.N. Rosenbluth, A.H. Teller, E. Teller, *J. Chem. Phys.* 21, 1087 (1953); U. Wolff, *Phys. Rev. Lett.* 62, 361 (1989).
- H.A. Kramers, G.H. Wannier, *Phys. Rev.* 60, 252 (1941); E. Ising, *Z. Phys.* 31, 253 (1925).
- A.D. Sokal, *Monte Carlo methods in statistical mechanics: foundations and new algorithms*, Cargèse lectures (1996): integrated autocorrelation time.
- K. Binder, *Z. Phys. B* 43, 119 (1981); G. Kamieniarz, H.W.J. Blöte, *J. Phys. A* 26, 201 (1993); A.E. Ferdinand, M.E. Fisher, *Phys. Rev.* 185, 832 (1969) (in the guided experiments' research level).
