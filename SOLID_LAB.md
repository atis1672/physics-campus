# Katıhal Fiziği Laboratuvarı / Solid State Physics Laboratory

*Türkçe:* Physics Campus başlangıç ekranındaki **Katıhal Fiziği Laboratuvarı** kartı ya da `Solid_State_Physics_Lab.bat` (Linux/macOS: `./Solid_State_Physics_Lab.sh`). / *English:* the **Solid State Physics Laboratory** card on the Physics Campus start screen, or `Solid_State_Physics_Lab.bat` (Linux/macOS: `./Solid_State_Physics_Lab.sh`).

Bu sürümde Fononlar ve Elektron bantları sekmeleri ve araştırma modu var. Birimler: yay N/m, kütle u, a nm, frekans THz; elektronlarda x nm, E eV, kütle mₑ (CODATA 2018, SciPy). / This version has the Phonons and Electron bands tabs and research mode. Units: springs in N/m, masses in u, a in nm, frequencies in THz; for electrons x in nm, E in eV, mass in mₑ (CODATA 2018, SciPy).

## Türkçe

**Fononlar** (`tests/test_solid.py`)

| Deney | Ne hesaplanır | Neyle sınandı |
|---|---|---|
| **Tek atomlu zincir** | Her k'de dinamik matrisin özdeğerleri; durum yoğunluğu ince k ızgarasından; ısı sığası bu dağınımın Einstein terimlerinin toplamı; ses hızı, grup hızı | 2√(K/M)\|sin(ka/2)\|; g(ν) = (2/π)/√(ν_max² − ν²); düşük T'de 1B Debye (π²/3)(T/θ_D), yüksek T'de Dulong–Petit; ses hızı a√(K/M) dağınımın eğiminden |
| **İki atomlu zincir** | 2×2 dinamik matris; iki dal, bölge kenarındaki aralık, k = 0'da optik dal | Kapalı formül; √(2K/M₂), √(2K/M₁), √(2K(1/M₁+1/M₂)); kütleler eşitken aralık kapanır ve dağınım tek atomlu zincirinkinin katlanmışıdır |
| **Sonlu zincir: kipler** | Duvarlar arasında n kütlenin üç köşegenli matrisinin özdeğerleri ve özvektörleri | 2√(K/M) sin(jπ/(2(n+1))), biçimler sin(jπl/(n+1)); kipler sonsuz zincirin dağınımı üstünde |

**Elektron bantları**

| Deney | Ne hesaplanır | Neyle sınandı |
|---|---|---|
| **Kronig–Penney zinciri** | Düzlem dalga açılımı (161 dalga); izinli bantlar, aralıklar, k'de Bloch dalgaları | cos(ka) = f(E) koşulunun kökleri (Brent); düzlem dalga sayısı arttıkça yakınsama; zayıf potansiyelde aralık → 2\|V_G\|; V₀ = 0'da serbest elektron |
| **Grafen (sıkı bağ)** | 2×2 Hamilton matrisi Γ–M–K–Γ boyunca; K çevresinde Dirac konisi; durum yoğunluğu 360 000 noktalı ızgaradan | Kapalı biçim; Γ'da ±3t, M'de ±t, K'da 0; v_F = 3ta/(2ħ) eğimden; sıfır yakınında g(E) = A\|E\|/(π(ħv_F)²); toplam durum sayısı 2 |
| **İki atlamalı zincir (SSH)** | Sonsuz zincirde 2×2 matris; açık zincirin üç köşegenli matrisi; E = 0'a en yakın durum | ±√(t₁² + t₂² + 2t₁t₂cos ka); aralık 2\|t₁ − t₂\|; t₁ < t₂'de iki uç durumu, enerjileri (t₁/t₂)^N ile küçülür; t₁ > t₂'de uç durumu yok |

**Araştırma modu:** altı deneyin hepsi (ν_max ve ses hızı, iki atomlu zincirin aralığı, sonlu zincirin kipleri, Kronig–Penney aralıkları ve 2\|V_G\| oranı, grafende v_F ve bant genişliği, SSH'de uç durumunun enerjisi ve (t₁/t₂)^N eğimi).

**Ne gerçek, ne yalınlaştırılmış:** zincirler bir boyutlu, yalnız en yakın komşu yaylı; gerçek katıda üç boyut, enine dallar, uzak komşular vardır. Elektronlar etkileşmez; grafende yalnız en yakın komşu atlaması.

**Gösterim:** Kronig–Penney'de k'deki Bloch durumunun |ψ|²'si durgun çizilir (Bloch durumu durağandır, zamanla yalnız evresi döner); ince çizgi Re ψ e^(−iEt/ħ), bir tur h/E₁. Grafende iki bant E±(k) fareyle döndürülen 3B yüzeydir; bantlar Brillouin bölgesinin altı köşesinde (K) değer. SSH'de 1. atoma konan elektronun yayılışı özdurumların toplamıyla kesin hesaplanır; t₁ < t₂'de elektronun bir kısmı kenarda kalır (t₁/t₂ = ½'de ilk dört atomda ortalama 3/4 · 15/16 = 0,703; test), t₁ > t₂'de zincire dağılır.

