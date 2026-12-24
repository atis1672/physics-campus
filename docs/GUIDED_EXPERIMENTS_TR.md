# Rehberli deneyler · Physics Campus 1.1.0

Deneyi programda açmak için: ilgili sekmede Deney menüsü → Rehberli deney → Deneyi kur.

Önce tahmininizi yazın, sonra deneyi çalıştırın. Eğitmeniniz sınıf kodu verdiyse Deney → Öğrenci bilgisi'ne sınıf kodunu ve numaranızı girin: ayarlarınız ve rastgele tohumunuz size özel olur, föydeki sayılar örnek ayarlardır. Ölçümlerinizi Deney → Ölçüm tablosu'na yazın.

Bu dosya programdaki deney listesinden üretilir (`python tools/make_worksheets.py`); elle değiştirmeyin. Lisans: CC BY 4.0.

## Öğrenci föyü

### Parçacık Laboratuvarı

#### 1. Rutherford saçılması: alfa ne kadar yaklaşır?

**Amaç:** Altın çekirdeğine gönderilen 5 MeV alfaların en yakın yaklaşma uzaklığını bulmak ve bunu iki çekirdeğin değme uzaklığıyla karşılaştırmak.

**Ayarlar:** Konu: Rutherford saçılması; mermi α, hedef Au-197, laboratuvar enerjisi 5 MeV, çizilen 60 parçacık.

**Tahmininiz (deneyden önce):** Kafa kafaya gelen bir alfa çekirdeğe ne kadar yaklaşır: birkaç fm mi, onlarca fm mi? Saçılan alfaların çoğu küçük açılara mı, büyük açılara mı gider?

..........................................................................................

..........................................................................................

**Soru:** d enerjiyle ters orantılıdır. Alfa enerjisi kaç MeV olunca en yakın yaklaşma değme uzaklığına iner? Enerjiyi o değere getirip bilgi kutusuna bakın.

#### 2. Bragg tepesi: protonlar suda nerede durur?

**Amaç:** Protonların enerjisini yolun sonunda bıraktığını görmek ve menzili NIST PSTAR değeriyle karşılaştırmak.

**Ayarlar:** Hazır deney: Bragg tepesi; parçacık proton, kinetik enerji 150 MeV, malzeme su, kalınlık 20 cm, ikinci katman yok, çizilen 25, toplam 2000.

**Tahmininiz (deneyden önce):** Protonlar enerjilerini suda nasıl bırakır: girişte mi, yol boyunca eşit mi, yolun sonunda mı? Kaç cm gider?

..........................................................................................

..........................................................................................

**Soru:** Enerjiyi 200 MeV ve kalınlığı 30 cm yapın. Tepe nereye kayar? Kalınlığı neden de değiştirmek gerekiyor?

#### 3. Z bozonu: kütle tepesi olay olay

**Amaç:** Z → μ⁺μ⁻ olaylarından değişmez kütleyi ölçmek ve dedektör çözünürlüğünün tepeyi nasıl genişlettiğini görmek.

**Ayarlar:** Olay türü Z → μ⁺μ⁻, manyetik alan 2 T, 20000 çarpışma.

**Tahmininiz (deneyden önce):** İki müonun değişmez kütlesi histogramda hangi değerde tepe yapar? Tepe dar mı olur, geniş mi; genişliği ne belirler?

..........................................................................................

..........................................................................................

**Soru:** Manyetik alanı 0,5 T'ya indirip yeniden başlatın. Tepe nerede kalır, genişliği ne olur? Neden?

#### 4. Olay okuma: pion ile kaon nerede ayırt edilemez?

**Amaç:** Bir çarpışmayı tutup izlere tıklayarak parçacıkların kimliğini ölçülen değerlerden tahmin etmek ve uçuş süresinin hangi momentumda yetmediğini bulmak.

**Ayarlar:** Olay türü φ → K⁺K⁻, manyetik alan 2 T, 20000 çarpışma. Bir olay görününce “Olayı tut ve oku” düğmesine basın ya da bir ize tıklayın.

