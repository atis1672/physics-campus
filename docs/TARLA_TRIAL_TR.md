# TARLA için deneme notu: linak sekmesinde üç deney

Physics Campus 1.1.0 · Nükleer ve Parçacık Fiziği Laboratuvarı · **Linak** sekmesi · English: [`TARLA_TRIAL_EN.md`](TARLA_TRIAL_EN.md)

**Bu not nedir?** Sekmedeki "TARLA değerleri" düğmesi yalnız yayımlanmış sayılarla kurulmuş bir temsildir; makinenin gerçek ayarı değildir.
TARLA bu ön ayarı görmedi ve onaylamadı. Amaç, elektron linakı kullananların modeli denemesi ve yanlışını söylemesidir.

**Alınan değerler:** 2 kriyomodülde 4 adet 9 hücreli TESLA kovuğu, 1,3 GHz, en çok 10 MV/m [1]; yaklaşık 250 keV termiyonik tabanca, 15–40 MeV,
demet boyu 0,4–6 ps, enerji yayılımı < 100 keV (rms) [1, 2]; en çok demet yükü 77 pC [2] ya da 120 pC [1]; U25 (λu 2,5 cm, 60 periyot) ve
U90 (9 cm, 40 periyot) ondülatörleri [3]; kızılötesi ışık 5–350 µm [2].
**Bizim varsaydıklarımız:** girişte 2 ps ve 10 keV, şikanın bütün ölçüleri, şikandan önceki 20 keV yayılım, U90 için K = 1,5.

## Üç deney

Her birinde deneyi seçin, **TARLA değerleri**'ne, sonra **Başlat**'a basın.

1. **RF kovukları.** 0,25 MeV'lik demet 4 kovukta 10 MV/m ile 41,6 MeV'e çıkar (β = 1 formülü: 41,8); yayımlanan 40 MeV için yaklaşık 9,6 MV/m yeter.
   Yavaş elektron ilk kovukta 36° erken fazda en çok kazanır. Fazı −10° yapın: rms yayılım yaklaşık 20 keV'den 110 keV'e çıkar.
2. **Demet sıkıştırma (şikan).** Ölçüler örnektir. 10° bükmede R56 = 71 mm ve 2 ps'lik demet 1,54 ps olur; 14°'de 1,12 ps. Kendi şikanınızın
   açısını ve boylarını girip bildiğiniz sonuçla karşılaştırın.
3. **Kızılötesi FEL.** U90, K = 1,5, 30 MeV: λ = 26,8 µm. K'yı 0,554–3,048, enerjiyi 15–40 MeV arasında değiştirince 8,3–276 µm.

Tarama için **Deney → Araştırma modu** (CSV, SVG ve yöntem metni yazar). FLUKA kullanıyorsanız: Maddeden geçiş sekmesinde örneğin 0,3 cm kurşuna
30 MeV elektron kurun, **Dosya → FLUKA** ile girdiyi yazın. Yazılan girdi henüz gerçek FLUKA ile koşulmadı; kartları denetleyin.

## Bilinen sınırlar

- Uzay yükü (250 keV'de de), iz alanları, CSR ve enine hareket yok; kovuklar arasında boşluk, kuplör ve yüksek kipler yok.
- Tabancadan sonraki demetleyiciler yok sayılır; demet ilk kovuğa 250 keV ile girer. Bütün kovuklar aynı gradyanda ve kendi tepesindedir.
- FEL'de yalnız rezonans dalga boyu ve tek elektronun tayfı hesaplanır; kazanç, doyum ve optik kavite yok.
- Maddeden geçiş sekmesinde nötron izlenmez: ışınım güvenliği, zırh ya da doz hesabı için kullanmayın.

## Neyi öğrenmek istiyoruz?

1. Yukarıdaki sayılardan hangisi sizin bildiğinizle uyuşmuyor, ne kadar?
2. İlk eksik hangisi: demetleyici, uzay yükü, enine optik, FEL kazancı?
3. FLUKA girdisini koşarsanız: hangi kart uyarı ya da hata verdi, hangi sürümle? Küçük bir `_tab.lis` ve `_sum.lis` okuyucumuzu sınamaya yeter.
4. Öğrenci ya da yeni gelen birine bu sekmeyi verir miydiniz? Neyi değiştirelim?

**Kaynaklar:** [1] A. Aksoy ve ark., IPAC2019, TUPMP048. [2] tarla-fel.org, *Elektron Hızlandırıcısı* ve *Demet Hatları* sayfaları.
[3] H. Tugay, S. Özkorucuklu, SDU Journal of Science (E-Journal) 9, 95 (2014). Yöntem ve sınamalar: [`PARTICLE_LAB.md`](../PARTICLE_LAB.md),
[`FLUKA_BRIDGE.md`](../FLUKA_BRIDGE.md).