## English

**Phonons** (`tests/test_solid.py`)

| Experiment | What is calculated | Checked against |
|---|---|---|
| **Monatomic chain** | Eigenvalues of the dynamical matrix at each k; the density of states from a fine k grid; the heat capacity as the sum of Einstein terms of this dispersion; the speed of sound, the group velocity | 2√(K/M)\|sin(ka/2)\|; g(ν) = (2/π)/√(ν_max² − ν²); 1D Debye (π²/3)(T/θ_D) at low T, Dulong–Petit at high T; the speed of sound a√(K/M) from the slope of the dispersion |
| **Diatomic chain** | The 2×2 dynamical matrix; both branches, the gap at the zone edge, the optical branch at k = 0 | The closed formula; √(2K/M₂), √(2K/M₁), √(2K(1/M₁+1/M₂)); with equal masses the gap closes and the dispersion is that of the monatomic chain folded |
| **Finite chain: modes** | Eigenvalues and eigenvectors of the tridiagonal matrix of n masses between walls | 2√(K/M) sin(jπ/(2(n+1))), shapes sin(jπl/(n+1)); the modes lie on the dispersion of the infinite chain |

**Electron bands**

| Experiment | What is calculated | Checked against |
|---|---|---|
| **Kronig–Penney chain** | Plane-wave expansion (161 waves); allowed bands, gaps, the Bloch waves at k | Roots of cos(ka) = f(E) (Brent); convergence with the number of plane waves; for a weak potential the gap → 2\|V_G\|; the free electron at V₀ = 0 |
| **Graphene (tight binding)** | The 2×2 Hamiltonian along Γ–M–K–Γ; the Dirac cone around K; the density of states from a grid of 360 000 points | The closed form; ±3t at Γ, ±t at M, 0 at K; v_F = 3ta/(2ħ) from the slope; g(E) = A\|E\|/(π(ħv_F)²) near zero; 2 states in all |
| **Chain with two hoppings (SSH)** | The 2×2 matrix of the infinite chain; the tridiagonal matrix of the open chain; the state nearest E = 0 | ±√(t₁² + t₂² + 2t₁t₂cos ka); gap 2\|t₁ − t₂\|; for t₁ < t₂ two end states whose energy falls as (t₁/t₂)^N; for t₁ > t₂ no end state |

**Research mode:** all six experiments (ν_max and the speed of sound, the gap of the diatomic chain, the modes of the finite chain, the Kronig–Penney gaps and their ratio to 2\|V_G\|, v_F and the bandwidth of graphene, the end-state energy of the SSH chain and its (t₁/t₂)^N slope).

**What is real and what is simplified:** the chains are one-dimensional with nearest-neighbour springs only; a real solid has three dimensions, transverse branches and further neighbours. The electrons do not interact; graphene has nearest-neighbour hopping only.

**Pictures:** in Kronig–Penney the |ψ|² of the Bloch state at k is drawn steady (a Bloch state is stationary; in time only its phase turns); the thin line is Re ψ e^(−iEt/ħ), one loop being h/E₁. In graphene both bands E±(k) are a 3D surface turned with the mouse; the bands touch at the six corners (K) of the Brillouin zone. In SSH an electron put on atom 1 spreads in time, computed exactly as a sum over eigenstates; for t₁ < t₂ part of it stays at the edge (for t₁/t₂ = ½ on average 3/4 · 15/16 = 0.703 on the first four atoms; tested), for t₁ > t₂ it spreads into the chain.

## Kaynaklar / Sources

- N.W. Ashcroft, N.D. Mermin, *Solid State Physics* (1976), ch. 8, 9, 22.
- C. Kittel, *Introduction to Solid State Physics*, 8th ed. (2005), ch. 4, 5, 7.
- R. de L. Kronig, W.G. Penney, *Proc. R. Soc. A* 130, 499 (1931).
- P.R. Wallace, *Phys. Rev.* 71, 622 (1947); A.H. Castro Neto, F. Guinea, N.M.R. Peres, K.S. Novoselov, A.K. Geim, *Rev. Mod. Phys.* 81, 109 (2009).
- W.P. Su, J.R. Schrieffer, A.J. Heeger, *Phys. Rev. Lett.* 42, 1698 (1979).
