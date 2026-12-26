# FLUKA köprüsü / FLUKA bridge

İsteğe bağlı bir köprü: Nükleer ve Parçacık Fiziği laboratuvarının *Maddeden geçiş* sekmesindeki deneyi bir FLUKA girdi dosyasına
(`.inp`) yazar ve FLUKA'nın metin sonuçlarını (`_tab.lis`, `_sum.lis`) okur. Menü: **Dosya → FLUKA (isteğe bağlı)**. Komut satırı:

```
python launch_particle_lab.py --fluka-read sonuc_tab.lis --csv sonuc.csv
```

## FLUKA bu pakette yoktur

- Physics Campus FLUKA'yı içermez, indirmez, çalıştırmaz. Pakette ne FLUKA'nın ne de GPL lisanslı bir yazılımın hiçbir dosyası
  yoktur; okuyucu ve yazıcı bu projenin kendi kodudur (MIT).
- İki ayrı FLUKA vardır, lisansları farklıdır:
  - **fluka.cern** — CERN'in sürdürdüğü FLUKA (FLUKA.CERN). Kayıt ve CERN'in FLUKA lisansıyla indirilir.
  - **fluka.eu** — INFN'nin sürdürdüğü FLUKA. Kendi kaydı ve lisansıyla indirilir.
  Hangisini kullandığınızı ve sürümünü sonuçlarınızla birlikte yazın; bir karşılaştırmayı yayımlamadan önce o lisansı okuyun.
- FLUKA Linux'ta çalışır. Windows'ta WSL (Windows Subsystem for Linux) içinde çalıştırılır; Physics Campus Windows'ta kalır, dosyalar
  ortak bir klasörden okunur.

## Yazılan girdi

- Önce `TITLE` ve sabit biçimde `DEFAULTS PRECISIO`, sonra serbest biçim (`FREE`); ad tabanlı geometri (`GEOBEGIN … COMBNAME`).
- Demet: `BEAM` ve `BEAMPOS` (z = −0.1 cm, +z yönünde). Demet parçacıkları: p, e⁻, e⁺, γ, μ±, π±, α (`4-HELIUM`) ve ¹²C (`HEAVYION`,
  `HI-PROPE` ile Z = 6, A = 12). İyonlarda `IONTRANS −2` (bütün iyonların tam taşınması) yazılır.
- Laboratuvarın tanımı ile FLUKA'nınki aynı değildir; çevrimler şöyledir ve `tests/test_fluka.py` her birini sınar:

  | Laboratuvar | FLUKA | Çevrim |
  |---|---|---|
  | T, bütün parçacığın kinetik enerjisi | `BEAM` WHAT(1) < 0, GeV | −T; ¹²C'de nükleer kütle birimi başına: −T/12; α'da çekirdeğin tamamı: −T |
  | enerji yayılımı σ_T/T (Gauss) | WHAT(2) < 0: Gauss biçimli **momentum** yayılımının FWHM'si, GeV/c | −2,3548·σ_T/β (E dE = p dp) |
  | demet genişliği σ (Gauss, iki yönde) | WHAT(4), WHAT(5) < 0: FWHM, cm | −2,3548·σ |
  | B, z boyunca; demet +x | `MGNFIELD` WHAT(4–6) = Bx, By, Bz, tesla; demet +z | lab (x, y, z) = FLUKA (z, x, y): By = +B; artı yüklü parçacık −x'e bükülür |

- Manyetik alan yalnız katmanlardadır (`ASSIGNMA` WHAT(5) = 1). `MGNFIELD` bir adımda en çok 20° bükülmeye, en ince katmanın yüzde biri kadar
  sınır hatasına izin verir; ince katmanlarda ve yavaş parçacıklarda bunları gözden geçirin, `STEPSIZE` ekleyin (dosyada not vardır).
- Geometri: kara cisim küresi, içinde boşluk; laboratuvardaki katmanlar sırayla `RPP` dilimleri (aynı kalınlık, aynı yan genişlik),
  arkada ince bir boşluk bölgesi (`BACK`). Bölgeler küreyi boşluksuz ve örtüşmesiz doldurur (test rastgele noktalarla sınar).
