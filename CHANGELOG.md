# Değişiklikler / Changelog

## 1.0.0 (hazırlanıyor / in preparation)

- **Tohum ve deney dosyası (pls-2):** Parçacık Lab'de rastgele sayı kullanan her sayfa (Maddeden geçiş, Çarpışma,
  Hızlandırıcı, Kristal, Çekirdek'te zincir/tepkime/fisyon/Rutherford) tohumu gösterir; "her başlatışta yeni tohum"
  kapatılıp bir tohum yazılınca aynı ayarlar aynı sonucu verir, veri dosyasına tohum yazılır. Komut satırındaki **Deney**
  menüsü (Ctrl+S, Ctrl+O) sekmeyi, deney türünü, bütün alanları ve tohumu JSON dosyasına kaydeder ve aynı duruma geri
  açar; bozuk, eski, daha yeni sürümün ya da öbür laboratuvarın dosyası pencereyi değiştirmeden açık bir mesaj verir.
  Maddeden geçişte parçacık grupları artık saate göre değil sabit büyür (aynı tohum, aynı parçacıklar). CITATION.cff
  yayından önce sürüm ve tarih taşımıyor. Windows'ta bağımsızlık testi sağ tık menüsünün kapanmasını beklemiyor. /
  *Seed and experiment file (pls-2): every page of the Particle Lab that draws random numbers shows its seed; with "new
  seed at every start" off and a seed typed, the same settings give the same result, and the data file names the seed.
  The **Experiment** menu in the command bar (Ctrl+S, Ctrl+O) saves the tab, the experiment, every field and the seed as
  JSON and opens it back to the same state; a damaged, old, newer or other laboratory's file gives a clear message and
  leaves the window as it was. Through matter now grows its batches by a fixed rule, not by the clock (same seed, same
  particles). CITATION.cff carries no version or date before the release. On Windows the independence test no longer
  waits for the right-click menu to be closed.*

- **Ayrı paket (pls-1):** Parçacık ve Optik laboratuvarları MLIP Workbench'ten geçmişleriyle ayrıldı ve Physics Campus adını
  aldı. Başlangıç ekranı: her laboratuvar bir kart, her biri kendi penceresinde ve kendi sürecinde açılır; yeni laboratuvar
  kendi klasörü ve bir kartla eklenir (`campus/labs.py`). Ayarlar penceresi: dil, tema (açık, koyu, Windows'a uy), sesli
  komut (motor seçimi, model indirme). Kendi ayar klasörü `~/.physics_campus`; Workbench'in indirdiği ses modelleri
  yalnız okunarak kullanılır. Kendi simgeleri (paket, Parçacık, Optik). `ase` isteğe bağlı: yoksa Kristal sayfası nasıl
  kurulacağını söyler, diğer sayfalar çalışır. Paket sürümleri sabit (`requirements*.txt`). README, LICENSE (MIT),
  THIRD_PARTY_LICENSES, CITATION.cff, Linux ve Windows'ta test eden iş akışı. /
  *Separate package (pls-1): the Particle and Optics laboratories were split from MLIP Workbench with their history and
  named Physics Campus. Start screen: one card per laboratory, each opening in its own window and process; a new laboratory
  is added as its own folder and one card (`campus/labs.py`). Settings window: language, theme (light, dark, follow
  Windows), voice commands (engine, model download). Own settings folder `~/.physics_campus`; voice models already
  downloaded by the Workbench are used read only. Own icons. `ase` optional: without it the crystal page says how to
  install it and every other page works. Pinned package versions. README, LICENSE (MIT), THIRD_PARTY_LICENSES,
  CITATION.cff, a workflow testing on Linux and Windows.*
