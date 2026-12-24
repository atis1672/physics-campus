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

**Rehberli deneyler:** Her sekmede bir hazır deney (amaç, ayarlar, ne görüleceği, soru, cevap, modelin sınırı); komut
satırında Deney → Rehberli deney. Öğrenci föyü ve eğitmen notu: [`docs/GUIDED_EXPERIMENTS_TR.md`](docs/GUIDED_EXPERIMENTS_TR.md).

**Tekrarlanabilirlik:** Rastgele sayı kullanan her deney tohumunu gösterir; aynı tohum ve aynı ayarlar aynı sonucu verir.
Komut satırındaki **Deney** menüsü (Ctrl+S / Ctrl+O) deneyin bütün ayarlarını ve tohumunu bir dosyaya kaydeder ve geri açar;
öğrenciye aynı deneyi vermek ya da bir sonucu yeniden üretmek için.

Yöntemler, sınamalar ve sınırlar: [`PARTICLE_LAB.md`](PARTICLE_LAB.md), [`OPTICS_LAB.md`](OPTICS_LAB.md).

**Kullanım sınırı:** Program öğretim ve gösterim içindir. Işınlama dozu ya da zırh hesabı yapmaz (bunun için Geant4 ya da
FLUKA kullanın), lazer güvenlik sınıfı, izin verilen maruziyet ya da güvenli uzaklık vermez; gözlük seçimi için kullanmayın.

### Kurulum (Windows)

**Kurulum dosyasıyla (önerilen):** GitHub'daki Releases sayfasından `Physics_Campus_Setup_<sürüm>.exe` dosyasını indirip
açın. Python gerekmez, yönetici hakkı istemez. Kristal sayfası (ase) kurulumda bir onay kutusudur. Bu sürümde sesli
komut yoktur; sesli komut için aşağıdaki kaynak kurulumunu kullanın.

**Kaynaktan:**

1. Python 3.10 ya da yenisi kurulu olmalı (python.org, "tcl/tk" seçili).
2. `Install.bat` dosyasına çift tıklayın. Kristal sayfası için `ase` ve sesli komut paketleri isteğe bağlıdır; kurulum sorar.
3. `Physics_Campus.bat` ile açın. Laboratuvarlar doğrudan `Particle_Lab.bat` ve `Optics_Lab.bat` ile de açılır.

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

**Guided experiments:** one prepared experiment per tab (goal, settings, what you will see, question, answer, limits of
the model); Experiment → Guided experiment in the command bar. Student sheet and instructor note:
[`docs/GUIDED_EXPERIMENTS_EN.md`](docs/GUIDED_EXPERIMENTS_EN.md).

**Reproducibility:** every experiment that draws random numbers shows its seed; the same seed and settings give the same
result. The **Experiment** menu in the command bar (Ctrl+S / Ctrl+O) saves every setting of the experiment and its seed to a
file and opens it again, to hand students the same experiment or to reproduce a result.

Methods, checks and limits: [`PARTICLE_LAB.md`](PARTICLE_LAB.md), [`OPTICS_LAB.md`](OPTICS_LAB.md).

**Limits of use:** for teaching and demonstration. No dose or shielding work (use Geant4 or FLUKA), no laser safety
class, permissible exposure or safe distance; do not choose goggles with it.

### Installation (Windows)

**With the installer (recommended):** download `Physics_Campus_Setup_<version>.exe` from the Releases page on GitHub and
run it. No Python and no administrator rights are needed. The crystal page (ase) is a box in the installer. This build has
no voice commands; for those use the installation from the source below.

**From the source:**

1. Python 3.10 or newer (python.org, with "tcl/tk").
2. Double-click `Install.bat`. `ase` (crystal page) and the voice packages are optional; it asks.
3. Start with `Physics_Campus.bat`. The laboratories also start directly with `Particle_Lab.bat` and `Optics_Lab.bat`.

Linux and macOS: `bash install.sh`, then `./Physics_Campus.sh` (`Physics_Campus.command` on macOS).

Language, theme (light, dark, follow Windows) and voice commands are in **Settings** on the start screen. Voice: in a
laboratory, hold Ctrl+Space and speak.

### Tests

    python tests/run_all.py

### Citation and licence

Code under the MIT licence (`LICENSE`). Data and libraries used: `THIRD_PARTY_LICENSES.md`. How to cite: `CITATION.cff`.
Authors: Serdar Önen, Emre Genc.