**Tahmininiz (deneyden önce):** Aynı momentumda pion, kaon ve proton 1,1 m'yi aynı sürede mi alır? Hangisi en geç gelir; momentum arttıkça fark büyür mü, küçülür mü?

..........................................................................................

..........................................................................................

**Soru:** Momentum büyüdükçe β 1'e yaklaşır. Pion ile kaonun 1,1 m'deki uçuş süresi farkı kaç GeV/c'nin üstünde 80 ps'lik çözünürlüğün üç katından küçük kalır? Δt = L (m_K² − m_π²) / (2 p² c) ile hesaplayın ve pencerede “π, K ve p'yi ayırt edemiyor” yazan izlerle karşılaştırın.

#### 5. FODO halkası: kararlılık sınırı

**Amaç:** Odaklayan ve dağıtan mercekler arasındaki dengenin demeti nasıl tuttuğunu ve nerede tutamadığını bulmak.

**Ayarlar:** Parçacık proton, momentum 7 GeV/c, 24 hücre, hücre boyu 10 m, odak uzaklığı 4 m; öbür alanlar varsayılan.

**Tahmininiz (deneyden önce):** Mercekler güçlendikçe (odak uzaklığı küçüldükçe) halka hep daha mı kararlı olur, yoksa bir sınır var mı?

..........................................................................................

..........................................................................................

**Soru:** Odak uzaklığını adım adım azaltın. Hangi değerin altında program halkayı kararsız bulur? Bunu hücre boyuyla ilişkilendirin.

#### 6. Ondülatör: hangi enerjide ışık verir?

**Amaç:** Ondülatörün ilk harmonik enerjisini hesaplamak ve K parametresinin rengi nasıl değiştirdiğini görmek.

**Ayarlar:** Kaynak: ondülatör; elektron enerjisi 3 GeV, periyot 18 mm, K = 1.8; öbür alanlar varsayılan (MAX IV benzeri).

**Tahmininiz (deneyden önce):** K büyüyünce ışığın foton enerjisi artar mı, azalır mı? Elektron enerjisi artınca ne olur?

..........................................................................................

..........................................................................................

**Soru:** K'yı 1.0'a indirin (mıknatıs aralığını açmak gibi). İlk harmonik enerjisi kaç keV olur?

#### 7. Kristale çarpma: elektron bir atomu yerinden oynatabilir mi?

**Amaç:** Hızlı bir elektronun bakır atomuna verebileceği en büyük enerjiyi bulmak ve yer değiştirme eşiğiyle karşılaştırmak.

**Ayarlar:** Metal Cu; parçacık elektron, enerji 1 MeV. Kristal benzetimi için isteğe bağlı ase kütüphanesi gerekir; bu hesap onsuz da görünür.

**Tahmininiz (deneyden önce):** Bir elektron kendisinden on binlerce kat ağır bir bakır atomuna en çok kaç eV aktarabilir: 1 eV mi, 10 eV mi, 100 eV mi?

..........................................................................................

..........................................................................................

**Soru:** Eşik 19 eV ise elektronun en az kaç MeV olması gerekir? Enerji alanını değiştirerek bulun.

### Optik ve Lazer Laboratuvarı

#### 1. Rezonatör: hangi uzunlukta kararlı?

**Amaç:** İki küresel aynalı bir rezonatörün kararlılık koşulunu (0 < g1·g2 < 1) uzunluğu değiştirerek bulmak.

**Ayarlar:** Işın: rezonatör; dalga boyu 1064 nm, uzunluk 300 mm, R1 = 500 mm, R2 = 400 mm, mod TEM00.

**Tahmininiz (deneyden önce):** Aynalar arası uzaklık arttıkça rezonatör hep kararlı kalır mı? Kararsız aralıklar varsa nerede olabilir?

..........................................................................................

..........................................................................................

**Soru:** Uzunluğu 300 mm'den 1000 mm'ye kadar artırın. Hangi aralıklarda rezonatör kararlı?

#### 2. Pockels hücresi: KD*P'nin yarım dalga gerilimi

**Amaç:** Bir elektro-optik kristalin ışığı açıp kapamak için gereken gerilimi (Vπ) bulmak.

