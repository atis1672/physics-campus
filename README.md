<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/logo/physics-campus-wordmark-dark.svg">
    <img src="docs/logo/physics-campus-wordmark-light.svg" alt="Physics Campus" height="96">
  </picture>
</p>

# Physics Campus

*Türkçe aşağıda, English below.*

## Türkçe

Physics Campus, öğretim ve gösterim için fizik laboratuvarlarıdır. Başlangıç ekranında her laboratuvar bir kart olarak
durur; karta basınca laboratuvar kendi penceresinde açılır. Deneyler canlı 3B, yazılı ve sesli komutla (Türkçe/İngilizce)
yürür. Sonuçlar yayımlanmış değerlerle otomatik olarak sınanır (`tests/`).

| Laboratuvar | Sayfalar |
|---|---|
| **Parçacık ve Hızlandırıcı Laboratuvarı** | Çekirdek (NUBASE2020 ile kararlılık vadisi, bozunma zincirleri, füzyon, fisyon, Rutherford, kabuk modeli), maddeden geçiş, çarpışma ve bozunum, FODO hızlandırıcısı, ışık kaynakları (ondülatör, MBA halkası, serbest elektron lazeri, plazma hızlandırıcı), kristale çarpma |
| **Optik ve Lazer Laboratuvarı** | Gauss demetleri ve rezonatörler, polarizasyon ve elektro-optik, kırınım ve girişim, ince filmler, lazer dinamiği, ikinci harmonik, fotonik (fiber, halka rezonatör, fotodiyot, fotonik kristal) |

**Rehberli deneyler:** Her sekmede en az bir hazır deney (amaç, ayarlar, ne görüleceği, soru, cevap, modelin sınırı);
pencerenin üstündeki **Deney** menüsü → Rehberli deney; föyler de bu menüden açılır. Öğrenci föyü ve eğitmen notu: [`docs/GUIDED_EXPERIMENTS_TR.md`](docs/GUIDED_EXPERIMENTS_TR.md).

**Tekrarlanabilirlik:** Rastgele sayı kullanan her deney tohumunu gösterir; aynı tohum ve aynı ayarlar aynı sonucu verir.
Pencerenin üstündeki **Dosya** menüsü: Yeni deney (Ctrl+N), Aç (Ctrl+O), Son dosyalar, Kaydet (Ctrl+S), Farklı
kaydet (Ctrl+Shift+S). Deney dosyası bütün ayarları ve tohumu tutar; öğrenciye aynı deneyi vermek ya da bir sonucu
yeniden üretmek için. **Dosya → Dışa aktar**: resim (PNG), animasyon (GIF), veri (CSV) ve **rapor** (Markdown): program
sürümü, bütün ayarlar, tohum, sonuçlar, o sekmenin veri kaynakları, sınırı ve atıf metni; makaleye, teze ya da ödeve eklenir.
**Yardım** menüsünde komutlar (F1), föyler ve atıf metnini panoya kopyalama var.

**Katalog** (menü satırında, Ctrl+K): programın kullandığı veriler tek pencerede aranır: Parçacık Lab'de maddeler,
parçacıklar, NUBASE2020'nin bütün çekirdekleri ve metaller; Optik Lab'de optik malzemeler, kristaller, metaller, lazer
ortamları, SMF-28 fiber ve TGG. Her kaydın değeri, kaynağı ve geçerli aralığı gösterilir; programda ya da kaynağında
olmayan bir kaynak ya da aralık "belirtilmemiş" diye yazılır. **Deneyde kullan** ilgili sekmeyi o kayıtla kurar. Optik
Lab'de kendi n, k dosyanı ekleyebilirsin; kopyası ayar klasöründe tutulur ve İnce film sekmesinde adıyla kullanılır.

