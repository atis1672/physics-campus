# Değişiklikler / Changelog

## Yayımlanmadı / Unreleased

- **"Uydur" yerine "uyarla" (pls-49):** eğrinin ölçümlere uydurulması için kullanılan sözcük her yerde "uyarla" oldu: ölçüm tablosundaki düğme "Eğri uyarla", rapor
  başlığı "Uyarlama", grafikler, deney föyleri ve kuram sayfaları. Bozuk okunan cümleler yeniden kuruldu. Komut araması, yazılı komutlar ve yardım
  "uydur"u da bulur; imla sınaması programın metinlerinde onu yakalar. Hesaplar değişmedi. /
  *The Turkish word for fitting a curve is now "uyarla" everywhere: the button of the measurement table, the report, graphs, worksheets and theory
  pages. The search and the typed commands still take the old word. English texts and the calculations are unchanged.*
- **"Arayer" ve "dedektör" tek yazım, görev çubuğunda programın simgesi (pls-48):** kristale çarpma deneyinde "ara yer" yerine "arayer" (interstitial);
  az geçen "detektör" ve "algılayıcı" yerine her yerde "dedektör". Arama ve komutlar eski yazımları da bulur, imla sınaması onları yakalar. Kaynak
  klasöründen açılan başlangıç ekranı ve laboratuvarlar Windows görev çubuğunda Python yerine kendi simgeleriyle görünür. Hesaplar değişmedi. /
  *One Turkish spelling each for interstitial ("arayer") and detector ("dedektör"); the search and the commands still take the older ones and the spelling
  test looks for them. Started from the source folder, the start screen and the laboratories show their own icons in the Windows taskbar instead of
  Python's. The calculations are unchanged.*
- **README'de ekran görüntüleri, küçük tema düzeltmesi (pls-47):** nüklit haritası, grafen bantları, lazer ve çarpışma (`docs/images/`). Tema, geri al / kes /
  kopyala simgeleri daha ekrana gelmeden değişirse simgelerin arkası eski temanın renginde kalıyordu; artık yeni temayı alır. /
  *Screenshots in the README (pls-47): nuclide chart, bands of graphene, laser and collision. If the theme changed before the undo / cut / copy icons
  first came on screen, they kept the background of the old theme; now they follow it.*
- **Türkçede ondalık virgül, tek yazımlı terimler (pls-46):** programın Türkçe gösterdiği bütün sayılar virgüllü: açıklamalar, formül satırları, bilgi
  kutusu, grafikler, 3B görünümün yazıları, tablolar, katalog, deney raporu, yöntem metni ve cevap anahtarı (0,5; listelerde "0,5; 1,0"). Hepsi tek
  yerden geçer: `lab_common/decimals.py`. Ayar kutularında 0,5 de 0.5 de okunur; araştırma modunun seri değerleri noktalı virgülle ayrılır.
  CSV, JSON ve .inp dosyaları, sürüm numaraları ve DOI'ler noktalı kaldı; İngilizce değişmedi. "kutuplanma" ("polarizasyon" yerine), "salınıcı" ("osilatör"
  yerine; aramada eskileri de bulunur), "yayıcılık" (emissivity), "alttaş" (substrate), "fisyon", "aktiflik" (kBq), "merkezî limit", 1 keV'e; hesaplanan sayıya gelen yanlış ekler
  ("55.9'ten") kalktı. İmla sınaması artık Türkçe cümlede ondalık noktayı ve bu ekleri de yakalar. Ising deneyinin sınır notu düzeltildi: sonsuz iki boyutlu
  örgüde mıknatıslanma T_c'de sıçramaz, sürekli olarak sıfıra iner. Hesaplar değişmedi.
  Test: `tests/test_decimals.py`. /
  *Decimal comma in Turkish, terms in one spelling (pls-46): every number the program shows in Turkish has a comma: explanations, formula lines, the
  information box, graphs, the words of the 3D view, tables, the catalogue, the experiment report, the methods text and the answer key. All go through
  `lab_common/decimals.py`. The setting boxes read 0,5 and 0.5; the series values of research mode are separated by semicolons in Turkish (in
  English by commas, as before). CSV, JSON and .inp files, version numbers and DOIs keep the point, and English texts do not change, except the note of the Ising experiment:
  the magnetisation of the infinite two-dimensional lattice falls continuously to zero at T_c and does not jump. The calculations are unchanged.*
- **İmla ve basit gramer sınaması (pls-45):** `tests/test_language.py` laboratuvarların gösterdiği bütün Türkçe ve İngilizce metinleri okur (Rusça
  eklenince onu da): bilinmeyen sözcükte, ayrı/bitişik yazım, ek uyumu, sen/siz, "boy" yerine "boyut", yinelenen sözcük gibi yanlışlarda durur; dosyayı,
  satırı ve metni yazar. Terimler `tests/language/` içindeki listelerdedir. Sözlükler (hunspell) yalnız sınama makinesine kurulur, programa girmez. İlk
  taramada bulunanlar düzeltildi: dalga boyu, yarı iletken, manyetik, MeV'de, iristen, dairesele, çekirdeğin boyutu, sonlu boyut etkileri. Hesaplar
  değişmedi. /
  *Spelling and simple grammar test (pls-45): reads every Turkish and English text the laboratories show (Russian once there is any) and stops on an
  unknown word or a clear mistake, naming file, line and text. Terms are listed in `tests/language/`. The dictionaries (hunspell) are installed on the
  test machine only. The mistakes of the first run are corrected. The calculations are unchanged.*
- **Açık listede Ctrl+A / Ctrl+C (pls-44):** açılır bir liste açıkken bu tuşlar hata veriyordu; deneyleri etkilemiyordu. Yeni sınama `tests/test_every_widget.py` bütün laboratuvarların sekme ve pencerelerinde tekerleği, tuşları, tıklamaları, düğmeleri ve listeleri dener. / Ctrl+A and Ctrl+C in the open list of a combo box reported an error; no experiment was affected. A new test goes over every widget of the laboratories with the wheel, keys, clicks, buttons and lists.
- **Ayarlar, açıklamalar, eğitmen modu, her programda olması gerekenler (pls-43):** soldaki her ayar kendi satırında; birimi kutunun sağında ayrı
  bir sütunda, %125 ölçekte ve en büyük yazıda da alta düşmez. Kutunun yanına sığmayan liste adının altına geçer, uzun adı hep bütün görünür. Üzerine gelince ne olduğu, birimi, kabul edilen aralık ve ilk değeri yazar. Seyrek
  değişen ayarlar "Gelişmiş" altında katlı; ilk değerinden farklı olan varsa düğme sayısını söyler. Kısa ekranda ayarlar kayar, sonuçlara hep yer
  kalır. Cevap anahtarı yalnız **eğitmen modunda** görünür (Görünüm → Eğitmen modu; kapalı gelir, program kapanınca kapanır, isteğe bağlı PIN).
  Tohum tek satırda; güvenlik uyarısı ayarlar kayarken de görünür. Başlat simgesi yeşil. Başlangıç ekranında kartın tamamı düğmedir (Tab ve Enter ile de).
  Kaydedilmemiş ölçümler varken kapatma, yeni deney ve dosya açma önce sorar. Ölçüm tablosunda geri al ve ileri al. Pencerenin yeri ve boyutu
  hatırlanır. Ayarların dizilişi kaydırma çubuğunun gelip gitmesine bağlı değildir; bağlı olsaydı pencere bazı yazı tiplerinde donardı. Sonucu sıfıra çok yakın uydurmalarda belirsizlik okunur yazılır: "(9 ± 1200000000000000)e-16" yerine "0.00 ± 0.12". Hesaplar
  değişmedi. Test: `tests/test_form.py`, `tests/test_layout_rest.py`, `tests/test_instructor.py`. /
  *Settings, explanations, instructor mode and what every program has (pls-43): each setting at the left has a row of its own, with its unit in a
  column right of the box that never drops below it, at 125 % and with the largest text too. A list without room beside its name goes below it, so its longest entry is always whole. Resting on it tells what it is, its unit, the accepted
  range and its first value. Rarely changed settings are folded under "Advanced", which says how many differ from their first value. On a low screen
  the settings scroll and the results keep their room. The answer key is there only in instructor mode (View → Instructor mode; off at first, off when
  the program closes, optional PIN). The seed takes one row; the safety line stays in sight while the settings scroll. The Start icon is green. On the
  start screen the whole card is the button (Tab and Enter work too). Closing, a new experiment and opening a file ask first when there are unsaved measurements. Undo and redo in the
  measurement table. The place and size of the window are remembered. The layout of the settings does not depend on the scroll bar coming and going; if it did, the window would freeze with some fonts. A fitted value of about zero is written legibly with its uncertainty: "0.00 ± 0.12"
  instead of "(9 ± 1200000000000000)e-16". The calculations are unchanged.*
- **Yeni pencere: menüler, tek satır düğme, geri alma, komut paleti (pls-42):** her laboratuvarda altı menü (Dosya, Düzen, Deney, Laboratuvar,
  Görünüm, Yardım) ve çizilmiş simgelerle tek satır düğme: yeni, aç, kaydet, geri al, ileri al, Başlat (F5), Durdur (Shift+F5), Ölçüm,
  Geçmiş, Araştırma, mikrofon, komut arama; her düğmenin açıklaması ve tuşu üzerine gelince görünür. Ayarlarda geri ve ileri alma
  (Ctrl+Z, Ctrl+Y) her sekmede ayrı çalışır; ölçüm tablosuna, koşu geçmişine, dosyalara ve süren hesaba dokunmaz. Kes, kopyala, yapıştır
  Düzen menüsünde. Alttaki komut satırının yerini **komut paleti** aldı (Ctrl+K, Ctrl+Shift+P): menü komutlarını, sekmeleri ve deneyleri
  Türkçe ya da İngilizce adıyla bulur, yazılan cümleleri eskisi gibi uygular; sesli komut aynı. Kataloğun tuşu Ctrl+Shift+K oldu. Laboratuvar
  menüsü öbür laboratuvarları açar. Dil, tema, yazı boyutu ve tam ekran Görünüm menüsünde; dil değişince yazılan ayarlar kalır, tema koşuyu
  durdurmaz. Alt satırda durum, tohum ve TR | EN. "Işıma" görüntü seçeneğinin adı "Parlama efekti" oldu (yalnız görüntü). Grafik büyütme düğmesi
  ⤢ simgesiyle çizilir; koyu temada mavi eğriler açıldı; eksen birimi büyütme düğmesinin altında kalmaz. Hesaplar değişmedi.
  Test: `tests/test_window.py`. /
  *The new window: menus, one row of buttons, undo, command palette (pls-42): every laboratory has six menus (File, Edit, Experiment,
  Laboratory, View, Help) and one row of buttons with drawn icons: new, open, save, undo, redo, Start (F5), Stop (Shift+F5), Measure, History,
  Research, microphone, command search; each button explains itself, with its key, under the mouse. Undo and redo of the settings (Ctrl+Z,
  Ctrl+Y) work in every tab by itself and leave the measurement table, the run history, files and a running calculation alone. Cut, copy
  and paste are in the Edit menu. The **command palette** (Ctrl+K, Ctrl+Shift+P) takes the place of the command line at the bottom: it finds the commands of
  the menus, the tabs and the experiments by their Turkish or English name and does typed sentences as before; voice commands are unchanged.
  The catalogue's key is now Ctrl+Shift+K. The Laboratory menu opens the other laboratories. Language, theme, text size and full screen are
  in the View menu; a change of language keeps what was typed, a change of theme does not stop a run. The bottom line shows the state, the seed
  and TR | EN. The display option "glow" is now "Glow effect" (display only). The button that enlarges a graph has the icon ⤢; blue curves are
  lighter in the dark theme; the unit of an axis no longer lies under that button. No calculation changed.*