**Ayarlar:** Polarizasyon: Pockels; dalga boyu 632.8 nm, kristal KD*P, gerilim 1000 V, analizör 90° (çapraz).

**Tahmininiz (deneyden önce):** Kristale gerilim uyguladıkça çapraz analizörden geçen ışık nasıl değişir? Yarım dalga gerilimi volt mertebesinde mi, kilovolt mertebesinde mi?

..........................................................................................

..........................................................................................

**Soru:** Gerilimi Vπ'ye getirin: geçen ışık ne olur? Sonra dalga boyunu 1064 nm yapın: Vπ kaç kV olur?

#### 3. Airy diski: ilk karanlık halka

**Amaç:** Dairesel bir açıklığın kırınım deseninde ilk karanlık halkanın yarıçapını ölçmek (1,22 λ z / D).

**Ayarlar:** Kırınım: dairesel delik; dalga boyu 632.8 nm, çap 1 mm, uzak alan, uzaklık 1 m.

**Tahmininiz (deneyden önce):** Dairesel bir açıklığın uzaktaki görüntüsü neye benzer? Açıklık küçülünce halkalar büyür mü, küçülür mü?

..........................................................................................

..........................................................................................

**Soru:** Çapı 0,5 mm yapın. Halka ne olur? Bu, bir teleskobun ayırma gücü için ne söyler?

#### 4. Yansıma önleyici kaplama: neden sıfıra inmiyor?

**Amaç:** Çeyrek dalga MgF2 kaplamanın cam yüzeyin yansımasını ne kadar düşürdüğünü görmek.

**Ayarlar:** İnce film: yansıma önleyici; katman MgF2 q, ön ortam hava, alt taş BK7, tasarım dalga boyu 550 nm, 440-800 nm, 0°.

**Tahmininiz (deneyden önce):** Çeyrek dalga MgF2 kaplama camın yansımasını sıfıra indirir mi? Hangi dalga boylarında en etkili olur?

..........................................................................................

..........................................................................................

**Soru:** Yansıma neden sıfır olmuyor? Hangi kırılma indisli bir katman sıfır verirdi?

#### 5. Lazer eşiği: ne zaman ışık verir?

**Amaç:** Pompa gücü eşiği geçince lazerin nasıl başladığını ve çıkış aynasının eşiği ve verimi nasıl değiştirdiğini görmek.

**Ayarlar:** Lazer: açılış ve sürekli çıkış; ortam Nd:YAG, kristal 10 mm, kovuk 150 mm, leke 200 µm, çıkış aynası %5, öbür kayıp %2, pompa 0.3 W.

**Tahmininiz (deneyden önce):** Pompa gücü artırıldıkça çıkış gücü nasıl değişir: hemen mi başlar, bir eşikten sonra mı? Grafik nasıl bir çizgi olur?

..........................................................................................

..........................................................................................

**Soru:** Çıkış aynasının geçirgenliğini %10 yapın. Eşik ve eğim nasıl değişir? Neden?

#### 6. İkinci harmonik: BBO'nun faz uyum açısı

**Amaç:** 1064 nm'den 532 nm üretmek için BBO kristalinin hangi açıyla kesileceğini ve açıya ne kadar duyarlı olduğunu bulmak.

**Ayarlar:** İkinci harmonik: BBO; dalga boyu 1064 nm, tip I, uzunluk 5 mm, şiddet 100 MW/cm², eğim 0.

**Tahmininiz (deneyden önce):** Kristal faz uyumu açısından biraz eğilince ikinci harmonik ne kadar azalır: biraz mı, neredeyse tamamen mi?

..........................................................................................

..........................................................................................

**Soru:** Eğimi 0.5 mrad, sonra 1 mrad yapın. Dönüşüm ne olur?

#### 7. Fiber: sıfır dağılım neden veri sayfasından farklı?

**Amaç:** SMF-28 benzeri bir fiberde dağılımın sıfır olduğu dalga boyunu bulmak ve modelin gerçek fiberden nerede ayrıldığını tartışmak.

**Ayarlar:** Fotonik: fiber; dalga boyu 1550 nm, çekirdek çapı 8.2 µm, Δ = %0.36.