- Malzemeler FLUKA'nın önceden tanımlı adlarıyla: su WATER, hava AIR, plastik POLYSTYR, Al ALUMINUM, Si SILICON, Fe IRON, Pb LEAD,
  boşluk VACUUM.
- Sayım: `USRBIN` (katmanlar boyunca 100 dilimde enerji bırakımı, birim 21, ikili) ve `USRBDX` (son katmandan arka bölgeye geçen
  akı, logaritmik enerji, birim 22): demet parçacığı, fotonlar ve (elektron/foton demeti değilse) nötronlar.
- `RANDOMIZ` laboratuvarın tohumuyla, `START` sekmedeki toplam parçacık sayısıyla.
- Taşıma ve üretim eşikleri `DEFAULTS PRECISIO`'dan gelir; USRBDX tayfları 1 keV'a (nötronlarda 10⁻⁵ eV'a) iner, ama eşiklerin
  altındaki kanallar boş kalır. Düşük enerjiler için `EMFCUT` ve `PART-THR` ekleyin (dosyada bir `* NOTE:` satırı bunu söyler).
- Yazılmayan bir şey dosyanın başında `* NOTE:` satırıyla söylenir: ¹²C demetinin enerji yayılımı (kılavuz `HEAVYION`'da WHAT(2)'nin
  nükleer kütle birimi başına olup olmadığını söylemiyor). Nükleon başına 125 MeV'in üstünde iyonlar için DPMJET ve RQMD'nin bağlı olması
  gerektiği ve iyon tayflarının toplam kinetik enerjiyle bölündüğü de not edilir.
- Kart alanları INFN'nin resmî kılavuzundan okundu (manual.fluka.eu, 2025 sürümü: BEAM, HI-PROPE, MGNFIELD, ASSIGNMA, IONTRANS, USRBDX).
  **Yazılan girdi henüz gerçek FLUKA ile çalıştırılmadı.** CERN sürümünün kılavuzuyla karşılaştırılmadı.
- Her kartı bir FLUKA çalıştırmasından önce FLUKA kılavuzuyla karşılaştırın. Bu dosya bir başlangıçtır, doğrulanmış bir girdi değildir.

## Okuyucunun durumu

Okuyucu CERN FLUKA ders notlarındaki düzene (USRBDX, USRTRACK, USRYIELD çıktıları, `usxsuw`/`ustsuw`/`usysuw` ile) ve gerçek bir
FLUKA çalıştırmasının `_sum.lis` dosyasından bir satıra (USRYIELD, 250 MeV proton, ×4π = 0.17268 nötron/proton) göre denendi.
**Henüz bütün bir gerçek çıktı dosyasıyla denenmedi.** Okuyucu bir bloğun ilan edilen satır sayısını okunanla karşılaştırır ve
farklıysa uyarır. Logaritmik eksende sıfır kanallar çizilmez; kaç tane olduğu grafiğin altında yazar. `usbsuw`'nun ikili `.bnn` dosyası okunmaz; Flair ya da `usbrea` ile metne çevirin.

---

An optional bridge: it writes the experiment of the *Matter* tab of the Nuclear and Particle Physics lab into a FLUKA input file
(`.inp`) and reads FLUKA's text results (`_tab.lis`, `_sum.lis`). Menu: **File → FLUKA (optional)**. Command line:

```
python launch_particle_lab.py --fluka-read results_tab.lis --csv results.csv
```

## FLUKA is not in this package

- Physics Campus does not include, download or run FLUKA. The package holds no file of FLUKA, and none of any GPL-licensed software;
  the reader and the writer are this project's own code (MIT).
- There are two FLUKAs, with different licences:
  - **fluka.cern** — FLUKA maintained by CERN (FLUKA.CERN), downloaded after registration under CERN's FLUKA licence.
  - **fluka.eu** — FLUKA maintained by INFN, downloaded under its own registration and licence.
  State which one and which version you used with your results; read that licence before publishing a comparison.
- FLUKA runs on Linux. On Windows it runs inside WSL (Windows Subsystem for Linux); Physics Campus stays on Windows and reads the
  files from a shared folder.

## The input written

- First `TITLE` and `DEFAULTS PRECISIO` in fixed format, then free format (`FREE`); name-based geometry (`GEOBEGIN … COMBNAME`).
- Beam: `BEAM` and `BEAMPOS` (z = −0.1 cm, along +z). Beam particles: p, e⁻, e⁺, γ, μ±, π±, α (`4-HELIUM`) and ¹²C (`HEAVYION`, with
  Z = 6, A = 12 in `HI-PROPE`). For ions `IONTRANS −2` (full transport of all ions) is written.
- The laboratory and FLUKA do not define things the same way; these are the conversions, each checked in `tests/test_fluka.py`:

  | Laboratory | FLUKA | Conversion |
  |---|---|---|
  | T, kinetic energy of the whole particle | `BEAM` WHAT(1) < 0, GeV | −T; for ¹²C per nuclear mass unit: −T/12; for α the whole nucleus: −T |
  | energy spread σ_T/T (Gaussian) | WHAT(2) < 0: FWHM of a Gaussian **momentum** spread, GeV/c | −2.3548·σ_T/β (E dE = p dp) |
  | beam width σ (Gaussian, both ways) | WHAT(4), WHAT(5) < 0: FWHM, cm | −2.3548·σ |
  | B along z; beam along +x | `MGNFIELD` WHAT(4–6) = Bx, By, Bz, tesla; beam along +z | lab (x, y, z) = FLUKA (z, x, y): By = +B; a positive particle bends towards −x |

- The magnetic field is in the layers only (`ASSIGNMA` WHAT(5) = 1). `MGNFIELD` allows a bend of at most 20° in one step and a boundary
  error of one hundredth of the thinnest layer; look at these for thin layers and slow particles, and add `STEPSIZE` (the file has a note).
- Geometry: a black-hole sphere with vacuum inside; the lab's layers in order as `RPP` slabs (same thicknesses, same width across),
  with a thin vacuum region behind (`BACK`). The regions fill the sphere without gaps or overlaps (the test checks this with random
  points).
- Materials by FLUKA's pre-defined names: water WATER, air AIR, plastic POLYSTYR, Al ALUMINUM, Si SILICON, Fe IRON, Pb LEAD, vacuum
  VACUUM.
- Scoring: `USRBIN` (energy deposited in 100 bins through the layers, unit 21, binary) and `USRBDX` (fluence from the last layer
  into the region behind, logarithmic in energy, unit 22): the beam particle, photons and (unless the beam is an electron or a
  photon) neutrons.
- `RANDOMIZ` with the lab's seed, `START` with the total number of particles of the tab.
- Transport and production thresholds come from `DEFAULTS PRECISIO`; the USRBDX spectra go down to 1 keV (10⁻⁵ eV for
  neutrons), but channels below the thresholds stay empty. For low energies add `EMFCUT` and `PART-THR` (a `* NOTE:` line in the
  file says so).
- What is not written is said in a `* NOTE:` line at the top of the file: the energy spread of a ¹²C beam (the manual does not say whether
  WHAT(2) is per nuclear mass unit for `HEAVYION`). It is also noted that ions above 125 MeV per nucleon need DPMJET and RQMD linked in, and
  that ion spectra are binned in total kinetic energy.
- The card fields were read in INFN's official manual (manual.fluka.eu, 2025 version: BEAM, HI-PROPE, MGNFIELD, ASSIGNMA, IONTRANS, USRBDX).
  **The input has not been run in real FLUKA yet.** It was not compared with the manual of the CERN version.
- Check every card against the FLUKA manual before a FLUKA run. The file is a starting point, not a validated input.

## Status of the reader

The reader was tried against the layout in the CERN FLUKA course notes (USRBDX, USRTRACK and USRYIELD output, through
`usxsuw`/`ustsuw`/`usysuw`) and against one line of the `_sum.lis` of a real FLUKA run (USRYIELD, 250 MeV protons, ×4π = 0.17268
neutrons per proton). **It has not yet been tried against a whole real output file.** The reader compares the number of rows a block
announces with the number read and warns when they differ. Empty channels are not drawn on a logarithmic axis; their number is written under the graph. The binary `.bnn` file of `usbsuw` is not read; turn it into text with
Flair or `usbrea`.