## 1.1.0 (2026-12-27)

**Özet / Summary.** 1.1.0, Physics Campus'un eğitim ve araştırma sürümüdür. Dört yeni laboratuvar (İstatistiksel Fizik ve
Termodinamik, Kuantum Fiziği, Katıhal Fiziği, Plazma Fiziği), Nükleer ve Parçacık Fiziği laboratuvarında yeni sekmeler (beta ve gama
bozunması, NaI ve HPGe gama spektrumları, elektron saçılması, nötrino salınımı, TURNA dedektör tasarımı, elektron linakı), bütün
laboratuvarlarda ölçüm tablosu ve üç düzeyli rehberli deneyler, Optik dışındakilerde araştırma modu (parçacık laboratuvarının beş sekmesinde), FLUKA'ya isteğe bağlı dosya köprüsü. Kristal sayfası
artık ase istemez. **v1.0.0'ın bir hatası düzeltildi:** Maddeden geçiş sekmesinde foton sonuçları yanlıştı (aşağıda pls-12); v1.0.0
ile foton demetlerinden alınmış sonuçları bu sürümle yeniden hesaplayın. Satırlardaki "pls-N" etiketi değişikliğin yama numarasıdır. /
*1.1.0 is the teaching and research release of Physics Campus. Four new laboratories (Statistical Physics and Thermodynamics,
Quantum Physics, Solid State Physics, Plasma Physics), new tabs in the Nuclear and Particle Physics laboratory (beta and gamma decay,
NaI and HPGe gamma spectra, electron scattering, neutrino oscillation, TURNA detector design, an electron linac), a measurement
table and guided experiments at three levels in every laboratory, research mode in all but Optics (in five tabs of the particle laboratory), and an optional file bridge to FLUKA. The Crystal
tab no longer needs ase. **An error of v1.0.0 is fixed:** photon results in the Matter tab were wrong (pls-12 below); recompute with
this version any result taken from photon beams in v1.0.0. The "pls-N" label on each line is the number of the patch.*

- **Grafiği büyütme düğmesi (pls-39):** pencerenin altındaki üç grafiğin sağ üst köşesinde □ düğmesi var: grafik, 3B görünümün ve öteki iki
  grafiğin yerini alır; aynı düğme ya da Esc eski boyuna döndürür. Koşu, yakınlaştırma ve seçili nokta korunur. Çekirdekler sekmesindeki
  izobar grafiğinde sıvı damla eğrisinin altı artık kesilmez (292 kütle sayısının 106'sında kesiliyordu; değerler doğruydu).
  Test: `tests/test_enlarge.py`. /
  *A button that enlarges a graph (pls-39): the three graphs at the bottom of the window have a □ button in the upper right corner. The
  graph takes the place of the 3D view and of the other two; the same button or Esc brings it back. The run, the zoom and the picked
  point stay. In the isobar graph of the nuclei tab the lower part of the liquid-drop curve is no longer cut (it was for 106 of 292 mass
  numbers; the values were right).*
- **Yazar mührü ve Yardım penceresinin işaretçisi (pls-38):** yalnız yazarların bildiği bir cümlenin SHA-256 özeti `lab_common/version.py`,
  README ve Yardım penceresinin "Programın kullanımı" konusunda durur; programda işlevi yoktur. Yardım penceresinde ↔ işaretçisi ayırma çizgisinden çıkınca
  kalmaz. Test: `tests/test_help.py`, `tests/test_packaging.py`. /
  *Seal of the authors and the pointer of the Help window (pls-38): the SHA-256 of a sentence known only to the authors is in
  `lab_common/version.py`, the README and Help → Using the program; it does nothing in the program. In the Help window the ↔ pointer no
  longer stays after it has left the divider.*
- **FLUKA girdisine demet yayılımı, genişlik, manyetik alan, α ve ¹²C (pls-37):** Maddeden geçiş sekmesine iki alan eklendi: demetin enerji
  yayılımı (σ, %) ve genişliği (σ, mm); araştırma modunda da taranır. FLUKA girdisi bunları `BEAM`'e (laboratuvarın kinetik enerji σ'sı
  momentum FWHM'sine çevrilerek), alanı `MGNFIELD` ve `ASSIGNMA`'ya, α'yı `4-HELIUM`, ¹²C'yi `HEAVYION` ve `HI-PROPE` ile yazar. Kartlar
  INFN'nin 2025 kılavuzundan okundu; ¹²C'nin enerji yayılımı kılavuzda açık olmadığı için `* NOTE:` olarak kalır. Yazılan girdi henüz
  gerçek FLUKA ile çalıştırılmadı. TARLA için bir sayfalık deneme notu: `docs/TARLA_TRIAL_TR.md`. Test: `tests/test_fluka.py`. /
  *Beam spread, width, magnetic field, α and ¹²C in the FLUKA input (pls-37): the Through matter tab has two new fields, the energy spread
  (σ, %) and the width (σ, mm) of the beam, also for sweeps in research mode. The FLUKA input writes them into `BEAM` (the lab's σ of the
  kinetic energy turned into the FWHM of the momentum), the field into `MGNFIELD` and `ASSIGNMA`, α as `4-HELIUM`, ¹²C as `HEAVYION` with
  `HI-PROPE`. The cards were read in INFN's manual of 2025; the energy spread of ¹²C stays a `* NOTE:` because the manual leaves it open.
  The input has not been run in real FLUKA yet. A one-page trial note for TARLA: `docs/TARLA_TRIAL_EN.md`. Test: `tests/test_fluka.py`.*
- **Parçacık laboratuvarında dört sekmeye araştırma modu (pls-36):** Maddeden geçiş, Dedektör tasarımı (izleme, kalorimetre, uçuş
  süresi), Hızlandırıcı ve Işık kaynakları (dipol, ondülatör, akromat halkası, FEL, plazma) sekmelerinin on deneyi de araştırma modunda:
  Deney → Araştırma modu ya da `launch_particle_lab.py --research girdi.json` (bu komut satırı daha önce yoktu, linak da artık buradan
  koşar). Her deney ölçtüğünü hatasıyla verir ve bağımsız bir sonucun yanına koyar: CSDA menzili ve exp(−μx), PDG'nin sağanak formülü,
  izin kovaryans formülü, gama profilinin integrali, ince mercek formülleri ve kova yüksekliği, K₅/₃ akısı ve Bessel formülü, MAX IV'ün
  yayımlanan değerleri, FEL'in dağınım bağıntısı, plazma dalgasının hareket sabiti. Farklar yöntem metninde yazılıdır (ör. sağanak doruğu
  PDG'den 0,3–0,6 X₀ önde, MAX IV emitansı %14 küçük). Grafiklerde karşılaştırma eğrisi kendi adıyla ve serinin her değeri için ayrı
  çizilir. Kalan sekmeler ve Optik 1.2.0'a kaldı. Test: `tests/test_studies.py`; yöntemler `PARTICLE_LAB.md`. /
  *Research mode in four tabs of the particle laboratory (pls-36): all ten experiments of Through matter, Detector design (tracking,
  calorimetry, timing), Accelerator and Light sources (dipole, undulator, achromat ring, FEL, plasma) have research mode: Experiment →
  Research mode, or `launch_particle_lab.py --research input.json` (this command line did not exist before; the linac now runs from it
  too). Each experiment gives what it measures with its error, next to an independent result: the CSDA range and exp(−μx), the PDG's
  shower formula, the covariance formula of the track, the integral of the gamma profile, thin-lens formulas and the bucket height, the
  K₅/₃ flux and the Bessel formula, the published values of MAX IV, the FEL dispersion relation, the constant of motion of the plasma
  wave. The differences are written in the methods text (for example the shower maximum 0.3–0.6 X₀ before the PDG's, the emittance of
  MAX IV 14 % smaller). In the charts the comparison has its own name and one line for each value of the series. The other tabs and
  Optics are left for 1.2.0. Test: `tests/test_studies.py`; methods in `PARTICLE_LAB.md`.*
- **Koşu geçmişi ve karşılaştırma (pls-35):** Deney → Koşu geçmişi ve karşılaştırma (Ctrl+G). Kullanıcının başlattığı her koşu
  ayarları, tohumu, zamanı, süresi, durumu (bitti, durduruldu, hata), program sürümü, grafikleri, tablosu ve sonuç metniyle saklanır;
  sekmenin açılınca kendi gösterdiği örnek koşu sayılmaz. Bir koşuya dönülür ya da aynı deneyin iki veya üç koşusu üst üste çizilir;
  fark ortak x aralığında alınır, x noktaları farklıysa doğrusal ara değerleme yapıldığı ekranda yazar, çubuk sınırları farklı
  histogramlar ve tek değerli olmayan eğriler çıkarılmaz. Kayıt `~/.physics_campus/runs/<laboratuvar>/<koşu>/` klasöründedir:
  `manifest.json` (biçim numaralı; ayarlar deney dosyasının içeriğidir, ikinci bir biçim yoktur), `graphs.json`, `data.csv`,
  `info.txt`. Tanınmayan alanlar atlanır, daha yeni bir sürümün kaydına dokunulmaz. Laboratuvar başına son 50 koşu durur; ölçüm
  tablosu, tahminler ve öğrenci numarası saklanmaz. Test: `tests/test_history.py` (altı laboratuvarın her sekmesi ve deneyi). /
  *Run history and comparison (pls-35): Experiment → Run history and comparison (Ctrl+G). Every run that the user starts is kept with
  its settings, seed, time, duration, status (done, stopped, failed), program version, graphs, table and result text; the example a
  tab shows when it is opened is not a run. Go back to a run, or draw two or three runs of the same experiment over each other; the
  difference is taken over the common x range, the window says when it had to interpolate linearly because the x points differ, and
  histograms with other bar edges and curves that are not single-valued are not subtracted. The record is in
  `~/.physics_campus/runs/<laboratory>/<run>/`: `manifest.json` (with a schema number; the settings are the content of an experiment
  file, there is no second format), `graphs.json`, `data.csv`, `info.txt`. Unknown fields are ignored and the record of a newer
  version is left alone. The last 50 runs of each laboratory are kept; the measurement table, predictions and the student's number
  are not. Test: `tests/test_history.py` (every tab and experiment of the six laboratories).*
- **Etkileşimli grafikler (pls-34):** Altı laboratuvarın bütün grafiklerinde tekerlekle yakınlaştırma (eksenin üstünde ya da Shift/Ctrl
  ile yalnız o eksen), sürükleyerek kaydırma, çift tıklamayla bütün grafiğe dönme; fare bir noktanın üstüne gelince verideki değer
  (varsa belirsizliğiyle) okunur, tıklanan noktanın değeri ekranda kalır. Sağ tıklama ya da köşedeki üç nokta menüyü açar: eksenleri
  logaritmik ya da doğrusal yapma ve noktayı ölçüm tablosuna ekleme. Logaritmik eksende gösterilemeyen sıfır ve negatif değerler
  artık küçük bir pozitif sayıyla değiştirilmiyor: eğri alt kenara iner ve grafik kaç nokta olduğunu yazar. Eğriler grafiğin kenarında
  bükülmüyor, kesiliyor. Dar grafikte uzun başlık küçülür, uzun ad alt satırda sürer; Yardım penceresi 1024 × 768 ekrana sığar. Yardım'da "Grafikler" bölümü.
  Test: `tests/test_plotview.py` (altı laboratuvarın her sekmesi ve deneyi). /
  *Interactive graphs (pls-34): in every graph of the six laboratories the wheel zooms (over an axis, or with Shift/Ctrl, only that
  axis), dragging moves, a double click brings the whole graph back; over a point the value in the data is read (with its uncertainty
  if it has one), and a clicked point keeps its value on the screen. The right button or the three dots in the corner open a menu:
  logarithmic or linear axes, and adding the point to the measurement table. Zero and negative values, which a logarithmic axis cannot
  show, are no longer replaced by a small positive number: the curve runs down to the lower edge and the graph says how many points
  there are. Curves are cut at the edge of a graph instead of being bent along it. In a narrow graph a long title gets smaller and a
  long name goes on in the next row; the Help window fits a 1024 x 768 screen. The Help has a section "Graphs". Test: `tests/test_plotview.py` (every tab and
  experiment of the six laboratories).*
- **Yardım: fizik ve matematik altyapısı (pls-32):** Altı laboratuvarın her sekmesi ve her deney türü için Yardım → Fizik ve
  matematik altyapısı (F1): model ve varsayımlar, denklemler (simgeler ve birimleriyle), türetmenin ana adımları, programın sayısal
  yöntemi ve hatası, geçerlilik sınırı, kaynaklar; Türkçe ve İngilizce, aranabilir. F1 açık sekmenin ve seçili deney türünün
  bölümünde açılır. Denklemlerin yanındaki sarı ⚠ satırları modelin bilerek konmuş sınırlarıdır. Optikte ikinci harmonik
  bölümleri her kristal için programın kendi eşleşme açılarını verir. Ayrıca "Programın kullanımı" konusu (Yardım penceresi). Yardım
  aramasında Tk 8.6'yı çökerten bir durum (🎤 işareti olan metinde büyük-küçük harf duyarsız arama) önlendi. Grafen 3B resminde
  etiketler bazı açılarda üst üste biniyordu: artık biri bir satır kayar. Plazma "Soğuk plazmada dalgalar" grafiğinde grafik dışına düşen noktalar bazı Python/Tk sürümlerinde pencere hatası veriyordu; artık çizilmeden bırakılır. İngilizce metinlerde kalan Türkçe sözcükleri bir test
  yakalar. / *Help: physics and mathematics (pls-32): for every tab and kind of experiment of the six laboratories, Help →
  Physics and mathematics (F1): model and assumptions, equations (with symbols and units), the main steps of the derivation, the
  program's numerical method and its error, limits of validity, sources; Turkish and English, searchable. F1 opens at the section
  of the open tab and the chosen kind. Yellow ⚠ lines beside the equations are deliberate limits of the model. In Optics the
  second-harmonic sections give the program's own phase-matching angles for each crystal. Also a topic "Using the program" (the
  Help window). A case that crashed Tk 8.6 in the Help search (a case-insensitive search in text holding the 🎤 sign) is avoided.
  In the graphene 3D picture labels covered each other at some angles: now one moves by a line. In the Plasma "Waves in a cold plasma" graph, points that fall off the graph gave a window error with some Python/Tk versions; they are now left out. A test catches Turkish words left
  in English texts.*
