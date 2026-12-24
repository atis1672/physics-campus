# Değişiklikler / Changelog

## 1.0.0 (hazırlanıyor / in preparation)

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
