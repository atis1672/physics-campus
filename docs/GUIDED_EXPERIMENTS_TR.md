# Rehberli deneyler · Physics Campus 1.1.0

Deneyi programda açmak için: ilgili sekmede Deney menüsü → Rehberli deney → Deneyi kur.

Önce tahmininizi yazın, sonra deneyi çalıştırın. Eğitmeniniz sınıf kodu verdiyse Deney → Öğrenci bilgisi'ne sınıf kodunu ve numaranızı girin: ayarlarınız ve rastgele tohumunuz size özel olur, föydeki sayılar örnek ayarlardır. Ölçümlerinizi Deney → Ölçüm tablosu'na yazın.

Üç düzey: soru rehberli kısımdır (lisans); derinleştirme türetme, sistematik hatalar ve kendi ayarlarınızı ister (yüksek lisans); araştırma kendi verinizle ya da yayımlanmış veriyle gerçek bir hesap ister ve sonucu kaynağıyla birlikte yayımlanmış değerle karşılaştırır (doktora). Eğitmen hangi düzeylerin yapılacağını söyler. Cevap anahtarı yalnız 1. düzey içindir; 2. ve 3. düzeyin cevabı türetmenin ve karşılaştırmanın kendisidir.

Bu dosya programdaki deney listesinden üretilir (`python tools/make_worksheets.py`); elle değiştirmeyin. Lisans: CC BY 4.0.

## Öğrenci föyü

### Nükleer ve Parçacık Fiziği Laboratuvarı

#### 1. Rutherford saçılması: alfa ne kadar yaklaşır?

**Amaç:** Altın çekirdeğine gönderilen 5 MeV alfaların en yakın yaklaşma uzaklığını bulmak ve bunu iki çekirdeğin değme uzaklığıyla karşılaştırmak.

**Ayarlar:** Konu: Rutherford saçılması; mermi α, hedef Au-197, laboratuvar enerjisi 5 MeV, çizilen 60 parçacık.

**Tahmininiz (deneyden önce):** Kafa kafaya gelen bir alfa çekirdeğe ne kadar yaklaşır: birkaç fm mi, onlarca fm mi? Saçılan alfaların çoğu küçük açılara mı, büyük açılara mı gider?

..........................................................................................

..........................................................................................

**Soru (1. düzey, lisans):** d enerjiyle ters orantılıdır. Alfa enerjisi kaç MeV olunca en yakın yaklaşma değme uzaklığına iner? Enerjiyi o değere getirip bilgi kutusuna bakın.

**Derinleştirme (2. düzey, yüksek lisans):** En yakın yaklaşmayı enerji korunumundan türetin: d = zZe²/(4πε₀·E_km), E_km = E_lab·M/(m + M). Altında ve bakırda E_lab yerine E_km kullanmanın d'yi yüzde kaç değiştirdiğini hesaplayın. Çarpma parametresi ile saçılma açısı arasındaki b = (d/2)·cot(θ/2) bağıntısını türetip çizilen yörüngelerden birkaçıyla sınayın. Sistematik hata: alfa hedef folyoda enerji kaybeder; Maddeden geçiş sekmesinde 5 MeV alfanın 1 µm kurşunda (altına en yakın malzeme) bıraktığı enerjiyi bulun ve d'ye etkisini hesaplayın.

**Araştırma (3. düzey, doktora):** Geiger ve Marsden'in altın ölçümlerini (Phil. Mag. 25, 604, 1913; açı ve sayım tablosu) Ölçüm tablosuna girin: x = 1/sin⁴(θ/2), y = sayım. Orijinden doğru modelini uyarlayın; χ²/sd ve p değerinden Rutherford yasasının verilere uyup uymadığını söyleyin. Sonra Farwell ve Wegner'in kurşun ölçümünde (Phys. Rev. 95, 1212, 1954) Rutherford'dan sapmanın başladığı alfa enerjisinden temas uzaklığını bulun ve programın 1,2·(A₁^⅓ + A₂^⅓) + 2 fm değeriyle karşılaştırın.

#### 2. Bragg tepesi: protonlar suda nerede durur?

**Amaç:** Protonların enerjisini yolun sonunda bıraktığını görmek ve menzili NIST PSTAR değeriyle karşılaştırmak.

**Ayarlar:** Hazır deney: Bragg tepesi; parçacık proton, kinetik enerji 150 MeV, malzeme su, kalınlık 20 cm, ikinci katman yok, çizilen 25, toplam 2000.

**Tahmininiz (deneyden önce):** Protonlar enerjilerini suda nasıl bırakır: girişte mi, yol boyunca eşit mi, yolun sonunda mı? Kaç cm gider?

..........................................................................................

..........................................................................................

**Soru (1. düzey, lisans):** Enerjiyi 200 MeV ve kalınlığı 30 cm yapın. Tepe nereye kayar? Kalınlığı neden de değiştirmek gerekiyor?

**Derinleştirme (2. düzey, yüksek lisans):** Bethe formülünden menzilin enerjiyle yaklaşık R ∝ E^p gittiğini gösterin (Bragg–Kleeman kuralı, p ≈ 1,75–1,8). 70, 100, 150, 200 ve 230 MeV için CSDA menzilini okuyun, Ölçüm tablosunda kuvvet yasasını uyarlayıp p'yi ± hatasıyla bulun. Sistematik hata: Bethe formülündeki ln(2mc²β²γ²/I) teriminden, suyun ortalama uyarılma enerjisi I'nın 75 eV'tan (ICRU 49) 78 eV'a (ICRU 90) çıkmasının 150 MeV'de menzili yaklaşık yüzde kaç değiştirdiğini kestirin.