**Tahmininiz (deneyden önce):** Tek modlu fiberin dispersiyonu hangi dalga boyu yakınında sıfırdan geçer: 850 nm, 1310 nm ya da 1550 nm?

..........................................................................................

..........................................................................................

**Soru:** Model neden 7-27 nm aşağıda kalıyor? Hangi varsayımlar sıfırı kaydırır?

## Eğitmen notu

Her deneyin öğrenciye özel ayarları ve beklenen sonuçları: Deney → Eğitmen: cevap anahtarı (sınıf kodu ve numara aralığı ile).

### Parçacık Laboratuvarı

#### 1. Rutherford saçılması: alfa ne kadar yaklaşır?

**Ne göreceksiniz:** Yörüngeler hiperbol çizer; kafa kafaya gelen alfa çekirdeğe en çok d ≈ 46,4 fm yaklaşıp geri döner. Değme uzaklığı yaklaşık 10,9 fm olduğu için nükleer kuvvet devreye girmez; ölçülen açı dağılımı Rutherford formülünün üstüne oturur.

**Cevap:** Yaklaşık 21,3 MeV (5 MeV × 46,4 / 10,9). Bunun üstünde geri saçılan alfalar çekirdeğe değer; gerçek ölçümlerde orada Rutherford formülünden sapma başlar (anomal saçılma).

**Modelin sınırı:** Çekirdekler nokta yük gibi alınır; elektronların perdelemesi ve nükleer kuvvet hesaba girmez. Değme uzaklığının altında sonuçlar geçerli değildir.

#### 2. Bragg tepesi: protonlar suda nerede durur?

**Ne göreceksiniz:** “Derinliğe göre bırakılan enerji” grafiği önce yavaş yükselir, 15,8 cm civarında keskin bir tepe yapar ve hemen düşer. Programın CSDA menzili 15,77 cm; NIST PSTAR 15,77 g/cm² veriyor. Tepe, son milimetrelerde yavaşlayan protonların çok daha fazla enerji bırakmasından doğar.

**Cevap:** Yaklaşık 26,0 cm'ye (PSTAR 25,96 g/cm²). 20 cm'lik su 200 MeV protonları durduramaz: protonlar tepeyi yapmadan arkadan çıkar. Proton tedavisinde tepe bu yüzden enerjiyle tümörün derinliğine taşınır.

**Modelin sınırı:** Doz ya da zırh hesabı değildir. Nükleer etkileşimler basitleştirilmiş, nötronlar izlenmez; menzil yayılması ve çok küçük enerjiler yaklaşık hesaplanır.

#### 3. Z bozonu: kütle tepesi olay olay

**Ne göreceksiniz:** Histogram olay geldikçe dolar; tepe 91,2 GeV'de (Z kütlesi 91,19 GeV, doğal genişlik 2,5 GeV). Ölçülen tepe bundan biraz daha geniştir, çünkü müonların momentumu izlerin bükülmesinden ölçülür.

**Cevap:** Tepe 91 GeV'de kalır ama yaklaşık iki kat genişler. Momentum çözünürlüğü σp/p ∝ p / (B L²): zayıf alanda iz daha az bükülür ve aynı konum hatası daha büyük momentum hatası verir.

**Modelin sınırı:** Olaylar Breit-Wigner dağılımından üretilir; parton dağılımları, ışıma düzeltmeleri ve gerçek tetikleme yoktur. Dedektör tek bir silindir olarak basitleştirilmiştir.

#### 4. Olay okuma: pion ile kaon nerede ayırt edilemez?

**Ne göreceksiniz:** Pencerede her parçacığın ölçülen yükü, momentumu, hızı (β), ayrı ölçülen p ve β'dan kütlesi, kalorimetre enerjisi ve nerede durduğu görünür; gerçek kimlik ancak istenince açılır. 1 GeV/c'nin altındaki kaonlarda kütle 0,49 GeV/c² çevresinde çıkar ve uçuş süresi yalnız K'ya uyar. İki kaonu seçip türünü K yapınca değişmez kütle φ'nin kütlesini (1,019 GeV/c²) verir.

