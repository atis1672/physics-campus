"""Help → "Using the program": what the windows and tools of every laboratory do, shared by all labs (lab_common.help_window shows
it as its own topic, after the list of commands). Each entry is one "## " section, (Turkish, English), in the same markup as the
theory modules. A patch that adds a tool to all laboratories adds its section here, in the same patch, so that the Help never
describes something the program cannot do yet (the tests check that every section has both languages and a heading)."""

from lab_common.version import AUTHORSHIP_SEAL, __version__

SECTIONS = [
    ("""## Yardım penceresi
F1 (Yardım → Fizik ve matematik altyapısı) pencereyi açık sekmenin ve seçili deney türünün konusunda açar; soldaki listeden başka bir konu
ya da bölüm seçilebilir. Her deneyin altı bölümü vardır: model ve varsayımlar, denklemler, türetme, sayısal yöntem ve hata,
geçerlilik sınırı, kaynaklar. Denklemler programın hesapladıklarıdır.
    ⚠ ile başlayan sarı satır: modelin bilerek konmuş bir sınırı; o denklemin nerede geçerli olmadığını söyler
Arama kutusu bütün konularda arar; Enter ya da F3 sıradaki eşleşmeye gider. Dil seçimi programın dilinden bağımsızdır.
Yardım → Komutlar ve kullanım yazılı ve sesli komutların sözdizimini ve izin verilen değer aralıklarını listeler.
""", """## Help window
F1 (Help → Physics and mathematics) opens the window at the topic of the open tab and the chosen kind of experiment; another topic
or section can be picked in the list on the left. Every experiment has six parts: model and assumptions, equations, derivation,
numerical method and error, limits of validity, sources. The equations are the ones the program computes.
    ⚠ a yellow line that starts like this: a deliberate limit of the model; it says where that equation does not hold
The search box searches all topics; Enter or F3 goes to the next match. The language choice is independent of the
program's language. Help → Commands and use lists the syntax of the typed and spoken commands and the allowed ranges of the values.
"""),
    ("""## Pencere ve menüler
Altı menü her komutu konusuna göre tutar: Dosya, Düzen, Deney, Laboratuvar, Görünüm, Yardım. Laboratuvar menüsü öbür laboratuvarları ve
başlangıç ekranını kendi pencerelerinde açar; katalog da oradadır (Ctrl+Shift+K). Dil, tema, yazı boyutu (Ctrl++, Ctrl+-, Ctrl+0), tam ekran
(F11) ve parlama efekti Görünüm menüsündedir; parlama efekti yalnız görüntüdür, hesabı değiştirmez.
Menülerin altındaki tek satırda: yeni, aç, kaydet; geri al, ileri al; Başlat (F5), Durdur (Shift+F5); Ölçüm, Geçmiş, Araştırma; sağda
mikrofon ve komut arama. Durdur yalnız süren bir şey varken açıktır. En alttaki satır durumu, tohumu ve dili gösterir.
""", """## Window and menus
Six menus keep every command by its subject: File, Edit, Experiment, Laboratory, View, Help. The Laboratory menu opens the other laboratories
and the start screen in windows of their own; the catalogue is there too (Ctrl+Shift+K). Language, theme, text size (Ctrl++, Ctrl+-, Ctrl+0),
full screen (F11) and the glow effect are in the View menu; the glow is display only and does not change the calculation.
The single row below the menus has: new, open, save; undo, redo; Start (F5), Stop (Shift+F5); Measure, History, Research; at the right the
microphone and the command search. Stop is on only while something runs. The line at the bottom shows the state, the seed and the language.
"""),
    ("""## Geri alma
Ctrl+Z ayarlardaki son değişikliği geri alır, Ctrl+Y ileri alır: yazılan bir değer, listeden bir seçim, başka bir deney, açılan bir dosya ya da
birkaç alanı birden değiştiren bir komut birer adımdır. Her sekmenin adımları ayrıdır. Yazı kutularında ve notlarda aynı tuşlar yazıyı geri alır.
    ⚠ geri alma yalnız ayarlara dokunur: ölçüm tablosu, tahminler, koşu geçmişi ve dosyalar olduğu gibi kalır; süren hesap başladığı ayarlarla sürer
""", """## Undo
Ctrl+Z takes back the last change of the settings, Ctrl+Y brings it back: a value typed, a choice in a list, another experiment, a file opened or a
command that set several fields at once are one step each. Every tab has steps of its own. In text boxes and notes the same keys undo the text.
    ⚠ undo touches the settings only: the measurement table, predictions, run history and files stay as they are; a calculation that is running goes on with the settings it was started with
"""),
    ("""## Komut paleti
Ctrl+K (ya da Ctrl+Shift+P) bir kutu açar: birkaç harf yazınca menülerdeki komutlar, sekmeler, her sekmenin deneyleri ve son dosyalar süzülür;
Türkçe ve İngilizce adlar ikisi de bulunur. Aynı kutuya cümle de yazılır ("kurşuna 5 GeV elektron gönder", "çift yarık başlat 532 nm"):
laboratuvar anlarsa ilk satırda ne yapacağını yazar, Enter uygular. Eskiden alt satıra yazılan bütün komutlar burada geçerlidir; mikrofonla
(Ctrl+Space) da söylenir. Soluk satır şu anda kullanılamaz; nedeni altta yazar.
""", """## Command palette
Ctrl+K (or Ctrl+Shift+P) opens a box: a few letters filter the commands of the menus, the tabs, the experiments of every tab and the recent files;
Turkish and English names both work. A sentence can be typed there too ("send 5 GeV electrons into lead", "double slit start 532 nm"): when the
laboratory understands it, the first line says what it will do and Enter does it. Every command that used to be typed in the bottom line works
here; it can also be spoken (Ctrl+Space). A pale line cannot run now; the reason is written below.
"""),
    ("""## Ayarlar
Soldaki her ayarın adı, kutusu ve birimi ayrı sütundadır. Adın ya da kutunun üstünde durunca ne olduğu, birimi, kabul edilen aralık ve ilk değeri
yazar. Seyrek değişen ayarlar "Gelişmiş" altında katlıdır; içlerinden biri ilk değerinden farklıysa düğmenin yanında kaç ayarın değişik olduğu
yazar, üzerine gelince hepsinin değeri görünür. Kısa ekranda ayarlar kendi içinde kayar (tekerlek, çubuk, Tab), sonuçlar hep görünür kalır.
    ⚠ tekerlek açılır listelerin değerini değiştirmez; değer yalnız listeden seçerek değişir
""", """## Settings
Each setting at the left has its name, its box and its unit in columns of their own. Resting the pointer on the name or the box tells what it is, its
unit, the accepted range and its first value. Rarely changed settings are folded under "Advanced"; when one of them differs from its first value,
the button says how many are changed, and resting on it lists them all. On a low screen the settings scroll (wheel, bar, Tab) and the results stay in sight.
    ⚠ the wheel does not change the value of a drop-down list; only choosing from the list does
"""),
    ("""## Eğitmen modu
Cevap anahtarı (Deney → Eğitmen: cevap anahtarı) yalnız bu mod açıkken menüde ve komut paletinde bulunur. Görünüm → Eğitmen modu ya da
başlangıç ekranındaki ayarlar açıp kapatır; mod kapalı gelir ve program kapanınca kapanır. Başlangıç ekranından açılan laboratuvarlar onunla açılır.
İstenirse 4 ile 32 karakterlik bir PIN konur; dosyaya yalnız tuzlanmış özeti yazılır. Unutulan PIN'i kaldırmak için kullanıcı klasöründeki
.physics_campus/settings.json dosyasından "instructor_pin" kaydını silin.
    ⚠ yanlışlıkla açılmayı önler, gerçek bir koruma değildir: programın kodu açıktır, anahtar sınıf kodu ile öğrenci numarasından yeniden hesaplanabilir
""", """## Instructor mode
The answer key (Experiment → Instructor: answer key) is in the menu and in the command palette only while this mode is on. View → Instructor mode, or
the settings of the start screen, switch it; it is off at first and goes off when the program closes. Laboratories opened from the start screen share it.
A PIN of 4 to 32 characters can be set; only its salted hash is written to disk. To remove a forgotten PIN, delete the "instructor_pin" entry in
.physics_campus/settings.json in the user folder.
    ⚠ it keeps the key from being opened by accident and is no real protection: the program's code is open, and the key can be calculated again from the class code and the student numbers
"""),
    ("""## Grafikler
Pencerenin altındaki her grafik fareyle kullanılır. Tekerlek işaretçinin çevresinde yakınlaştırır; bir eksenin üstünde yalnız o ekseni,
Shift ile yalnız x'i, Ctrl ile yalnız y'yi değiştirir. Sürüklemek kaydırır, çift tıklamak bütün grafiği geri getirir.
İşaretçi bir noktaya yaklaşınca kutuda verideki değer yazar (varsa ± belirsizliğiyle); tıklanan noktanın değeri ekranda kalır. Yakında
nokta yoksa kutu işaretçinin eksenlerdeki yerini ≈ işaretiyle verir; bu bir hesap sonucu değildir.
Sağ tıklama ya da köşedeki üç nokta menüyü açar: x ve y eksenini logaritmik ya da doğrusal yapma ve seçili noktayı ölçüm tablosuna
(Ctrl+M) ekleme. Üç noktanın solundaki ⤢ düğmesi grafiği 3B görünümün ve öteki iki grafiğin yerine büyütür; aynı düğme ya da Esc
eski boyutuna döndürür. Koşu ve canlandırma bu sırada sürer. Logaritmik olmanın anlamsız olduğu eksende (örneğin dB) seçenek kapalıdır.
    ⚠ logaritmik eksende sıfır ve negatif değerlerin yeri yoktur: eğri alt kenara iner, x ≤ 0 olan noktalar çizilmez; sayıları başlığın altında yazar
""", """## Graphs
Every graph at the bottom of the window takes the mouse. The wheel zooms around the pointer; over an axis it changes only that axis,
with Shift only x, with Ctrl only y. Dragging moves the graph, a double click brings the whole graph back.
Near a point the box shows the value in the data (with its ± uncertainty if it has one); a clicked point keeps its value on the
screen. Where no point is near, the box gives the place of the pointer on the axes with the sign ≈; that is not a computed result.
The right button or the three dots in the corner open the menu: a logarithmic or linear x and y axis, and adding the picked point to
the measurement table (Ctrl+M). The ⤢ button left of the dots enlarges the graph over the place of the 3D view and of the other two;
the same button or Esc brings it back. The run and its animation go on meanwhile. Where a logarithm makes no sense (dB, for example) the entry is off.
    ⚠ zero and negative values have no place on a logarithmic axis: the curve falls to the lower edge, points with x ≤ 0 are not drawn; the line under the title counts them
"""),
    ("""## Koşu geçmişi ve karşılaştırma
Başlat ile yapılan her koşu ayarları, tohumu, süresi, durumu, program sürümü, grafikleri, veri tablosu ve sonuç metniyle saklanır.
Sekmenin açılınca kendi gösterdiği örnek koşu sayılmaz. Deney → Koşu geçmişi ve karşılaştırma (Ctrl+G) listeyi açar.
Bu koşuya dön (ya da çift tıklama): ayarlar, metin ve grafikler geri gelir, hesap yapılmaz; Başlat aynı ayarlar ve tohumla yeniden hesaplar.
Karşılaştırma: aynı deneyin iki ya da üç koşusu Ctrl ile seçilir; eğriler üst üste, farkları yandaki grafikte çizilir, değişen ayarlar yazılır.
    fark(x) = y_B(x) − y_A(x);  belirsizlik σ = √(σ_A² + σ_B²), yalnız iki koşunun noktaları aynıysa
    ⚠ x noktaları farklıysa y_B, A'nın noktalarında doğrusal ara değerlemeyle bulunur ve pencere bunu yazar; sivri tepelerde bu hata farkın kendisinden büyük olabilir
Çubuk sınırları farklı histogramlar ve x'in tek değerli fonksiyonu olmayan eğriler çıkarılmaz.
Her laboratuvarın son 50 koşusu kullanıcı klasöründeki .physics_campus/runs altında durur; ölçüm tablosu, tahminler ve öğrenci numarası saklanmaz.
Araştırma modunun taramaları geçmişe girmez, kendi dışa aktarması vardır.
""", """## Run history and comparison
Every run started with Start is kept with its settings, seed, duration, status, program version, graphs, data table and result text.
The example that a tab shows when it is opened is not a run. Experiment → Run history and comparison (Ctrl+G) opens the list.
Go back to this run (or a double click): settings, text and graphs come back without a calculation; Start calculates again with the
same settings and seed.
Comparison: select two or three runs of the same experiment with Ctrl; the curves are drawn over each other, their difference in the
graph beside them, and the settings that changed are listed.
    difference(x) = y_B(x) − y_A(x);  uncertainty σ = √(σ_A² + σ_B²), only if both runs have the same points
    ⚠ if the x points differ, y_B is found at the points of A by linear interpolation, and the window says so; at sharp peaks this error can exceed the difference itself
Histograms with other bar edges and curves that are not a single-valued function of x are not subtracted.
The last 50 runs of each laboratory are in .physics_campus/runs in the user's folder; the measurement table, predictions and the
student's number are not kept. Sweeps of research mode are not in the history; they have their own export.
"""),
    ("""## Araştırma modu
Deney → Araştırma modu bir deneyi bir alanın değerleri boyunca (istenirse ikinci bir alan seri olarak) pencere olmadan koşar. Girdi: taranan
alan, aralık, tekrar sayısı ve ilk tohum; öbür alanlar formdan alınır.
Her nokta ölçülen büyüklükleri hatalarıyla verir; kapalı formülü ya da yayımlanmış değeri olan büyüklük onun yanında yazılır.
    k tekrarın ortalaması, hatası max(s/√k, √Σσᵢ²/k)  (s: tekrarların standart sapması, σᵢ: tekrarın kendi hatası)
Çıktı klasörü: girdi dosyası, her tekrar ve birleşmiş sonuçlar (CSV), her büyüklük için SVG grafik, yöntem metni (sürümler, tohumlar, kaynaklar).
Aynı girdi dosyası penceresiz de koşar: laboratuvarın launch_….py dosyası --research girdi.json ile çağrılır; aynı tohum aynı sayıları verir.
    ⚠ hata yalnız istatistiktir: modelin eksikleri onda görünmez, yöntem metninde yazılıdır; değeri olmayan nokta boş bırakılır
Optik ve Lazer laboratuvarında araştırma modu yoktur; Nükleer ve Parçacık laboratuvarında beş sekmededir: Maddeden geçiş, Dedektör tasarımı,
Hızlandırıcı, Linak, Işık kaynakları.
""", """## Research mode
Experiment → Research mode runs an experiment over the values of one field (and, if wanted, a second field as a series) without the window.
Input: the swept field, its range, the number of repeats and the first seed; the other fields are taken from the form.
Every point gives the measured quantities with their errors; a quantity with a closed formula or a published value has it beside it.
    mean of k repeats, its error max(s/√k, √Σσᵢ²/k)  (s: standard deviation of the repeats, σᵢ: a repeat's own error)
Output folder: the input file, every repeat and the joined results (CSV), an SVG chart for each quantity, a methods text (versions, seeds, sources).
The same input file runs without the window: the laboratory's launch_….py is called with --research input.json; the same seed gives the same numbers.
    ⚠ the error is statistical only: what the model leaves out does not show in it, it is written in the methods text; a point without a value is left empty
The Optics and Laser laboratory has no research mode; the Nuclear and Particle laboratory has it in five tabs: Through matter, Detector design,
Accelerator, Linac, Light sources.
"""),
    (f"""## Sürüm ve yazar mührü
Physics Campus {__version__}. Yazarlar: Serdar Önen, Emre Genc. MIT lisansı.
Yazar mührü, yalnız yazarların bildiği bir cümlenin SHA-256 özetidir:
    {AUTHORSHIP_SEAL}
Programda hiçbir işlevi yoktur, bilgi toplamaz ve bir yere bağlanmaz. Yazarlık tartışılırsa cümle açıklanır; README nasıl sınanacağını yazar.
""", f"""## Version and seal of the authors
Physics Campus {__version__}. Authors: Serdar Önen, Emre Genc. MIT licence.
The seal of the authors is the SHA-256 of a sentence that only the authors know:
    {AUTHORSHIP_SEAL}
It has no function in the program, collects nothing and connects to nothing. If the authorship is ever disputed the sentence is
disclosed; the README says how to check it.
"""),
]