- **Grafikler (pls-33):** Katıhal Fiziği: Kronig–Penney resmindeki zamanla değişen |ψ|² bir fizik hatasıydı (Bloch durumu
  durağandır) ve kaldırıldı; |ψ|² durgun, ince çizgi Re ψ e^(−iEt/ħ) ile döner. Grafende iki bant E±(k) fareyle döndürülen 3B
  yüzeydir, Dirac konileri K'de. SSH zincirinde 1. atoma konan elektronun yayılışı kesin hesaplanır: t₁ < t₂'de bir kısmı kenarda
  kalır (t₁/t₂ = ½'de 0,703, test), t₁ > t₂'de dağılır. Plazma Fiziği: yörüngeler döndürülebilir 3B sahne (iz zaman sırasıyla, B,
  E, ∇B okları, şişede alan çizgileri ve bobinler). 3B görünüm opak yüzeyleri uzaktan yakına çizer. Dört yeni laboratuvarın
  açık ve koyu zemin için yazılı logoları `docs/logo` içinde. SSH kenar durumu grafiğinde sıfırları gizleyen 1e-16 tabanı kaldırıldı. /
  *Graphics (pls-33): Solid State Physics: the time-varying |ψ|² in the Kronig–Penney picture was a physics error (a Bloch state is
  stationary) and is removed; |ψ|² stands, a thin line Re ψ turns as e^(−iEt/ħ). Graphene's two bands E±(k) are a 3D surface
  turned with the mouse, the Dirac cones at K. In the SSH chain an electron put on atom 1 spreads, computed exactly: for t₁ < t₂
  part of it stays at the edge (0.703 for t₁/t₂ = ½, tested), for t₁ > t₂ it spreads. Plasma Physics: the orbits are a rotatable
  3D scene (the trail in the order of time, arrows for B, E and grad B, field lines and coils in the bottle). The 3D view draws
  opaque surfaces far to near. Lettered logos of the four new laboratories for light and dark ground are in `docs/logo`. The 1e-16
  floor that hid zeros in the SSH edge-state graph is removed.*
- **Küçük ekranlar ve testler (pls-31):** Başlangıç ekranı kaydırmasız olarak 1024 × 768 ekrana da sığar (%100 ve %125 ölçek):
  pencere taşarsa resimler, yazılar ve boşluklar kademe kademe küçülür, kartlar ekranın genişliğine göre sarılır, yazı kısaltılmaz.
  3B resimler yazı tipini her çizimde yeniden aramaz (Linux'ta her çizimde yazı tipi klasörleri taranıyordu); testler ve
  laboratuvarlar bu yüzden hızlanır. Hata ayıklama için `… console` ile başlatılan programlar kalan argümanları (`--lab`,
  `--selftest` gibi) iletir. Ayarlar'daki tema seçeneği Linux ve macOS'ta "Sisteme uy" adını taşır. GitHub testleri her işletim
  sisteminde dört paralel parçada çalışır (`tests/run_all.py --part k/4`); her test dosyası tam bir parçadadır. /
  *Small screens and tests (pls-31): the start screen fits a 1024 x 768 screen without scrolling (100 % and 125 %): if the window
  would overflow, pictures, type and padding get smaller step by step and the cards wrap to the screen's width; no text is cut. 3D
  pictures no longer look the font up on every drawing (on Linux every drawing searched the font folders), so tests and
  laboratories are faster. Programs started with `… console` for debugging pass on the other arguments (`--lab`, `--selftest`).
  The theme choice in Settings is called "Follow system" on Linux and macOS. GitHub runs the tests in four parallel parts on each
  operating system (`tests/run_all.py --part k/4`); every test file is in exactly one part.*
- **İsteğe bağlı FLUKA köprüsü (pls-29):** Nükleer ve Parçacık Fiziği laboratuvarında Dosya → FLUKA (isteğe bağlı). Maddeden geçiş
  sekmesinin deneyi bir FLUKA girdisine yazılır (serbest biçim, ad tabanlı geometri, FLUKA'nın önceden tanımlı malzemeleri, USRBIN
  enerji bırakımı ve USRBDX akıları; yazılmayan alan, yayılım ve genişlik dosyada not edilir). FLUKA'nın `_tab.lis` ve `_sum.lis`
  sonuçları bir pencerede açılır (dedektör, blok, grafik, CSV) ya da komut satırında okunur (`--fluka-read`). FLUKA pakete girmez;
  okuyucu ders notlarındaki düzene ve gerçek bir `_sum.lis` satırına göre denendi, bütün bir gerçek çıktıyla henüz denenmedi.
  Test: `tests/test_fluka.py`; belge `FLUKA_BRIDGE.md`. /
  *Optional FLUKA bridge (pls-29): File → FLUKA (optional) in the Nuclear and Particle Physics lab. The experiment of the Matter tab
  is written into a FLUKA input (free format, name-based geometry, FLUKA's pre-defined materials, USRBIN energy deposition and
  USRBDX fluences; a field, spread and width that are not written are noted in the file). FLUKA's `_tab.lis` and `_sum.lis` results
  open in a window (detector, block, graph, CSV) or on the command line (`--fluka-read`). FLUKA is not in the package; the reader was
  tried against the layout of the course notes and one real `_sum.lis` line, not yet against a whole real output. Test:
  `tests/test_fluka.py`; document `FLUKA_BRIDGE.md`.*
- **Yeni laboratuvar: Plazma Fiziği (pls-28):** Altıncı laboratuvar, kendi kartı, simgesi ve programıyla (`Plasma_Physics_Lab.bat`).
  İki sekme. Yörüngeler: göreli Boris itici ile düzgün alanda dönme (kesin sarmal ve ikinci mertebe hata), E×B sürüklenmesi (E/B ve
  kesin trokoid), ∇B sürüklenmesi (birinci mertebe kuram), manyetik ayna (zıplama süresi, dönüş noktası, kayıp konisi, μ'nün
  korunması). Dalgalar ve perdeleme: Debye perdelemesi sonlu farklar ve Newton ile (Gouy–Chapman, Grahame), soğuk mıknatıslı plazmada
  iki dalga dielektrik tensörün özdeğerleriyle (Appleton–Hartree), iki akım kararsızlığı bir boyutlu elektrostatik PIC koduyla
  (doğrusal kuramın büyüme hızı). Araştırma modu yedi deneyde, dört rehberli deney üç düzeyiyle, katalog, öz-sınama. Test:
  `tests/test_plasma.py`; yöntemler `PLASMA_LAB.md`. `SOLID_LAB.md`'deki 1B Debye düşük sıcaklık katsayısı düzeltildi: (π²/3)T/θ_D
  (program doğru hesaplıyordu, yalnız belge yanlıştı). /
  *New laboratory: Plasma Physics (pls-28): the sixth laboratory, with its own card, icon and program (`Plasma_Physics_Lab.bat`).
  Two tabs. Particle orbits: the relativistic Boris push for gyration in a uniform field (the exact helix and the second-order error),
  the E×B drift (E/B and the exact trochoid), the grad-B drift (first-order theory), the magnetic mirror (bounce period, turning
  point, loss cone, μ kept). Waves and shielding: Debye shielding by finite differences and Newton (Gouy–Chapman, Grahame), the two
  waves of a cold magnetised plasma from the eigenvalues of the dielectric tensor (Appleton–Hartree), the two-stream instability in a
  one-dimensional electrostatic PIC code (the growth rate of linear theory). Research mode in seven experiments, four guided
  experiments with their three levels, catalogue, self test. Test: `tests/test_plasma.py`; methods in `PLASMA_LAB.md`. The
  low-temperature coefficient of 1D Debye in `SOLID_LAB.md` is corrected to (π²/3)T/θ_D (the program computed it right; only the
  document was wrong).*
- **Yeni laboratuvar: Katıhal Fiziği (pls-27):** Beşinci laboratuvar, kendi kartı, simgesi ve programıyla
  (`Solid_State_Physics_Lab.bat`). İki sekme. Fononlar: tek ve iki atomlu zincirin dağınımı dinamik matrisin özdeğerlerinden, kapalı
  formüllerle karşılaştırılarak; durum yoğunluğu, ısı sığası (1B Debye ve Dulong–Petit ile), sonlu zincirin kipleri. Elektron bantları:
  Kronig–Penney düzlem dalga açılımıyla, cos(ka) = f(E) koşulunun kesin kökleriyle karşılaştırılarak; neredeyse serbest elektron
  kestirimi; grafende sıkı bağ, Dirac konisi, Fermi hızı ve sıfır yakınındaki doğrusal durum yoğunluğu; iki atlamalı zincirde (SSH)
  uç durumları. Araştırma modu altı deneyde, dört rehberli deney üç düzeyiyle, katalog, öz-sınama. Ortak çizim modülü
  `lab_common/scene.py`'ye taşındı. Test: `tests/test_solid.py`; yöntemler `SOLID_LAB.md`. /
  *New laboratory: Solid State Physics (pls-27): the fifth laboratory, with its own card, icon and program
  (`Solid_State_Physics_Lab.bat`). Two tabs. Phonons: dispersion of the monatomic and the diatomic chain from the eigenvalues of the
  dynamical matrix, compared with the closed formulas; density of states, heat capacity (against 1D Debye and Dulong–Petit), modes of
  a finite chain. Electron bands: Kronig–Penney by a plane-wave expansion, compared with the exact roots of cos(ka) = f(E); the nearly
  free electron estimate; graphene by tight binding, the Dirac cone, the Fermi velocity and the linear density of states near zero;
  end states of the chain with two hoppings (SSH). Research mode in six experiments, four guided experiments with their three
  levels, catalogue, self test. The shared drawing module moved to `lab_common/scene.py`. Test: `tests/test_solid.py`; methods in
  `SOLID_LAB.md`.*
- **Yeni laboratuvar: Kuantum Fiziği (pls-26):** Dördüncü laboratuvar, başlangıç ekranında kendi kartı ve simgesiyle, ayrı program
  olarak (`Quantum_Physics_Lab.bat`, Windows kurulumunda "Quantum Physics Lab"). İki sekme. Bağlı durumlar: sonsuz ve sonlu kuyu,
  harmonik salınıcı, çift kuyu, Morse (H₂, ölçülmüş D_e ve ω_e ile) ve doğrusal duvar; düzeyler sonlu farklarla (iki ızgara ve
  Richardson, kesin sonuçlardan 10⁻⁹ düzeyinde), dalga fonksiyonları, (ψ₀ + ψ₁)/√2'nin zamanla salınımı kapalı biçimde ve
  Crank–Nicolson ile. Tünelleme: dikdörtgen engel aktarım matrisiyle kapalı formülün yanında, çift engelde rezonans, genişlik ve
  Breit–Wigner, Gauss dalga paketi Crank–Nicolson ile ve geçen payın T(E) ortalamasıyla karşılaştırılması. Her sekmede "Hesap: …
  Gösterim: …" satırı; araştırma modu dokuz deneyde; dört rehberli deney üç düzeyiyle; katalogda kesin sonuçlar ve kaynakları;
  öz-sınama ve pencere sınaması. Test: `tests/test_quantum.py`; yöntemler `QUANTUM_LAB.md`. /
  *New laboratory: Quantum Physics (pls-26): the fourth laboratory, with its own card and icon on the start screen, as a separate
  program (`Quantum_Physics_Lab.bat`, "Quantum Physics Lab" in the Windows installation). Two tabs. Bound states: infinite and
  finite wells, harmonic oscillator, double well, Morse (H₂, with the measured D_e and ω_e) and a linear wall; levels by finite
  differences (two grids and Richardson, within about 10⁻⁹ of the exact results), wave functions, how (ψ₀ + ψ₁)/√2 moves in time in
  closed form and by Crank–Nicolson. Tunnelling: a rectangular barrier by transfer matrices next to the closed formula, resonance,
  width and Breit–Wigner in a double barrier, a Gaussian wave packet by Crank–Nicolson with its transmitted part compared with T(E)
  averaged over it. Every tab has its "Calculation: … Picture: …" line; research mode in nine experiments; four guided experiments
  with their three levels; exact results and their sources in the catalogue; self test and window test. Test:
  `tests/test_quantum.py`; methods in `QUANTUM_LAB.md`.*
- **pyproject.toml istatistik laboratuvarını da paketliyor (pls-26):** `pip install` ile kurulumda `stat_lab` ve başlatıcısı eksikti;
  şimdi o da, kuantum laboratuvarı da pakette. / *pyproject.toml packages the statistical lab too (pls-26): an installation with
  `pip install` left out `stat_lab` and its launcher; now it and the quantum lab are in the package.*
- **Nükleer ve Parçacık Fiziği laboratuvarı, yeni sekme: Linak (pls-25):** Hızlandırıcı grubunda. Üç deney: RF kovukları (TESLA
  tipi 9 hücreli 1,3 GHz süperiletken kovuklarda her elektron duran dalga alanında izlenir; yavaş elektronun faz kayması, her
  kovuğun tepeye ayarlanması, enerji yayılımı ve hız demetlemesi; duran elektronlar sayılır), demet sıkıştırma (şikanda her
  elektronun yolu dipollerin kesin geometrisinden; R56, T566, cıvıltı, tepe akımı, doğrusal formülle karşılaştırma) ve kızılötesi
  FEL dalgaboyu (TARLA'nın U25 ve U90 ondülatörleri). TARLA ön ayarı yalnız yayımlanan değerlerle, kaynaklarıyla; site ile
  IPAC2019 ayrıldığında ikisi de verilir. Üç deney de araştırma modunda; parçacık laboratuvarı böylece araştırma modunu ilk kez
  sunuyor. Rehberli deney üç düzeyiyle; katalogda TARLA, TESLA kovuğu, U25 ve U90. Test: `tests/test_linac.py`. /
  *Nuclear and Particle Physics lab, new tab: Linac (pls-25):* in the Accelerators group. Three experiments: RF cavities (every
  electron tracked through the standing-wave field of TESLA-type nine-cell 1.3 GHz superconducting cavities; phase slip of slow
  electrons, each cavity set to its crest, energy spread and velocity bunching; stopped electrons counted), bunch compression
  (the path of every electron in a chicane from the exact geometry of the dipoles; R56, T566, chirp, peak current, compared with
  the linear formula) and the infrared FEL wavelength (TARLA's U25 and U90 undulators). The TARLA preset uses published values
  only, with their sources; where the website and IPAC2019 differ both are given. All three in research mode, the first research
  mode of the particle lab. A guided experiment with its three levels; TARLA, the TESLA cavity, U25 and U90 in the catalogue.
  Test: `tests/test_linac.py`.*
- **İdeal gaz sekmesinde Z'deki alan açıkça yazıldı (pls-25):** Z = PA/NkT'deki A, disk merkezlerinin ulaşabildiği alandır,
  (1 − σ)²; tüm kutuyla hesaplanan Z başka çıkar (N = 100, η = 0,3'te yaklaşık %12). Sekmenin varsayımlarına, STAT_LAB.md'ye ve
  rehberli deneye eklendi. `tests/test_ideal.py` reddedilen bir girdide artık 60 s beklemiyor. /
  *Ideal gas tab: the area in Z is stated (pls-25): the A in Z = PA/NkT is the area the centres of the disks can reach, (1 − σ)²;
  Z worked out with the whole box differs (about 12 % at N = 100, η = 0.3). Added to the tab's assumptions, STAT_LAB.md and the
  guided experiment. `tests/test_ideal.py` no longer waits 60 s after an input that is refused.*

- **İstatistiksel Fizik laboratuvarı, beşinci sekme: İdeal gaz (pls-24):** İki deney: sert disk gazı (birim kutuda olaya dayalı
  kesin moleküler dinamik, zaman adımı yok; Z = PA/NkT duvardan ve çarpışmaların virialinden hatasıyla, Henderson hal denklemi ve
  virial serisiyle karşılaştırma; Enskog çarpışma sıklığı; başta eşit hızların Maxwell dağılımına durulması) ve ısı makinesi
  çevrimi (Carnot, Otto, Diesel, Stirling; her bacakta W = ∫P dV sayısal, Q = ΔU + W, verim kapalı formülle; P–V ve T–S çizimleri;
  ΔS ve Clausius toplamı). İkisi de araştırma modunda (η taramasında hal denklemi, hacim oranı taramasında verim). İki rehberli
  deney üç düzeyiyle, katalogda virial katsayıları ve verim formülleri. Bu sekmeyle istatistik laboratuvarının planlanan beş
  sekmesi tamamlandı. Test: `tests/test_ideal.py`. /
  *Statistical Physics lab, fifth tab: Ideal gas (pls-24): two experiments: a hard-disk gas (exact event-driven molecular dynamics
  in the unit box, no time step; Z = PA/NkT from the walls and from the virial of the collisions with its error, compared with
  Henderson's equation of state and the virial series; the Enskog collision rate; equal starting speeds relaxing to the Maxwell
  distribution) and a heat-engine cycle (Carnot, Otto, Diesel, Stirling; W = ∫P dV numerically on each leg, Q = ΔU + W, the
  efficiency against the closed formula; P–V and T–S diagrams; ΔS and the Clausius sum). Both in research mode (the equation of
  state in a sweep of η, the efficiency in a sweep of the volume ratio). Two guided experiments with their three levels, the virial
  coefficients and the efficiency formulas in the catalogue. With this tab the five planned tabs of the statistical lab are done.
  Test: `tests/test_ideal.py`.*

- **İstatistiksel Fizik laboratuvarı, dördüncü sekme: Isı sığası (pls-23):** Üç deney: katı (Debye ve Einstein modelleri,
  metalde elektronik γT, birkaç elementin θ_D ve γ değerleri Kittel'den; C(T), C/T ve T², log–log çizimde T³ ve T yasaları);
  ölçüme uydurma (kullanıcının T, C, hata dosyası ya da programın örnek verisi; düşük T doğrusu C/T = γ + βT² ve bütün eğriye
  Debye + γT uydurması, θ_D ve γ hatalarıyla); iki düzey (Schottky tepesi, nüfuslar, entropi). Üçü de araştırma modunda (T³
  üssü ve θ_D, uydurma aralığının taraması, Schottky tepesi). Rehberli üç deney üç düzeyiyle, katalogda kesin sonuçlar.
  İki düzeyde entropi mutlaktır (soğukta ln g₀, sıcakta ln(g₀ + g₁)); düşük T doğrusu uydurulamazsa bütün eğri yine uydurulur ve
  nedeni yazılır; hatası 0 ya da negatif olan satırlar atlanır ve sayısı söylenir; Al ve Pb için süperiletkenlik notu.
  Hemen biten hesaplarda da animasyon oynar. Test: `tests/test_heat.py`. /
  *Statistical Physics lab, fourth tab: Heat capacity (pls-23): three experiments: the solid (Debye and Einstein models, the
  electronic γT of a metal, θ_D and γ of a few elements from Kittel; C(T), C/T against T², the T³ and T laws on a log–log plot);
  fit to a measurement (the user's T, C, error file or the program's example data; the low-T line C/T = γ + βT² and Debye + γT
  fitted to the whole curve, θ_D and γ with their errors); two levels (the Schottky peak, the populations, the entropy). All
  three in research mode (the T³ exponent and θ_D, a sweep of the fitting range, the Schottky peak). Three guided experiments
  with their three levels, the exact results in the catalogue. Calculations that finish at once also play their animation.
  For two levels the entropy is absolute (ln g₀ when cold, ln(g₀ + g₁) when hot); when the low-T line cannot be fitted the
  whole curve is still fitted and the reason is given; rows with an error of 0 or below are left out and counted; a note on
  superconductivity for Al and Pb.
  Test: `tests/test_heat.py`.*
- **Katalog penceresinin üst satırı dar ekranda taşıyordu (pls-23):** İstatistik laboratuvarında grup adları uzun olduğu için
  arama, grup ve kayıt sayısı satırı GitHub'ın Linux testinde (DejaVu yazı tipi, 125 %) pencereye sığmıyordu. Grup kutusu en çok
  24 karakter genişliğinde, açılan liste en uzun grup adına göre geniş; test artık pencerenin onda biri kadar pay istiyor. /
  *The top row of the catalogue window overflowed on a narrow screen (pls-23): with the statistical lab's long group names the row
  of search, group and entry count did not fit the window in GitHub's Linux test (DejaVu font, 125 %). The group box is at most
  24 characters wide and its list opens as wide as the longest group name; the test now asks for a tenth of the window to spare.*
- **Açılış ekranı GitHub'ın Windows'unda donuyordu (pls-23):** pls-22'den sonra `test_campus` ve kurulu programın `--guitest`'i
  windows-latest'te bitmedi. Kartların ve üst yazıların sarma genişliği `<Configure>` içinde pencerenin genişliğinden
  ayarlanıyordu; pencere de boyutunu bu yazılardan alıyordu. Ayrıca 1024 px'lik ekranda pencere 1059 px genişliğindeydi.
  Yeni `lab_common/wrapfit.py`: sarma yalnız boşta ve genişlik gerçekten değişince ayarlanır, pencere birkaç turda yazılara
  göre büyür (ekrandan geniş olmaz) ve sonra boyutu sabitlenir; parçacık laboratuvarının okuma penceresi de aynı yolu kullanır.
  Açılış ekranı testi ayrı süreçte süre sınırıyla çalışır ve boyut değişimlerini sayar; `--guitest` her laboratuvara süre sınırı
  koyar; iş akışı adımlarında süre sınırı var; sürüm iş akışı İstatistiksel Fizik Laboratuvarı'nı da sınar. Windows'ta
  doğrulanmadı: kesin sonucu GitHub gösterecek. /
  *The start screen hung on GitHub's Windows (pls-23): after pls-22, `test_campus` and `--guitest` of the built program did not
  finish on windows-latest. The wrap length of the cards and of the top texts was set from the window's width inside
  `<Configure>`, while the window took its size from those texts; on a 1024 px screen the window was also 1059 px wide. New
  `lab_common/wrapfit.py`: wraps change only from an idle call and only when the width really changes, the window grows for a
  few rounds to fit its texts (never wider than the screen) and then keeps its size; the particle lab's readout window uses it
  too. The start-screen test runs in its own process with a time limit and counts the size changes; `--guitest` gives every
  laboratory a time limit; the workflow steps have time limits; the release workflow also tests the Statistical Physics Lab.
  Not verified on Windows: GitHub will show the result.*
- **GitHub'ın yazı tipiyle (DejaVu) denetim (pls-23):** Isı sığasının uydurma notu DejaVu ile bilgi kutusundan taşıyordu,
  kısaltıldı; kara cisim çiziminin İngilizce başlığı kısaldı. / *Checked with GitHub's font (DejaVu) (pls-23): the heat-capacity
  fit note overflowed the info box with DejaVu and was shortened; the English title of the black-body plot is shorter.*

- **İstatistiksel Fizik laboratuvarı, üçüncü sekme: Kuantum dağılımları (pls-22):** Üç deney: ideal kuantum gazı (spinsiz
  Fermi–Dirac, Bose–Einstein ve Maxwell–Boltzmann gazı aynı yoğunlukta; μ, enerji, basınç, ısı sığası ve yoğuşan oran kendi
  Fermi–Dirac ve Bose–Einstein integralleriyle; Fermi gazında Sommerfeld açılımı yanında); tuzakta Bose yoğuşması (N bozonun
  kanonik bölüşüm fonksiyonu özyinelemeyle kesin, büyük kanonik toplam, termodinamik limit ve sonlu N terimi, ısı sığasının
  limiti); kara cisim ışıması (Planck yasası, Wien ve Stefan–Boltzmann, cismin rengi). Üçü de araştırma modunda (Sommerfeld
  eğimi, T_c'de C, sonlu N üssü, Stefan–Boltzmann üssü). Rehberli üç deney üç düzeyiyle, katalogda kesin sonuçlar kaynaklarıyla.
  Test: `tests/test_qstat.py`. /
  *Statistical Physics lab, third tab: Quantum distributions (pls-22): three experiments: the ideal quantum gas (spinless
  Fermi–Dirac, Bose–Einstein and Maxwell–Boltzmann gases at one density; μ, energy, pressure, heat capacity and the condensed
  fraction from our own Fermi–Dirac and Bose–Einstein integrals; the Sommerfeld expansion next to the Fermi gas); Bose
  condensation in a trap (the canonical partition function of N bosons exactly by recursion, the grand canonical sum, the
  thermodynamic limit and the finite-N term, the limit of the heat capacity); black-body radiation (Planck's law, Wien and
  Stefan–Boltzmann, the colour of the body). All three in research mode (the Sommerfeld slope, C at T_c, the finite-N exponent,
  the Stefan–Boltzmann exponent). Three guided experiments with their three levels, the exact results with their sources in
  the catalogue. Test: `tests/test_qstat.py`.*

- **İstatistiksel Fizik laboratuvarı, ikinci sekme: Rastgele yürüyüş ve difüzyon (pls-21):** Üç deney: 1B, 2B ve 3B'de
  yürüyücüler (⟨r²⟩ ve hatası, D = 1/(2d), bir koordinatın dağılımının Gauss'a yaklaşması, hepsi kesin değerlerle yan yana);
  başlangıca dönüş (Monte Carlo, kesin dönme olasılıkları yenileme denkleminden; Pólya'nın teoremi, 3B'de Watson'ın 0,340537'si);
  difüzyon denklemi (kendi Crank–Nicolson çözücüsü, soğuran ya da yansıtan uçlar, kesin çözüm görüntüler yöntemiyle, sapma ve
  ∫u dx). Üçü de araştırma modunda (difüzyon üssü, dönme oranları χ², çözücünün yakınsama derecesi). Rehberli iki deney üç
  düzeyiyle, katalogda kesin sonuçlar kaynaklarıyla. `Statistical_Physics_Lab.sh` yine çalıştırılabilir (web'den yüklenen
  pls-19 ve pls-20 izni düşürmüştü); `test_campus` artık her `.sh` dosyasının git'teki iznini denetler. Test:
  `tests/test_walk.py`. /
  *Statistical Physics lab, second tab: Random walk and diffusion (pls-21): three experiments: walkers in 1D, 2D and 3D
  (⟨r²⟩ and its error, D = 1/(2d), the distribution of one coordinate approaching a Gaussian, all next to the exact values);
  return to the origin (Monte Carlo, exact probabilities of return from the renewal equation; Pólya's theorem, Watson's
  0.340537 in 3D); the diffusion equation (own Crank–Nicolson solver, absorbing or reflecting ends, the exact solution by the
  method of images, the deviation and ∫u dx). All three in research mode (diffusion exponent, χ² of the returns, order of
  convergence of the solver). Two guided experiments with their three levels, the exact results with their sources in the
  catalogue. `Statistical_Physics_Lab.sh` is executable again (the web uploads of pls-19 and pls-20 lost the bit);
  `test_campus` now checks the git mode of every `.sh` file. Test: `tests/test_walk.py`.*

- **Araştırma modu ve Ising'de sonlu boyut ölçeklemesi (pls-20):** Bütün laboratuvarların kullanacağı ortak araştırma motoru
  (`lab_common/research.py`): pencerenin hesabı bir alanın taraması ve bir seri boyunca tekrarlarla çalışır; her noktanın tohumu
  yazılır. Çıktı: girdi dosyası (aynı çalışmayı yeniden yapmak için), her tekrar ve birleşmiş sonuçlar (CSV), her büyüklük için
  SVG grafik, yöntem metni (sürümler, tohumlar, kaynaklar). Deney menüsünde **Araştırma modu** penceresi; pencere açmadan
  `launch_stat_lab.py --research girdi.json`. Ising'de T taraması ve L serisiyle Binder kesişimi ve T_c'de β/ν, γ/ν uydurması;
  yeni Swendsen–Wang küme yöntemi (NumPy/SciPy) bunu hızlı yapar. T_c'nin tam değeri taramaya ek nokta olarak girer; az
  tekrarda hata, tekrarların yayılımı ile koşuların kendi hatalarından büyük olanıdır; yöntem metni yalnız kullanılan algoritmayı
  ve kaynağını yazar. Test: `tests/test_research.py` (kesişim ve γ/ν kesin değerlerle 3σ içinde, Swendsen–Wang ve Wolff ile;
  hata paylarının kapsama sınaması). /
  *Research mode and finite-size scaling for Ising (pls-20): a shared research engine for every laboratory
  (`lab_common/research.py`): the window's calculation runs over a sweep of a field and a series, with repeats; the seed of every
  point is written down. Output: the input file (to repeat the study), every repeat and the joined results (CSV), an SVG chart
  per quantity, a methods text (versions, seeds, references). A **Research mode** window in the Experiment menu; without the
  window `launch_stat_lab.py --research input.json`. For Ising, a sweep of T with a series of L gives the Binder crossing and fits
  of β/ν and γ/ν at T_c; the new Swendsen–Wang cluster method (NumPy/SciPy) makes this fast. The exact T_c is added to the
  sweep as an extra point; with few repeats the error is the larger of the repeats' spread and the runs' own errors; the methods
  text names only the algorithm used and its reference. Test: `tests/test_research.py` (crossing and γ/ν within 3σ of the exact
  values, with Swendsen–Wang and with Wolff; a coverage check of the errors).*

- **İstatistiksel Fizik ve Termodinamik Laboratuvarı, ilk sekme: Ising modeli (pls-19):** Üçüncü laboratuvar başlangıç
  ekranında kendi kartıyla. Ising sekmesinde dört deney: tek sıcaklıkta kare örgü (Metropolis ya da Wolff kümesi Monte Carlo;
  ⟨e⟩, ⟨|m|⟩, ısı sığası, alınganlık, Binder kümülantı bütün seriden, hataları jackknife ve özilinti süresinden, seri kısaysa
  uyarı; dış alan), sıcaklık taraması (sonsuz örgünün
  Onsager ve Yang eğrileriyle yan yana), 4×4 örgüde 65 536 durumun hepsinin sayımı (Monte Carlo'yla σ biriminde
  karşılaştırma) ve 1B zincirin aktarım matrisi. Her sonuç neyin hesap, neyin gösterim olduğunu yazar; rastgele tohum
  ayarlanabilir. Rehberli iki deney üç düzeyiyle (lisans, yüksek lisans, doktora), katalogda kesin sonuçlar kaynaklarıyla.
  Simge bir öneridir. Ayrıntılar: `STAT_LAB.md`; test: `tests/test_stat_lab.py`. /
  *Statistical Physics and Thermodynamics Laboratory, first tab: the Ising model (pls-19): the third laboratory, with its
  own card on the start screen. Four experiments on the Ising tab: a square lattice at one temperature (Metropolis or Wolff
  cluster Monte Carlo; ⟨e⟩, ⟨|m|⟩, heat capacity, susceptibility, Binder cumulant from the whole series, errors from a jackknife
  and the autocorrelation time, a warning when the series is short; an outer field), a
  temperature scan (next to Onsager's and Yang's curves of the infinite lattice), all 65 536 states of a 4×4 lattice counted
  (compared with Monte Carlo in units of σ) and the transfer matrix of the 1D chain. Every result says what is a calculation
  and what is a picture; the random seed can be set. Two guided experiments with their three levels (undergraduate,
  master's, doctorate), the exact results with their sources in the catalogue. The icon is a proposal. Details:
  `STAT_LAB.md`; test: `tests/test_stat_lab.py`.*

- **Kapanan pencerelerin zamanlayıcıları (pls-18):** Bir pencere ya da sayfa kapandığında, ona bağlı bekleyen zamanlayıcılar
  Tk'de kalıyordu. tkinter geri çağrıların adını nesnenin kimlik numarası ile fonksiyonun adından yapar; boşalan numara yeni bir
  geri çağrıya (ör. yeni bir lambda) verilince eski zamanlayıcı onu çağırabiliyordu: yanlış bağımsız değişkenle ya da hiç
  çalışmaması gereken bir komut olarak. Dil ve tema değişikliği bütün pencereyi yeniden kurduğundan bu programda da olabilirdi;
  GitHub'ın Windows testi pls-16'da buna takıldı. Artık her zamanlayıcı, bağlı olduğu öğe yok edildiği anda iptal edilir.
  Test: `tests/test_timers.py` (eski kodda adın yeniden verilmesini bilerek kurar ve her seferinde hata verir). /
  *Timers of closed windows (pls-18): when a window or a page was destroyed, its pending timers stayed in Tk. tkinter names a
  callback after the object's id and the function's name; when the freed id went to a new callback (e.g. a new lambda), the old
  timer could call it, with the wrong arguments or as a command that should never run. A language or theme switch rebuilds the
  whole window, so this could happen in the program too; GitHub's Windows test failed on it in pls-16. Every timer is now
  cancelled the moment its widget is destroyed. Test: `tests/test_timers.py` (it reuses the name on purpose and fails on the old
  code every time).*

- **Lisans metinleri kurulum paketinde (pls-17):** Windows kurulum programı NumPy, SciPy ve Pillow'u içeriyordu ama SciPy'ın
  (OpenBLAS, LAPACK ve GCC çalışma kitaplığıyla), Pillow'un ve Windows Python'unun (Tcl/Tk ile) lisans metinlerini içermiyordu;
  BSD ve MIT-CMU kodla birlikte bu metnin de verilmesini ister. Artık kurulu programın `_internal/licenses` klasöründe her paket
  için kendi lisans dosyaları vardır; biri eksikse paket kurulmaz. Programın kendisi değişmedi. /
  *Licence texts in the installer (pls-17): the Windows installer carried NumPy, SciPy and Pillow but not the licence texts of
  SciPy (with OpenBLAS, LAPACK and the GCC runtime), Pillow and the Windows Python (with Tcl/Tk); BSD and MIT-CMU ask for the text
  to go with the code. The installed program now has each package's own licence files in `_internal/licenses`; the build stops
  when one is missing. The program itself did not change.*

- **Dedektör tasarımı sekmesi, TURNA (pls-16):** Hızlandırıcı grubunda yeni sekme. TURNA, bu programın öğretim için yaptığı
  bir çarpıştırıcı dedektörü başvuru tasarımıdır (4 piksel ve 6 şerit katmanı, 80 ps uçuş süresi katmanı, 25,8 X₀ PbWO₄ ECAL,
  2 T bobin, 7,3 λ çelik/sintilatör HCAL, demir boyunduruk içinde üç müon istasyonu); gerçek bir dedektör değildir. *İzleyici*:
  isabetlere en küçük kareler çember uydurmasıyla σ(pT)/pT ve çarpma parametresi çözünürlüğü (isabet hataları ve her katmanın
  ilişkili çoklu saçılması kovaryansta), η'ya karşı malzeme; başvuru tasarımında a = 2,6·10⁻⁴ /GeV, b = %0,61 (Olaylar
  sekmesinin varsaydığı 3·10⁻⁴ ve %0,8'e yakın). *Kalorimetreler*: PDG gama fonksiyonu profiliyle EM sağanağı ve ECAL'den sızma,
  hadron sağanağının derinliği (ATLAS Tile ölçümü yanında), müonun istasyonlara varma momentumu. *Uçuş süresi*: e/π, π/K, K/p
  ayrımı ve 3σ sınırının zaman çözünürlüğüne bağlılığı. Rehberli deney "TURNA'nın momentum çözünürlüğü" üç düzeyiyle. Grafiklerdeki
  kesikli çizgilerin etiketleri de artık eğrinin geçmediği yüksekliğe, yer yoksa grafiğin üstündeki bir şeride yazılır; y
  ekseninin en üst etiketi başlığa binmez. Çarpışma ve bozunum sekmesinin 3B dedektörü ilk çizimde görünümden taşıyordu, artık
  sığar. Testler: `tests/test_design.py`; `tests/test_view_fit.py` iki laboratuvarın her sekmesinde ve her deneyinde 3B
  çerçevelerin ilk çizimde ve Sığdır'dan sonra görünümün içinde kaldığını denetler. /
  *Detector design tab, TURNA (pls-16): a new tab in the Accelerators group. TURNA is a reference design of a collider
  detector made by this program for teaching (4 pixel and 6 strip layers, an 80 ps time-of-flight layer, a 25.8 X₀ PbWO₄ ECAL,
  a 2 T coil, a 7.3 λ steel/scintillator HCAL, three muon stations in an iron yoke); it is not a real detector. Tracker:
  σ(pT)/pT and the impact parameter resolution from a least-squares circle fit to the hits (hit errors and the correlated
  multiple scattering of every layer in the covariance), material against η; the reference design gives a = 2.6·10⁻⁴ /GeV,
  b = 0.61 % (close to the 3·10⁻⁴ and 0.8 % the Events tab assumes). Calorimeters: electromagnetic showers with PDG's
  gamma-function profile and the leakage out of the ECAL, the depth of hadron showers (with the ATLAS Tile measurement next to
  it), the momentum a muon needs to reach the stations. Time of flight: e/π, π/K, K/p separation and how the 3σ limit depends on
  the time resolution. Guided experiment "The momentum resolution of TURNA" with its three levels. The labels of the dashed lines
  in the charts now also go to a height that no curve crosses, or into a strip above the plot when there is none; the top label of
  the y axis no longer runs into the title. The 3D detector of the Collisions and decays tab ran out of the view at first
  drawing; it now fits. Tests: `tests/test_design.py`; `tests/test_view_fit.py` checks in every tab and experiment of both
  laboratories that the 3D frames stay inside the view at first drawing and after Fit.*

- **Saçılma ve Nötrino sekmeleri, gruplu sekme satırı (pls-15):** Nükleer ve Parçacık Fiziği Laboratuvarının sekmeleri üç gruba
  ayrıldı (Çekirdek, Madde, Hızlandırıcı); satır bir grubun sekmelerini gösterir, grup düğmesi o grupta en son açık sekmeye döner.
  *Saçılma*: elektronların çekirdekten esnek saçılması; Rutherford ve Mott tesir kesiti (geri tepmeyle), birinci Born
  yaklaşımında form faktörü (düzgün küre, Fermi, harmonik osilatör; hepsi Angeli ve Marinova 2013'ün ölçülen rms yarıçaplarına
  ayarlı), kırınım çukuru (C-12, 420 MeV: 50°), yedi çekirdekten R = r₀A^(1/3) uydurması (r₀ = 1,238 ± 0,023 fm). *Nötrino*: iki
  ve üç tat salınımı, sabit yoğunlukta madde etkisi (tam çözüm), CP fazı, iki kütle sıralaması, NuFIT 6.0 parametreleri; T2K,
  NOvA, DUNE, JUNO, KamLAND ve Daya Bay düzenleri (DUNE, normal sıralama: P(νμ→νe) = 0,072). Rehberli deneyler "Karbon
  çekirdeğinin boyu" ve "DUNE'da kütle sıralaması" üç düzeyiyle. Kristale çarpma: 3B kutu görünüme sığar; en yakın yaklaşma
  ölçülür ve sonuçlarda gösterilir (önce hep 99 kalıyordu, hiçbir yerde kullanılmıyordu). Bütün grafiklerde açıklama artık
  hiçbir eğrinin geçmediği köşeye, böyle köşe yoksa grafiğin üstünde bir şeride yazılır. Testler: `tests/test_scatter.py`,
  `tests/test_neutrino.py`. /
  *Scattering and Neutrinos tabs, grouped tab row (pls-15): the tabs of the Nuclear and Particle Physics Laboratory are now in
  three groups (Nuclei, Matter, Accelerators); the row shows the tabs of one group, and a group button goes back to the tab last
  open in it. Scattering: elastic scattering of electrons on nuclei; Rutherford and Mott cross sections (with recoil), form
  factor in the first Born approximation (uniform sphere, Fermi, harmonic oscillator; all set to the measured rms radii of
  Angeli and Marinova 2013), diffraction minimum (C-12, 420 MeV: 50°), R = r₀A^(1/3) fitted to seven nuclei (r₀ = 1.238 ±
  0.023 fm). Neutrinos: oscillation of two and three flavours, matter effect at constant density (exact solution), CP phase,
  both mass orderings, NuFIT 6.0 parameters; set-ups of T2K, NOvA, DUNE, JUNO, KamLAND and Daya Bay (DUNE, normal ordering:
  P(νμ→νe) = 0.072). Guided experiments "The size of the carbon nucleus" and "The mass ordering at DUNE" with their three
  levels. Crystal hit: the 3D box fits the view; the closest approach is measured and shown with the results (it used to stay at
  99 and was used nowhere). In every chart the legend now goes into a corner that no curve crosses, or into a strip above the
  plot when there is no such corner. Tests: `tests/test_scatter.py`, `tests/test_neutrino.py`.*

- **Kristal sayfası artık ase istemez (pls-14):** Etkin ortam kuramının (EMT) enerjisi ve kuvvetleri, fcc kristali, Maxwell-Boltzmann
  hızları ve birimler programın kendi kodudur (`particle_lab/emt.py`, yalnız NumPy ve SciPy). Parametreler Jacobsen, Stoltze ve
  Nørskov'un (Surf. Sci. 366, 394, 1996) parametreleridir, ASE 3.30.0'daki tablodan alındı; makalenin kendisinden okunmadı.
  Yedi metalin hepsinde enerji, kuvvet ve örgü sabiti ASE 3.30.0'la 1e-7 içinde aynıdır; karşılaştırma sayıları testte saklıdır
  (`tools/emt_reference.py`), test ase kurulu olmadan çalışır. Kayıtlı kristal deneyleri açılır ve aynı tohumla aynı sonucu verir
  (sayı yuvarlaması kadar fark). `requirements-crystal.txt`, kurulumdaki kristal sorusu ve onay kutusu, ase ve matplotlib
  kaldırıldı; yeni kurulum eski sürümün ase klasörünü siler. İngilizce adı "Optics and Laser Laboratory" oldu (Türkçe ad aynı). /
  *The crystal page no longer needs ase (pls-14): the energy and forces of effective medium theory (EMT), the fcc crystal,
  Maxwell-Boltzmann velocities and the units are the program's own code (`particle_lab/emt.py`, NumPy and SciPy only). The
  parameters are those of Jacobsen, Stoltze and Nørskov (Surf. Sci. 366, 394, 1996), as tabulated in ASE 3.30.0; they were not
  read from the paper itself. For all seven metals energy, forces and lattice constant agree with ASE 3.30.0 within 1e-7; the
  comparison numbers are kept in the test (`tools/emt_reference.py`), which runs without ase. Saved crystal experiments open
  and give the same result with the same seed (up to rounding). `requirements-crystal.txt`, the crystal question and box of
  the installers, ase and matplotlib are gone; the new installer removes the ase folder of an older version. The English
  name of the second laboratory is now "Optics and Laser Laboratory" (the Turkish name stays).*

- **Yeni ad (pls-13):** Birinci laboratuvar başlangıç kartında, pencere başlığında, README'de ve föylerde artık
  "Nükleer ve Parçacık Fiziği Laboratuvarı" adını taşır (eski adı Parçacık ve Hızlandırıcı Laboratuvarı). Paket, başlatıcı,
  program (`Particle Lab.exe`), simge ve deney dosyası adları aynı kalır; v1.0.0 kurulumları ve kayıtlı deneyler çalışır. /
  *New name (pls-13): the first laboratory is now called "Nuclear and Particle Physics Laboratory" on the start card, in
  the window title, the README and the worksheets (it was the Particle & Accelerator Lab). Package, launcher, program
  (`Particle Lab.exe`), icon and experiment file names stay the same, so v1.0.0 installs and saved experiments keep
  working.*

- **Düzeltme, v1.0.0'ın bilinen hatası (pls-12):** Maddeden geçiş sekmesinde foton zayıflaması kısımlarına ayrılırken
  koherent (Rayleigh) saçılma fotoelektrik soğurmaya sayılıyordu; 1 MeV üstünde de fotoelektrik pay bu yüzden yüksekti.
  Toplam zayıflama (NIST) doğruydu, kısımlar ve Monte Carlo'da bırakılan enerji yanlıştı. Örnek değerler (v1.0.0 → şimdi):
  suda 100 keV fotoelektrik 0,00598 → 0,00276 cm²/g; kurşunda 662 keV 0,0500 → 0,0435 cm²/g; demirde 100 keV 0,234 → 0,204
  cm²/g; 2 cm kurşundan geçen 662 keV fotonları %11,6 → %13,5, bırakılan enerji %86,2 → %84,1; 10 cm suda 100 keV fotonlarının
  bıraktığı enerji %24,5 → %21,2. Şimdi fotoelektrik (Kissel), koherent olmayan saçılma (Hubbell 1975) ve koherent saçılma
  (EPDL97) ayrı tablolardan gelir; çift oluşumu 1,022 MeV üstünde NIST toplamının kalanıdır (eşiğe yakın Maximon 1968).
  Koherent saçılma Monte Carlo'da fotonun yönünü değiştirir, enerjisini değil. Zayıflama grafiğinde koherent saçılma da
  çizilir. Kayıtlı deneyler açılır; aynı tohumla foton demetlerinde sonuçlar değişir. /
  *Fix, a known error of v1.0.0 (pls-12): when the photon attenuation in the Through matter tab was split into its parts,
  coherent (Rayleigh) scattering was counted as photoelectric absorption, and above 1 MeV the photoelectric share was too
  high for the same reason. The total attenuation (NIST) was right; the parts and the energy left in the Monte Carlo were
  not. Example values (v1.0.0 → now): water at 100 keV, photoelectric 0.00598 → 0.00276 cm²/g; lead at 662 keV 0.0500 →
  0.0435 cm²/g; iron at 100 keV 0.234 → 0.204 cm²/g; 662 keV photons through 2 cm of lead 11.6 % → 13.5 %, energy left
  86.2 % → 84.1 %; energy left by 100 keV photons in 10 cm of water 24.5 % → 21.2 %. Photoelectric absorption (Kissel),
  incoherent scattering (Hubbell 1975) and coherent scattering (EPDL97) now come from their own tables; pair production is
  the rest of the NIST total above 1.022 MeV (Maximon 1968 near threshold). In the Monte Carlo coherent scattering turns
  the photon and keeps its energy. The attenuation chart also draws coherent scattering. Saved experiments open; with the
  same seed, photon beams give different results.*

- **NaI ve HPGe gama spektrumları (pls-11):** Bozunma sekmesinde iki yeni tür. Gama spektrumu: Cs-137, Co-60, Na-22,
  Am-241, K-40 ya da Ba-133 kaynağı, NaI(Tl) 3″×3″ ya da HPGe 60×60 mm kristali, uzaklık, etkinlik ve süre; kristalde foton
  Monte Carlo (Kissel fotoelektrik, Hubbell koherent olmayan saçılma ve Maximon çift oluşumu tabloları; toplamları 1,25 MeV'e kadar NIST'le %0,3 içinde; fotoelektrik, Klein-Nishina, çift oluşumu, Ge ve I K X-ışınlarının kaçışı), aynı bozunmanın
  fotonları birlikte (Co-60 2505 keV toplam tepesi), dedektör çözünürlüğü; her çizgide tepe, FWHM, net alan ve tam enerji
  verimi ±; Compton kenarı, geri saçılma, kaçış tepeleri. 25 cm'de Co-60 için IEEE 325 değeriyle karşılaştırma (model çıplak
  kristal: 1,38·10⁻³, IEEE 1,2·10⁻³). Kendi gama spektrumunuz: enerji ve sayım ya da yalnız sayım (E = a + b·kanal), tepe arama,
  Gauss + düz taban uydurması, çizgi adı. Rehberli deney "NaI mı, HPGe mi?" üç düzeyiyle. Testler: `tests/test_gammaspec.py`. /
  *NaI and HPGe gamma spectra (pls-11): two new kinds on the Decays tab. Gamma spectrum: a Cs-137, Co-60, Na-22, Am-241, K-40
  or Ba-133 source, a NaI(Tl) 3″×3″ or HPGe 60×60 mm crystal, distance, activity and live time; photon Monte Carlo in the
  crystal (Kissel photoelectric, Hubbell incoherent and Maximon pair tables, adding up to NIST within 0.3 % up to 1.25 MeV; photoelectric, Klein-Nishina, pair production, escape of Ge and I K X-rays), the photons of one
  decay together (Co-60 sum peak at 2505 keV), detector resolution; for every line the peak, FWHM, net area and full-energy
  efficiency with errors; Compton edge, backscatter, escape peaks. For Co-60 at 25 cm a comparison with the IEEE 325 value
  (model, bare crystal: 1.38·10⁻³, IEEE 1.2·10⁻³). Own gamma spectrum: energy and counts or counts alone (E = a + b·channel),
  peak search, Gaussian on a straight background, line names. Guided experiment "NaI or HPGe?" with its three levels. Tests:
  `tests/test_gammaspec.py`.*

- **Beta ve gama bozunması, üç düzey (pls-10):** Parçacık Lab'de yeni Bozunma sekmesi. Beta spektrumu: izinli ve 1. yasak
  tek şekil, göreli Fermi fonksiyonu (Huber 2011), çözünürlük ve eşikle ölçülmüş gibi spektrum, Kurie doğrusundan uç nokta ±
  hatası, f, log ft (³H 3,05, ¹⁴C 9,04, ³²P 7,90; ENSDF ile aynı) ve ortalama enerji. Kendi spektrumunuz: enerji ve sayım
  dosyası (CSV, TXT) yüklenir, Kurie uydurması yapılır ve sonuç kütlelerden gelen Q ile karşılaştırılır. Gama geçişi:
  E1–E4 ve M1–M4 Weisskopf hızları, iç dönüşüm ve daldan kısmi γ yarı ömrü, B (W.u.); ¹⁵²Sm B(E2) = 146 W.u. (ENSDF 144).
  İki yeni rehberli deney (Kurie, Weisskopf). Her rehberli deneyin artık üç düzeyi var: soru (lisans), derinleştirme
  (yüksek lisans: türetme, sistematik hata, kendi ayarlar), araştırma (doktora: kendi ya da yayımlanmış veriyle hesap,
  kaynağıyla karşılaştırma); README ve iki föy bunu anlatır. Sesli ve yazılı komut: "bozunma", "beta spektrumu",
  "Kurie", "Weisskopf". Testler: `tests/test_decay.py`. /
  *Beta and gamma decay, three levels (pls-10): a new Decays tab in the Particle Lab. Beta spectrum: allowed and
  first-forbidden unique shapes, relativistic Fermi function (Huber 2011), a spectrum as if measured with resolution and
  threshold, the end point with its error from the Kurie line, f, log ft (³H 3.05, ¹⁴C 9.04, ³²P 7.90; the same as ENSDF)
  and the mean energy. Own spectrum: a file of energy and counts (CSV, TXT) is loaded, fitted with a Kurie line and compared
  with Q from the masses. Gamma transition: Weisskopf rates E1–E4 and M1–M4, partial γ half-life from conversion and
  branch, B (W.u.); B(E2) of ¹⁵²Sm = 146 W.u. (ENSDF 144). Two new guided experiments (Kurie, Weisskopf). Every guided
  experiment now has three levels: question (undergraduate), going deeper (master's: derivation, systematic errors, own
  settings), research (doctorate: calculation with own or published data, compared with its source); README and both
  sheets explain this. Spoken and typed commands: "decay" stays with the collisions tab, "beta spectrum", "Kurie",
  "Weisskopf". Tests: `tests/test_decay.py`.*

- **Ölçüm, tahmin ve öğrenciye özel veri (pls-9):** Deney → Ölçüm tablosu (Ctrl+M): okumalar belirsizlikleriyle yazılır ya
  da yapıştırılır, aynı x'teki tekrarlar ortalanır (GUM: s/√n okuma belirsizliğiyle karesel toplanır), beş modelden biri
  ağırlıklı en küçük karelerle uydurulur; sonuç ± hata, χ², p değeri ve artıklarla gösterilir, deney dosyasına ve rapora
  girer. Rehberli deneyde ne görüleceği ve soru, öğrenci tahminini yazınca açılır; basılı föyde tahmin için yer var, ne
  görüleceği eğitmen notuna geçti. Deney → Öğrenci bilgisi: sınıf kodu ve numara her öğrenciye ayrı ayar ve tohum verir
  (13 deneyin 12'sinde ayar, rastgele sayı kullananlarda tohum); Deney → Eğitmen: cevap anahtarı sınıfın bütün
  numaraları için ayarları ve programın beklediği sonuçları yazar. Ad saklanmaz. Ölçüm, tahmin ya da öğrenci bilgisi
  taşıyan deney dosyası biçim 2'dir (1.0.0 bunu "daha yeni" diye açmaz, sessizce eksik okumaz); taşımayan dosya biçim 1
  kalır. README'de Zenodo DOI rozeti, atıf bilgisinde bütün sürümlerin DOI'si. /
  *Measurement, prediction and data for each student (pls-9): Experiment → Measurement table (Ctrl+M): readings are typed
  with their uncertainties or pasted, repeats at the same x are averaged (GUM: s/√n added in quadrature to the reading
  uncertainty), one of five models is fitted by weighted least squares; the result comes with its error, χ², p-value and
  residuals and goes into the experiment file and the report. In a guided experiment, what the student will see and the
  question open after the prediction is written; the printed sheet has room for the prediction, and what they will see
  moved to the instructor note. Experiment → Student data: a class code and a number give each student their own settings
  and seed (settings in 12 of the 13 experiments, a seed where random numbers are drawn); Experiment → Instructor: answer
  key writes the settings and the results the program expects for every number of the class. No names are kept. An
  experiment file with measurements, predictions or student data is format 2 (1.0.0 refuses it as newer instead of reading
  it without them); a file without them stays format 1. A Zenodo DOI badge in README, the DOI of all versions in the citation.*

## 1.0.0 (2026-12-24)

İlk sürüm. Parçacık ve hızlandırıcı laboratuvarı ile optik ve lazer laboratuvarı: canlı 3B deneyler, rehberli deneyler,
çarpışma olayı okuma, kaynaklı veri kataloğu, deney dosyaları ve raporlar; Türkçe ve İngilizce. Aşağıda yapım adımları var. /
*First release. A particle and accelerator laboratory and an optics and laser laboratory: live 3D experiments, guided
experiments, reading of collision events, a data catalogue with sources, experiment files and reports; Turkish and English.
The steps of the work are listed below.*

- **Yayın hazırlığı (pls-8):** Yayın testleri sürüm yayımlandıktan sonra da geçer. Atıf bilgisinde soyadı "Onen" yazılır. /
  *Release preparation (pls-8): the release tests also pass once the version is out. The citation spells the surname "Onen".*

- **Olay okuma düzeltmesi (pls-7b):** İzleyicinin ucundan, uçuş süresi katmanına ulaşmadan çıkan izler "kabul dışı"
  görünüyor, yük boş ama pT dolu yazılıyordu. Artık "uçtan çıktı" yazıyor; yükü ve pT'si var, β'sı yok. Yük, listede ve
  CSV'de yalnız pT ile birlikte yazılır. Ayrıntı kutusu satırları sığacak kadar uzar; cevap satırı kesilmez. /
  *Event reading fix (pls-7b): tracks leaving through the end of the tracker before the time-of-flight layer showed as
  "outside" with no charge but a pT. They now read "left at the end", with charge and pT and no beta. The charge stands in
  the list and the CSV exactly where a pT does. The details box grows to fit its lines; the answer line is no longer cut.*

- **Olay okuma (pls-7):** Çarpışma ve bozunum sekmesinde **Olayı tut ve oku** (ya da bir ize tıklamak) olayı durdurur ve
  bir pencere açar: her parçacığın ölçülen yükü, pT ve p'si, uçuş süresinden β'sı (1,1 m'de 80 ps), ayrı ölçülen p ve β'dan
  kütlesi (ya da sıfırdan ayrılamıyorsa m²), EM ve hadronik kalorimetre enerjisi (hadronik çözünürlük daha kötü), nerede
  durduğu (EM kalorimetre, hadronik kalorimetre, müon odaları, kıvrıldı, kabul dışı); uçuş süresinin uyduğu türler ya da
  "π, K ve p'yi ayırt edemiyor". Önce tahmin, sonra cevap. Seçilen parçacıkların değişmez kütlesi, eksik enine enerji.
  Yeni olay türü W → μν: histogram enine kütledir, tepe uydurulmaz. Olayın ve kabul edilen bütün olayların (en çok 20000)
  CSV'si birimler ve tohumla. Raporda dedektör çözünürlükleri, formüller ve kaynakları. Yeni rehberli deney: uçuş süresiyle
  π/K sınırı (1,31 GeV/c); bir sekmede birden çok rehberli deney olunca föy penceresinde seçilir. Olay okuma kendi rastgele
  sayı akışını kullanır: histogramlar ve önceki sonuçlar değişmez. Katalog: çekirdeklerde "kararlı" ve "sistematik" yalnız
  arayüz dilinde; NUBASE'in oran vermediği bozunma dalı "0 %" değil "?" yazılır. /
  *Event reading (pls-7): on the Collisions and decays tab, **Hold and read the event** (or a click on a track) stops at the
  event and opens a window: for every particle the measured charge, pT and p, β from the time of flight (80 ps at 1.1 m),
  the mass from p and β measured separately (or m² when it cannot be told from zero), the energy in the EM and hadronic
  calorimeters (the hadronic resolution is worse), where it stopped (EM calorimeter, hadronic calorimeter, muon chambers,
  curled up, outside the acceptance); the types the time of flight fits, or "cannot tell π, K and p apart". Guess first,
  then see the answer. Invariant mass of the particles picked, missing transverse energy. New process W → μν: the histogram
  is the transverse mass, no peak is fitted. CSV of the event and of all accepted events (at most 20000) with units and
  seed. The report gives the detector resolutions, formulas and sources. New guided experiment: the π/K limit of the time
  of flight (1.31 GeV/c); a tab with more than one guided experiment chooses in the sheet. Event reading draws its own
  random numbers: histograms and earlier results do not change. Catalogue: "stable" and "systematics" of the nuclides only
  in the language of the window; a decay branch for which NUBASE gives no share reads "?", not "0 %".*

- **Katalog (pls-6):** Menü satırında **Katalog** (Ctrl+K): programın içindeki veriler aranabilir bir pencerede.
  Parçacık Lab: 7 madde, 14 parçacık, NUBASE2020'nin 4428 çekirdeği, 7 metal; Optik Lab: 10 optik malzeme ve kristal, Ag,
  Au, 4 lazer ortamı, SMF-28, TGG. Her kayıtta değerler (hesaplananlar "hesap" diye işaretli), kaynak ve geçerli aralık;
  programda ya da kaynağında olmayanlar "belirtilmemiş". "Deneyde kullan" sekmeyi kurar. Optik Lab'de kendi n, k
  dosyan eklenir, ayar klasöründe saklanır, İnce film sekmesinde adıyla kullanılır. Dışarıdan yeni veri eklenmedi. /
  *Catalogue (pls-6): Catalogue in the menu row (Ctrl+K), the data inside the program in a searchable window: 7 materials,
  14 particles, the 4428 nuclides of NUBASE2020 and 7 metals in the Particle Lab; 10 optical materials and crystals, Ag, Au,
  4 laser media, SMF-28 and TGG in the Optics Lab. Each entry has its values (calculated ones marked), its source and valid
  range, "not given" where neither the program nor its reference has one; "Use in experiment" sets the tab up. Your own
  n, k files in the Optics Lab are kept in the settings folder and used by name on the Thin film tab. No outside data added.*

- **Kapanışta takılma (pls-5b):** Pencere bir hesap sürerken kapatılınca hesaba durması söylenir; pencere bunu yazar ve en
  çok 10 saniye bekler. Program biterken süren hesaplar beklenir. Önceden süreç OpenBLAS kapanırken kilitlenebiliyordu
  (testlerde görüldü). / *Hang at exit (pls-5b): closing a window during a calculation tells it to stop; the window says
  so and waits up to 10 seconds. Calculations still running when the program ends are waited for. Before, the process could
  lock up while OpenBLAS shut down (seen in the tests).*

- **Dosya menüsü ve deney raporu (pls-5):** Pencerenin üstünde bir menü satırı: **Dosya**, **Deney**, **Yardım**. Dosya: Yeni deney (Ctrl+N), Aç (Ctrl+O), Son
  dosyalar (8), Kaydet (Ctrl+S, açılan ya da kaydedilen dosyaya yazar), Farklı kaydet (Ctrl+Shift+S), Dışa aktar (rapor,
  resim, animasyon, veri), Kapat. Yardım: komutlar (F1), föyler, atıf metnini kopyala. Pencere başlığında açık dosyanın adı. **Rapor** (Markdown): program sürümü, bütün
  ayarlar, tohum, sonuçlar, sekmenin veri kaynakları ve sınırı, atıf metni. Resim, animasyon ve veri düğmeleri Dosya →
  Dışa aktar'a taşındı; Deney menüsünde rehberli deney ve föyler. Komutlar: "rapor kaydet", "yeni deney". Sol bölmenin genişliği ekran
  ölçeğine uyar (%125'te listeler kesilmez). Physics_Campus.bat,
  Particle_Lab.bat ve Optics_Lab.bat kurulum yoksa Install.bat'ı çalıştırmayı önerir. /
  *File menu and experiment report (pls-5): a menu row at the top of the window, File, Experiment, Help. File: New experiment, Open, Recent files,
  Save (into the file opened or saved), Save as, Export (report, picture, animation, data), Close; Help: commands (F1), worksheets, copy the citation; the title shows the
  open file. The report (Markdown) holds the program version, every setting, the seed, the results, the data sources and
  limit of the tab and the text to cite. The picture, animation and data buttons moved to File → Export; the Experiment
  menu keeps the guided experiments and opens the worksheets. Commands "save report", "new experiment". The .bat
  launchers offer to run Install.bat when the program is not installed yet.*

- **Windows kurulum dosyası (pls-4):** `Physics_Campus_Setup_<sürüm>.exe`: Python gerektirmez, yalnız o kullanıcı için
  kurulur, Başlat menüsünde Physics Campus, Particle Lab, Optics Lab ve rehberli deney föyü. Kristal sayfası (ase) bir
  onay kutusudur ve ayrı bir klasöre kurulur; sesli komut bu kurulumda yoktur (Install.bat ile vardır). GitHub'da her
  gönderimde kurulum dosyası yapılır, kurulmuş program kristalli ve kristalsiz olarak sınanır; `v*` etiketiyle yayımlanır.
  Sürüm günü için `tools/release.py`: CHANGELOG ve CITATION.cff'e sürümü ve tarihi yazar. /
  *Windows installer (pls-4): no Python needed, installs for one user, Start menu entries for Physics Campus, both
  laboratories and the worksheets. The crystal page (ase) is a box and goes into a folder of its own; this build has no
  voice commands (Install.bat has them). GitHub builds the installer on every push and tests the installed program with
  and without the crystal page; a `v*` tag publishes it. `tools/release.py` writes the version and the date into
  CHANGELOG.md and CITATION.cff on the day of the release.*

- **Rehberli deneyler ve güvenlik satırları (pls-3):** Her sekmede bir rehberli deney, toplam 13 (Parçacık 6, Optik 7):
  Rutherford en yakın yaklaşma, Bragg tepesi, Z kütle tepesi, FODO kararlılık sınırı, ondülatör harmoniği, elektronun
  bakıra verdiği enerji; rezonatör kararlılığı, KD*P yarım dalga gerilimi, Airy diski, MgF2 yansıma önleyici, lazer eşiği,
  BBO faz uyumu, fiberin sıfır dağılımı. Deney menüsü → Rehberli deney: amaç, ayarlar, ne görüleceği, soru;
  cevap ve modelin sınırı istenince açılır, "Deneyi kur" sekmeyi ayarlar. Metindeki her sayı programın hesabıyla ve
  yayımlanmış değerle sınanır (`tests/test_guided.py`). Öğrenci föyü ve eğitmen notu aynı listeden üretilir:
  `docs/GUIDED_EXPERIMENTS_TR.md`, `docs/GUIDED_EXPERIMENTS_EN.md` (`python tools/make_worksheets.py`). Maddeden geçiş
  sayfasında doz/zırh, Lazer sayfasının her deneyinde lazer güvenliği satırı görünür. /
  *Guided experiments and safety lines (pls-3): one guided experiment per tab, 13 in all (Particle 6, Optics 7). Experiment
  menu → Guided experiment: goal, settings, what you will see, question; the answer and the limits of
  the model on request; "Set up the experiment" sets the tab. Every number in the texts is checked against the program
  and a published value (`tests/test_guided.py`). The student sheet and the instructor note are written from the same list
  (`docs/GUIDED_EXPERIMENTS_*.md`, `python tools/make_worksheets.py`). Through matter shows a dose/shielding line, every
  Laser experiment a laser safety line.*

- **Tohum ve deney dosyası (pls-2):** Parçacık Lab'de rastgele sayı kullanan her sayfa (Maddeden geçiş, Çarpışma,
  Hızlandırıcı, Kristal, Çekirdek'te zincir/tepkime/fisyon/Rutherford) tohumu gösterir; "her başlatışta yeni tohum"
  kapatılıp bir tohum yazılınca aynı ayarlar aynı sonucu verir, veri dosyasına tohum yazılır. Deney dosyası (bugün **Dosya**
  menüsünde, Ctrl+S, Ctrl+O) sekmeyi, deney türünü, bütün alanları ve tohumu JSON dosyasına kaydeder ve aynı duruma geri
  açar; bozuk, eski, daha yeni sürümün ya da öbür laboratuvarın dosyası pencereyi değiştirmeden açık bir mesaj verir.
  Maddeden geçişte parçacık grupları artık saate göre değil sabit büyür (aynı tohum, aynı parçacıklar). CITATION.cff
  yayından önce sürüm ve tarih taşımıyor. Windows'ta bağımsızlık testi sağ tık menüsünün kapanmasını beklemiyor. /
  *Seed and experiment file (pls-2): every page of the Particle Lab that draws random numbers shows its seed; with "new
  seed at every start" off and a seed typed, the same settings give the same result, and the data file names the seed.
  The experiment file (now in the **File** menu, Ctrl+S, Ctrl+O) saves the tab, the experiment, every field and the seed as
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