**Cevap:** Yaklaşık 1,3 GeV/c: p = √(L (m_K² − m_π²) / (2c · 3σt)) = 1,31 GeV/c. Kaon ile proton 2,2 GeV/c'ye kadar ayrılır. Daha yüksek momentumda deneyler iyonlaşma kaybı (dE/dx), Çerenkov ya da geçiş ışıması dedektörleri kullanır; uçuş süresi tek başına yetmez.

**Modelin sınırı:** Uçuş yolu demet hattından hesaplanır, zaman çözünürlüğü sabit ve kuyruksuzdur; dE/dx ölçümü yoktur. Hadronik kalorimetre %100/√E çözünürlükle alınır; yeniden yapılandırma hatası ve üst üste binen çarpışma yoktur.

#### 5. FODO halkası: kararlılık sınırı

**Ne göreceksiniz:** Demet halkada döner ve boyu sınırlı kalır. Hücre başına faz ilerlemesi μ = 2 arcsin(L / 4f) = 77,4°.

**Cevap:** f < L/4 = 2,5 m olunca: μ 180°'ye ulaşır, |iz(M)| > 2 olur ve demet büyüyerek kaybolur. 2,51 m kararlı, 2,49 m kararsız.

**Modelin sınırı:** İnce mercek yaklaşımı ve doğrusal optik; sekstupol ve ışımanın dışında doğrusal olmayan etkiler, hatalar ve bağlaşım yoktur.

#### 6. Ondülatör: hangi enerjide ışık verir?

**Ne göreceksiniz:** Spektrumda tek sayılı harmonikler görünür. İlk harmonik λ1 = λu (1 + K²/2) / 2γ² = 0,684 nm, yani 1,81 keV.

**Cevap:** 3,17 keV: enerji 1 / (1 + K²/2) ile orantılı, 1,81 × 2,62 / 1,5. Işın hatlarında enerji böyle ayarlanır.

**Modelin sınırı:** Alan sinüs biçiminde ve kusursuz alınır; faz hataları, alanın uçları ve enerji yayılmasının tüm etkisi yaklaşık hesaplanır.

#### 7. Kristale çarpma: elektron bir atomu yerinden oynatabilir mi?

**Ne göreceksiniz:** Form altındaki satır: 1 MeV elektron bu atoma en çok 68 eV verebilir (Tmax = 2E(E + 2mc²) / Mc²). Bu, bakırın en düşük yer değiştirme eşiğinin (yaklaşık 19 eV, <100> yönünde) üstünde.

**Cevap:** Yaklaşık 0,40 MeV. Elektron mikroskoplarında hasarın belli bir hızlandırma geriliminin üstünde başlaması bundandır.

**Modelin sınırı:** Tmax yalnız iki cisim çarpışması; eşik yöne ve sıcaklığa bağlıdır (dpa hesaplarında yön ortalaması olarak 30 eV kullanılır). Kristal benzetimi EMT potansiyeli, küçük hücre ve birkaç ps ile çalışır; elektronik durdurma yoktur.

### Optik ve Lazer Laboratuvarı

#### 1. Rezonatör: hangi uzunlukta kararlı?

**Ne göreceksiniz:** g1 = 1 − L/R1 = 0,4, g2 = 0,25, çarpım 0,1: rezonatör kararlı, mod kaplar arasında sınırlı bir bel yapar.

**Cevap:** 0-400 mm ve 500-900 mm. 400 ile 500 mm arasında g1·g2 < 0, 900 mm'nin üstünde g1·g2 > 1 olur. Sınırlarda mod büyüklüğü sonsuza gider.

**Modelin sınırı:** Paraksiyel Gauss optiği; aynaların açıklığı, kırınım kayıpları ve kazanç ortamının merceklenmesi yoktur.

#### 2. Pockels hücresi: KD*P'nin yarım dalga gerilimi

**Ne göreceksiniz:** Bilgi kutusu Vπ ≈ 3,73 kV verir: λ / (2 no³ r63). 1000 V'ta gecikme 48°, çapraz analizörden az ışık geçer.

