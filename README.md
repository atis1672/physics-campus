<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/logo/physics-campus-wordmark-dark.svg">
    <img src="docs/logo/physics-campus-wordmark-light.svg" alt="Physics Campus" height="96">
  </picture>
</p>

# Physics Campus

[![DOI](https://zenodo.org/badge/github/1509467294.svg)](https://doi.org/10.5281/zenodo.25613115)

*Türkçe aşağıda, English below.*

| | |
|:---:|:---:|
| <img src="docs/images/nuclide-chart.png" alt="Nuclide chart in 3D"> | <img src="docs/images/graphene.png" alt="Bands of graphene with the Dirac cones"> |
| Nüklit haritası, kararlılık vadisi / Nuclide chart, valley of stability | Grafen bantları ve Dirac konileri / Bands of graphene with the Dirac cones |
| <img src="docs/images/laser.png" alt="Nd:YAG laser switching on"> | <img src="docs/images/collisions.png" alt="Z boson decaying to two muons in a detector"> |
| Nd:YAG lazerinin açılışı / An Nd:YAG laser switching on | Çarpışmada Z → μ⁺μ⁻ / Z → μ⁺μ⁻ in a collision |

## Türkçe

Physics Campus, öğretim ve gösterim için fizik laboratuvarlarıdır. Başlangıç ekranında her laboratuvar bir kart olarak
durur; karta basınca laboratuvar kendi penceresinde açılır. Deneyler canlı 3B, yazılı ve sesli komutla (Türkçe/İngilizce)
yürür. Sonuçlar yayımlanmış değerlerle otomatik olarak sınanır (`tests/`).

| Laboratuvar | Sayfalar |
|---|---|
| **Nükleer ve Parçacık Fiziği Laboratuvarı** | Çekirdek (NUBASE2020 ile kararlılık vadisi, bozunma zincirleri, füzyon, fisyon, Rutherford, kabuk modeli), beta ve gama bozunması (Kurie çizimi, log ft, kendi spektrumunuz, Weisskopf hızları, NaI ve HPGe gama spektrumları), elektron saçılması (Mott, form faktörü, çekirdeğin boyutu), nötrino salınımı (iki ve üç tat, madde etkisi, NuFIT 6.0), maddeden geçiş, çarpışma ve bozunum, dedektör tasarımı (TURNA: iz çözünürlüğü, malzeme, sağanak sızması, uçuş süresi), FODO hızlandırıcısı, elektron linakı (TESLA kovuklarında izleme, şikanla sıkıştırma, kızılötesi FEL; TARLA ön ayarı), ışık kaynakları (ondülatör, MBA halkası, serbest elektron lazeri, plazma hızlandırıcı), kristale çarpma; beş sekmede araştırma modu (maddeden geçiş, dedektör tasarımı, hızlandırıcı, linak, ışık kaynakları); FLUKA'ya isteğe bağlı köprü (girdi yazar, sonuçlarını okur) |
| **Optik ve Lazer Laboratuvarı** | Gauss demetleri ve rezonatörler, kutuplanma ve elektro-optik, kırınım ve girişim, ince filmler, lazer dinamiği, ikinci harmonik, fotonik (fiber, halka rezonatör, fotodiyot, fotonik kristal) |
| **İstatistiksel Fizik ve Termodinamik Laboratuvarı** | Ising modeli (kare örgüde Metropolis, Wolff ve Swendsen–Wang Monte Carlo, sıcaklık taraması, Onsager ve Yang'ın kesin çözümleri, 4×4 örgüde bütün durumların sayımı, 1B zincirin aktarım matrisi); rastgele yürüyüş ve difüzyon (⟨r²⟩ ve D, Pólya'nın başlangıca dönüş olasılıkları, Crank–Nicolson ile difüzyon denklemi kesin çözümün yanında); kuantum dağılımları (Fermi, Bose ve klasik ideal gaz, Sommerfeld açılımı, tuzakta Bose–Einstein yoğuşması kesin kanonik hesapla, Planck yasası); ısı sığası (Debye, Einstein, elektronlar, kendi ölçümünüze uyarlanan eğriden θ_D ve γ, Schottky); ideal gaz (sert disklerin olaya dayalı kesin moleküler dinamiği: duvar ve virial basıncı, hal denklemi, Maxwell dağılımına durulma; Carnot, Otto, Diesel ve Stirling çevrimleri); araştırma modu (girdi dosyası, tarama, sonlu boyut ölçeklemesi, CSV, SVG ve yöntem metni) |
| **Kuantum Fiziği Laboratuvarı** | Bağlı durumlar (sonsuz ve sonlu kuyu, harmonik salınıcı, çift kuyu, H₂ için Morse, doğrusal duvar: sonlu farklarla düzeyler ve dalga fonksiyonları kesin sonuçların yanında, iki düzeyin üst üste binmesinin zamanla salınımı Crank–Nicolson ile); tünelleme (dikdörtgen engel aktarım matrisiyle kapalı formülün yanında, çift engelde rezonans ve Breit–Wigner genişliği, zaman içinde Gauss dalga paketi ve geçen payın T(E) ortalamasıyla karşılaştırılması); araştırma modu |
| **Katıhal Fiziği Laboratuvarı** | Fononlar (tek ve iki atomlu zincirin dağınımı dinamik matrisle kapalı formülün yanında, durum yoğunluğu, ısı sığası ve 1B Debye, sonlu zincirin kipleri); elektron bantları (Kronig–Penney düzlem dalgalarla kesin koşulun yanında, bant aralıkları ve neredeyse serbest kestirim, grafende Dirac konisi, Fermi hızı ve durum yoğunluğu, iki atlamalı zincirde uç durumları); araştırma modu |
| **Plazma Fiziği Laboratuvarı** | Yörüngeler (göreli Boris itici: düzgün alanda dönme kesin sarmalın yanında, E×B ve ∇B sürüklenmeleri, manyetik şişede zıplama ve kayıp konisi); dalgalar ve perdeleme (Debye perdelemesi Gouy–Chapman ve Grahame ile, soğuk mıknatıslı plazmada iki dalga Appleton–Hartree ile, iki akım kararsızlığı bir boyutlu PIC ile doğrusal kuramın yanında); araştırma modu |

**Pencere:** altı menü (Dosya, Düzen, Deney, Laboratuvar, Görünüm, Yardım) ve tek satır düğme. Ayarlar geri ve ileri alınır (Ctrl+Z, Ctrl+Y);
ölçümler ve süren hesap bundan etkilenmez. **Ctrl+K** komut paletini açar: komutu, sekmeyi ya da deneyi birkaç harfle bulur, "kurşuna 5 GeV
elektron gönder" gibi cümleleri de uygular. Dil, tema, yazı boyutu ve tam ekran **Görünüm** menüsündedir.

**Rehberli deneyler:** Her sekmede en az bir hazır deney (amaç, ayarlar, ne görüleceği, soru, cevap, modelin sınırı);
pencerenin üstündeki **Deney** menüsü → Rehberli deney; föyler de bu menüden açılır. Öğrenci föyü ve eğitmen notu: [`docs/GUIDED_EXPERIMENTS_TR.md`](docs/GUIDED_EXPERIMENTS_TR.md).
Öğrenci önce tahminini yazar; ne göreceği ve soru ondan sonra açılır (föyde tahmin için yer var, ne görüleceği eğitmen notunda).

**Üç düzey:** Program üniversitede lisans, yüksek lisans ve doktora çalışması için hazırlanmıştır. Her rehberli deneyin üç düzeyi var:
1. **Lisans:** rehberli kısım; tahmin, ölçüm ve soru, cevabı eğitmen notunda.
2. **Yüksek lisans:** derinleştirme; sonucu türetmek, sistematik hataları kestirmek, kendi ayarlarınızla sınamak.
3. **Doktora:** araştırma; kendi verinizi ya da yayımlanmış veriyi yükleyip gerçek hesap yapmak ve sonucu kaynağıyla birlikte yayımlanmış değerle karşılaştırmak.

Eğitmen hangi düzeylerin yapılacağını söyler; cevap anahtarı 1. düzey içindir.

**Ölçüm ve belirsizlik:** **Deney → Ölçüm tablosu** (Ctrl+M): öğrenci okumalarını belirsizlikleriyle yazar ya da bir
tablodan yapıştırır; aynı x'teki okumalar ortalanır (s/√n okuma belirsizliğiyle karesel toplanır), doğru, orijinden doğru,
parabol, kuvvet yasası ya da üstel model ağırlıklı en küçük karelerle uyarlanır; sonuç ± hatası, χ², p değeri ve artıklarla
gösterilir. Tablo deney dosyasına ve rapora girer.

**Etkileşimli grafikler:** tekerlek yakınlaştırır, sürükleme kaydırır, çift tıklama bütün grafiğe döner. Fare bir noktanın
üstündeyken verideki değer okunur; tıklanan nokta sağ tık menüsünden ölçüm tablosuna eklenir. Aynı menü eksenleri logaritmik
ya da doğrusal yapar; logaritmik eksenin gösteremediği sıfır ve negatif değerleri grafik sayıyla bildirir. Köşedeki ⤢ düğmesi
grafiği büyütür, aynı düğme ya da Esc eski boyutuna döndürür.

**Koşu geçmişi ve karşılaştırma:** Başlat'a basılan her koşu ayarları, tohumu, süresi, grafikleri, veri tablosu ve sonuç metniyle
saklanır. **Deney → Koşu geçmişi ve karşılaştırma** (Ctrl+G) listeyi açar: bir koşuya dönülür, ya da aynı deneyin iki veya üç koşusu
üst üste çizilir, farkları ayrı grafikte gösterilir ve hangi ayarların değiştiği yazılır. x noktaları farklıysa fark doğrusal ara
değerlemeyle alınır ve bu ekranda yazar. Her laboratuvarın son 50 koşusu `~/.physics_campus/runs` klasöründe durur; ölçüm tablosu,
tahminler ve öğrenci numarası saklanmaz. Araştırma modunun taramaları geçmişe girmez, onların kendi dışa aktarması vardır.

**Öğrenciye özel veri:** Eğitmen bir sınıf kodu verir; öğrenci **Deney → Öğrenci bilgisi**'ne kodu ve numarasını girer.
Rehberli deneylerin ayarları ve rastgele tohum her öğrenciye ayrı olur; cevap eğitmende kalır. **Deney → Eğitmen: cevap
anahtarı** sınıfın bütün numaraları için ayarları, tohumları ve programın beklediği sonuçları tek dosyaya yazar. Ad sorulmaz, saklanmaz.
Bu komut yalnız **eğitmen modunda** görünür: **Görünüm → Eğitmen modu** ya da başlangıç ekranındaki ayarlar. Mod kapalı gelir, program
kapanınca kapanır, istenirse PIN sorar (yalnız tuzlanmış özeti saklanır). Unutulan PIN: `.physics_campus/settings.json` dosyasından
`instructor_pin` kaydını silin. Bu, anahtarın yanlışlıkla açılmasını önler; gerçek bir koruma değildir, çünkü kod açıktır ve anahtar
sınıf kodu ile öğrenci numarasından yeniden hesaplanabilir.

**Tekrarlanabilirlik:** Rastgele sayı kullanan her deney tohumunu gösterir; aynı tohum ve aynı ayarlar aynı sonucu verir.
Pencerenin üstündeki **Dosya** menüsü: Yeni deney (Ctrl+N), Aç (Ctrl+O), Son dosyalar, Kaydet (Ctrl+S), Farklı
kaydet (Ctrl+Shift+S). Deney dosyası bütün ayarları ve tohumu tutar; öğrenciye aynı deneyi vermek ya da bir sonucu
yeniden üretmek için. **Dosya → Dışa aktar**: resim (PNG), animasyon (GIF), veri (CSV) ve **rapor** (Markdown): program
sürümü, bütün ayarlar, tohum, sonuçlar, o sekmenin veri kaynakları, sınırı ve atıf metni; makaleye, teze ya da ödeve eklenir.
**Yardım** menüsünde her sekmenin fizik ve matematik altyapısı (F1: model, denklemler, türetme, sayısal yöntem ve hata, geçerlilik sınırı, kaynaklar; aranabilir), komutlar, föyler ve atıf metnini panoya kopyalama var.

**Katalog** (Laboratuvar menüsünde, Ctrl+Shift+K): programın kullandığı veriler tek pencerede aranır: Nükleer ve Parçacık Fiziği Laboratuvarı'nda maddeler,
parçacıklar, NUBASE2020'nin bütün çekirdekleri ve metaller; Optik Lab'de optik malzemeler, kristaller, metaller, lazer
ortamları, SMF-28 fiber ve TGG. Her kaydın değeri, kaynağı ve geçerli aralığı gösterilir; programda ya da kaynağında
olmayan bir kaynak ya da aralık "belirtilmemiş" diye yazılır. **Deneyde kullan** ilgili sekmeyi o kayıtla kurar. Optik
Lab'de kendi n, k dosyanızı ekleyebilirsiniz; kopyası ayar klasöründe tutulur ve İnce film sekmesinde adıyla kullanılır.

**Olay okuma** (Çarpışma ve bozunum sekmesi): **Olayı tut ve oku** ya da bir ize tıklayın. Pencerede her parçacığın dedektörün
ölçtüğü değerleri belirsizlikleriyle görünür: yük, pT ve p, uçuş süresinden β, ayrı ölçülen p ve β'dan kütle, EM ve hadronik
kalorimetre enerjisi, nerede durduğu; uçuş süresi türleri ayıramıyorsa bunu söyler. Önce tahmin, sonra cevap. Seçilen
parçacıkların değişmez kütlesi, eksik enine enerji (W → μν'de enine kütle), olayın ve bütün olayların CSV'si.

Yöntemler, sınamalar ve sınırlar: [`PARTICLE_LAB.md`](PARTICLE_LAB.md), [`OPTICS_LAB.md`](OPTICS_LAB.md), [`STAT_LAB.md`](STAT_LAB.md), [`QUANTUM_LAB.md`](QUANTUM_LAB.md), [`SOLID_LAB.md`](SOLID_LAB.md), [`PLASMA_LAB.md`](PLASMA_LAB.md).
İsteğe bağlı FLUKA köprüsü (girdi yazma, `_tab.lis` / `_sum.lis` okuma; FLUKA pakette yoktur): [`FLUKA_BRIDGE.md`](FLUKA_BRIDGE.md).

**Kullanım sınırı:** Program öğretim ve gösterim içindir. Işınlama dozu ya da zırh hesabı yapmaz (bunun için Geant4 ya da
FLUKA kullanın), lazer güvenlik sınıfı, izin verilen maruziyet ya da güvenli uzaklık vermez; gözlük seçimi için kullanmayın.

### Kurulum (Windows)

**Kurulum dosyasıyla (önerilen):** GitHub'daki Releases sayfasından `Physics_Campus_Setup_<sürüm>.exe` dosyasını indirip
açın. Python gerekmez, yönetici hakkı istemez. Bütün sayfalar, Kristal sayfası da, onunla gelir. Bu sürümde sesli
komut yoktur; sesli komut için aşağıdaki kaynak kurulumunu kullanın.

**Kaynaktan** (repo klasöründen, örneğin `C:\Users\<ad>\physics-campus`):

1. Python 3.10 ya da yenisi kurulu olmalı (python.org, "tcl/tk" seçili).
2. Önce **bir kez** `Install.bat` dosyasına çift tıklayın: programın kendi Python ortamını `%LOCALAPPDATA%\PhysicsCampus\env`
   altına kurar. Sesli komut paketleri isteğe bağlıdır; kurulum sorar.
   `Physics_Campus.bat` bu kurulum olmadan açılmaz; kurulum yoksa Install.bat'ı şimdi çalıştırmayı önerir.
3. Sonra `Physics_Campus.bat` ile açın. Laboratuvarlar doğrudan `Particle_Lab.bat`, `Optics_Lab.bat`, `Statistical_Physics_Lab.bat`, `Quantum_Physics_Lab.bat`, `Solid_State_Physics_Lab.bat` ve `Plasma_Physics_Lab.bat` ile de açılır.

Linux ve macOS: `bash install.sh`, sonra `./Physics_Campus.sh` (macOS'ta `Physics_Campus.command`).

Dil, tema (açık, koyu, Windows'a uy; Linux ve macOS'ta Sisteme uy), yazı boyutu ve sesli komut başlangıç ekranındaki **Ayarlar**'dadır. Sesli komut:
laboratuvarda mikrofona ya da Ctrl+Space'e basıp konuşun.

### Atıf ve lisans

Kod MIT lisanslıdır (`LICENSE`). Kullanılan veri ve kütüphaneler: `THIRD_PARTY_LICENSES.md`. Atıf bilgisi: `CITATION.cff`.
DOI (bütün sürümler, hep en yenisine gider): [10.5281/zenodo.25613115](https://doi.org/10.5281/zenodo.25613115);
v1.1.0: [10.5281/zenodo.25696249](https://doi.org/10.5281/zenodo.25696249); v1.0.0: [10.5281/zenodo.25613116](https://doi.org/10.5281/zenodo.25613116). Bir çalışmada hangi sürümü kullandıysanız onun DOI'sini yazın.
v1.0.0'da Maddeden geçiş sekmesinin foton sonuçları hatalıdır (zayıflamanın kısımlara ayrılması); 1.1.0'da düzeltildi, ayrıntı `CHANGELOG.md`'de.

## English

Physics Campus is a set of physics laboratories for teaching and demonstration. The start screen shows one card per
laboratory; a click opens that laboratory in its own window. Experiments run live in 3D, with typed and spoken commands
(Turkish/English). Results are checked automatically against published values (`tests/`).

| Laboratory | Pages |
|---|---|
| **Nuclear and Particle Physics Laboratory** | Nucleus (valley of stability from NUBASE2020, decay chains, fusion, fission, Rutherford, shell model), beta and gamma decay (Kurie plot, log ft, your own spectrum, Weisskopf rates, NaI and HPGe gamma spectra), electron scattering (Mott, form factor, size of the nucleus), neutrino oscillation (two and three flavours, matter effect, NuFIT 6.0), particles through matter, collisions and decays, detector design (TURNA: track resolution, material, shower leakage, time of flight), FODO accelerator, an electron linac (tracking in TESLA cavities, compression in a chicane, infrared FEL; TARLA preset), light sources (undulator, MBA ring, free-electron laser, plasma accelerator), a hit on a crystal; research mode in five tabs (through matter, detector design, accelerator, linac, light sources); an optional bridge to FLUKA (writes an input, reads its results) |
| **Optics and Laser Laboratory** | Gaussian beams and resonators, polarisation and electro-optics, diffraction and interference, thin films, laser dynamics, second harmonic, photonics (fibre, ring resonator, photodiode, photonic crystal) |
| **Statistical Physics and Thermodynamics Laboratory** | Ising model (Metropolis, Wolff and Swendsen–Wang Monte Carlo on a square lattice, temperature scan, Onsager's and Yang's exact solutions, every state of a 4×4 lattice counted, transfer matrix of the 1D chain); random walk and diffusion (⟨r²⟩ and D, Pólya's probabilities of return to the origin, the diffusion equation by Crank–Nicolson next to its exact solution); quantum distributions (the Fermi, Bose and classical ideal gases, the Sommerfeld expansion, Bose–Einstein condensation in a trap by the exact canonical calculation, Planck's law); heat capacity (Debye, Einstein, electrons, fitting θ_D and γ to your own measurement, Schottky); ideal gas (exact event-driven molecular dynamics of hard disks: wall and virial pressure, the equation of state, relaxation to the Maxwell distribution; the Carnot, Otto, Diesel and Stirling cycles); research mode (input file, sweep, finite-size scaling, CSV, SVG and a methods text) |
| **Quantum Physics Laboratory** | Bound states (infinite and finite wells, harmonic oscillator, double well, Morse for H₂, linear wall: levels and wave functions by finite differences next to the exact results, a superposition of two levels moving in time by Crank–Nicolson); tunnelling (rectangular barrier by transfer matrices next to the closed formula, resonance and Breit–Wigner width in a double barrier, a Gaussian wave packet in time with its transmitted part compared with T(E) averaged over it); research mode |
| **Solid State Physics Laboratory** | Phonons (dispersion of the monatomic and the diatomic chain from the dynamical matrix next to the closed formula, density of states, heat capacity and 1D Debye, modes of a finite chain); electron bands (Kronig–Penney by plane waves next to the exact condition, band gaps and the nearly free estimate, the Dirac cone, Fermi velocity and density of states of graphene, end states of a chain with two hoppings); research mode |
| **Plasma Physics Laboratory** | Particle orbits (relativistic Boris push: gyration in a uniform field next to the exact helix, the E×B and grad-B drifts, bouncing and the loss cone in a magnetic bottle); waves and shielding (Debye shielding against Gouy–Chapman and Grahame, the two waves of a cold magnetised plasma against Appleton–Hartree, the two-stream instability in a one-dimensional PIC code next to linear theory); research mode |

**Window:** six menus (File, Edit, Experiment, Laboratory, View, Help) and one row of buttons. Settings can be undone and redone (Ctrl+Z,
Ctrl+Y); measurements and a running calculation are not touched. **Ctrl+K** opens the command palette: it finds a command, a tab or an
experiment by a few letters and also does sentences such as "send 5 GeV electrons into lead". Language, theme, text size and full screen
are in the **View** menu.

**Guided experiments:** at least one prepared experiment per tab (goal, settings, what you will see, question, answer, limits of
the model); the **Experiment** menu at the top of the window → Guided experiment; the worksheets also open there. Student sheet and instructor note:
[`docs/GUIDED_EXPERIMENTS_EN.md`](docs/GUIDED_EXPERIMENTS_EN.md).
The student writes a prediction first; what they will see and the question open after it (the sheet has room for the
prediction, and what they will see is in the instructor note).

**Three levels:** the program is made for undergraduate, master's and doctoral work at university. Every guided experiment has three levels:
1. **Undergraduate:** the guided part; prediction, measurement and question, with the answer in the instructor note.
2. **Master's:** going deeper; derive the result, estimate the systematic errors, test it with settings of your own.
3. **Doctorate:** research; load your own or published data, make a real calculation and compare the result, with its source, with a published value.

The instructor says which levels to do; the answer key is for level 1.

**Measurement and uncertainty:** **Experiment → Measurement table** (Ctrl+M): the student types the readings with their
uncertainties or pastes them from a spreadsheet; readings at the same x are averaged (s/√n added in quadrature to the
reading uncertainty), and a line, a line through zero, a parabola, a power law or an exponential is fitted by weighted
least squares; the result comes with its error, χ², p-value and residuals. The table goes into the experiment file and the report.

**Interactive graphs:** the wheel zooms, dragging moves, a double click brings the whole graph back. Over a point the value in
the data is read; a clicked point goes into the measurement table from the menu of the right button. The same menu makes an axis
logarithmic or linear; the graph says how many zero and negative values a logarithmic axis cannot show. The ⤢ button in the corner
enlarges a graph; the same button or Esc brings it back.

**Run history and comparison:** every run started with Start is kept with its settings, seed, duration, graphs, data table and
result text. **Experiment → Run history and comparison** (Ctrl+G) opens the list: go back to a run, or draw two or three runs of the
same experiment over each other, with their difference in a second graph and the settings that changed. If the x points differ, the
difference uses linear interpolation, and the window says so. The last 50 runs of each laboratory are in `~/.physics_campus/runs`;
the measurement table, predictions and the student's number are not kept. Sweeps of research mode are not in the history; they have
their own export.

**Data for each student:** the instructor gives a class code; the student enters it and their number in **Experiment →
Student data**. The settings of the guided experiments and the random seed become each student's own, and the answer
stays with the instructor. **Experiment → Instructor: answer key** writes the settings, seeds and the results the program
expects for every number of the class into one file. No name is asked for or kept. The command is there only in **instructor mode**:
**View → Instructor mode**, or the settings of the start screen. The mode is off at first, goes off when the program closes and can ask
for a PIN (only its salted hash is stored). A forgotten PIN: delete the `instructor_pin` entry in `.physics_campus/settings.json`. This
keeps the key from being opened by accident; it is no real protection, because the code is open and the key can be calculated again from
the class code and the student numbers.

**Reproducibility:** every experiment that draws random numbers shows its seed; the same seed and settings give the same
result. The **File** menu at the top of the window: New experiment (Ctrl+N), Open (Ctrl+O), Recent files, Save (Ctrl+S),
Save as (Ctrl+Shift+S). An experiment file holds every setting and the seed, to hand students the same experiment or to
reproduce a result. **File → Export**: picture (PNG), animation (GIF), data (CSV) and a **report** (Markdown) with the
program version, every setting, the seed, the results, the data sources and the limit of the tab, and the text to cite;
for a paper, a thesis or homework. The **Help** menu has the physics and mathematics of every tab (F1: model, equations, derivation, numerical method and error, limits, sources; searchable), the commands, the worksheets and a copy of the citation.

**Catalogue** (in the Laboratory menu, Ctrl+Shift+K): the data the program uses, searchable in one window: materials, particles, every
nuclide of NUBASE2020 and the metals in the Nuclear and Particle Physics Laboratory; optical materials, crystals, metals, laser media, the SMF-28
fibre and TGG in the Optics and Laser Laboratory. Each entry shows its value, its source and its valid range; a source or range that neither
the program nor its reference gives is written as "not given". **Use in experiment** sets the tab up with the entry. In
the Optics and Laser Laboratory you can add your own n, k file; a copy is kept in the settings folder and used by name on the Thin film tab.

**Event reading** (Collisions and decays tab): press **Hold and read the event** or click a track. A window shows what the
detector measured for every particle, with its uncertainty: charge, pT and p, β from the time of flight, the mass from p and β
measured separately, the energy in the EM and hadronic calorimeters, and where it stopped; where the time of flight cannot
tell the types apart it says so. Guess first, then see the answer. Invariant mass of the particles picked, missing
transverse energy (transverse mass for W → μν), the event and all events as CSV.

Methods, checks and limits: [`PARTICLE_LAB.md`](PARTICLE_LAB.md), [`OPTICS_LAB.md`](OPTICS_LAB.md), [`STAT_LAB.md`](STAT_LAB.md), [`QUANTUM_LAB.md`](QUANTUM_LAB.md), [`SOLID_LAB.md`](SOLID_LAB.md), [`PLASMA_LAB.md`](PLASMA_LAB.md).
The optional FLUKA bridge (writing an input, reading `_tab.lis` / `_sum.lis`; FLUKA is not in the package): [`FLUKA_BRIDGE.md`](FLUKA_BRIDGE.md).

**Limits of use:** for teaching and demonstration. No dose or shielding work (use Geant4 or FLUKA), no laser safety
class, permissible exposure or safe distance; do not choose goggles with it.

### Installation (Windows)

**With the installer (recommended):** download `Physics_Campus_Setup_<version>.exe` from the Releases page on GitHub and
run it. No Python and no administrator rights are needed. Every page, the crystal page too, comes with it. This build has
no voice commands; for those use the installation from the source below.

**From the source** (in the folder of the repository, for example `C:\Users\<name>\physics-campus`):

1. Python 3.10 or newer (python.org, with "tcl/tk").
2. Double-click `Install.bat` **once** first: it installs the program's own Python environment under
   `%LOCALAPPDATA%\PhysicsCampus\env`. The voice packages are optional; it asks.
   `Physics_Campus.bat` does not start without it; if it is missing it offers to run Install.bat now.
3. Then start with `Physics_Campus.bat`. The laboratories also start directly with `Particle_Lab.bat`, `Optics_Lab.bat`, `Statistical_Physics_Lab.bat`, `Quantum_Physics_Lab.bat`, `Solid_State_Physics_Lab.bat` and `Plasma_Physics_Lab.bat`.

Linux and macOS: `bash install.sh`, then `./Physics_Campus.sh` (`Physics_Campus.command` on macOS).

Language, theme (light, dark, follow Windows; follow system on Linux and macOS), text size and voice commands are in **Settings** on the start screen.
Voice: in a laboratory press the microphone or Ctrl+Space and speak.

### Tests

    python tests/run_all.py

`tests/test_language.py` checks the spelling of all texts with hunspell where it is installed (Ubuntu: `hunspell hunspell-tr hunspell-en-gb hunspell-ru`);
it is not needed by the program and not part of the installer. A right word that no dictionary knows goes into `tests/language/words_*.txt`.

### Citation and licence

Code under the MIT licence (`LICENSE`). Data and libraries used: `THIRD_PARTY_LICENSES.md`. How to cite: `CITATION.cff`.
DOI (all versions, always resolves to the latest): [10.5281/zenodo.25613115](https://doi.org/10.5281/zenodo.25613115);
v1.1.0: [10.5281/zenodo.25696249](https://doi.org/10.5281/zenodo.25696249); v1.0.0: [10.5281/zenodo.25613116](https://doi.org/10.5281/zenodo.25613116). In a paper, give the DOI of the version you used.
In v1.0.0 the photon results of the Matter tab are wrong (the split of the attenuation into its parts); fixed in 1.1.0, details in `CHANGELOG.md`.
Authors: Serdar Önen, Emre Genc.

## Yazar mührü / Seal of the authors

`bccf7d09cd0cebdfd0035e91b701fa9aba30803d8672672aa6f4c4a2dc5e4fd4`

*Türkçe:* Bu, yalnız yazarların bildiği bir cümlenin SHA-256 özetidir (UTF-8). Programda hiçbir işlevi yoktur, bilgi toplamaz ve bir yere bağlanmaz. Yazarlık tartışılırsa cümle açıklanır ve herkes aynı özeti verdiğini sınayabilir: `python -c "import hashlib; print(hashlib.sha256(input().encode('utf-8')).hexdigest())"`.

*English:* The SHA-256 (UTF-8) of a sentence kept private by the authors. It has no function in the program, collects nothing and connects to nothing. If the authorship is ever disputed the sentence is disclosed, and anyone can check with the command above that it gives this value.