**Olay okuma** (Çarpışma ve bozunum sekmesi): **Olayı tut ve oku** ya da bir ize tıklayın. Pencerede her parçacığın dedektörün
ölçtüğü değerleri belirsizlikleriyle görünür: yük, pT ve p, uçuş süresinden β, ayrı ölçülen p ve β'dan kütle, EM ve hadronik
kalorimetre enerjisi, nerede durduğu; uçuş süresi türleri ayıramıyorsa bunu söyler. Önce tahmin, sonra cevap. Seçilen
parçacıkların değişmez kütlesi, eksik enine enerji (W → μν'de enine kütle), olayın ve bütün olayların CSV'si.

Yöntemler, sınamalar ve sınırlar: [`PARTICLE_LAB.md`](PARTICLE_LAB.md), [`OPTICS_LAB.md`](OPTICS_LAB.md).

**Kullanım sınırı:** Program öğretim ve gösterim içindir. Işınlama dozu ya da zırh hesabı yapmaz (bunun için Geant4 ya da
FLUKA kullanın), lazer güvenlik sınıfı, izin verilen maruziyet ya da güvenli uzaklık vermez; gözlük seçimi için kullanmayın.

### Kurulum (Windows)

**Kurulum dosyasıyla (önerilen):** GitHub'daki Releases sayfasından `Physics_Campus_Setup_<sürüm>.exe` dosyasını indirip
açın. Python gerekmez, yönetici hakkı istemez. Kristal sayfası (ase) kurulumda bir onay kutusudur. Bu sürümde sesli
komut yoktur; sesli komut için aşağıdaki kaynak kurulumunu kullanın.

İlk sürüm (v1.0.0) yayımlanana kadar Releases sayfası boştur; kurulum dosyası o zamana kadar yalnız GitHub'daki
**Actions → release** çalıştırmasının sonunda (Artifacts) indirilebilir.

**Kaynaktan** (repo klasöründen, örneğin `C:\Users\<ad>\physics-campus`):

1. Python 3.10 ya da yenisi kurulu olmalı (python.org, "tcl/tk" seçili).
2. Önce **bir kez** `Install.bat` dosyasına çift tıklayın: programın kendi Python ortamını `%LOCALAPPDATA%\PhysicsCampus\env`
   altına kurar. Kristal sayfası için `ase` ve sesli komut paketleri isteğe bağlıdır; kurulum sorar.
   `Physics_Campus.bat` bu kurulum olmadan açılmaz; kurulum yoksa Install.bat'ı şimdi çalıştırmayı önerir.
3. Sonra `Physics_Campus.bat` ile açın. Laboratuvarlar doğrudan `Particle_Lab.bat` ve `Optics_Lab.bat` ile de açılır.

Linux ve macOS: `bash install.sh`, sonra `./Physics_Campus.sh` (macOS'ta `Physics_Campus.command`).

Dil, tema (açık, koyu, Windows'a uy) ve sesli komut başlangıç ekranındaki **Ayarlar**'dadır. Sesli komut: laboratuvarda
Ctrl+Space basılı tutularak konuşulur.

### Atıf ve lisans

Kod MIT lisanslıdır (`LICENSE`). Kullanılan veri ve kütüphaneler: `THIRD_PARTY_LICENSES.md`. Atıf bilgisi: `CITATION.cff`.

## English

Physics Campus is a set of physics laboratories for teaching and demonstration. The start screen shows one card per
laboratory; a click opens that laboratory in its own window. Experiments run live in 3D, with typed and spoken commands
(Turkish/English). Results are checked automatically against published values (`tests/`).

| Laboratory | Pages |
|---|---|
| **Particle & Accelerator Lab** | Nucleus (valley of stability from NUBASE2020, decay chains, fusion, fission, Rutherford, shell model), particles through matter, collisions and decays, FODO accelerator, light sources (undulator, MBA ring, free-electron laser, plasma accelerator), a hit on a crystal |
| **Optics & Laser Lab** | Gaussian beams and resonators, polarisation and electro-optics, diffraction and interference, thin films, laser dynamics, second harmonic, photonics (fibre, ring resonator, photodiode, photonic crystal) |

**Guided experiments:** at least one prepared experiment per tab (goal, settings, what you will see, question, answer, limits of
the model); the **Experiment** menu at the top of the window → Guided experiment; the worksheets also open there. Student sheet and instructor note:
[`docs/GUIDED_EXPERIMENTS_EN.md`](docs/GUIDED_EXPERIMENTS_EN.md).

**Reproducibility:** every experiment that draws random numbers shows its seed; the same seed and settings give the same
result. The **File** menu at the top of the window: New experiment (Ctrl+N), Open (Ctrl+O), Recent files, Save (Ctrl+S),
Save as (Ctrl+Shift+S). An experiment file holds every setting and the seed, to hand students the same experiment or to
reproduce a result. **File → Export**: picture (PNG), animation (GIF), data (CSV) and a **report** (Markdown) with the
program version, every setting, the seed, the results, the data sources and the limit of the tab, and the text to cite;
for a paper, a thesis or homework. The **Help** menu has the commands (F1), the worksheets and a copy of the citation.

**Catalogue** (in the menu row, Ctrl+K): the data the program uses, searchable in one window: materials, particles, every
nuclide of NUBASE2020 and the metals in the Particle Lab; optical materials, crystals, metals, laser media, the SMF-28
fibre and TGG in the Optics Lab. Each entry shows its value, its source and its valid range; a source or range that neither
the program nor its reference gives is written as "not given". **Use in experiment** sets the tab up with the entry. In
the Optics Lab you can add your own n, k file; a copy is kept in the settings folder and used by name on the Thin film tab.

**Event reading** (Collisions and decays tab): press **Hold and read the event** or click a track. A window shows what the
detector measured for every particle, with its uncertainty: charge, pT and p, β from the time of flight, the mass from p and β
measured separately, the energy in the EM and hadronic calorimeters, and where it stopped; where the time of flight cannot
tell the types apart it says so. Guess first, then see the answer. Invariant mass of the particles picked, missing
transverse energy (transverse mass for W → μν), the event and all events as CSV.

Methods, checks and limits: [`PARTICLE_LAB.md`](PARTICLE_LAB.md), [`OPTICS_LAB.md`](OPTICS_LAB.md).

**Limits of use:** for teaching and demonstration. No dose or shielding work (use Geant4 or FLUKA), no laser safety
class, permissible exposure or safe distance; do not choose goggles with it.

### Installation (Windows)

**With the installer (recommended):** download `Physics_Campus_Setup_<version>.exe` from the Releases page on GitHub and
run it. No Python and no administrator rights are needed. The crystal page (ase) is a box in the installer. This build has
no voice commands; for those use the installation from the source below.

Until the first release (v1.0.0) the Releases page is empty; until then the installer can only be downloaded at the end
of the **Actions → release** run on GitHub (Artifacts).

**From the source** (in the folder of the repository, for example `C:\Users\<name>\physics-campus`):

1. Python 3.10 or newer (python.org, with "tcl/tk").
2. Double-click `Install.bat` **once** first: it installs the program's own Python environment under
   `%LOCALAPPDATA%\PhysicsCampus\env`. `ase` (crystal page) and the voice packages are optional; it asks.
   `Physics_Campus.bat` does not start without it; if it is missing it offers to run Install.bat now.
3. Then start with `Physics_Campus.bat`. The laboratories also start directly with `Particle_Lab.bat` and `Optics_Lab.bat`.

Linux and macOS: `bash install.sh`, then `./Physics_Campus.sh` (`Physics_Campus.command` on macOS).

Language, theme (light, dark, follow Windows) and voice commands are in **Settings** on the start screen. Voice: in a
laboratory, hold Ctrl+Space and speak.

### Tests

    python tests/run_all.py

### Citation and licence

Code under the MIT licence (`LICENSE`). Data and libraries used: `THIRD_PARTY_LICENSES.md`. How to cite: `CITATION.cff`.
Authors: Serdar Önen, Emre Genc.