**Cevap:** Vπ'de polarizasyon 90° döner ve ışığın tamamı geçer. 1064 nm'de Vπ ≈ 6,4 kV, veri sayfalarındaki değerle aynı; λ ile orantılı, kırılma indisi azaldığı için biraz daha fazla.

**Modelin sınırı:** Elektro-optik katsayı sabit alınır; sıcaklık, piezo-elektrik rezonanslar ve elektrot kenarları yoktur.

#### 3. Airy diski: ilk karanlık halka

**Ne göreceksiniz:** Merkezde parlak bir disk ve sönükleşen halkalar. İlk karanlık halka 0,772 mm yarıçapında: 1,22 × 632,8 nm × 1 m / 1 mm.

**Cevap:** Yarıçap iki katına, 1,544 mm'ye çıkar. Açıklık büyüdükçe disk küçülür: büyük aynalı teleskoplar daha yakın iki yıldızı ayırır (Rayleigh ölçütü).

**Modelin sınırı:** Skaler kırınım, tek dalga boyu ve düz dalga; açıklığın kenar kalınlığı ve polarizasyon yoktur.

#### 4. Yansıma önleyici kaplama: neden sıfıra inmiyor?

**Ne göreceksiniz:** Çıplak BK7 550 nm'de %4,24 yansıtır; kaplama bunu %1,25'e indirir. Eğri 550 nm'de en düşük, iki uçta yükselir.

**Cevap:** Sıfır için n1 = √(n0·ns) = 1,232 gerekir; MgF2 1,38. Daha düşük indisli dayanıklı malzeme olmadığı için iki-üç katlı kaplama kullanılır (Üç katlı AR deneyine bakın).

**Modelin sınırı:** Katmanlar düzgün, homojen ve kayıpsız; yüzey pürüzlülüğü ve gözenekler yoktur.

#### 5. Lazer eşiği: ne zaman ışık verir?

**Ne göreceksiniz:** Eşik ≈ 102 mW, eğim verimi ≈ %43,7. Açılışta çıkış birkaç sönen salınım (relaksasyon salınımları) yapıp sabitlenir.

**Cevap:** Eşik ≈ 180 mW'a çıkar, eğim ≈ %51,1'e yükselir: daha fazla kayıp için daha fazla kazanç gerekir, ama çıkan ışığın kayıplar içindeki payı artar. En iyi çıkış aynası ikisinin dengesidir.

**Modelin sınırı:** Hız denklemleri, tek mod ve düzgün pompa; ısıl mercek ve uzaysal yanma yoktur. Lazer güvenlik sınıfı hesaplanmaz.

#### 6. İkinci harmonik: BBO'nun faz uyum açısı

**Ne göreceksiniz:** Faz uyum açısı θ ≈ 22,8° (Kato'nun ölçümüyle aynı). Kristal boyunca yeşil güç büyür.

**Cevap:** 0,5 mrad'da dönüşüm yaklaşık yarıya iner, 1 mrad'da neredeyse kalmaz (yaklaşık %2). Kabul açısı (tam genişlik) 5 mm'lik kristalde yaklaşık 1 mrad; uzun kristal daha çok dönüştürür ama daha dar açı ister.

**Modelin sınırı:** Düz dalga, sürekli ışın; demet yürümesi, ısınma ve ikinci harmoniğin soğurulması basitleştirilmiştir.

#### 7. Fiber: sıfır dağılım neden veri sayfasından farklı?

**Ne göreceksiniz:** Tek modlu fiber; dağılım grafiği 1297 nm civarında sıfırdan geçer. Corning SMF-28 veri sayfası 1304-1324 nm verir.

**Cevap:** Model basamak profilli, Δ dalga boyundan bağımsız ve çekirdek katkısını yalnız saf silikadan alıyor. Gerçek fiberde Ge katkılı çekirdeğin malzeme dağılımı ve dereceli profil dalga kılavuzu dağılımını değiştirir; üretim toleransı da aralığı açar.

**Modelin sınırı:** Zayıf yönlendirme (LP modları), dairesel ve düz fiber; bükülme, çift kırılma ve polarizasyon mod dağılımı yoktur.