**Araştırma (3. düzey, doktora):** NIST PSTAR'dan (physics.nist.gov) suda 50–250 MeV proton CSDA menzillerini alın, aynı enerjilerde programın değerleriyle karşılaştırıp bağıl farkı enerjiye göre çizin. Yayımlanmış bir su fantomu derinlik-doz eğrisini Ölçüm tablosuna girip R80'i (tepenin arkasında dozun %80'e düştüğü derinlik) bulun; R80'in CSDA menziline yakın olduğu bilinir (Paganetti, Phys. Med. Biol. 57, R99, 2012). Farkın nedenlerini (menzil yayılması, nükleer etkileşimler, I değeri) tartışın.

#### 3. Z bozonu: kütle tepesi olay olay

**Amaç:** Z → μ⁺μ⁻ olaylarından değişmez kütleyi ölçmek ve dedektör çözünürlüğünün tepeyi nasıl genişlettiğini görmek.

**Ayarlar:** Olay türü Z → μ⁺μ⁻, manyetik alan 2 T, 20000 çarpışma.

**Tahmininiz (deneyden önce):** İki müonun değişmez kütlesi histogramda hangi değerde tepe yapar? Tepe dar mı olur, geniş mi; genişliği ne belirler?

..........................................................................................

..........................................................................................

**Soru (1. düzey, lisans):** Manyetik alanı 0,5 T'ya indirip yeniden başlatın. Tepe nerede kalır, genişliği ne olur? Neden?

**Derinleştirme (2. düzey, yüksek lisans):** Kütle çözünürlüğünü türetin: kütlesi küçük iki parçacık için m² ≈ 2p₁p₂(1 − cos θ₁₂); açı hatası ihmal edilirse σ_m/m = ½·√((σ₁/p₁)² + (σ₂/p₂)²). Programın iz çözünürlüğüyle (2 T'da σ_pT/pT = 3·10⁻⁴·pT ⊕ 0,008, alanla ters orantılı; PARTICLE_LAB.md) 45 GeV'lik müonlar için beklenen genişliği hesaplayın, Z'nin doğal genişliğiyle (Γ = 2,4952 GeV, PDG) birleştirip tepenin yarı yükseklikteki tam genişliğiyle karşılaştırın. Sistematik hata: manyetik alanın ölçeği %0,1 hatalıysa tepe kaç MeV kayar?

**Araştırma (3. düzey, doktora):** Açık veriden (ör. CMS ya da ATLAS, opendata.cern.ch) Z → μμ olaylarının değişmez kütle dağılımını alın ve kendi koşunuzun CSV'siyle yan yana koyun. Breit–Wigner ile Gauss'un katlamasını (Voigt) kendi kodunuzla (ör. scipy) iki veriye de uyarlayın; kütleyi ve deneysel çözünürlüğü bulun, kütleyi LEP sonucuyla (m_Z = 91,1876 ± 0,0021 GeV, PDG) karşılaştırın. Farkı neyin açıkladığını (alan ölçeği, malzeme, son durum ışıması) yazın.

#### 4. Olay okuma: pion ile kaon nerede ayırt edilemez?

**Amaç:** Bir çarpışmayı tutup izlere tıklayarak parçacıkların kimliğini ölçülen değerlerden tahmin etmek ve uçuş süresinin hangi momentumda yetmediğini bulmak.

**Ayarlar:** Olay türü φ → K⁺K⁻, manyetik alan 2 T, 20000 çarpışma. Bir olay görününce “Olayı tut ve oku” düğmesine basın ya da bir ize tıklayın.

**Tahmininiz (deneyden önce):** Aynı momentumda pion, kaon ve proton 1,1 m'yi aynı sürede mi alır? Hangisi en geç gelir; momentum arttıkça fark büyür mü, küçülür mü?

..........................................................................................

..........................................................................................

**Soru (1. düzey, lisans):** Momentum büyüdükçe β 1'e yaklaşır. Pion ile kaonun 1,1 m'deki uçuş süresi farkı kaç GeV/c'nin üstünde 80 ps'lik çözünürlüğün üç katından küçük kalır? Δt = L (m_K² − m_π²) / (2 p² c) ile hesaplayın ve pencerede “π, K ve p'yi ayırt edemiyor” yazan izlerle karşılaştırın.

**Derinleştirme (2. düzey, yüksek lisans):** Δt ≈ L(m_K² − m_π²)/(2p²c) yaklaşımını β = p/√(p² + m²)'den türetin ve 1 GeV/c'de kesin formülle farkını hesaplayın. Ayırma gücünü n_σ = Δt/σ_t olarak yazıp ayrımın bittiği momentumun 1/√σ_t ve √L ile ölçeklendiğini gösterin; 50 ps ve 120 ps için hesaplayın. Sistematik hata: uçuş yolunun 1 cm belirsizliği ve çarpışma anının 30 ps belirsizliği σ_t'ye nasıl eklenir?

**Araştırma (3. düzey, doktora):** Yayımlanmış bir uçuş süresi sisteminin başarımını okuyun (ör. ALICE TOF, çözünürlük yaklaşık 80 ps; Eur. Phys. J. Plus 128, 44, 2013). Makaledeki β–p dağılımından π/K ayrımının bittiği momentumu çıkarın, ALICE'in yaklaşık 3,7 m'lik uçuş yoluna göre ölçekleyip programın 80 ps ve 1,1 m için verdiği değerle karşılaştırın.

#### 5. FODO halkası: kararlılık sınırı

**Amaç:** Odaklayan ve dağıtan mercekler arasındaki dengenin demeti nasıl tuttuğunu ve nerede tutamadığını bulmak.

**Ayarlar:** Parçacık proton, momentum 7 GeV/c, 24 hücre, hücre boyu 10 m, odak uzaklığı 4 m; öbür alanlar varsayılan.

**Tahmininiz (deneyden önce):** Mercekler güçlendikçe (odak uzaklığı küçüldükçe) halka hep daha mı kararlı olur, yoksa bir sınır var mı?

..........................................................................................

..........................................................................................

**Soru (1. düzey, lisans):** Odak uzaklığını adım adım azaltın. Hangi değerin altında program halkayı kararsız bulur? Bunu hücre boyuyla ilişkilendirin.

**Derinleştirme (2. düzey, yüksek lisans):** İnce mercek matrisleriyle bir FODO hücresinin transfer matrisini yazın ve cos μ = 1 − L²/(8f²) bağıntısını türetin (L hücre boyu, f her merceğin odak uzaklığı); |cos μ| ≤ 1'den kararlılık sınırı f ≥ L/4'ü gösterin. β_max = L(1 + sin(μ/2))/sin μ'yu türetip programın β grafiğiyle karşılaştırın. Halkanın ayarını Q = N·μ/2π'den hesaplayın; tam ve yarım sayılara yakın ayarın neden tehlikeli olduğunu (rezonans) açıklayın. Sistematik hata: odak uzaklığındaki %1 hata ayarı ne kadar kaydırır?

**Araştırma (3. düzey, doktora):** Gerçek bir halkanın ark hücresini kurun: LHC Design Report Cilt 1 (CERN-2004-003) hücre boyunu yaklaşık 106,9 m, hücre başına faz ilerlemesini yaklaşık 90° verir. Odak uzaklığını bu faz ilerlemesini verecek şekilde seçin; programın β grafiğinden β_max'ı okuyup ince mercek formülüyle ve rapordaki yaklaşık 180 m ile karşılaştırın. Farkın nedenini (kalın mercekler, dipoller, yerleşim) yazın.

#### 6. Ondülatör: hangi enerjide ışık verir?

**Amaç:** Ondülatörün ilk harmonik enerjisini hesaplamak ve K parametresinin rengi nasıl değiştirdiğini görmek.

**Ayarlar:** Kaynak: ondülatör; elektron enerjisi 3 GeV, periyot 18 mm, K = 1,8; öbür alanlar varsayılan (MAX IV benzeri).

**Tahmininiz (deneyden önce):** K büyüyünce ışığın foton enerjisi artar mı, azalır mı? Elektron enerjisi artınca ne olur?

..........................................................................................

..........................................................................................

**Soru (1. düzey, lisans):** K'yı 1,0'a indirin (mıknatıs aralığını açmak gibi). İlk harmonik enerjisi kaç keV olur?

**Derinleştirme (2. düzey, yüksek lisans):** Ondülatör denklemini türetin: λ₁ = λ_u/(2γ²)·(1 + K²/2 + γ²θ²). K = 0,934·B[T]·λ_u[cm] ile K = 1,8'in kaç tesla demek olduğunu bulun. Elektron enerjisini ve K'yı değiştirip birinci harmoniğin enerjisini Ölçüm tablosuna yazın; E₁·(1 + K²/2)'nin γ²'ye karşı orijinden doğru olduğunu sınayın. Sistematik hata: elektron enerjisinin %0,1 yayılması harmoniği yaklaşık ne kadar genişletir; bunu doğal genişlikle (yaklaşık 1/N, N periyot sayısı) karşılaştırın.

**Araştırma (3. düzey, doktora):** Gerçek bir ondülatör hattının yayımlanmış değerlerini (elektron enerjisi, periyot, K aralığı; tesisin veri sayfası) programa girin, birinci harmoniğin ayar aralığını hesaplayın ve hattın yayımlanmış foton enerjisi aralığıyla karşılaştırın. Aynı değerlerle SPECTRA'da (Tanaka ve Kitamura, J. Synchrotron Rad. 8, 1221, 2001) hesap yapıp tepe enerjisini ve genişliği karşılaştırın; farkı (emitans, enerji yayılması, sonlu periyot sayısı) tartışın.

#### 7. Kristale çarpma: elektron bir atomu yerinden oynatabilir mi?

**Amaç:** Hızlı bir elektronun bakır atomuna verebileceği en büyük enerjiyi bulmak ve yer değiştirme eşiğiyle karşılaştırmak.

**Ayarlar:** Metal Cu; parçacık elektron, enerji 1 MeV. Bu hesap benzetimi başlatmadan, formun altında görünür.

**Tahmininiz (deneyden önce):** Bir elektron kendisinden on binlerce kat ağır bir bakır atomuna en çok kaç eV aktarabilir: 1 eV mi, 10 eV mi, 100 eV mi?

..........................................................................................

..........................................................................................

**Soru (1. düzey, lisans):** Eşik 19 eV ise elektronun en az kaç MeV olması gerekir? Enerji alanını değiştirerek bulun.

**Derinleştirme (2. düzey, yüksek lisans):** Göreli iki cisim çarpışmasından en büyük enerji aktarımını türetin: T_max = 2E(E + 2mc²)/(Mc²), M ≫ m. Bakırın eşiği 19 eV (<100>) ile 30 eV (yön ortalaması) arasında değişince gereken en düşük elektron enerjisinin nasıl değiştiğini hesaplayın. Aynı hesabı nikel ve altın için yapıp atom kütlesiyle nasıl ölçeklendiğini gösterin. Sistematik hata: eşik yöne ve sıcaklığa bağlıdır; en düşük enerjiyi bir aralık olarak verin.

**Araştırma (3. düzey, doktora):** Bakırda elektron mikroskobunda ölçülmüş eşik yüzeyini okuyun (King, Merkle ve Meshii, Phys. Rev. B 23, 6319, 1981). Yayımlanmış eşiklerden en düşük elektron enerjilerini hesaplayın ve makalenin hızlandırma gerilimleriyle karşılaştırın. Programın kristal benzetimini farklı yönlerde ve enerjilerde çalıştırıp atomun yerinden çıktığı en düşük aktarımı bulun, yayımlanmış değerle karşılaştırın ve EMT potansiyelinin sınırını tartışın.

#### 8. Beta spektrumu: P-32'nin uç noktası ve log ft

**Amaç:** P-32 spektrumundan Kurie çizimiyle uç nokta enerjisini ölçmek, kütlelerden gelen Q ile karşılaştırmak ve log ft'yi ENSDF değeriyle sınamak.

**Ayarlar:** Tür: beta spektrumu; ana çekirdek P-32, düzey 0 keV, dal %100, izinli şekil, 200000 olay, çözünürlük (FWHM) 0 keV, eşik 0 keV, Kurie aralığı kendiliğinden, göreli Fermi fonksiyonu; tohum 2026.

**Tahmininiz (deneyden önce):** Beta elektronlarının hepsi aynı enerjiyle mi çıkar, yoksa enerjileri yayılır mı? Ortalama enerji uç nokta enerjisinin yarısından büyük mü, küçük mü?

..........................................................................................

..........................................................................................

**Soru (1. düzey, lisans):** Çözünürlüğü 50 keV'e, eşiği 100 keV'e çıkarıp yeniden başlatın. Kurie doğrusu nerede eğrilir? Uç nokta değişir mi?

**Derinleştirme (2. düzey, yüksek lisans):** Fermi'nin altın kuralından izinli spektrumun N(p) ∝ F(Z, E)·p²·(Q − T)² şeklini türetin ve Kurie çiziminin neden doğru olduğunu gösterin. Fermi fonksiyonunu göreli yerine göreli olmayan (Fermi 1934) seçip log ft'nin ne kadar değiştiğini P-32 ve ağır bir çekirdek için karşılaştırın. Sistematik hata: Kurie aralığını 0–1800 keV yapın, çözünürlüğü 50 keV ve eşiği 100 keV seçin; χ²/sd ve Q nasıl değişir? Uç noktayı yanlı bulmamak için aralığı nasıl seçersiniz?

**Araştırma (3. düzey, doktora):** Kendi ölçtüğünüz ya da yayımlanmış bir beta spektrumunu (enerji ve sayım, CSV) Kendi spektrumun türüne yükleyin; Z, A ve şekli seçip Kurie doğrusundan Q'yu ± hatasıyla bulun ve AME2020/NUBASE2020 kütlelerinden gelen değerle karşılaştırın. Dedektör yanıtının (çözünürlük, geri saçılma, eşik) etkisini tartışın. Bir ölçüm grubunun log ft değerlerini ENSDF (nndc.bnl.gov) ile karşılaştırıp ağır çekirdeklerde sonlu boyut ve perdeleme düzeltmelerinin büyüklüğünü (Huber 2011; Hayen ve ark., Rev. Mod. Phys. 90, 015008, 2018) kestirin.

#### 9. Gama geçişi: Sm-152'nin 2⁺ düzeyi neden bu kadar hızlı?

**Amaç:** 121,78 keV'lik E2 geçişinin ölçülen kısmi γ yarı ömrünü tek parçacık (Weisskopf) tahminiyle karşılaştırmak ve B(E2)'yi Weisskopf biriminde bulmak.

**Ayarlar:** Tür: gama geçişi; örnek Sm-152, A = 152, E = 121,78 keV, çok kutupluluk E2, düzeyin yarı ömrü 1,403 ns, iç dönüşüm katsayısı 1,145, γ dalı %100.

**Tahmininiz (deneyden önce):** Deforme bir çekirdeğin 2⁺ düzeyinden gelen E2 geçişi, tek bir nükleonun geçişi için hesaplanan süreden daha mı hızlı, daha mı yavaş olur?

..........................................................................................

..........................................................................................

**Soru (1. düzey, lisans):** Örneği Fe-57'ye (14,4 keV, M1) çevirin. Bu geçiş tahminden hızlı mı, yavaş mı? Fotonların yüzde kaçı çıkar?

**Derinleştirme (2. düzey, yüksek lisans):** Weisskopf tahmininin E2 ve M1 için A ve E'ye bağımlılığını yazın (λ(E2) ∝ A^(4/3)·E⁵, λ(M1) ∝ E³) ve Krane'in 10. bölümündeki formüllerle sınayın. Kısmi γ yarı ömrünün düzey yarı ömründen T½(γ) = T½·(1 + α)/dal ile neden geldiğini açıklayın. Sistematik hata: R = 1,2 A^(1/3) fm yerine 1,4 A^(1/3) fm almak E2 tahminini kaç kat değiştirir? Karışık M1 + E2 geçişinde karışım oranı δ'nın bilinmemesi B'yi nasıl etkiler?

**Araştırma (3. düzey, doktora):** Bir bölgedeki çift-çift çekirdeklerin ilk 2⁺ düzeylerinin enerjisini, yarı ömrünü ve iç dönüşüm katsayısını ENSDF'den (nndc.bnl.gov) alın; programla B(E2)'yi Weisskopf biriminde hesaplayın ve Pritychenko ve ark.'nın derlemesiyle (At. Data Nucl. Data Tables 107, 1, 2016) karşılaştırın. B(E2)'yi nötron sayısına karşı çizip kapalı kabuklarda küçük, deforme bölgede büyük olduğunu gösterin.

#### 10. Gama spektrumu: NaI mı, HPGe mi?

**Amaç:** Cs-137'nin 662 keV çizgisini bir NaI(Tl) ve bir HPGe dedektörle ölçmek; tepe, Compton kenarı, çözünürlük ve tam enerji verimini karşılaştırmak.

**Ayarlar:** Tür: gama spektrumu; kaynak Cs-137, dedektör NaI(Tl) 3″×3″, uzaklık 10 cm, aktiflik 37 kBq, süre 600 s, logaritmik eksen; tohum 2026.

**Tahmininiz (deneyden önce):** 662 keV'lik tepe NaI'de mi HPGe'de mi daha dar olur, kaç kat? Hangisi fotonların daha çoğunu tam enerjiyle sayar?

..........................................................................................

..........................................................................................

**Soru (1. düzey, lisans):** Dedektörü HPGe yapıp yeniden başlatın. Tepenin genişliği ve tam enerji verimi nasıl değişir? Hangi işte hangisini seçersiniz?

**Derinleştirme (2. düzey, yüksek lisans):** Compton kenarını ve geri saçılma enerjisini Compton bağıntısından türetin; 1332 keV için tek ve çift kaçış tepelerinin yerini gösterin. HPGe çözünürlüğünü FWHM² = W_e² + 2,355²·F·ε·E + (cE)² olarak yazın; F = 0,1 ve ε = 2,96 eV ile istatistik payının 122 ve 1332 keV'de ne kadar olduğunu hesaplayın. Sistematik hata: Co-60'ı 1, 5 ve 25 cm'ye koyup 1332 keV verimini ve 2505 keV toplam tepesini karşılaştırın; toplam tepesinin alanının yaklaşık A·t·ε₁·ε₂ olduğunu ve yakın ölçümde tepelerden sayım kaybettirdiğini (toplama düzeltmesi) gösterin.

**Araştırma (3. düzey, doktora):** Kendi ölçtüğünüz (ya da yayımlanmış) bir NaI veya HPGe spektrumunu Kendi gama spektrumun türüne yükleyin; Cs-137 ve Co-60 çizgileriyle enerji kalibrasyonu yapın, tepelere Gauss eğrisi uyarlayıp FWHM'yi enerjiye karşı çizin ve tam enerji verim eğrisini çıkarın. HPGe'nin bağıl verimini 25 cm'de 1332 keV için IEEE Std 325-1996'nın tanımıyla hesaplayıp üreticinin değeriyle karşılaştırın; programın çıplak kristal modeliyle farkı (ölü katman, kutu, iç boşluk) tartışın. Kaynaklar: G.F. Knoll, Radiation Detection and Measurement, 4. baskı (2010); G. Gilmore, Practical Gamma-ray Spectrometry, 2. baskı (2008).

#### 11. Elektron saçılması: karbon çekirdeğinin boyutu

**Amaç:** 420 MeV elektronların karbon çekirdeğinden saçılmasında tesir kesitinin açıyla nasıl düştüğünü ve çekirdeğin boyutunun kırınım çukurunu nereye koyduğunu görmek.

**Ayarlar:** Tür: Mott saçılması ve form faktörü; hedef C-12, 420 MeV, yük dağılımı kendiliğinden (harmonik salınıcı), açılar 20°–120°.

**Tahmininiz (deneyden önce):** 420 MeV elektronlar karbondan saçılırken tesir kesiti açıyla yalnız düzgünce mi düşer, yoksa bir yerde çukur yapar mı? Çekirdek büyüyünce ne olur?

..........................................................................................

..........................................................................................

**Soru (1. düzey, lisans):** Hedefi Ca-40, sonra Pb-208 yapın (enerji aynı). Çukur hangi açıya gider, neden?

**Derinleştirme (2. düzey, yüksek lisans):** Birinci Born yaklaşımında form faktörünün yük yoğunluğunun Fourier dönüşümü olduğunu türetin; düzgün küre için F(q) = 3(sin x − x cos x)/x³ (x = qR) bağıntısını çıkarın ve küçük q'da F ≈ 1 − q²⟨r²⟩/6 olduğunu gösterin. Programın üç dağılımında (küre, Fermi, salınıcı) C-12 için ilk sıfırı karşılaştırın; aynı rms yarıçapla neden farklı yerlere düştüklerini yüzey kalınlığıyla açıklayın. Sistematik hata: rms yarıçapı ±0,0022 fm (ölçüm belirsizliği) değiştirip çukurun açısının ne kadar oynadığını bulun.

**Araştırma (3. düzey, doktora):** Hofstadter'in elektron saçılması ölçümlerini (R. Hofstadter, Rev. Mod. Phys. 28, 214 (1956)) okuyun; 420 MeV'de karbonun tesir kesitini programınkiyle aynı grafikte karşılaştırın, çukurun yerinden rms yarıçapı çıkarın ve Angeli ve Marinova'nın (At. Data Nucl. Data Tables 99, 69 (2013)) değeriyle karşılaştırın. Pb-208 için de Vries ve arkadaşlarının (At. Data Nucl. Data Tables 36, 495 (1987)) Fermi parametrelerini programın c ve a değerleriyle karşılaştırın; Born yaklaşımının ağır çekirdekte neden yetmediğini (Coulomb bozulması) tartışın.

#### 12. Nötrino salınımı: DUNE'da kütle sıralaması

**Amaç:** 1300 km uzaktaki bir dedektörde müon nötrinolarının ne kadarının elektron nötrinosu olarak göründüğünü bulmak; maddenin ve kütle sıralamasının bu olasılığı nasıl değiştirdiğini görmek.

**Ayarlar:** Tür: üç tat (NuFIT 6.0); düzen DUNE, başlangıç tadı müon, nötrino, normal sıralama, δ = 177°, 1300 km, 2,5 GeV, yoğunluk 2,848 g/cm³, çözünürlük 0.

**Tahmininiz (deneyden önce):** 1300 km'de müon nötrinolarının yüzde kaçı elektron nötrinosu olarak görünür: %1 mi, %10 mu, %50 mi? Yerin maddesi bunu değiştirir mi?

..........................................................................................

..........................................................................................

**Soru (1. düzey, lisans):** Kütle sıralamasını ters yapın (δ 285° olur) ve yeniden başlatın. Nötrino ve karşı nötrino olasılıkları nasıl değişir? DUNE sıralamayı neden ölçebilir?

**Derinleştirme (2. düzey, yüksek lisans):** İki tat için P = sin²2θ·sin²(1,267·Δm²·L/E) bağıntısını Schrödinger denkleminden türetin; ilk doruğun 1,267·Δm²·L/E = π/2'de olduğunu gösterin. Maddede elektron nötrinosunun potansiyelini V = √2·G_F·N_e olarak yazıp 2,848 g/cm³ için rezonans enerjisini hesaplayın ve programın sonucuyla karşılaştırın. δ'yı −90°, 0°, 90° ve 180° yapıp 2,5 GeV'de ν ve anti-ν olasılıklarını bir tabloya yazın; sıralama ile CP fazının etkilerinin hangi enerjilerde birbirine karıştığını tartışın. Sistematik hata: yoğunluğu ±%5 değiştirip P(νμ→νe)'nin ne kadar oynadığını bulun.

**Araştırma (3. düzey, doktora):** DUNE'un Teknik Tasarım Raporundaki (DUNE Collaboration, arXiv:2002.03005) νe görünme spektrumunu okuyun; programın P(νμ→νe) eğrisini aynı sıralama ve δ değerleri için çizip doruğun yerini ve yüksekliğini karşılaştırın. Farkı (demet spektrumu, tesir kesiti, yoğunluk profili) tartışın. NuFIT 6.0'ın 1σ aralıklarıyla (JHEP 12 (2024) 216, tablo 1) sin²θ₂₃ ve δ'yı değiştirip 2,5 GeV'deki olasılığın belirsizliğini kestirin; sonuçları T2K ve NOvA'nın yayımlanmış ölçümleriyle karşılaştırın.

#### 13. Dedektör tasarımı: TURNA'nın momentum çözünürlüğü

**Amaç:** TURNA izleyicisinin momentum çözünürlüğünü isabet hatalarından ve çoklu saçılmadan hesaplamak; manyetik alanın onu nasıl değiştirdiğini görmek.

**Ayarlar:** Tür: izleyici; B = 2 T, nokta çözünürlüğü piksel 10 µm, şerit 25 µm, katman başına %1 X₀, 6 şerit katmanı, dış yarıçap 1 m, η = 0.

**Tahmininiz (deneyden önce):** Manyetik alanı yarıya indirirseniz 100 GeV/c'lik bir izin momentum çözünürlüğü ne olur: aynı mı kalır, iki katına mı çıkar, dört katına mı?

..........................................................................................

..........................................................................................

**Soru (1. düzey, lisans):** Alanı 1 T yapın. 100 GeV/c'deki çözünürlük ne olur? Sonra alanı 2 T'ye getirip dış yarıçapı 1,5 m yapın: hangisi daha çok kazandırır?

**Derinleştirme (2. düzey, yüksek lisans):** Eşit aralıklı N noktaya parabol uyarlamanın eğrilik hatasını en küçük kareler yöntemiyle türetin ve Gluckstern'in formülünü (σκ = σ/L²·√(720(N−1)³/((N−2)N(N+1)(N+2)))) elde edin; programın 10 noktalık sonucuyla karşılaştırın. Çoklu saçılma teriminin neden momentumdan bağımsız olduğunu θ₀ ∝ 1/p'den gösterin. Katman başına malzemeyi %0,5 ile %2 arasında değiştirip b'nin √x ile büyüdüğünü doğrulayın. Sistematik hata: θ₀ formülündeki logaritmayı her katmana ayrı uygulamak b'yi ne kadar değiştirir?

**Araştırma (3. düzey, doktora):** CMS ve ATLAS'ın dedektör makalelerindeki (CMS Collaboration, JINST 3 (2008) S08004; ATLAS Collaboration, JINST 3 (2008) S08003) momentum ve çarpma parametresi çözünürlüklerini okuyun; TURNA'yı onların alanı, yarıçapı ve malzemesiyle yeniden kurup sonuçları karşılaştırın. Farkların (uç kapaklar, servis malzemesi, alan, nokta çözünürlüğü) hangisinden geldiğini tartışın. Kalorimetre sekmesinde hadron sağanağı modelinin sızmasını ATLAS Tile ölçümüyle (arXiv:1604.01415) karşılaştırın.

#### 14. Linak: kovuk fazı ve enerji kazancı

**Amaç:** Süperiletken bir linakın çıkış enerjisini kovuk sayısı, alan ve fazdan hesaplamak; yavaş elektronların neden başka bir fazda en çok kazandığını görmek.

**Ayarlar:** Deney: RF kovukları; giriş 30 MeV, 4 kovuk, 10 MV/m, faz 0, σt 2 ps, σE 10 keV, 1000 makroparçacık (TARLA'nın 4 kovuğu ve alanı).

**Tahmininiz (deneyden önce):** Elektron her kovukta aynı enerjiyi mi kazanır? 250 keV'lik yavaş bir elektron en çok kazancı, ışık hızındaki elektronla aynı fazda mı alır?

..........................................................................................

..........................................................................................

**Soru (1. düzey, lisans):** Fazı −30° yapın: kazanç ne olur? Sonra fazı 0'a getirip giriş enerjisini 0,25 MeV yapın (TARLA'nın elektron tabancası). Birinci kovukta en çok kazanç kaç derecede?

**Derinleştirme (2. düzey, yüksek lisans):** Kazancı türetin: β = 1 elektron için ∫E₀ sin(kz) sin(kz + φ) dz = E_acc·L·cos φ, k = π/d, z iristen ölçülür. Gauss demette ⟨cos(φ + ωt)⟩ = cos φ·e^(−σφ²/2) ile enerji yayılımının φ'ye bağlılığını bulun ve fazı −40°'den +20°'ye değiştirerek programın yayılımıyla Ölçüm tablosunda karşılaştırın. Sonra giriş enerjisini 0,25 ile 30 MeV arasında değiştirip birinci kovuğun tepe kaymasını β'ya karşı çizin. Sistematik hata: makroparçacık sayısı; σ/√(2N) ile yayılımın istatistik hatasını tahmin edin.

**Araştırma (3. düzey, doktora):** Yayımlanmış bir süperiletken linakın değerlerini girin (TARLA: 4 TESLA kovuğu, en çok 10 MV/m, 250 keV tabanca, 15–40 MeV; A. Aksoy ve ark., IPAC2019, TUPMP048 ve tarla-fel.org) ve en yüksek çıkış enerjisini yayımlanan 40 MeV ile karşılaştırın; farkı kovukların gerçekte farklı alanlarda çalışmasıyla ve sonraki demetleyicilerle tartışın. Araştırma modunda fazı tarayıp en küçük enerji yayılımının fazını ve değerini yayımlanan rms 100 keV sınırıyla karşılaştırın; kaynakları belirtin.

### Optik ve Lazer Laboratuvarı

#### 1. Rezonatör: hangi uzunlukta kararlı?

**Amaç:** İki küresel aynalı bir rezonatörün kararlılık koşulunu (0 < g1·g2 < 1) uzunluğu değiştirerek bulmak.

**Ayarlar:** Işın: rezonatör; dalga boyu 1064 nm, uzunluk 300 mm, R1 = 500 mm, R2 = 400 mm, mod TEM00.

**Tahmininiz (deneyden önce):** Aynalar arası uzaklık arttıkça rezonatör hep kararlı kalır mı? Kararsız aralıklar varsa nerede olabilir?

..........................................................................................

..........................................................................................

**Soru (1. düzey, lisans):** Uzunluğu 300 mm'den 1000 mm'ye kadar artırın. Hangi aralıklarda rezonatör kararlı?

**Derinleştirme (2. düzey, yüksek lisans):** Bir gidiş-dönüşün ABCD matrisini yazıp kararlılık koşulu 0 ≤ g₁g₂ ≤ 1'i türetin. Bel boyutunu w₀² = (λL/π)·√(g₁g₂(1 − g₁g₂))/|g₁ + g₂ − 2g₁g₂| ile hesaplayıp programın değeriyle karşılaştırın. Sistematik hata: ayna eğrilik yarıçaplarının %1'lik üretim toleransı kararlılık sınırlarını kaç mm kaydırır?

**Araştırma (3. düzey, doktora):** Bir lazerin veri sayfasındaki ayna yarıçaplarını, rezonatör boyunu, çıkış demeti çapını ve ıraksamasını alın; rezonatörü programda kurup beli ve ıraksamayı (θ = λ/(πw₀)) hesaplayın, veri sayfasıyla karşılaştırıp M² ≈ 1'den sapmayı tartışın. Kaynak: Kogelnik ve Li, Appl. Opt. 5, 1550 (1966).

#### 2. Pockels hücresi: KD*P'nin yarım dalga gerilimi

**Amaç:** Bir elektro-optik kristalin ışığı açıp kapamak için gereken gerilimi (Vπ) bulmak.

**Ayarlar:** Kutuplanma: Pockels; dalga boyu 632,8 nm, kristal KD*P, gerilim 1000 V, analizör 90° (çapraz).

**Tahmininiz (deneyden önce):** Kristale gerilim uyguladıkça çapraz analizörden geçen ışık nasıl değişir? Yarım dalga gerilimi volt mertebesinde mi, kilovolt mertebesinde mi?

..........................................................................................

..........................................................................................

**Soru (1. düzey, lisans):** Gerilimi Vπ'ye getirin: geçen ışık ne olur? Sonra dalga boyunu 1064 nm yapın: Vπ kaç kV olur?

**Derinleştirme (2. düzey, yüksek lisans):** Boyuna Pockels hücresinde gecikmeyi indis elipsoidinden türetin: Γ = 2π·n_o³·r₆₃·V/λ, dolayısıyla V_π = λ/(2n_o³r₆₃). Çapraz analizörde geçirgenliğin sin²(Γ/2) olduğunu gösterin; 0 ile V_π arasında beş gerilimde geçen ışığı Ölçüm tablosuna yazıp x = sin²(πV/2V_π)'ye karşı orijinden geçen bir doğru uyarlayın. Sistematik hata: r₆₃'ün sıcaklıkla değişimi ve indisin dalga boyuna bağlılığı V_π'yi nasıl etkiler?

**Araştırma (3. düzey, doktora):** Yayımlanmış KD*P sabitlerini (n_o ve r₆₃; ör. Handbook of Optics ya da bir üreticinin veri sayfası) kullanarak 532 nm ve 1064 nm için V_π'yi elle hesaplayın, programla ve veri sayfasının V_π değeriyle karşılaştırın. Döteryumlama oranının r₆₃'ü değiştirdiğini göz önüne alarak farkın kaynağını tartışın.

#### 3. Airy diski: ilk karanlık halka

**Amaç:** Dairesel bir açıklığın kırınım deseninde ilk karanlık halkanın yarıçapını ölçmek (1,22 λ z / D).

**Ayarlar:** Kırınım: dairesel delik; dalga boyu 632,8 nm, çap 1 mm, uzak alan, uzaklık 1 m.

**Tahmininiz (deneyden önce):** Dairesel bir açıklığın uzaktaki görüntüsü neye benzer? Açıklık küçülünce halkalar büyür mü, küçülür mü?

..........................................................................................

..........................................................................................

**Soru (1. düzey, lisans):** Çapı 0,5 mm yapın. Halka ne olur? Bu, bir teleskobun ayırma gücü için ne söyler?

**Derinleştirme (2. düzey, yüksek lisans):** Dairesel açıklığın Fraunhofer kırınımını türetip yoğunluğun [2J₁(x)/x]² olduğunu ve ilk sıfırın x = 3,8317'de, yani sin θ = 1,22·λ/D'de olduğunu gösterin. Beş çapta karanlık halkanın yarıçapını okuyup Ölçüm tablosunda 1/D'ye karşı orijinden geçen bir doğru uyarlayın; eğimi 1,22·λ·z ile karşılaştırın. Sistematik hata: ekranı “belli uzaklıkta” seçip z'yi 0,2 ile 5 m arasında değiştirin; Fresnel sayısı N_F = a²/(λz) (a yarıçap) 1'in altına indikçe desenin mercek odağındaki Airy desenine yaklaştığını gösterin. 1 mm çapta 1 m'de N_F ≈ 0,4: merceksiz uzak alan için ne kadar uzağa gitmek gerekir?

**Araştırma (3. düzey, doktora):** Çapı bilinen bir iğne deliği ve bir lazerle kendi çektiğiniz (ya da yayımlanmış) bir Airy deseninin yoğunluk profilini konum–yoğunluk olarak Ölçüm tablosuna girin; ilk minimumdan çapı geri hesaplayıp bilinen değerle karşılaştırın. Hubble Uzay Teleskobu'nun (D = 2,4 m) 500 nm'deki Rayleigh sınırını hesaplayıp yayımlanmış yaklaşık 0,05″ ile karşılaştırın.

#### 4. Yansıma önleyici kaplama: neden sıfıra inmiyor?

**Amaç:** Çeyrek dalga MgF2 kaplamanın cam yüzeyin yansımasını ne kadar düşürdüğünü görmek.

**Ayarlar:** İnce film: yansıma önleyici; katman MgF2 q, ön ortam hava, alttaş BK7, tasarım dalga boyu 550 nm, 440-800 nm, 0°.

**Tahmininiz (deneyden önce):** Çeyrek dalga MgF2 kaplama camın yansımasını sıfıra indirir mi? Hangi dalga boylarında en etkili olur?

..........................................................................................

..........................................................................................

**Soru (1. düzey, lisans):** Yansıma neden sıfır olmuyor? Hangi kırılma indisli bir katman sıfır verirdi?

**Derinleştirme (2. düzey, yüksek lisans):** Tek katmanlı kaplamanın yansımasını karakteristik matris yönteminden türetin: çeyrek dalga kalınlığında R = ((n₀n_s − n₁²)/(n₀n_s + n₁²))². MgF2 ve BK7'nin 550 nm'deki indisleriyle R'yi elle hesaplayıp programın değeriyle karşılaştırın. Sistematik hata: katman kalınlığının %2 hatası ve 30°'lik gelme açısı en düşük yansımayı hangi dalga boyuna kaydırır?

**Araştırma (3. düzey, doktora):** Bir üreticinin yayımlanmış tek katmanlı MgF2 kaplama eğrisini (dalga boyu ve R) Ölçüm tablosuna girin ya da kendi n, k dosyanızı Katalog'a ekleyin; programın eğrisiyle karşılaştırıp kaplamanın gerçek kalınlığını ve indisini (gözenekler yüzünden daha düşük olabilir) bulun. Kaynak: H.A. Macleod, Thin-Film Optical Filters, 5. baskı (2018).

#### 5. Lazer eşiği: ne zaman ışık verir?

**Amaç:** Pompa gücü eşiği geçince lazerin nasıl başladığını ve çıkış aynasının eşiği ve verimi nasıl değiştirdiğini görmek.

**Ayarlar:** Lazer: açılış ve sürekli çıkış; ortam Nd:YAG, kristal 10 mm, kovuk 150 mm, leke 200 µm, çıkış aynası %5, öbür kayıp %2, pompa 0,3 W.

**Tahmininiz (deneyden önce):** Pompa gücü artırıldıkça çıkış gücü nasıl değişir: hemen mi başlar, bir eşikten sonra mı? Grafik nasıl bir çizgi olur?

..........................................................................................

..........................................................................................

**Soru (1. düzey, lisans):** Çıkış aynasının geçirgenliğini %10 yapın. Eşik ve eğim nasıl değişir? Neden?

**Derinleştirme (2. düzey, yüksek lisans):** Dört düzeyli lazerin hız denklemlerinden eşik pompa gücünün P_th ∝ (−ln(1 − T) + L) ve eğim veriminin ∝ −ln(1 − T)/(−ln(1 − T) + L) olduğunu türetin (T çıkış aynasının geçirgenliği, L gidiş-dönüş iç kaybı). Çıkış aynasını %1 ile %20 arasında beş değerde değiştirip eşiği Ölçüm tablosuna yazın; x = −ln(1 − T)'ye karşı bir doğru uyarlayın ve L'yi kesişim/eğim oranından bulup programa girdiğiniz %2 ile karşılaştırın (Findlay–Clay yöntemi). Sistematik hata: pompa ışığının kristalde soğurulmayan kısmı eşiği nasıl değiştirir?

**Araştırma (3. düzey, doktora):** Yayımlanmış bir diyot pompalı Nd:YAG lazerin farklı çıkış aynalarıyla ölçülmüş eşiklerini Ölçüm tablosuna girin; eşiğe −ln(1 − T)'ye karşı bir doğru uyarlayıp iç kaybı L'yi ± hatasıyla bulun ve makalenin değeriyle karşılaştırın (Findlay ve Clay, Phys. Lett. 20, 277, 1966). Programın eğim veriminin ölçülenden farkını (mod örtüşmesi, kuantum verimi, ısıl mercek) tartışın.

#### 6. İkinci harmonik: BBO'nun faz uyum açısı

**Amaç:** 1064 nm'den 532 nm üretmek için BBO kristalinin hangi açıyla kesileceğini ve açıya ne kadar duyarlı olduğunu bulmak.

**Ayarlar:** İkinci harmonik: BBO; dalga boyu 1064 nm, tip I, uzunluk 5 mm, şiddet 100 MW/cm², eğim 0.

**Tahmininiz (deneyden önce):** Kristal faz uyumu açısından biraz eğilince ikinci harmonik ne kadar azalır: biraz mı, neredeyse tamamen mi?

..........................................................................................

..........................................................................................

**Soru (1. düzey, lisans):** Eğimi 0,5 mrad, sonra 1 mrad yapın. Dönüşüm ne olur?

**Derinleştirme (2. düzey, yüksek lisans):** Tip I faz eşleme koşulunu n_e(2ω, θ) = n_o(ω)'dan türetip θ'yı Sellmeier denklemleriyle hesaplayın. Δk'nın açıyla değişimini yazarak dönüşümün sinc²(ΔkL/2) gibi düştüğünü gösterin; eğimi 0–1,5 mrad arasında beş değerde okuyup bu eğriyle karşılaştırın ve kabul açısının 1/L ile ölçeklendiğini 2,5 mm ve 10 mm'lik kristallerle sınayın. Sistematik hata: farklı Sellmeier katsayıları (Kato, IEEE J. Quantum Electron. 22, 1013, 1986; Eimerl ve ark., J. Appl. Phys. 62, 1968, 1987) açıyı kaç derece değiştirir?

**Araştırma (3. düzey, doktora):** Yayımlanmış bir BBO ikinci harmonik ölçümünün dönüşüm verimi–şiddet verisini (ya da kendi ölçümünüzü) Ölçüm tablosuna girin; düşük şiddette kuvvet yasasının üssünün 1'e yakın olduğunu sınayın, d_eff'i çıkarıp yayımlanmış değerle (1064 nm, tip I için yaklaşık 2 pm/V; Nikogosyan, Nonlinear Optical Crystals, 2005) karşılaştırın.

#### 7. Fiber: sıfır dağılım neden veri sayfasından farklı?

**Amaç:** SMF-28 benzeri bir fiberde dağılımın sıfır olduğu dalga boyunu bulmak ve modelin gerçek fiberden nerede ayrıldığını tartışmak.

**Ayarlar:** Fotonik: fiber; dalga boyu 1550 nm, çekirdek çapı 8,2 µm, Δ = %0,36.

**Tahmininiz (deneyden önce):** Tek modlu fiberin dispersiyonu hangi dalga boyu yakınında sıfırdan geçer: 850 nm, 1310 nm ya da 1550 nm?

..........................................................................................

..........................................................................................

**Soru (1. düzey, lisans):** Model neden 7-27 nm aşağıda kalıyor? Hangi varsayımlar sıfırı kaydırır?

**Derinleştirme (2. düzey, yüksek lisans):** Basamak profilli fiberde V = (2πa/λ)·NA ile tek mod koşulu V < 2,405'i türetin ve kesme dalga boyunu hesaplayın. Toplam dağılımı malzeme dağılımı (silika, Malitson, J. Opt. Soc. Am. 55, 1205, 1965) ile dalga kılavuzu dağılımının toplamı olarak yazın; çekirdek çapını 7 ile 10 µm arasında değiştirip sıfır dağılım dalga boyunun nasıl kaydığını Ölçüm tablosunda inceleyin. Sistematik hata: Δ'yı dalga boyundan bağımsız almak sıfırı yaklaşık kaç nm kaydırabilir?

**Araştırma (3. düzey, doktora):** Corning SMF-28 veri sayfasının dağılım formülünden (D(λ) = (S₀/4)·(λ − λ₀⁴/λ³)) noktalar üretip Ölçüm tablosuna girin, aynı dalga boylarında programın dağılımıyla karşılaştırın; farkı Ge katkılı çekirdeğin malzeme dağılımıyla (Fleming, Appl. Opt. 23, 4486, 1984) açıklamaya çalışın.

### İstatistiksel Fizik ve Termodinamik Laboratuvarı

#### 1. Faz geçişi: mıknatıslanma nerede kaybolur?

**Amaç:** Kare örgüde Ising modelinin kendiliğinden mıknatıslanmasını ve onun kritik sıcaklıkta kayboluşunu görmek.

**Ayarlar:** Ising modeli: tek sıcaklıkta örgü; L = 48, T = 2, H = 0, Metropolis, 1000 tarama, tohum 1.

**Tahmininiz (deneyden önce):** Sıcaklık 2'den 2,6'ya çıkınca mıknatıslanma ne olur: biraz mı azalır, birden mi düşer? Örgünün resmi nasıl değişir?

..........................................................................................

..........................................................................................

**Soru (1. düzey, lisans):** Sıcaklığı 2,6 yapıp başlatın, sonra 2,27 yapın. ⟨|m|⟩, resim ve ısı sığası c nasıl değişir?

**Derinleştirme (2. düzey, yüksek lisans):** Ortalama alan yaklaşımında m = tanh(4m/T) denkleminden T_c^OA = 4'ü türetin ve Onsager'in 2,269'uyla karşılaştırın; farkın nedeni olarak dalgalanmaları tartışın. Sıcaklık taramasıyla L = 8, 16 ve 32 için c'nin tepesinin yerini okuyup Ölçüm tablosunda 1/L'ye karşı çizin. Sistematik hata: denge için atılan taramalar (ölçülenlerin beşte biri) T_c yakınında yeter mi? Seriyi Tarama başına e ve |m| grafiğinde inceleyip ilk kısmı atmanın ⟨|m|⟩'yi nasıl değiştirdiğini gösterin.

**Araştırma (3. düzey, doktora):** Sıcaklık taramasını L = 8, 16, 32 ve 64 için yapıp verileri kaydedin. Binder kümülantı U₄'ün eğrilerinin kesiştiği sıcaklıktan T_c'yi, ⟨|m|⟩'nin T_c'deki L'ye bağlılığından (m ∝ L^(−β/ν)) β/ν'yü bulun ve hatalarıyla verin. Onsager'in T_c'si ve β/ν = 1/8 ile karşılaştırın. Kaynak: K. Binder, Z. Phys. B 43, 119 (1981); kesişim değeri U₄* ≈ 0,611 için G. Kamieniarz, H.W.J. Blöte, J. Phys. A 26, 201 (1993).

#### 2. Monte Carlo doğru mu? 4×4 örgüde tam sayım

**Amaç:** Monte Carlo ortalamalarını, bütün durumları sayılan küçük bir örgünün kesin değerleriyle hatası içinde karşılaştırmak.

**Ayarlar:** Ising modeli: 4×4 örgü: tam sayım; T = 2,27; 20000 tarama, tohum 1.

**Tahmininiz (deneyden önce):** Monte Carlo sonucu tam sayımdan ne kadar uzak olur? Tarama sayısını 10 kat azaltınca hata kaç kat büyür?

..........................................................................................

..........................................................................................

**Soru (1. düzey, lisans):** Tarama sayısını 2000'e indirin. Hata çubukları ne olur? Sonsuz örgüde 2,27'de m = 0 iken 4×4 örgü neden 0,84 verir?

**Derinleştirme (2. düzey, yüksek lisans):** Bölüşüm fonksiyonunu Z = Σ exp(−E/T) olarak yazıp ⟨E⟩ = −∂ln Z/∂β ve c = β²(⟨E²⟩ − ⟨E⟩²)/N bağıntılarını türetin. 2×2 örgünün 16 durumunu elle sayıp ⟨e⟩'yi kapalı biçimde yazın. Ayrıntılı denge koşulundan Metropolis kabul olasılığını min(1, e^(−ΔE/T)) türetin. Sistematik hata: bilgi kutusundaki özilinti süresi τ ile ⟨e⟩'nin hatasını √(2τ·var(e)/n) olarak elle hesaplayın ve τ'yu yok sayan σ/√n ile karşılaştırın; ilintili örneklerde hatanın neden olduğundan küçük görünebileceğini açıklayın.

**Araştırma (3. düzey, doktora):** Ferdinand ve Fisher'ın sonlu kare örgünün bölüşüm fonksiyonu için verdiği kesin sonucu (A.E. Ferdinand, M.E. Fisher, Phys. Rev. 185, 832, 1969) 4×4 ve 8×8 için yazıp programın tam sayımıyla ve Monte Carlo ile karşılaştırın. Isı sığası tepesinin yerinin ve yüksekliğinin L ile değişimini (tepe ∝ ln L) inceleyin.

#### 3. Difüzyon nereden gelir? Yürüyücülerin yayılması

**Amaç:** Bağımsız rastgele adımlardan ⟨r²⟩ = 2dDt yasasını ve dağılımın Gauss biçimini Monte Carlo ile bulmak.

**Ayarlar:** Rastgele yürüyüş ve difüzyon: yürüyücüler; d = 2, örgüde birim adım, n = 1000, 2000 yürüyücü, tohum 1.

**Tahmininiz (deneyden önce):** Adım sayısı dört katına çıkınca yürüyücüler başlangıçtan ortalama ne kadar uzaklaşır: dört kat mı, iki kat mı?

..........................................................................................

..........................................................................................

**Soru (1. düzey, lisans):** Adım sayısını 4000 yapın. ⟨r²⟩, dağılımın genişliği ve D nasıl değişir? Sonra boyutu 3 yapın: D ne olur?

**Derinleştirme (2. düzey, yüksek lisans):** Merkezî limit teoremiyle n adımdan sonra bir koordinatın dağılımının Gauss olduğunu, varyansının n/d olduğunu türetin. 1B örgüde ⟨x⁴⟩ = 3n² − 2n'yi adımların bağımsızlığından hesaplayıp ⟨x⁴⟩/⟨x²⟩² = 3 − 2/n'yi bulun ve grafikteki kesin eğriyle karşılaştırın. Einstein bağıntısı ⟨r²⟩ = 2dDt'den D'yi adım uzunluğu a ve adım süresi τ ile yazın (D = a²/(2dτ)). Sistematik hata: ⟨r²⟩'nin farklı zamanlardaki değerleri aynı yürüyücülerden geldiği için ilintilidir; bütün eğriye bir doğru uyarlamak yerine D'yi neden son zamandan aldığımızı ve hatanın nasıl yanlış küçük çıkabileceğini açıklayın.

**Araştırma (3. düzey, doktora):** Araştırma modunda adım sayısını 100'den 10 000'e tarayıp boyutu seri yapın (d = 1, 2, 3) ve log ⟨r²⟩'ye karşı log n eğiminden difüzyon üssünü (kesin 1) ve D'yi hatalarıyla verin. Kendi verinizle (örneğin bir parçacık izleme deneyinden ya da bir MD yörüngesinden ⟨r²⟩) karşılaştırın; normal difüzyondan sapmayı (alt-difüzyon, üs < 1) tartışın. Kaynak: A. Einstein, Ann. Phys. 17, 549 (1905); J. Perrin, Ann. Chim. Phys. 18, 5 (1909) (Brown hareketinden Avogadro sayısı).

#### 4. Sarhoş eve döner mi? Pólya'nın teoremi

**Amaç:** Bir yürüyücünün başlangıca dönme olasılığının boyuta nasıl bağlı olduğunu Monte Carlo ve kesin sonuçla görmek.

**Ayarlar:** Rastgele yürüyüş ve difüzyon: başlangıca dönüş; d = 3, n = 1000, 20000 yürüyücü, tohum 1.

**Tahmininiz (deneyden önce):** 3B örgüde başlayan bir yürüyücü er geç başlangıç noktasına döner mi? 1B ve 2B'de?

..........................................................................................

..........................................................................................

**Soru (1. düzey, lisans):** Boyutu 2, sonra 1 yapıp başlatın. 1000 adımda kaç yürüyücü döner? Sağdaki grafikte 2B eğrisi 100 000 adımda nerededir?

**Derinleştirme (2. düzey, yüksek lisans):** u_2m = C(2m, m)/4^m'yi (1B) sayarak türetin ve Stirling'le u_2m ≈ 1/√(πm) bulun; Σu = ∞ olduğundan dönüşün kesin olduğunu gösterin. Yenileme denklemi u_n = Σ f_k u_(n−k)'dan dönme olasılığı F = 1 − 1/Σu'yu türetin. 2B'de u_2m ≈ 1/(πm) ile 1 − F(n) ≈ π/ln n'yi kestirip sağdaki grafikle karşılaştırın. Sistematik hata: Monte Carlo oranının hatası √(F(1−F)/N); 20 000 yürüyücüyle 3B'de 0,331 ile sonsuz adım değeri 0,3405'i ayırabilir misiniz?

**Araştırma (3. düzey, doktora):** Araştırma modunda 3B'de adım sayısını tarayıp dönme oranının Monte Carlo değerlerini yenileme denkleminin kesin değerleriyle σ biriminde karşılaştırın; büyük n'de 1 − F(n) − (1 − F(∞)) ∝ n^(−1/2) yaklaşımını uyarlayarak F(∞)'u kestirin ve Watson'ın 0,340537'siyle karşılaştırın. Kaynak: G. Pólya, Math. Ann. 84, 149 (1921); G.N. Watson, Q. J. Math. 10, 266 (1939); B.D. Hughes, Random Walks and Random Environments, vol. 1 (1995).

#### 5. Metaldeki elektronlar neden ısınmaz? Fermi gazı

**Amaç:** İdeal Fermi gazında kimyasal potansiyeli, enerjiyi ve ısı sığasını kesin integrallerle hesaplayıp Sommerfeld açılımıyla karşılaştırmak.

**Ayarlar:** Kuantum dağılımları: ideal kuantum gazı; Fermi–Dirac, T = 0,1 T_F.

**Tahmininiz (deneyden önce):** Sıcaklık 0,1 T_F iken Fermi gazının ısı sığası klasik değer 3/2'ye göre büyük mü, küçük mü olur? Neden?

..........................................................................................

..........................................................................................

**Soru (1. düzey, lisans):** Sıcaklığı 1, sonra 3 yapın. Doluluk eğrisi, μ ve C ne olur? Bir metalde T_F ≈ 50 000 K ise oda sıcaklığı kaç T_F'dir?

**Derinleştirme (2. düzey, yüksek lisans):** Durum yoğunluğu g(ε) ∝ √ε ile N = ∫g f dε ve E = ∫ε g f dε yazıp T = 0'da E/N = 3E_F/5 ve P = 2nE_F/5'i türetin. Sommerfeld açılımıyla μ = E_F[1 − (π²/12)(T/T_F)²] ve C = (π²/2)Nk T/T_F'yi bulun; programın μ ve C eğrisiyle 0,05–0,3 T_F arasında karşılaştırın ve açılımın nerede bozulduğunu gösterin. Sistematik hata: spinsiz gaz varsayımı; g = 2 alınca T_F nasıl değişir?

**Araştırma (3. düzey, doktora):** Araştırma modunda sıcaklığı 0,02'den 0,4 T_F'ye tarayıp düşük sıcaklıkta C/(NkT/T_F) eğimini uyarlamayla bulup π²/2'yi hatasıyla kestirin. Bir metalin ölçülmüş elektronik ısı sığası katsayısı γ ile (C = γT) serbest elektron değerini karşılaştırıp etkin kütle oranını m*/m = γ_ölçülen/γ_serbest olarak verin. Kaynak: N.W. Ashcroft, N.D. Mermin, Solid State Physics (1976), bölüm 2 ve tablo 2.3; C. Kittel, Introduction to Solid State Physics, 8. baskı (2005), tablo 6.3.

#### 6. Bose–Einstein yoğuşması: bin atom ne kadar sonsuzdur?

**Amaç:** Harmonik tuzakta N bozonun yoğuşan oranını kesin kanonik hesapla, büyük kanonik toplamla ve termodinamik limitle karşılaştırmak.

**Ayarlar:** Kuantum dağılımları: tuzakta Bose yoğuşması; N = 1000, T = 0,5 T_c.

**Tahmininiz (deneyden önce):** 1000 atomluk tuzakta, sonsuz sistemin 1 − (T/T_c)³ formülüne göre yoğuşan oran daha mı büyük, daha mı küçük olur?

..........................................................................................

..........................................................................................

**Soru (1. düzey, lisans):** Atom sayısını 100'e indirin, sonra 4000'e çıkarın. Kanonik eğri limite nasıl yaklaşır? T = 0,9'da kanonik ve büyük kanonik değerler neden ayrılır?

**Derinleştirme (2. düzey, yüksek lisans):** Harmonik tuzakta düzeylerin katlılığını (n+1)(n+2)/2 olarak sayıp N = ζ(3)(kT/ħω)³ ile T_c'yi türetin; 1 − t³ formülünü bulun. Sıfır noktası enerjisinden gelen düzeltmeyi açarak N₀/N ≈ 1 − t³ − (3ζ(2)/(2ζ(3)^(2/3))) t² N^(−1/3) terimini türetin ve katsayının 2,18 olduğunu gösterin. Sistematik hata: büyük kanonik toplam T_c altında N₀'ın dalgalanmasını ⟨N₀⟩ mertebesinde verir; bunu kanonik hesapla karşılaştırın.

**Araştırma (3. düzey, doktora):** Araştırma modunda N = 125, 1000, 8000 için sıcaklığı tarayıp 1 − t³ − N₀/N farkını N'ye karşı çizin; üssü (−1/3) ve katsayıyı hatalarıyla birlikte uyarlamayla bulup 2,18 t² ile karşılaştırın. Ensher ve arkadaşlarının ölçtüğü yoğuşan oranları ve T_c kaymasını ideal gaz öngörüsüyle karşılaştırın. Kaynak: S. Grossmann, M. Holthaus, Phys. Lett. A 208, 188 (1995); W. Ketterle, N.J. van Druten, Phys. Rev. A 54, 656 (1996); J.R. Ensher ve ark., Phys. Rev. Lett. 77, 4984 (1996).

#### 7. Güneş neden beyaz? Planck yasası

**Amaç:** Kara cisim tayfının tepesini (Wien) ve toplam ışınımı (Stefan–Boltzmann) Planck yasasından hesaplamak.

**Ayarlar:** Kuantum dağılımları: kara cisim ışıması; T = 5772 K (Güneş'in yüzeyi).

**Tahmininiz (deneyden önce):** Güneş'in tayfının tepesi hangi renkte? 3000 K'deki bir lambanın ışıması kaç kat zayıftır?

..........................................................................................

..........................................................................................

**Soru (1. düzey, lisans):** Sıcaklığı 3000 K'e indirin (akkor lamba). Tepe ve renk ne olur? Toplam ışınım kaç kat azalır?

**Derinleştirme (2. düzey, yüksek lisans):** Planck yasasını B_λ biçiminden B_ν biçimine dλ = −c dν/ν² ile geçirin ve iki tepenin aynı yerde olmadığını gösterin. Tepe koşulundan x = 5(1 − e^(−x)) denklemini türetip Lambert W ile çözün (x = 4,965). Toplam ışınımı ∫x³/(eˣ−1) dx = π⁴/15 ile hesaplayıp σ = 2π⁵k⁴/(15h³c²)'yi bulun. Sistematik hata: Güneş'in tayfını kara cisim saymanın sınırlarını tartışın.

**Araştırma (3. düzey, doktora):** Araştırma modunda sıcaklığı 300'den 30 000 K'e tarayıp log M'ye karşı log T eğiminden Stefan–Boltzmann üssünü (4) ve σ'yı hatalarıyla verin. Kendi ölçtüğünüz ya da yayımlanmış bir tayfa (örneğin COBE/FIRAS kozmik mikrodalga arka planı) Planck eğrisini uyarlayıp sıcaklığı bulun ve 2,72548 ± 0,00057 K ile karşılaştırın. Kaynak: M. Planck, Ann. Phys. 4, 553 (1901); D.J. Fixsen, Astrophys. J. 707, 916 (2009); CODATA 2018.

#### 8. Soğukta katılar neden ısı tutmaz? Debye'nin T³ yasası

**Amaç:** Bakırın ısı sığasını Debye ve Einstein modelleriyle hesaplamak, düşük sıcaklıkta T³ yasasını ve elektronların payını görmek.

**Ayarlar:** Isı sığası: katı; bakır, θ_D = 343 K, γ = 0,695 mJ mol⁻¹ K⁻², T = 20 K.

**Tahmininiz (deneyden önce):** 20 K'de bakırın ısı sığası Dulong–Petit değeri 3R'nin yaklaşık yüzde kaçıdır: yarısı mı, onda biri mi, daha mı az?

..........................................................................................

..........................................................................................

**Soru (1. düzey, lisans):** Sıcaklığı 300 K'e çıkarın, sonra 2 K'e indirin. C 3R'ye ne kadar yaklaşır? 2 K'de örgü mü, elektronlar mı ağır basar?

**Derinleştirme (2. düzey, yüksek lisans):** Debye modelinde durum yoğunluğunu g(ω) ∝ ω² olarak ω_D'ye kadar alıp C = 9Nk (T/θ_D)³ ∫ x⁴eˣ/(eˣ−1)² dx'i türetin; T ≪ θ_D'de ∫₀^∞ = 4π⁴/15 ile T³ yasasını, T ≫ θ_D'de C → 3Nk[1 − (θ_D/T)²/20]'yi bulun. Einstein modelinde C'nin düşük T'de neden üstel düştüğünü açıklayın. Sistematik hata: θ_E = √(3/5) θ_D seçiminin yüksek T'de iki modeli nasıl eşitlediğini gösterin.

**Araştırma (3. düzey, doktora):** Araştırma modunda sıcaklığı θ_D/200'den 2θ_D'ye tarayıp düşük T'de log C ile log T'nin eğiminden üssü (3) ve β'dan θ_D'yi verin. Bir elementin yayımlanmış ısı sığası verisini dosya olarak yükleyip (örneğin bakır için NIST ya da Kittel'in kaynakları) Debye + γT eğrisini uyarlayın ve θ_D'yi tablo değeriyle karşılaştırın. Kaynak: P. Debye, Ann. Phys. 39, 789 (1912); C. Kittel, Introduction to Solid State Physics (2005), bölüm 5 ve 6.

#### 9. Ölçümden θ_D ve γ: uyarlama ve sistematik hata

**Amaç:** Bir ısı sığası ölçümünden Debye sıcaklığını ve elektronik katsayıyı hatalarıyla bulmak; uyarlama aralığının sonucu nasıl değiştirdiğini görmek.

**Ayarlar:** Isı sığası: ölçüme uyarlama; dosya boş (programın örnek verisi, tohum 1), 1 atom, metal, düşük T sınırı 12 K.

**Tahmininiz (deneyden önce):** Düşük T uyarlamasına daha yüksek sıcaklıkları da katarsanız θ_D'nin hatası küçülür mü? Sonuç doğruya yaklaşır mı?

..........................................................................................

..........................................................................................

**Soru (1. düzey, lisans):** Düşük T sınırını 40 K yapın. γ, θ_D ve χ²/sd ne olur? Neden?

**Derinleştirme (2. düzey, yüksek lisans):** C/T = γ + βT² doğrusunun ağırlıklı en küçük kareler çözümünü ve kovaryansını yazın; θ_D'nin hatasını σ_θ = θ σ_β/(3β) olarak türetin. Düşük T sınırını 8'den 40 K'e tarayıp θ_D ve χ²/sd'nin değişimini çizin; istatistik ve sistematik hatanın dengelendiği aralığı seçin. χ²/sd < 1 iken hataların neden büyütülmediğini tartışın.

**Araştırma (3. düzey, doktora):** Kendi ölçtüğünüz ya da yayımlanmış bir düşük sıcaklık ısı sığası verisini (T, C, hata) dosya olarak yükleyin; araştırma modunda düşük T sınırını tarayıp γ ve θ_D'nin aralığa bağlılığını hatalarıyla verin ve en iyi aralığı gerekçelendirin. Sonucu metal için serbest elektron γ'sıyla karşılaştırıp etkin kütle oranını hesaplayın. Kaynak: N.W. Ashcroft, N.D. Mermin, Solid State Physics (1976), bölüm 2 ve 23.

#### 10. İki düzey: Schottky tepesi

**Amaç:** İki enerji düzeyli bir sistemin ısı sığasının neden bir tepe yaptığını ve entropinin nereye gittiğini görmek.

**Ayarlar:** Isı sığası: iki düzey; Δ/k = 10 K, g₀ = g₁ = 1, T = 4 K.

**Tahmininiz (deneyden önce):** İki düzeyli bir sistemi ısıttıkça ısı sığası sürekli artar mı, bir tepe yapıp azalır mı?

..........................................................................................

..........................................................................................

**Soru (1. düzey, lisans):** Üst düzeyin katlılığını g₁ = 2 yapın. Tepe nereye kayar, yüksekliği ne olur, entropi nereye gider?

**Derinleştirme (2. düzey, yüksek lisans):** Z = g₀ + g₁e^(−Δ/kT) ile E, C ve S'yi türetin; g₀ = g₁ için tepenin x = Δ/kT'de x tanh(x/2) = 2 koşulundan geldiğini gösterin ve x ≈ 2,40 bulun. ∫ C/T dT = k ln(1 + g₁/g₀) olduğunu gösterin. Sistematik hata: bir ölçümde Schottky katkısını örgü ve elektron katkısından nasıl ayırırsınız?

**Araştırma (3. düzey, doktora):** Araştırma modunda sıcaklığı tarayıp tepenin yerini ve yüksekliğini g₁ = 1, 2, 3 için hatasız hesapla bulun ve analitik koşulla karşılaştırın. Bir paramanyetik tuzun ya da bir camın düşük sıcaklık ısı sığasında Schottky tepesini yayımlanmış bir veriyle tartışın. Kaynak: W. Schottky, Phys. Z. 23, 448 (1922); E.S.R. Gopal, Specific Heats at Low Temperatures (1966).

#### 11. Sert diskler: basınç ve Maxwell dağılımı

**Amaç:** Disklerin kendi alanının basıncı ideal gaz yasasından nasıl ayırdığını ve hızların Maxwell dağılımına nasıl durulduğunu görmek.

**Ayarlar:** İdeal gaz: sert disk gazı; N = 200, η = 0,2, disk başına 100 çarpışma, hızlar başta eşit.

**Tahmininiz (deneyden önce):** Disklerin alanı toplam alanın beşte biri olunca basınç ideal gaz yasasının verdiğinden büyük mü, küçük mü olur? Ne kadar?

..........................................................................................

..........................................................................................

**Soru (1. düzey, lisans):** η = 0,4 yapın. Z ne kadar büyür? Henderson ve virial serisinden hangisine yakın?

**Derinleştirme (2. düzey, yüksek lisans):** İki diskin çarpışma koşulunu (|r + vt| = σ) çözüp çarpışma zamanını türetin; esnek çarpışmada yalnız bağlantı doğrultusundaki hız bileşeninin değiştiğini gösterin. Virial teoreminden PA = NkT + (1/2t) Σ σ|Δp| bağıntısını yazın. Z − 1 = 2η g(σ) ile temas olasılığı g(σ)'yı ölçülen Z'den bulun ve Enskog çarpışma sıklığıyla karşılaştırın. Sistematik hata: duvarların ve sonlu N'nin Z'ye etkisini N = 50, 100, 200, 400 ile tarayıp 1/N'ye karşı çizin.

**Araştırma (3. düzey, doktora):** Araştırma modunda η'yı 0,05'ten 0,5'e tarayıp her noktada birkaç tohumla Z'yi hatasıyla bulun; Henderson ve virial serisiyle karşılaştırın ve sapmanın η ile nasıl büyüdüğünü verin. η ≈ 0,7 yakınındaki sıvı–katı geçişini yayımlanmış simülasyonla tartışın. Kaynaklar: B.J. Alder, T.E. Wainwright, Phys. Rev. 127, 359 (1962); D. Henderson, Mol. Phys. 30, 971 (1975); E.P. Bernard, W. Krauth, Phys. Rev. Lett. 107, 155704 (2011).

#### 12. Otto çevrimi: verim ve sıkıştırma oranı

**Amaç:** Benzinli motorun ideal çevriminin veriminin yalnız sıkıştırma oranına bağlı olduğunu ve Carnot sınırının altında kaldığını görmek.

**Ayarlar:** İdeal gaz: ısı makinesi çevrimi; Otto, iki atomlu gaz, T = 300 ve 1500 K, hacim oranı 8.

**Tahmininiz (deneyden önce):** Sıkıştırma oranı 8 olan bir Otto çevrimi 300 ile 1500 K arasındaki Carnot veriminin ne kadarına ulaşır?

..........................................................................................

..........................................................................................

**Soru (1. düzey, lisans):** Hacim oranını 10 yapın; sonra gazı tek atomlu yapın. Verim nasıl değişir? Sıcak T'yi değiştirmek verimi değiştirir mi?

**Derinleştirme (2. düzey, yüksek lisans):** Adyabatik süreç için TV^(γ−1) = sabit bağıntısını birinci yasadan türetin; Otto verimini 1 − r^(1−γ) ve Diesel verimini kesme oranı r_c ile türetin. Aynı sıkıştırma oranında hangisinin verimi büyüktür, neden? T–S çiziminde çevrimin alanının net işe eşit olduğunu gösterin. Sayısal integralin hatasını nokta sayısını değiştirerek tahmin edin.

**Araştırma (3. düzey, doktora):** Araştırma modunda hacim oranını 4'ten 20'ye tarayıp Otto ve Diesel verimlerini aynı sıcaklıklarla karşılaştırın; gerçek bir motorun yayımlanmış verimini (fren ısıl verimi) ideal çevrimle karşılaştırıp farkın nedenlerini sıralayın. Kaynak: J.B. Heywood, Internal Combustion Engine Fundamentals, 2nd ed. (2018), bölüm 5.

### Kuantum Fiziği Laboratuvarı

#### 1. Kuyu sonlu olunca ne değişir?

**Amaç:** Sonlu kare kuyunun bağlı düzeylerini bulmak, sonsuz kuyuyla karşılaştırmak ve dalga fonksiyonunun duvarın içine sızdığını görmek.

**Ayarlar:** Bağlı durumlar: sonlu kare kuyu; a = 1 nm, V₀ = 2 eV, m = 1 mₑ (elektron).

**Tahmininiz (deneyden önce):** Aynı genişlikteki sonsuz kuyuya göre sonlu kuyunun taban düzeyi daha yüksek mi, daha alçak mı olur?

..........................................................................................

..........................................................................................

**Soru (1. düzey, lisans):** Derinliği yarıya, V₀ = 1 eV'a indirin. Kaç bağlı düzey kalır? Taban düzeyi nasıl değişir?

**Derinleştirme (2. düzey, yüksek lisans):** Kuyunun içinde ψ = cos(kx), dışında e^(−κ|x|) yazıp ψ ve ψ′'nin sürekliliğinden çift durumlar için k·tan(ka/2) = κ koşulunu türetin; z = ka/2 ile z·tan z = √(z₀² − z²) biçimine getirip kökleri çizimle bulun. Sistematik hata: sonlu farklar ızgara adımı h ile h² gibi hata yapar; Ölçüm tablosunda nokta sayısını değiştiremezsiniz ama Araştırma modunda a'yı tarayıp sayısal ve kesin değerin farkının bilgi kutusunda 10⁻⁹ düzeyinde kaldığını gösterin. Kuyunun ortasında ψ'nin bulunma olasılığını kuyunun dışındaki payla karşılaştırın.

**Araştırma (3. düzey, doktora):** Araştırma modunda GaAs/AlGaAs kuantum kuyusu için (m = 0,067 mₑ, V₀ = 0,3 eV) a'yı 3'ten 15 nm'ye tarayın ve E₀'ın a'ya bağlılığını çıkarın. Yayımlanmış bir fotolüminesans ölçümüyle (ör. R. Dingle, W. Wiegmann, C.H. Henry, Phys. Rev. Lett. 33, 827 (1974)) karşılaştırın; boşlukların katkısını ve etkin kütle farkını sistematik hata olarak tartışın.

#### 2. Çift kuyuda tünel yarılması

**Amaç:** Simetrik çift kuyunun en düşük iki düzeyinin farkını ölçmek ve parçacığın bir kuyudan ötekine ne kadar sürede geçtiğini bulmak.

**Ayarlar:** Bağlı durumlar: çift kuyu V₀((x/b)² − 1)²; V₀ = 0,3 eV, b = 1 nm, m = 1 mₑ.

**Tahmininiz (deneyden önce):** Bir kuyuda başlayan parçacık ötekine geçer mi? Engeli yükseltince geçiş hızlanır mı, yavaşlar mı?

..........................................................................................

..........................................................................................

**Soru (1. düzey, lisans):** Engeli V₀ = 0,5 eV'a yükseltin. Yarılma ve geçiş süresi ne olur?

**Derinleştirme (2. düzey, yüksek lisans):** ψ± = (ψ_L ± ψ_R)/√2 iki kuyulu yaklaşımında ΔE = 2|⟨ψ_L|H|ψ_R⟩| olduğunu ve Ψ(0) = ψ_L'nin ⟨x⟩(t) = x₀cos(ΔEt/ħ) verdiğini türetin. WKB ile ΔE ∝ exp(−∫κdx) yazıp V₀ = 0,2, 0,3, 0,4, 0,5 eV için ln ΔE'yi ∫κdx'e karşı çizin. Sistematik hata: ⟨x⟩(t)'nin kapalı biçimi ile Crank–Nicolson farkı Δt² ile küçülür; bilgi kutusundaki farkın neden 10⁻⁴ nm düzeyinde olduğunu açıklayın.

**Araştırma (3. düzey, doktora):** Amonyak molekülünün eğilme koordinatı için yayımlanmış bir çift kuyu potansiyeli (ör. J.D. Swalen, J.A. Ibers, J. Chem. Phys. 36, 1914 (1962)) uygun V₀, b ve indirgenmiş kütleyle buraya yaklaştırın; ΔE'yi ölçülen 0,796 cm⁻¹ (23,87 GHz) ile karşılaştırın. Potansiyelin biçiminin ve tek boyut yaklaşımının sistematik hatasını tartışın.

#### 3. Engelden geçmek: tünelleme

**Amaç:** Bir elektronun enerjisinden yüksek bir engelden geçme olasılığını hesaplamak ve engelin kalınlığına bağlılığını görmek.

**Ayarlar:** Tünelleme: dikdörtgen engel; V₀ = 1 eV, a = 0,5 nm, E = 0,5 eV, m = 1 mₑ.

**Tahmininiz (deneyden önce):** Engelin kalınlığı iki katına çıkınca geçiş olasılığı yarıya mı iner, çok daha mı fazla düşer?

..........................................................................................

..........................................................................................

**Soru (1. düzey, lisans):** Engeli iki katına, a = 1 nm'ye kalınlaştırın. T kaç kat küçülür?

**Derinleştirme (2. düzey, yüksek lisans):** Her bölgede ψ = Ae^(ikx) + Be^(−ikx) yazıp ψ ve ψ′'nin sürekliliğinden 2×2 aktarım matrisini kurun ve dikdörtgen engel için T'yi türetin; E → V₀ limitinde T = [1 + mV₀a²/(2ħ²)]⁻¹ olduğunu gösterin. Olasılık akımı j = (ħ/m)Im(ψ*ψ′)'nin her bölgede aynı olduğunu kullanarak R + T = 1'i kanıtlayın. Sistematik hata: kalın engel formülünün hatasını a'ya karşı (T ve a grafiği) okuyun.

**Araştırma (3. düzey, doktora):** Araştırma modunda a'yı tarayıp ln T'nin eğiminden κ'yı çıkarın ve bir taramalı tünelleme mikroskobu ölçümündeki akım–uzaklık eğrisiyle (ör. G. Binnig, H. Rohrer et al., Phys. Rev. Lett. 49, 57 (1982)) karşılaştırarak etkin engel yüksekliğini bulun. İş fonksiyonunu ve görüntü kuvvetini sistematik hata olarak tartışın.

#### 4. Dalga paketi engele çarpınca

**Amaç:** Zaman içinde bir Gauss paketinin engelde ikiye ayrılmasını izlemek ve geçen payı T(E) ile karşılaştırmak.

**Ayarlar:** Tünelleme: dalga paketi; E₀ = 0,5 eV, σ = 3 nm, V₀ = 0,6 eV, a = 0,5 nm, m = 1 mₑ.

**Tahmininiz (deneyden önce):** Paketin geçen payı, ortalama enerjisindeki T(E₀)'dan büyük mü, küçük mü olur?

..........................................................................................

..........................................................................................

**Soru (1. düzey, lisans):** Geçen pay neden tam T(E₀) = 0,4060 değil? σ'yı 10 nm yapın; ne değişir?

**Derinleştirme (2. düzey, yüksek lisans):** Gauss paketinin momentum dağılımını |φ(k)|² ∝ exp(−2σ²(k − k₀)²) olarak türetin ve geçen payın ∫T(E(k))|φ(k)|²dk olması gerektiğini açıklayın. Crank–Nicolson'un birim dönüşümlü olduğunu (norm korunur) (1 + iHΔt/2ħ)⁻¹(1 − iHΔt/2ħ) matrisinin özdeğerlerinden gösterin. Sistematik hata: ızgara adımı h ile sayısal T(E) değişir; bilgi kutusundaki farkın (10⁻⁴) nereden geldiğini tartışın.

**Araştırma (3. düzey, doktora):** Araştırma modunda σ'yı tarayıp geçen payın T(E₀)'a yaklaşmasını ölçün ve 1/σ² ile beklenen düzeltmeyle karşılaştırın (T(E)'nin ikinci türevinden). Sonucunuzu A. Goldberg, H.M. Schey, J.L. Schwartz, Am. J. Phys. 35, 177 (1967)'nin paket simülasyonlarıyla karşılaştırın.

### Katıhal Fiziği Laboratuvarı

#### 1. Zincirde ses: dağınım bağıntısı

**Amaç:** Tek atomlu zincirin dağınımını çıkarmak, ses hızını ve en yüksek frekansı bulmak.

**Ayarlar:** Fononlar: tek atomlu zincir; K = 10 N/m, M = 40 u, a = 0,5 nm.

**Tahmininiz (deneyden önce):** Kütle iki katına çıkınca zincirde ses hızı ne olur: yarıya mı iner, biraz mı azalır?

..........................................................................................

..........................................................................................

**Soru (1. düzey, lisans):** Kütleyi iki katına, M = 80 u'ya çıkarın. Ses hızı ve en yüksek frekans ne olur?

**Derinleştirme (2. düzey, yüksek lisans):** Mu″_n = K(u_(n+1) − 2u_n + u_(n−1)) denklemine u_n = A e^(i(kna − ωt)) koyarak ω = 2√(K/M)|sin(ka/2)| bağıntısını türetin; grup hızını dω/dk olarak yazın ve k = π/a'da sıfır olduğunu gösterin. Durum yoğunluğunu g(ω) = (L/π)/|dω/dk| ile türetip grafikteki sayısal histogramla karşılaştırın. Sistematik hata: histogramın kutu genişliği ν_max'taki sonsuzluğu nasıl yuvarlıyor?

**Araştırma (3. düzey, doktora):** Araştırma modunda M'yi tarayıp en yüksek frekansın M^(−1/2) ile değiştiğini gösterin. Bir elementin ölçülmüş fonon dağınımına (ör. bakır için E.C. Svensson, B.N. Brockhouse, J.M. Rowe, Phys. Rev. 155, 619 (1967)) [100] yönünde zincir modelini uyarlayıp K'yı çıkarın ve uyarlamanın neden bölge kenarında bozulduğunu tartışın.

#### 2. İki atomlu zincirde optik dal ve aralık

**Amaç:** Kütleleri farklı iki atomlu zincirin iki dalını ve aralarındaki frekans aralığını bulmak.

**Ayarlar:** Fononlar: iki atomlu zincir; M₁ = 22,99 u (Na), M₂ = 35,45 u (Cl), K = 15 N/m, a = 0,564 nm.

**Tahmininiz (deneyden önce):** İki kütle eşit olunca iki dal arasındaki frekans aralığı ne olur?

..........................................................................................

..........................................................................................

**Soru (1. düzey, lisans):** İki kütleyi de 30 u yapın. Aralık ne olur? Neden?

**Derinleştirme (2. düzey, yüksek lisans):** İki atomlu zincirin 2×2 hareket denklemini kurup ω²'nin iki kökünü türetin; k = 0 ve k = π/a'daki değerleri elle bulun. Optik dalda k = 0'da iki atomun genliklerinin oranının −M₂/M₁ olduğunu gösterin. Ayarlar: M₂'yi 25'ten 80 u'ya değiştirip aralığın M₂'ye bağlılığını Ölçüm tablosunda çizin.

**Araştırma (3. düzey, doktora):** NaCl'nin ölçülmüş fonon dağınımıyla (ör. G. Raunio, L. Almqvist, R. Stedman, Phys. Rev. 178, 1496 (1969)) karşılaştırarak K'yı uyarlayın; optik dalın LO ve TO olarak ayrılmasını bu modelin neden veremediğini tartışın ve Lyddane–Sachs–Teller bağıntısıyla ilişkilendirin.

#### 3. Bant aralıkları nereden gelir? Kronig–Penney

**Amaç:** Kare engellerden oluşan periyodik potansiyelde izinli bantları ve aralıkları bulmak, neredeyse serbest elektron kestirimiyle karşılaştırmak.

**Ayarlar:** Elektron bantları: Kronig–Penney; a = 1 nm, b = 0,2 nm, V₀ = 2 eV, m = 1 mₑ.

**Tahmininiz (deneyden önce):** Engel yüksekliği yarıya inince ilk bant aralığı da yarıya mı iner?

..........................................................................................

..........................................................................................

**Soru (1. düzey, lisans):** Engeli V₀ = 1 eV'a indirin. İlk aralık ve kestirim ne olur?

**Derinleştirme (2. düzey, yüksek lisans):** Bloch kuramı ve aktarım matrisiyle cos(ka) = f(E) koşulunu türetin. Zayıf potansiyelde ikinci mertebe pertürbasyonla bölge kenarındaki aralığın 2|V_G| olduğunu gösterin ve V_G'yi kare engelin Fourier katsayısı olarak hesaplayın. Sistematik hata: düzlem dalga sayısı azaldıkça (kodda 161) bantlar nasıl değişir? b → 0, V₀b sabit limitinde Dirac tarağına geçin.

**Araştırma (3. düzey, doktora):** Araştırma modunda V₀'ı tarayıp ilk aralığın V₀'a bağlılığını çıkarın; zayıf potansiyelde doğrusal (2|V_G|), güçlü potansiyelde sıkı bağ sınırına geçişi gösterin. Bir yarı iletken üstörgüsü ölçümüyle (ör. L. Esaki, R. Tsu, IBM J. Res. Dev. 14, 61 (1970)) minibant genişliklerini karşılaştırın.

#### 4. Grafende Dirac konisi

**Amaç:** Grafenin iki bandının K noktasında birleştiğini görmek ve Fermi hızını eğimden ölçmek.

**Ayarlar:** Elektron bantları: grafen; t = 2,8 eV, a_CC = 0,142 nm.

**Tahmininiz (deneyden önce):** Grafende iki bant bir noktada birleşir mi, yoksa aralarında bir aralık mı kalır?

..........................................................................................

..........................................................................................

**Soru (1. düzey, lisans):** t'yi 3 eV yapın. Fermi hızı ne olur? Ölçülen yaklaşık 10⁶ m/s'ye hangisi daha yakın?

**Derinleştirme (2. düzey, yüksek lisans):** Bal peteği örgüsünde A ve B alt örgüleriyle 2×2 Hamilton matrisini kurup E = ±t|f(k)| bağıntısını türetin; K çevresinde açarak E = ±(3ta/2)|q| bulun. Durum yoğunluğunun sıfır yakınında |E| ile doğrusal olduğunu ve katsayısını türetip bilgi kutusundaki oranla karşılaştırın. Sistematik hata: ızgara durum yoğunluğunu |E| → 0'da nasıl bozar?

**Araştırma (3. düzey, doktora):** Araştırma modunda t'yi tarayıp v_F'nin t ile doğrusal olduğunu gösterin. Ölçülen Fermi hızını (ör. K.S. Novoselov et al., Nature 438, 197 (2005)) kullanarak t'yi çıkarın ve DFT ile verilen değerle (A.H. Castro Neto et al., Rev. Mod. Phys. 81, 109 (2009)) karşılaştırın; elektron–elektron etkileşmesinin v_F'yi artırmasını tartışın.

### Plazma Fiziği Laboratuvarı

#### 1. Mıknatıs alanında elektron: dönme frekansı ve sarmal

**Amaç:** Düzgün alanda elektronun dönme frekansını, çemberin yarıçapını ve sarmalın adımını bulmak; sayısal yöntemin hatasını görmek.

**Ayarlar:** Yörüngeler: düzgün alanda dönme; elektron, W = 1000 eV, B = 0,01 T, eğim açısı 30°, turda 64 adım.

**Tahmininiz (deneyden önce):** Alan iki katına çıkınca dönme frekansı ve çemberin yarıçapı ne olur?

..........................................................................................

..........................................................................................

**Soru (1. düzey, lisans):** Alanı iki katına (0,02 T) çıkarın. Frekans ve yarıçap ne olur? Turda adımı 128'e çıkarırsanız hata ne olur?

**Derinleştirme (2. düzey, yüksek lisans):** Lorentz kuvvetinden göreli dönme frekansını ω_c = |q|B/(γm) türetin. Boris yönteminin bir adımda hızı 2 atan(ω_cΔt/2) kadar döndürdüğünü gösterin ve bunun frekans hatasını (ω_cΔt)²/12 olarak açın; bilgi kutusundaki değerle karşılaştırın. Ayarlar: Ölçüm tablosunda adım/tur'u 16'dan 256'ya değiştirip hatanın N⁻² ile düştüğünü çizin.

**Araştırma (3. düzey, doktora):** Araştırma modunda B'yi tarayıp f_c'nin B ile doğrusal olduğunu gösterin. Bir siklotron rezonans ölçümünü (ör. elektron siklotron rezonans ısıtması, ITER için 170 GHz jirotronlar: T. Omori et al., Fusion Eng. Des. 96–97, 547 (2015)) kullanarak gereken alanı hesaplayın ve kaynaktaki değerle karşılaştırın.

#### 2. Manyetik şişe: zıplama ve kayıp konisi

**Amaç:** Manyetik aynada tutulan bir protonun zıplama süresini ve dönüş noktasını bulmak; hangi parçacıkların kaçtığını görmek.

**Ayarlar:** Yörüngeler: manyetik ayna; proton, W = 1000 eV, B₀ = 1 T, L = 0,5 m, R_m = 4, eğim açısı 60°.

**Tahmininiz (deneyden önce):** Eğim açısı küçüldükçe proton aynada tutulmaya devam eder mi?

..........................................................................................

..........................................................................................

**Soru (1. düzey, lisans):** Eğim açısını 40°'ye, sonra 25°'ye indirin. Ne olur?

**Derinleştirme (2. düzey, yüksek lisans):** Manyetik momentin adyabatik değişmez olduğunu gösterin ve kılavuz merkez denklemi m z'' = −μ ∂B/∂z'den B = B₀(1 + z²/L²) için zıplama frekansını ω_b = v⊥₀/L olarak türetin. Kayıp konisi koşulunu sin²α = B₀/B_max olarak bulun. Sistematik hata: r_L/L büyüdükçe μ'nün değişimi ve zıplama süresinin kuramdan sapması nasıl büyür?

**Araştırma (3. düzey, doktora):** Araştırma modunda eğim açısını tarayıp tutulan/kaçan sınırının sin²α = 1/R_m olduğunu gösterin. Dünya'nın radyasyon kuşaklarındaki protonların zıplama süresini dipol alan için yayımlanmış değerlerle (ör. M. Walt, Introduction to Geomagnetically Trapped Radiation (1994), ch. 4) karşılaştırın ve paraksiyel şişenin nerede yetersiz kaldığını tartışın.

#### 3. Debye perdelemesi

**Amaç:** Plazmanın yüklü bir plakayı nasıl perdelediğini görmek; Debye uzunluğunu ve perdeleyen yükü bulmak.

**Ayarlar:** Dalgalar ve perdeleme: Debye perdelemesi; n₀ = 1e16 m⁻³, kT = 2 eV, φ₀ = 10 V.

**Tahmininiz (deneyden önce):** Yoğunluk yüz katına çıkınca Debye uzunluğu ne kadar değişir?

..........................................................................................

..........................................................................................

**Soru (1. düzey, lisans):** Yoğunluğu 1e18 m⁻³'e çıkarın. λ_D ve Debye küresindeki elektron sayısı ne olur?

**Derinleştirme (2. düzey, yüksek lisans):** Poisson–Boltzmann denklemini iki tür için kurup ψ'' = sinh ψ/λ_D² biçimine getirin; birinci integrali alarak Gouy–Chapman çözümünü ve Grahame bağıntısını türetin. Doğrusal yasanın hangi eφ₀/kT değerinde %10 yanıldığını bulun. Sistematik hata: kutunun sonlu uzunluğu ve ızgaranın sıklaşması sonucu nasıl değiştirir?

**Araştırma (3. düzey, doktora):** Araştırma modunda n₀'ı tarayıp λ_D ∝ n₀^(−1/2) olduğunu gösterin. Bir Langmuir sondası ölçümünden (ör. I.H. Hutchinson, Principles of Plasma Diagnostics, 2nd ed. (2002), ch. 3) n₀ ve kT'yi alıp λ_D'yi hesaplayın; sondanın boyutunun λ_D'ye göre neden önemli olduğunu tartışın.

#### 4. İki akım kararsızlığı

**Amaç:** Zıt yönde akan iki elektron demetinin kararsız olduğunu görmek ve büyüme hızını doğrusal kuramla karşılaştırmak.

**Ayarlar:** Dalgalar ve perdeleme: iki akım kararsızlığı; kv₀/ω_p = 0,6124, demet başına 10000 parçacık, 64 hücre, süre 50/ω_p.

**Tahmininiz (deneyden önce):** İki demet birbirinin içinden geçerken düzgün kalır mı, yoksa bir bozulma büyür mü?

..........................................................................................

..........................................................................................

**Soru (1. düzey, lisans):** kv₀/ω_p'yi 0,9 yapın. Büyüme ne olur? 1'in üstünde ne beklersiniz?

**Derinleştirme (2. düzey, yüksek lisans):** Soğuk akışkan denklemlerinden iki simetrik demet için dağınım bağıntısını türetin ve en büyük büyüme hızını 1/(2√2) ω_p olarak bulun. Sistematik hata: hücre sayısı, zaman adımı ve parçacık sayısı ölçülen γ'yı nasıl değiştirir? Hücre sayısını 32'den 256'ya değiştirip sonucu çizin; ızgara ısınmasını tartışın.

**Araştırma (3. düzey, doktora):** Araştırma modunda kv₀/ω_p'yi 0,3'ten 0,95'e tarayıp PIC büyüme hızlarını kuramsal eğriyle karşılaştırın. Yayımlanmış bir PIC karşılaştırmasıyla (ör. C.K. Birdsall, A.B. Langdon, Plasma Physics via Computer Simulation (1991), §5-10) farkları tartışın ve doyumdaki alan enerjisini tuzaklama kestirimiyle karşılaştırın.

## Eğitmen notu

Her deneyin öğrenciye özel ayarları ve beklenen sonuçları: eğitmen modunda Deney → Eğitmen: cevap anahtarı (sınıf kodu ve numara aralığı ile). Mod: Görünüm → Eğitmen modu.

### Nükleer ve Parçacık Fiziği Laboratuvarı

#### 1. Rutherford saçılması: alfa ne kadar yaklaşır?

**Ne göreceksiniz:** Yörüngeler hiperbol çizer; kafa kafaya gelen alfa çekirdeğe en çok d ≈ 46,4 fm yaklaşıp geri döner. Değme uzaklığı yaklaşık 10,9 fm olduğu için nükleer kuvvet devreye girmez; ölçülen açı dağılımı Rutherford formülünün üstüne oturur.

**Cevap (1. düzey):** Yaklaşık 21,3 MeV (5 MeV × 46,4 / 10,9). Bunun üstünde geri saçılan alfalar çekirdeğe değer; gerçek ölçümlerde orada Rutherford formülünden sapma başlar (anomal saçılma).

**Modelin sınırı:** Çekirdekler nokta yük gibi alınır; elektronların perdelemesi ve nükleer kuvvet hesaba girmez. Değme uzaklığının altında sonuçlar geçerli değildir.

#### 2. Bragg tepesi: protonlar suda nerede durur?

**Ne göreceksiniz:** “Derinliğe göre bırakılan enerji” grafiği önce yavaş yükselir, 15,8 cm civarında keskin bir tepe yapar ve hemen düşer. Programın CSDA menzili 15,77 cm; NIST PSTAR 15,77 g/cm² veriyor. Tepe, son milimetrelerde yavaşlayan protonların çok daha fazla enerji bırakmasından doğar.

**Cevap (1. düzey):** Yaklaşık 26,0 cm'ye (PSTAR 25,96 g/cm²). 20 cm'lik su 200 MeV protonları durduramaz: protonlar tepeyi yapmadan arkadan çıkar. Proton tedavisinde tepe bu yüzden enerjiyle tümörün derinliğine taşınır.

**Modelin sınırı:** Doz ya da zırh hesabı değildir. Nükleer etkileşimler basitleştirilmiş, nötronlar izlenmez; menzil yayılması ve çok küçük enerjiler yaklaşık hesaplanır.

#### 3. Z bozonu: kütle tepesi olay olay

**Ne göreceksiniz:** Histogram olay geldikçe dolar; tepe 91,2 GeV'de (Z kütlesi 91,19 GeV, doğal genişlik 2,5 GeV). Ölçülen tepe bundan biraz daha geniştir, çünkü müonların momentumu izlerin bükülmesinden ölçülür.

**Cevap (1. düzey):** Tepe 91 GeV'de kalır ama yaklaşık iki kat genişler. Momentum çözünürlüğü σp/p ∝ p / (B L²): zayıf alanda iz daha az bükülür ve aynı konum hatası daha büyük momentum hatası verir.

**Modelin sınırı:** Olaylar Breit-Wigner dağılımından üretilir; parton dağılımları, ışıma düzeltmeleri ve gerçek tetikleme yoktur. Dedektör tek bir silindir olarak basitleştirilmiştir.

#### 4. Olay okuma: pion ile kaon nerede ayırt edilemez?

**Ne göreceksiniz:** Pencerede her parçacığın ölçülen yükü, momentumu, hızı (β), ayrı ölçülen p ve β'dan kütlesi, kalorimetre enerjisi ve nerede durduğu görünür; gerçek kimlik ancak istenince açılır. 1 GeV/c'nin altındaki kaonlarda kütle 0,49 GeV/c² çevresinde çıkar ve uçuş süresi yalnız K'ya uyar. İki kaonu seçip türünü K yapınca değişmez kütle φ'nin kütlesini (1,019 GeV/c²) verir.

**Cevap (1. düzey):** Yaklaşık 1,3 GeV/c: p = √(L (m_K² − m_π²) / (2c · 3σt)) = 1,31 GeV/c. Kaon ile proton 2,2 GeV/c'ye kadar ayrılır. Daha yüksek momentumda deneyler iyonlaşma kaybı (dE/dx), Çerenkov ya da geçiş ışıması dedektörleri kullanır; uçuş süresi tek başına yetmez.

**Modelin sınırı:** Uçuş yolu demet hattından hesaplanır, zaman çözünürlüğü sabit ve kuyruksuzdur; dE/dx ölçümü yoktur. Hadronik kalorimetre %100/√E çözünürlükle alınır; yeniden yapılandırma hatası ve üst üste binen çarpışma yoktur.

#### 5. FODO halkası: kararlılık sınırı

**Ne göreceksiniz:** Demet halkada döner ve boyutu sınırlı kalır. Hücre başına faz ilerlemesi μ = 2 arcsin(L / 4f) = 77,4°.

**Cevap (1. düzey):** f < L/4 = 2,5 m olunca: μ 180°'ye ulaşır, |iz(M)| > 2 olur ve demet büyüyerek kaybolur. 2,51 m kararlı, 2,49 m kararsız.

**Modelin sınırı:** İnce mercek yaklaşımı ve doğrusal optik; sekstupol ve ışımanın dışında doğrusal olmayan etkiler, hatalar ve bağlaşım yoktur.

#### 6. Ondülatör: hangi enerjide ışık verir?

**Ne göreceksiniz:** Spektrumda tek sayılı harmonikler görünür. İlk harmonik λ1 = λu (1 + K²/2) / 2γ² = 0,684 nm, yani 1,81 keV.

**Cevap (1. düzey):** 3,17 keV: enerji 1 / (1 + K²/2) ile orantılı, 1,81 × 2,62 / 1,5. Işın hatlarında enerji böyle ayarlanır.

**Modelin sınırı:** Alan sinüs biçiminde ve kusursuz alınır; faz hataları, alanın uçları ve enerji yayılmasının tüm etkisi yaklaşık hesaplanır.

#### 7. Kristale çarpma: elektron bir atomu yerinden oynatabilir mi?

**Ne göreceksiniz:** Form altındaki satır: 1 MeV elektron bu atoma en çok 68 eV verebilir (Tmax = 2E(E + 2mc²) / Mc²). Bu, bakırın en düşük yer değiştirme eşiğinin (yaklaşık 19 eV, <100> yönünde) üstünde.

**Cevap (1. düzey):** Yaklaşık 0,40 MeV. Elektron mikroskoplarında hasarın belli bir hızlandırma geriliminin üstünde başlaması bundandır.

**Modelin sınırı:** Tmax yalnız iki cisim çarpışması; eşik yöne ve sıcaklığa bağlıdır (dpa hesaplarında yön ortalaması olarak 30 eV kullanılır). Kristal benzetimi EMT potansiyeli, küçük hücre ve birkaç ps ile çalışır; elektronik durdurma yoktur.

#### 8. Beta spektrumu: P-32'nin uç noktası ve log ft

**Ne göreceksiniz:** Spektrum süreklidir: elektron enerjisi sıfırdan uç noktaya kadar yayılır, ortalaması 695 keV, yani Q'nun yalnız %41'i; gerisini nötrino götürür. Kurie çizimi düz bir doğrudur; enerji eksenini Q ≈ 1708 ± 2 keV'de keser (kütlelerden 1710,66 keV). log ft = 7,90, ENSDF ile aynı.

**Cevap (1. düzey):** Doğru uç noktanın yakınında kuyruk yapar (çözünürlük olayları Q'nun ötesine taşır) ve eşiğin altında kopar. Program doğruyu ortadaki aralıkta (Q'nun %15'i ile %85'i arası) uyarladığı için Q yine birkaç keV içinde, istatistik hatası kadar doğru çıkar. Kurie uyarlaması bu yüzden uç noktadan ve eşikten uzak bir aralıkta yapılır.

**Modelin sınırı:** İzinli şekilde şekil faktörü 1'dir; sonlu çekirdek boyutu, atom elektronlarının perdelemesi ve radyatif düzeltmeler yoktur. Dedektör yalnız Gauss çözünürlüğü ve keskin bir eşikle temsil edilir; geri saçılma ve kaynak kalınlığı yoktur.

#### 9. Gama geçişi: Sm-152'nin 2⁺ düzeyi neden bu kadar hızlı?

**Ne göreceksiniz:** Weisskopf tahmini T½(γ) ≈ 438 ns verir. Düzey 1,403 ns'de bozunur ve bozunmaların yarısından fazlası iç dönüşüm elektronudur; fotonun kısmi yarı ömrü 3,01 ns. Oran 0,0069: geçiş tek parçacık tahmininden yaklaşık 146 kat hızlıdır (ENSDF B(E2) = 144 W.u.). Bu, birçok nükleonun birlikte hareket ettiği deforme, dönen bir çekirdeğin işaretidir.

**Cevap (1. düzey):** Yaklaşık 230 kat yavaş (B ≈ 0,0044 W.u.): ölçülen M1 geçişleri çoğu zaman tek parçacık tahmininden yavaştır, çünkü düzeylerin dalga fonksiyonları tek bir nükleonun basit geçişi değildir. Düzey çoğunlukla iç dönüşümle bozunur (α = 8,56): bozunmaların yalnız 1/(1 + α) ≈ %10'u foton verir. Mössbauer spektroskopisinde kullanılan foton budur.

**Modelin sınırı:** Weisskopf tahmini tek bir nükleonun geçişi içindir (R = 1,2 A^(1/3) fm, radyal integral sabit) ve yalnız büyüklük mertebesi verir. Karışık çok kutupluluk (M1 + E2) hesaba girmez; iç dönüşüm katsayısı hesaplanmaz, ENSDF'den alınır.

#### 10. Gama spektrumu: NaI mı, HPGe mi?

**Ne göreceksiniz:** 662 keV'de bir tepe (FWHM yaklaşık 46 keV, %7), altında düz bir Compton sürekliliği ve 477 keV'de Compton kenarı; 32 keV'de baryum X-ışınları. Tam enerji verimi yaklaşık 1,1·10⁻²: kristale giren 662 keV fotonlarının üçte birinden fazlası bütün enerjisini bırakır.

**Cevap (1. düzey):** Tepe yaklaşık 33 kat daralır (FWHM 46 keV'den 1,4 keV'e), verim yarıya iner (yaklaşık 5·10⁻³): germanyum kristali daha küçük ve atom numarası daha düşük. Birbirine yakın çizgileri ayırmak, bilinmeyen bir kaynağı tanımak için HPGe; yüksek verim, oda sıcaklığı ve düşük fiyat için NaI.

**Modelin sınırı:** Kristal çıplaktır: kutu, yansıtıcı, ölü katman ve koaksiyel HPGe'nin iç boşluğu yoktur; zırh ve geri saçılma tepesi yoktur. Elektronlar enerjisini doğduğu yerde bırakır (kaçış ve frenleme ışıması yok). Çözünürlük için tipik veri sayfası değerleri seçilmiştir. Bu yüzden verimler gerçek dedektörden yüksek çıkar (3″×3″ NaI, 25 cm, 1332 keV: model 1,38·10⁻³, IEEE 325 değeri 1,2·10⁻³, oran 1,15).

#### 11. Elektron saçılması: karbon çekirdeğinin boyutu

**Ne göreceksiniz:** Tesir kesiti 20°'den 120°'ye on mertebe düşer; Mott eğrisinden ayrılıp yaklaşık 50°'de bir çukur yapar (q = 1,79 fm⁻¹). 60°'de σ/σ_Mott = |F|² yaklaşık 3·10⁻⁴: elektronların gördüğü yük noktasal değil, 2,47 fm'lik bir buluttur.

**Cevap (1. düzey):** Ca-40'ta yaklaşık 31°'ye, Pb-208'de 18°'ye iner. Çukur form faktörünün ilk sıfırındadır ve q₀ çekirdeğin yarıçapıyla ters orantılıdır (düzgün kürede q₀R = 4,49): büyük çekirdek küçük açıda kırınım yapar, ışığın küçük delikte değil büyük delikte dar kırınması gibi. Yarıçap yaklaşık R = r₀A^(1/3), r₀ ≈ 1,2 fm büyür.

**Modelin sınırı:** Birinci Born yaklaşımıdır: elektron dalgaları çekirdeğin alanında bükülmez. Ağır çekirdeklerde gerçek ölçümde çukurlar dolar ve biraz kayar. Işınımsal düzeltmeler ve dedektörün açı çözünürlüğü yoktur. Yük dağılımı ölçülen rms yarıçapa ayarlı basit bir modeldir.

#### 12. Nötrino salınımı: DUNE'da kütle sıralaması

**Ne göreceksiniz:** P(νμ→νe) yaklaşık 0,072: yüz müon nötrinosundan yedisi elektron nötrinosu olarak gelir; boşlukta bu 0,049 olurdu. Karşı nötrinolarda 0,029. Δm²₃₁ teriminin ilk doruğu bu uzaklıkta 2,66 GeV'de; DUNE'un demeti bu enerjiye göre seçilmiştir.

**Cevap (1. düzey):** Nötrinoda 0,072'den 0,039'a düşer, karşı nötrinoda 0,029'dan 0,058'e çıkar. Yerkabuğunun elektronları elektron nötrinolarına ek bir potansiyel verir: normal sıralamada nötrino olasılığını, ters sıralamada karşı nötrino olasılığını büyütür. Etki uzaklık ve enerjiyle büyür; 1300 km'de CP fazının etkisinden ayrılacak kadar büyüktür.

**Modelin sınırı:** Yoğunluk yol boyunca sabittir (gerçekte kabuk katmanları vardır, fark küçüktür); demetin enerji dağılımı, akı, tesir kesitleri ve dedektör verimi yoktur, bunlar olasılıklardır. Parametreler NuFIT 6.0'ın en iyi değerleridir, belirsizlikleri hesaba girmez; θ₂₃'ün sekizi ve δ hâlâ iyi bilinmez.

#### 13. Dedektör tasarımı: TURNA'nın momentum çözünürlüğü

**Ne göreceksiniz:** σ(pT)/pT = a·pT ⊕ b, a ≈ 2,6·10⁻⁴ /GeV, b ≈ %0,61. Düşük momentumda çoklu saçılma, yüksek momentumda isabet hataları baskındır; ikisi yaklaşık 23 GeV/c'de eşitlenir. 100 GeV/c'de çözünürlük %2,7, çarpma parametresi 8,3 µm.

**Cevap (1. düzey):** 1 T'de %5,4: iki katı, çünkü eğrilik κ = 0,3·B/pT alanla orantılıdır, hatası ise alana bağlı değildir. Kol uzunluğu L'yi büyütmek a'yı yaklaşık 1/L² ile küçültür: 1,5 m'de çözünürlük %1,3'e iner, alanı 3 T yapmak ise yalnız %1,8'e indirir. Büyük yarıçap aynı oranda güçlü alandan daha çok kazandırır; bedeli kalorimetrenin ve bobinin büyümesidir.

**Modelin sınırı:** İzleyici yalnız namlu katmanlarıdır (uç kapaklar yoktur), katmanlar ince ve tekdüzedir, η = 1,6'ya kadar. Çoklu saçılma Gauss'tur (PDG θ₀), enerji kaybı ve alan düzensizliği yoktur; hizalama hataları ve hiç isabet kaybı yoktur. TURNA gerçek bir dedektör değildir.

#### 14. Linak: kovuk fazı ve enerji kazancı

**Ne göreceksiniz:** Çıkış 71,51 MeV: kazanç N·E·L·cos φ = 4 × 10 × 1,038 = 41,51 MeV. Bir kovukta kazanç grafiğinde iki eğri üst üste: 30 MeV'de elektron neredeyse ışık hızında (β = 0,99986). Enerji yayılımı yaklaşık 13 keV: demetin ±2 ps'si fazda ±0,9°.

**Cevap (1. düzey):** −30°'de 35,95 MeV = 41,51 × cos 30°; yayılım yaklaşık 340 keV'e çıkar, çünkü tepeden uzakta kazanç zamana bağlıdır (demet sıkıştırmada bu cıvıltı kullanılır). 0,25 MeV'de en çok kazanç −36,3°'de: β = 0,74 olan elektron dalganın gerisinde kalır, bu yüzden kovuğa erken girmelidir; kazancı (10,22 MeV) ışık hızındaki elektronunkinden (10,38 MeV) azdır. Program her kovuğu bu tepeye ayarlar; çıkış 41,60 MeV olur. Sonraki kovuklarda elektron artık hızlıdır ve kayma küçülür.

**Modelin sınırı:** Alan ideal π kipi E₀ sin(πz/d) sin(ωt + φ), E₀ = 2E_acc: irislerde sıfır, hücre ortalarında en büyük; tek uzay harmoniği, uç hücrelerin ötesinde demet borusunda alan yok; uç hücre ayarı, kuplör, yüksek kipler, iz alanları ve uzay yükü (250 keV'de de) yoktur; kovuklar arasında boşluk ve enine hareket yoktur. İlk kovuktan önce demetleyici yoktur (TARLA'da tabancadan sonraki normal iletken demetleyiciler burada yok sayılır).

### Optik ve Lazer Laboratuvarı

#### 1. Rezonatör: hangi uzunlukta kararlı?

**Ne göreceksiniz:** g1 = 1 − L/R1 = 0,4, g2 = 0,25, çarpım 0,1: rezonatör kararlı, mod kaplar arasında sınırlı bir bel yapar.

**Cevap (1. düzey):** 0-400 mm ve 500-900 mm. 400 ile 500 mm arasında g1·g2 < 0, 900 mm'nin üstünde g1·g2 > 1 olur. Sınırlarda mod büyüklüğü sonsuza gider.

**Modelin sınırı:** Paraksiyel Gauss optiği; aynaların açıklığı, kırınım kayıpları ve kazanç ortamının merceklenmesi yoktur.

#### 2. Pockels hücresi: KD*P'nin yarım dalga gerilimi

**Ne göreceksiniz:** Bilgi kutusu Vπ ≈ 3,73 kV verir: λ / (2 no³ r63). 1000 V'ta gecikme 48°, çapraz analizörden az ışık geçer.

**Cevap (1. düzey):** Vπ'de kutuplanma 90° döner ve ışığın tamamı geçer. 1064 nm'de Vπ ≈ 6,4 kV, veri sayfalarındaki değerle aynı; λ ile orantılı, kırılma indisi azaldığı için biraz daha fazla.

**Modelin sınırı:** Elektro-optik katsayı sabit alınır; sıcaklık, piezo-elektrik rezonanslar ve elektrot kenarları yoktur.

#### 3. Airy diski: ilk karanlık halka

**Ne göreceksiniz:** Merkezde parlak bir disk ve sönükleşen halkalar. İlk karanlık halka 0,772 mm yarıçapında: 1,22 × 632,8 nm × 1 m / 1 mm.

**Cevap (1. düzey):** Yarıçap iki katına, 1,544 mm'ye çıkar. Açıklık büyüdükçe disk küçülür: büyük aynalı teleskoplar daha yakın iki yıldızı ayırır (Rayleigh ölçütü).

**Modelin sınırı:** Skaler kırınım, tek dalga boyu ve düz dalga; açıklığın kenar kalınlığı ve kutuplanma yoktur.

#### 4. Yansıma önleyici kaplama: neden sıfıra inmiyor?

**Ne göreceksiniz:** Çıplak BK7 550 nm'de %4,24 yansıtır; kaplama bunu %1,25'e indirir. Eğri 550 nm'de en düşük, iki uçta yükselir.

**Cevap (1. düzey):** Sıfır için n1 = √(n0·ns) = 1,232 gerekir; MgF2 1,38. Daha düşük indisli dayanıklı malzeme olmadığı için iki-üç katlı kaplama kullanılır (Üç katlı AR deneyine bakın).

**Modelin sınırı:** Katmanlar düzgün, homojen ve kayıpsız; yüzey pürüzlülüğü ve gözenekler yoktur.

#### 5. Lazer eşiği: ne zaman ışık verir?

**Ne göreceksiniz:** Eşik ≈ 102 mW, eğim verimi ≈ %43,7. Açılışta çıkış birkaç sönen salınım (relaksasyon salınımları) yapıp sabitlenir.

**Cevap (1. düzey):** Eşik ≈ 180 mW'a çıkar, eğim ≈ %51,1'e yükselir: daha fazla kayıp için daha fazla kazanç gerekir, ama çıkan ışığın kayıplar içindeki payı artar. En iyi çıkış aynası ikisinin dengesidir.

**Modelin sınırı:** Hız denklemleri, tek mod ve düzgün pompa; ısıl mercek ve uzaysal yanma yoktur. Lazer güvenlik sınıfı hesaplanmaz.

#### 6. İkinci harmonik: BBO'nun faz uyum açısı

**Ne göreceksiniz:** Faz uyum açısı θ ≈ 22,8° (Kato'nun ölçümüyle aynı). Kristal boyunca yeşil güç büyür.

**Cevap (1. düzey):** 0,5 mrad'da dönüşüm yaklaşık yarıya iner, 1 mrad'da neredeyse kalmaz (yaklaşık %2). Kabul açısı (tam genişlik) 5 mm'lik kristalde yaklaşık 1 mrad; uzun kristal daha çok dönüştürür ama daha dar açı ister.

**Modelin sınırı:** Düz dalga, sürekli ışın; demet yürümesi, ısınma ve ikinci harmoniğin soğurulması basitleştirilmiştir.

#### 7. Fiber: sıfır dağılım neden veri sayfasından farklı?

**Ne göreceksiniz:** Tek modlu fiber; dağılım grafiği 1297 nm civarında sıfırdan geçer. Corning SMF-28 veri sayfası 1304-1324 nm verir.

**Cevap (1. düzey):** Model basamak profilli, Δ dalga boyundan bağımsız ve çekirdek katkısını yalnız saf silikadan alıyor. Gerçek fiberde Ge katkılı çekirdeğin malzeme dağılımı ve dereceli profil dalga kılavuzu dağılımını değiştirir; üretim toleransı da aralığı açar.

**Modelin sınırı:** Zayıf yönlendirme (LP modları), dairesel ve düz fiber; bükülme, çift kırılma ve kutuplanma kip dağınımı yoktur.

### İstatistiksel Fizik ve Termodinamik Laboratuvarı

#### 1. Faz geçişi: mıknatıslanma nerede kaybolur?

**Ne göreceksiniz:** Örgü neredeyse tek renk, içinde küçük adacıklar. ⟨|m|⟩ ≈ 0,912; Yang'ın sonsuz örgü değeri 0,9113. ⟨e⟩ ≈ −1,746, Onsager −1,7456.

**Cevap (1. düzey):** 2,6'da ⟨|m|⟩ ≈ 0,1'e düşer, iki renk karışık küçük bölgeler yapar; sonsuz örgüde T_c = 2,269'un üstünde m = 0'dır, 48×48 örgüde kalan küçük değer sonlu boyuttan gelir. 2,27'de her boyda bölge vardır, seri çok dalgalanır ve c en büyük değerine yakındır: ilinti uzunluğu örgüyü aşar.

**Modelin sınırı:** En yakın komşular ve ±1 spinler; gerçek mıknatısta spin her yöne dönebilir, örgü kusurludur ve manyetik dipol etkileşmesi vardır.

#### 2. Monte Carlo doğru mu? 4×4 örgüde tam sayım

**Ne göreceksiniz:** Tam sayım ⟨e⟩ = −1,5650 ve ⟨|m|⟩ = 0,8436 verir; Monte Carlo bunları birkaç binde bir içinde, birkaç σ içinde bulur.

**Cevap (1. düzey):** Hatalar yaklaşık √10 ≈ 3 kat büyür (hata 1/√N ile gider). 4×4 örgüde ilinti uzunluğu örgüden büyüktür; bütün örgü birlikte döner ve |m| büyük kalır. Sonlu örgüde gerçek bir faz geçişi yoktur, eğriler yumuşaktır.

**Modelin sınırı:** Kesin değerler yalnız bu küçük örgü içindir; sonsuz örgünün davranışı (mıknatıslanmanın T_c'de sürekli olarak sıfıra inmesi, ıraksayan c) ancak büyük L'de görülür.

#### 3. Difüzyon nereden gelir? Yürüyücülerin yayılması

**Ne göreceksiniz:** ⟨r²⟩ zamanla doğru gibi büyür; 1000 adımda ⟨r²⟩ ≈ 1005 ± 22, kesin değer n = 1000. D ≈ 0,251 ± 0,006, kesin 1/(2d) = 0,25. x'in dağılımı Gauss eğrisine oturur.

**Cevap (1. düzey):** ⟨r²⟩ dört katına çıkar, genişlik yalnız iki katına (√n ile büyür): yürüyücü uzaklaşır ama yavaşlayarak. D değişmez; D bir malzeme sabiti gibi yürüyüşün özelliğidir. 3B'de adımlar üç eksene bölünür: ⟨r²⟩ yine n'dir, D = 1/6 olur.

**Modelin sınırı:** Adımlar bağımsız ve eşit uzunlukta; gerçek bir parçacığın adımları kısa sürede ilintilidir ve yoğun ortamda parçacıklar birbirini iter. Uzun zamanda ⟨r²⟩ ∝ t yine geçerlidir.

#### 4. Sarhoş eve döner mi? Pólya'nın teoremi

**Ne göreceksiniz:** 1000 adım içinde yürüyücülerin 0,3353 ± 0,0033'ü döner; kesin değer 0,3315. Eğri hızla düzleşir: sonsuz adımda bile yalnız 0,3405 (Pólya, Watson).

**Cevap (1. düzey):** 1B'de 0,975, 2B'de 0,678. 2B'de dönüş kesindir ama çok yavaş gelir: 100 000 adımda bile ancak 0,78 (1 − F ∝ 1/ln n). 3B'de yürüyücünün gidebileceği yer o kadar çoktur ki üçte ikisi hiç dönmez.

**Modelin sınırı:** Sonsuz, kusursuz basit kübik örgü ve eşit olasılıklı en yakın komşu adımları; gerçek örgüde kusurlar ve sınırlar vardır.

#### 5. Metaldeki elektronlar neden ısınmaz? Fermi gazı

**Ne göreceksiniz:** Düzeyler μ'nün altında dolu, üstünde boş; doluluk eğrisi yalnız ε ≈ μ civarında kT genişliğinde yumuşar. μ = 0,99164 kT_F, Sommerfeld 0,99165. C/Nk = 0,477: klasik 3/2'nin üçte biri bile değil; Sommerfeld'in ilk terimi π²T/(2T_F) = 0,4935. Basınç P/nkT = 4,16: sıfır sıcaklıkta bile kalan Fermi basıncı.

**Cevap (1. düzey):** T = T_F'de μ neredeyse sıfıra iner, 3 T_F'de −5,6 kT_F olur ve üç istatistik birbirine yaklaşır: C/Nk = 1,48, klasik değere yakın. Oda sıcaklığı 300/50 000 = 0,006 T_F'dir: yalnız μ'ye kT kadar yakın elektronlar ısınır, bu yüzden metallerin elektronik ısı sığası küçüktür ve T ile doğru orantılıdır.

**Modelin sınırı:** Elektronlar etkileşmez ve kutu içinde serbesttir; gerçek metalde örgünün periyodik potansiyeli ve elektron–elektron etkileşmesi etkin kütleyi ve durum yoğunluğunu değiştirir.

#### 6. Bose–Einstein yoğuşması: bin atom ne kadar sonsuzdur?

**Ne göreceksiniz:** Bulutun ortasında dar bir tepe: yoğuşma. kT_c = 9,405 ħω. N₀/N kanonik 0,8139, büyük kanonik 0,8142, limit 1 − t³ = 0,875; sonlu N terimi 2,18 t² N^(−1/3) ile 0,820. Yoğuşma limitten erken biter ve geçiş yumuşaktır.

**Cevap (1. düzey):** N = 100'de N₀/N = 0,742 (limitten 0,13 aşağıda); fark N^(−1/3) ile küçülür. T_c yakınında büyük kanonik toplam en alt düzeyde atom sayısının çok dalgalanmasına izin verir; sabit N'li gerçek tuzakta bu dalgalanma yoktur, kanonik hesap doğru olandır (N = 1000, T = 0,9: 0,080 ve 0,093).

**Modelin sınırı:** Atomlar etkileşmez ve tuzak izotropiktir; gerçek yoğuşmada atomlar arası etkileşme T_c'yi birkaç yüzde kaydırır ve yoğuşmanın biçimini değiştirir; tuzaklar çoğu zaman eşyönsüzdür.

#### 7. Güneş neden beyaz? Planck yasası

**Ne göreceksiniz:** Tepe 502,04 nm'de, görünür bölgenin ortasında; ama tayf bütün görünür bölgeyi kaplar ve renk neredeyse beyazdır. Frekans tayfının tepesi 339,3 THz'de (c/ν = 883 nm): tepenin yeri çizdiğiniz değişkene bağlıdır. Toplam ışınım 62,94 MW/m², σT⁴ ile aynı.

**Cevap (1. düzey):** Tepe 965,9 nm'ye, kızılötesine kayar; görünür bölgede kırmızı ağır basar ve renk turuncuya döner: lambanın ışığının çoğu ısıdır. Toplam ışınım (5772/3000)⁴ ≈ 13,7 kat azalır.

**Modelin sınırı:** İdeal kara cisim; Güneş'in tayfında soğurma çizgileri vardır ve yüzey tek sıcaklıkta değildir; atmosfer de tayfı değiştirir. Rengin resmi ekranın renk aralığıyla sınırlıdır.

#### 8. Soğukta katılar neden ısı tutmaz? Debye'nin T³ yasası

**Ne göreceksiniz:** 20 K'de C = 0,3853 J mol⁻¹ K⁻¹, 3R'nin yalnız %1,5'i; T³ yasası 0,3853 ile aynısını verir. Elektronlar 0,0139 katar. Einstein modeli 0,0075 verir: 50 kat küçük, çünkü düşük frekanslı titreşimler onda yoktur.

**Cevap (1. düzey):** 300 K'de C, 3R'nin %93,8'idir (Dulong–Petit). 2 K'de örgü βT³ = 0,000385, elektronlar γT = 0,00139 J mol⁻¹ K⁻¹ verir: 3,8 K'in altında elektronlar ağır basar. Bu yüzden metallerde γ, C/T'nin T² ile çiziminin kesiminden ölçülür.

**Modelin sınırı:** Debye modeli tek bir θ_D ile bütün fonon tayfını yaklaştırır; gerçek bakırda θ_D sıcaklıkla birkaç yüzde değişir, yüksek sıcaklıkta ölçülen C_p, C_v'den büyüktür.

#### 9. Ölçümden θ_D ve γ: uyarlama ve sistematik hata

**Ne göreceksiniz:** 12 K'e kadar 11 noktayla γ = 0,698 ± 0,007, θ_D = 342,9 ± 0,6 K; bütün eğri θ_D = 343,2 ± 0,3 K. Örneğin doğru değerleri 343 K ve 0,695: ikisi de hataları içinde. Sapmalar ±2σ içinde dağılır.

**Cevap (1. düzey):** χ²/sd 1,88'e çıkar, γ 0,707'ye kayar: 40 K'e kadar Debye eğrisi artık γ + βT² doğrusu değildir, T⁵ terimi doğruyu büker. Daha çok nokta istatistik hatayı küçültür ama modelin geçmediği yerde sistematik hata getirir.

**Modelin sınırı:** Örnek veri programın yaptığı, ölçüm değil; gerçek ölçümde ayrıca çekirdek Schottky katkısı, safsızlık ve kalorimetre sistematiği olur.

#### 10. İki düzey: Schottky tepesi

**Ne göreceksiniz:** Tepe T = 4,168 K'de (Δ/k'nin 0,417'si), C/Nk = 0,439. 4 K'de parçacıkların 0,076'sı üst düzeyde. Isındıkça iki düzey eşit dolar ve entropi ln 2 = 0,693'e gider.

**Cevap (1. düzey):** Tepe 3,767 K'e iner ve 0,762'ye yükselir; entropi ln 3 = 1,099'a gider. Sıcakta parçacıklar üç duruma eşit dağılır. Isı sığası sıcakta sıfıra düşer: sınırlı sayıda durum dolunca enerji artık soğurulmaz.

**Modelin sınırı:** Düzeyler birbirinden bağımsız; gerçek paramanyetik tuzlarda ve kusurlarda düzeyler arası etkileşme ve kristal alanı tepeyi genişletir.

#### 11. Sert diskler: basınç ve Maxwell dağılımı

**Ne göreceksiniz:** Z = PA/NkT yaklaşık 1,57'dir (ideal gazda 1): diskler alanın bir kısmını kapladığı için daha sık çarpışırlar. Henderson'ın hal denklemi 1,570, virial serisi 1,559 verir. Başta eşit olan hızlar disk başına birkaç çarpışmada Maxwell dağılımına gelir: ⟨v⁴⟩/⟨v²⟩² 1'den 2'ye çıkar.

**Cevap (1. düzey):** Z yaklaşık 2,8'e çıkar; Henderson 2,83, η³'e kadar virial serisi 2,57 verir. Yoğunlukta serinin kesilmesi yetmez: yüksek terimler önem kazanır. Küçük kutuda duvar ve sonlu boyut etkisi de yüzde birkaçı bulur.

**Modelin sınırı:** Diskler iki boyutludur ve birbirini çekmez; gerçek gazda moleküller üç boyutludur ve uzaktan çekişir (van der Waals), bu yüzden basınç düşük sıcaklıkta ideal gazınkinden küçük de olabilir. Z'deki A, disk merkezlerinin ulaşabildiği alandır, (1 − σ)²; tüm kutuyla hesaplanan Z birkaç yüzde ile on yüzde arası farklı çıkar (N = 100, η = 0,3'te yaklaşık %12).

#### 12. Otto çevrimi: verim ve sıkıştırma oranı

**Ne göreceksiniz:** Verim 0,5647: integrallerden bulunan değer 1 − r^(1−γ) formülüyle aynıdır. Sıkıştırma gazı 689 K'e ısıtır. Carnot sınırı 0,80'dir; Otto çevrimi ısıyı sabit sıcaklıkta almadığı için bu sınıra ulaşamaz.

**Cevap (1. düzey):** Oran 10'da verim 0,602 olur; tek atomlu gazda (γ = 5/3) oran 8'de 0,750. Sıcak T verimi değiştirmez, yalnız işi değiştirir: Otto veriminde sıcaklık yoktur.

**Modelin sınırı:** Çevrim tersinir ve sürtünmesizdir, gaz ideal ve ısı sığası sabittir; gerçek benzinli motorda yanma, ısı kaybı ve vuruntu sınırı yüzünden verim yaklaşık 0,25–0,35'tir.

### Kuantum Fiziği Laboratuvarı

#### 1. Kuyu sonlu olunca ne değişir?

**Ne göreceksiniz:** Üç bağlı düzey: 0,22894, 0,88716 ve 1,81479 eV; aşkın denklemin kökleriyle aynı. Aynı genişlikte sonsuz kuyunun taban düzeyi 0,37603 eV'tur: sonlu kuyunun düzeyleri daha aşağıdadır, çünkü ψ duvarın içine sızar ve parçacığın gördüğü genişlik büyür.

**Cevap (1. düzey):** İki bağlı düzey kalır, çünkü z₀ = (a/2)√(2mV₀)/ħ = 2,56 olur ve düzey sayısı ⌈2z₀/π⌉ = 2'dir. Taban düzeyi 0,19076 eV'a iner: sığ kuyuda ψ duvarın daha da içine sızar. Bir boyutta kuyu ne kadar sığ olursa olsun en az bir bağlı düzey vardır.

**Modelin sınırı:** Duvarlar keskindir ve kütle her yerde aynıdır; gerçek bir kuantum kuyusunda (GaAs/AlGaAs) sınır birkaç atom katmanı kalınlığındadır ve etkin kütle duvarda başkadır; kuyu üç boyutludur, düzlemdeki hareket her düzeyi bir alt banda çevirir.

#### 2. Çift kuyuda tünel yarılması

**Ne göreceksiniz:** En düşük iki düzey birbirine yakındır, aralarında ΔE = 0,035721 eV vardır: ψ₀ simetrik, ψ₁ antisimetriktir. Beyaz |Ψ|² bir kuyudan ötekine gider gelir; ⟨x⟩ kosinüs gibi salınır ve parçacık bir kuyudan ötekine h/(2ΔE) = 57,89 fs'de geçer.

**Cevap (1. düzey):** ΔE 0,019989 eV'a küçülür, geçiş süresi 103,45 fs'ye uzar: yarılma engelin içindeki sönme ile, kabaca e^(−∫κdx) gibi azalır. Amonyak molekülündeki azot atomunun düzlemden düzleme geçişi (maser) bu olaydır.

**Modelin sınırı:** Tek boyut ve tek parçacık; gerçek bir molekülde çift kuyu birçok atomun hareketinin bir koordinatıdır ve ortam (çarpışmalar) salınımı bozar.

#### 3. Engelden geçmek: tünelleme

**Ne göreceksiniz:** T = 0,10136: klasik olarak sıfır olacak olasılık yüzde on. Aktarım matrisi kapalı formülle aynı sonucu verir; R + T = 1. Engelin içinde ψ söner, sağda daha küçük bir dalga olarak çıkar.

**Cevap (1. düzey):** T = 0,0028502'ye iner, 35,6 kat. Kalın engelde T ≈ 16E(V₀−E)/V₀²·e^(−2κa) = 4e^(−2κa) = 0,0028542: kalınlık iki katına çıkınca T üstel olarak düşer. Taramalı tünelleme mikroskobu bu duyarlılıkla atomları görür.

**Modelin sınırı:** Engel keskin kenarlıdır ve bir boyutludur; gerçek bir oksit katmanında engel yüksekliği konuma bağlıdır, kalınlık atom katmanlarıyla değişir ve elektronun etkin kütlesi engelde başkadır.

#### 4. Dalga paketi engele çarpınca

**Ne göreceksiniz:** Paket engele varır, bir kısmı yansır, bir kısmı geçer. Geçen pay 0,4071; paketin kendi enerjileri üzerinden ortalanmış T(E) 0,4070 verir. Toplam olasılık 10⁻⁹'dan iyi korunur.

**Cevap (1. düzey):** Dar bir paketin enerjileri yayvandır (Δk = 1/(2σ)); yüksek enerjili kısmı daha kolay geçtiği için ortalama T(E₀)'dan büyüktür. σ = 10 nm'de enerji dağılımı daralır ve ortalama 0,4061'e, T(E₀)'a yaklaşır: geniş paket düzlem dalgaya benzer.

**Modelin sınırı:** Izgaranın uçları duvardır; hesap paket oraya varmadan biter. Paket tek bir parçacığın olasılık genliğidir; ölçümde parçacık ya solda ya sağda bulunur, yarısı iki tarafta değil.

### Katıhal Fiziği Laboratuvarı

#### 1. Zincirde ses: dağınım bağıntısı

**Ne göreceksiniz:** Küçük k'de ν doğru gibi artar: eğimi ses hızıdır, a√(K/M) = 6135 m/s. Bölge kenarında (k = π/a) eğri düzleşir ve en yüksek frekans 3,9057 THz'dir; orada grup hızı sıfırdır, dalga durur.

**Cevap (1. düzey):** İkisi de √2 kat küçülür: ses hızı 4338,1 m/s, en yüksek frekans 2,7617 THz. Ağır atomlu katılarda ses yavaştır ve fonon frekansları düşüktür; Debye sıcaklıkları da bu yüzden küçüktür (kurşun 105 K, elmas 2230 K).

**Modelin sınırı:** Tek boyut, yalnız en yakın komşu yayları ve küçük titreşimler; gerçek katıda üç boyut, enine dallar ve uzak komşular vardır, büyük titreşimlerde yaylar doğrusal değildir.

#### 2. İki atomlu zincirde optik dal ve aralık

**Ne göreceksiniz:** İki dal var. Bölge kenarında akustik dal 3,5929 THz'de biter, optik dal 4,4616 THz'de başlar: arada hiçbir titreşimin olmadığı bir aralık vardır. Optik dal k = 0'da 5,7284 THz'dedir; orada iki atom birbirine karşı titreşir.

**Cevap (1. düzey):** Aralık kapanır: iki dal bölge kenarında 3,9057 THz'de buluşur. Kütleler eşitse hücre gerçekte iki kat küçüktür; iki atomlu anlatım tek atomlu zincirin dağınımını yarıya katlar. Aralık yalnız kütleler (ya da yaylar) farklı olunca açılır.

**Modelin sınırı:** Tek yay sabiti seçilmiştir; gerçek NaCl'de kuvvetler iyonlar arası uzun erimli Coulomb etkileşmesini de içerir ve optik dal boyuna ve enine olarak ayrılır (LO–TO yarılması).

#### 3. Bant aralıkları nereden gelir? Kronig–Penney

**Ne göreceksiniz:** İlk bant 0,2427 eV'ta başlar. Aralıklar 0,5778 ve 0,6412 eV'tur; düzlem dalgalar kesin köklerle aynı bantları verir. cos(ka) = f(E) grafiğinde |f| > 1 olan enerjilerde çözüm yoktur: aralıklar oralardır. Neredeyse serbest kestirim ilk aralık için 0,7484 eV verir.

**Cevap (1. düzey):** İlk aralık 0,3296 eV'a iner, kestirim 0,3742 eV olur: potansiyel zayıfladıkça kestirim gerçeğe yaklaşır, çünkü 2|V_G| birinci mertebe bir sonuçtur. Aralık bölge kenarında açılır, orada Bragg yansıması iki duran dalga yaratır.

**Modelin sınırı:** Tek elektron, bir boyut, kare engeller; gerçek bir kristalde potansiyel yumuşaktır ve elektronlar birbirini iter.

#### 4. Grafende Dirac konisi

**Ne göreceksiniz:** Bantlar Γ'da ±8,4 eV (±3t), M'de ±2,8 eV, K'da sıfırda birleşir. K çevresinde enerji |q| ile doğrusal artar: ħv_F = 0,5964 eV·nm, v_F = 9,061·10⁵ m/s, ışık hızının yaklaşık üç yüzde biri. Durum yoğunluğu sıfırın yakınında |E| ile doğrusaldır.

**Cevap (1. düzey):** v_F t ile orantılıdır: 9,708·10⁵ m/s olur ve ölçülene daha yakındır. Ölçülen v_F'ye elektronlar arası etkileşme de katkı yapar; t'nin seçimi bu yüzden kullanılan ölçüme bağlıdır.

**Modelin sınırı:** Yalnız en yakın komşu atlaması; ikinci komşular elektron–boşluk simetrisini bozar, tek katman ve alttaş yok; gerçek örnekte alttaş ve kusurlar K'daki konilere küçük aralıklar açabilir.

### Plazma Fiziği Laboratuvarı

#### 1. Mıknatıs alanında elektron: dönme frekansı ve sarmal

**Ne göreceksiniz:** Elektron saniyede 279,38 milyon tur atar (f_c = eB/2πγm; γ = 1,002 olduğundan göreli olmayan değerden biraz düşük). Çemberin yarıçapı v⊥/ω_c = 5,334 mm, her turda alan boyunca 5,805 cm ilerler. Boris itici turda 64 adımla sarmaldan binde birkaç yarıçap uzaklaşır.

**Cevap (1. düzey):** Frekans B ile orantılıdır: 558,76 MHz; yarıçap 1/B ile: 2,667 mm. Adım sayısı iki katına çıkınca hata dörtte birine iner: Boris yöntemi ikinci mertebedir ve enerjiyi tam korur, bu yüzden plazma kodlarında kullanılır.

**Modelin sınırı:** Alan verilmiştir, parçacık onu değiştirmez; elektronun dönerken yaydığı ışıma (siklotron ışıması) ve çarpışmalar yok sayılmıştır.

#### 2. Manyetik şişe: zıplama ve kayıp konisi

**Ne göreceksiniz:** Proton iki bobin arasında gidip gelir: zıplama süresi 8,288 μs, dönüş noktası z = 0,2887 m (kılavuz merkez kuramı L cot α). Manyetik moment μ = mv⊥²/2B neredeyse sabit kalır. Kayıp konisi sin²α = 1/R_m'den 30°'dir; 60° onun dışında olduğu için proton tutulur.

**Cevap (1. düzey):** 40°'de dönüş noktası bobinlere yaklaşır, 0,5959 m. 25° kayıp konisinin içindedir: proton bobini geçip kaçar. Füzyon için ilk aynalar bu yüzden sızdırır: çarpışmalar açıları karıştırdıkça parçacıklar koniye düşer.

**Modelin sınırı:** Alan eksene yakın bir yaklaşıklıktır (paraksiyel) ve bobinlerde kesilir; tek parçacık, çarpışma ve elektrik alanı yok.

#### 3. Debye perdelemesi

**Ne göreceksiniz:** Potansiyel birkaç Debye uzunluğunda söner: λ_D = 74,34 μm (iki tür birden perdeler). Bir Debye küresinde yaklaşık 48 670 elektron vardır, bu yüzden topluca davranış geçerlidir. eφ₀/kT = 5 büyüktür: sonlu farklar kesin Gouy–Chapman çözümüyle örtüşür, doğrusal yasa ise plaka yakınında yanılır; perdeleyen yük Grahame'in 2 sinh(5/2) = 12,10 değeridir, doğrusal yasanın 5'i değil.

**Cevap (1. düzey):** λ_D, n₀^(−1/2) ile değişir: on kat küçülerek 7,434 μm olur. Küredeki elektron sayısı 4867'ye iner: yoğun ve soğuk plazmalarda bu sayı küçülür, sayı 1'e yaklaşınca plazma artık ideal değildir.

**Modelin sınırı:** İki tür de aynı sıcaklıkta Boltzmann dağılımında, bir boyut ve düz plaka; gerçek bir sondanın önünde iyonlar hızlanır ve bir kılıf oluşur (Bohm koşulu), bu modelde yoktur.

#### 4. İki akım kararsızlığı

**Ne göreceksiniz:** Küçük bir bozulma üstel büyür: PIC'in ölçtüğü büyüme hızı yaklaşık 0,352 ω_p, kuramın en büyük değeri 1/(2√2) = 0,3536 ω_p. Sonra demetler faz uzayında girdaplar oluşturur, kinetik enerjinin bir kısmı alana geçer ve büyüme durur.

**Cevap (1. düzey):** Kuram 0,2397 ω_p verir, PIC yaklaşık 0,239 ölçer: daha yavaş büyür. kv₀ > ω_p olunca kip kararlıdır, bozulma yalnız salınır. Bu kararsızlık parçacık demetlerinin plazmada enerji kaybetmesinin ve dalga ısıtmasının temel örneğidir.

**Modelin sınırı:** Bir boyut, elektrostatik, soğuk demetler ve hareketsiz iyonlar; gerçek bir plazmadan çok daha az parçacık, sessiz başlangıç gürültüyü bastırır.
