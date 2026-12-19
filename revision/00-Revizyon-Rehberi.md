# Uygulamalı Doğal Dil İşleme
## Türkçe baskı için revizyon rehberi

**20 Aralık 2026 · Editoryal öneri ve uygulama dosyaları**

[Kitabın Türkçe baskısı](https://bbardakk.github.io/uygulamali-dogal-dil-isleme/tr/) · [Kaynak depo](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/tree/main/tr) · [Defterler](https://github.com/bbardakk/uygulamali-dogal-dil-isleme-notebooks)

**Öncelik okurun ilk on dakikası.** Kitabın güçlü yanı Türkçe veriyle yapılmış karşılaştırmalar ve bazı yöntemlerin hangi koşullarda bekleneni vermediğini açıkça göstermesi. Bunları koru. Okurun ilgisini önce bir kararla yakala. Örneğin “Kargo teslim edilmiş görünüyor ama paket bende yok” mesajını ilk bölümde doğru ekibe yönlendirmek yeterli. Son bölümde aynı mesaj, bir işlemin hangi kanıt ve yetkiyle yürütülebileceğini sınayan vaka olsun.

## Dosyaları bir yapay zekâya nasıl veririm?

Tek bölüm için numaralı dosya kendi başına kullanılabilir. Güncel kaynak depo erişimi yoksa o bölümün `.qmd` dosyasını da ver. Kitap genelinde tutarlılık için bu rehberi ekle. Birleştirilmiş Markdown kopyasında gereken dosyanın başlığını arayabilirsin. Aşağıdaki metin doğrudan kullanılabilir.

> Türkçe baskının editörü olarak çalış. İlgili bölüm dosyasındaki satır aralıklarını güncel kaynakta başlık ve çapa ile doğrula. Bana yalnız öneri listesi sunmakla yetinme. Verilen Türkçe bölümü baştan sona düzenle. Açılışı örnekle kur, ilk çözümü okurla birlikte yap, yöntemi adlandır, teknik ayrıntıyı ve sınırı göster. Kaynakta çalışan kodu, görselleri, Türkçe veriye dayalı ölçümleri ve gerekli atıfları koru. Verisi değişen deneylerin yeni sonuçlarını yalnız çalıştırmışsan yaz. Şekil ve cevap anahtarlarını aynı örnekle uyumlu yap. Ana kavramları öğrenmek için ileri kutular zorunlu olmasın. Mevcut iyi soruları koru, yeni soruları mükerrerlik açısından kontrol et. Sonunda değiştirilen dosyalar, çalıştırılan testler, doğrulanmamış sonuçlar ve sonraki İngilizce uyarlama için kısa bir fark listesi ver. İngilizce baskıyı ve ortak kaynakları bu aşamada değiştirme. Depoya gönderim veya yayın yapma.

## 1. En önemli editoryal kararlar

| Öncelik | Bulgudan çıkan karar | Kontrol |
|---|---|---|
| P0 · hedef kitle | Ana sayfa, önsöz ve 1. bölümdeki istatistik varsayımını değiştir. Ek D ve E’de dersin özgün hedef kitlesiyle kitabın hedefini ayır. | İlk örneği anlamak için regresyon, Python veya alan terimi gerekmiyor. |
| P0 · örnek bütünlüğü | 1–4 ile 32–33’te alan örneklerini anlatım, şekil, OJS, kod ve defter boyunca birlikte yenile. 39’daki alışveriş örneğini başlangıca bağla. | Her sürenin, puanın ve tablonun hangi girdiye ait olduğu belli. |
| P0 · okuma yükü | Özellikle 3, 7, 8, 11 ve 12’de kısa bir okuma yolu oluştur. Bugünkü derinlik kutularını ve ayrıntılı deneyleri koruyup ilk okumanın dışına yerleştir. | İlk okuma sonunda bölüm görevi çözülebiliyor. |
| P0 · kaynakların kapsamı | 38’de tarihler, kapsam ve hukuki ifadeler için doğrulama iste. Model ve maliyet sayılarında deney tarihini ve varsayımı görünür tut. | İddia aynı satırdan birincil kaynağına veya deney notuna götürüyor. |
| P1 · bütün bölümler | Numaralı dosyalardaki bölüm sırasını, soru ve görsel tasarımını uygula. Her bölümde bir ana görev ve bir karşı örnek bırak. | Öğrenci kavramı anlatabiliyor ve yeni bir vakada neden başarısız olabileceğini söylüyor. |
| P2 · ikinci geçiş | Erişilebilirlik, cihaz boyutları, terim eşleşmesi, yardımcı defterler ve sonraki İngilizce farklarını denetle. | Türkçe dosyalar tek başına tutarlı ve derlenebilir. |

P0 ve P1 dosya etiketleri çalışmaya nereden başlamayı önerdiğimi gösterir. Hiçbir bölümü kapsam dışına çıkarmaz. Ders planı ve örnekler için bu rehberdeki sıralama bir editoryal tercihtir.

## 2. Giriş sayfaları için doğrudan değişiklikler

### Ana sayfa ve önsöz

- [Ana sayfa, 16. satır](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/index.qmd#L16) ve [önsöz](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/preface.qmd) kitabın kökenini bilgisayar mühendisliği dışındaki öğrencilere verilen ders üzerinden tanımlıyor. Bu kökeni ayrı bir paragrafta koru. [Kitap ayarındaki](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/_quarto.yml) alt başlığı “Token’lardan ajanlara, örneklerle doğal dil işleme” olarak değerlendir.
- [135–152. satırlar](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/index.qmd#L135-L152) için regresyon tablosu önkoşulunu kaldır. Kavramları okumak, kısa kodu değiştirmek ve tüm deneyleri yeniden çalıştırmak için gerekenleri ayrı ayrı yaz. “Aracına de” ifadesini “aracına da” olarak düzelt.
- 01–05 ve 08’in alt kelime kısmında eşlik eden defterleri görünür kıl. Defter bağlantısı ile doğrulanmış Colab rozeti farklı imkânlar. 3. bölüm zaten deftere gidiyor. Ek A, ana sayfa ve bölüm kutularında aynı bilgiyi ver.
- [1. bölümdeki alan seçicinin 588–600. satırlarında](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/01-neden-nlp.qmd#L588-L600) başlangıç alanı kimya ve proses mühendisliği. Varsayılanı “Günlük yaşam ve yazılım” yap. Hem `fieldChoice` hem `useCases` dizisini değiştir. Yönlendirme → 12, sipariş bilgisi çıkarma → 13, yardım sayfasında arama → 19 örneklerini aynı veri biçimiyle ekle. 107 ve 816–847’deki hedef kitle dilini de yenile.

**Önerilen tanıtım**

> Bir arama kutusu yazım hatanızı nasıl anlar? Bir çeviri neden akıcı olduğu hâlde yanlış olabilir? Bir asistan, cevabını hangi belgeye dayandırdığını gösterebilir mi?
>
> Bu kitapta kısa Türkçe metinlerden başlayıp bu soruları birlikte sınayacağız. Önce tahmin yapacak, sonra sonucu bir tablo, çizim veya küçük bir program üzerinde göreceksiniz. Bilgisayar mühendisliği öğrencileri ve yazılım geliştirenler için uygulamalar, başka bir alandan gelenler için adım adım örnekler var. Konuları izlemek için makine öğrenmesi dersi almış olmanız gerekmiyor. Kodları değiştirmek istediğinizde temel Python bilgisi işinizi kolaylaştıracak.

### Künye ve kaynakça

[Künye](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/cite.qmd#L13) sürümü `v2026.09` olarak veriyor. Ana sayfanın derleme tarihi ile atıf yapılacak sürüm aynı anlama gelmeyebilir. Gerçek bir sürüm yayımlanmadan yeni etiket, DOI veya ISBN yazma. Güncelleme notuna Türkçe baskının hangi bölümlerinin değiştiğini ekle. Dersin kökenini, yazar bilgisini, teşekkürleri ve lisansları koru.

[Kaynakça sayfası](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/references.qmd) ortak [BibTeX kaynağından](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/en/references.bib) üretiliyor. Bir makaleye atıf, araç belgesi ve mülakat sorusunun kökeni üç ayrı bilgi. Kaynaklardan esinlenilen bir soru için doğrudan bağlantı ve mümkünse soru numarası ver. Belirli şirkette sorulduğu kanıtlanamayan soruya şirket adı koyma. Yeni soruları “Özgün çalışma sorusu” olarak işaretle. Eski sorunun kaynağını saptayamazsan “kaynağı doğrulanamadı” diye editöre bildir.

## 3. Kitap boyunca aynı örneği büyüt

| Bölümler | Ortak vaka | Sabit kalması gereken |
|---|---|---|
| 1–6 | Paket teslimi ve ürün yorumları | Sipariş kaydı ile müşteri beyanı farklı. Türkçe yorum derlemindeki gerçek sonuçları küçük örneğe aktarma. |
| 7–10 | Kısa cümleden talimat izlemeye | Önce tek satır, sonra matris. Eğitim maliyetini kullanım anındaki maliyetten ayır. |
| 11–18 | Yorum, haber ve dil karşılaştırması | Örneklem kimliği, dil yönü, sınıf dengesi, değerlendirme ölçüsü. |
| 19–22 | Arama, kütüphane saatleri ve istisnalar | Belge kimliği, desteklenen iddia, yanlış veya eksik bilgi. |
| 23–30 | Şube, etkinlik, boş oda ve onay | Okuma, karar ve yazma ayrı olaylar. Takvim kaydı olmadan “ayrıldı” denmez. |
| 31–38 | Aynı kullanıcı işleminin işletilmesi | Süre, kullanım, kullanıcı etkisi, izin ve nihai durum farklı birimler. |
| 39 | İlk mesajı yeniden açan e-ticaret vakası | Sipariş sorgusu ve iade talebi ile para ödeme yetkisi ayrılır. |

### Alan değişiminde kritik noktalar

- **2. bölüm** · P-101 → TR-42, pompa → paket dönüşümü tek başına yeterli olmaz. Yeni üç mesajın sözcük sıklıklarını tekrar say. Basit IDF örneğiyle metindeki yumuşatılmış scikit-learn formülünü ayrı göster. Aynı hücre etiketleri görsel, kod ve defterde aynı sayıyı vermeli.
- **3. bölüm** · Statik SVG’deki 734, 751 ve 803. satırlar, etkileşimli örneğin 837. satırındaki giriş ve 992 civarındaki sayısal hesap birlikte ele alınmalı. Eğitim verisi İngilizce kaldığında tren örneğini öğretici Türkçe örnek olarak ayır. Ölçülmüş komşuluk listesini çevirerek yeniden kullanma.
- **4. bölüm** · 1921–1925’teki uzun bağımlılık için “Paket mağazadan geçen hafta yola çıkmasına rağmen gecikti” kullanılabilir. Boşluktan ayırınca sekiz sözcük ve ilk ile son arasında altı sözcük var. Gerçek çözümleyiciyle sonucu yeniden doğrula.
- **32–33** · Garanti benzerliği ile araç argümanlarının yeniden üretimi ölçülmüş. Yeni nesneyle yeniden deney yapılmadıysa eski sonucu yalnız özgün girdisiyle arka plandaki yöntem notunda sakla. Yeni kurguda sayısal iddia kurma. 33’teki sekiz üretimde beş alıcı, gerçek gönderim sayısı değildir.
- **Yanlış eşleşmeler** · Öğrenme oranındaki tavlama, teknik bir sistem arızası ve hizmet sağlayıcısıyla yapılan sözleşme sırf bu kelimeler geçiyor diye değiştirilmez. Kurumsal deneyimi gerektiren bağlamı hedefle.

## 4. Türkçe anlatım ve derinlik standardı

İlk paragrafta somut bir soru, ikinci adımda yanlış ama makul bir ilk tahmin, üçüncüde çözümün sezgisi gelsin. Teknik adı okur ihtiyacı gördüğünde tanımla. Her formülün yanında sembollerin anlamı, bir küçük hesap ve bir sınır durumu olsun. Birden çok yöntemi ancak cevabı değiştiren bir ayrım varsa yan yana getir.

| Metindeki ifade veya kalıp | Kullanıldığı bağlama uygun öneri |
|---|---|
| “Problem, tek cümlede” | Sorunun kendisini başlık yap. Örneğin “Ortak kelime yoksa benzerliği nasıl buluruz?” |
| “1. raunt” | “Sayıma dayalı yöntemleri karşılaştıralım” |
| “Alt kelimeler ne satın alıyor” | “Alt kelimeler hangi hataları azaltıyor ve ne kadar bellek gerektiriyor?” |
| “Yenilmesi gereken tek sayı” | “Yalnızca çoğunluğu seçersek ne olur?” |
| “Bir trajectory’yi yargılamak” | “Ajanın izlediği adımları değerlendirmek” |
| “Wall-clock süresi” | “Başlangıçtan sonuca kadar geçen süre” |
| “2026 alet çantası” | “Bu uygulama için araç seçimi” ve doğrulama tarihi |

Ölçümle başlaması gereken deney dışında ilk sayfayı sürüm numaralarıyla doldurma. Mevcut “Bölüm durumu” kutularından yöntem ve sınırlılık bilgilerini çıkarmadan ilgili deneyin yanına taşı. Gerekli uyarıları ilk okumada görünür tut. “Sezgi kontrolleri” kısa tahmin, “Mülakat” gerekçeli karar, “Alıştırmalar” somut teslim üretsin. Bir görevi üç yerde aynı biçimde tekrarlama.

## 5. Görsel, kod ve kaynak kabul ölçütleri

1. Şeklin tek bir sorusu ve okurun yapacağı tek ilk hareket olsun. Okurun önce tahminini al, sonra sonucu göster. Dekoratif görsel ekleme. Çizim şematikse belirt, veri grafiğiyse veriyi ve birimi yaz.
2. SVG metni Türkçe karakterleri desteklesin. Dar ekranda taşma, koyu temada düşük kontrast, klavyeyle erişilemeyen kontroller ve renge bağımlı farklar için test yap. Etkileşimli araç açılmadığında da okunabilecek sabit bir başlangıç durumu sun.
3. Ana metinde anlaşılabilir en kısa örneği seç. Her bölümdeki küçük Python parçası editöre bir seçenek sunar. Kodun öğrenme katkısı düşükse laboratuvar çözümüne taşı. Tam model eğitimini kavramı anlamak için zorunlu kılma.
4. Her bölümün başvuru listesinde önce 2–3 seçilmiş kaynağı ve her birinde yapılacak işi göster. Daha kapsamlı mevcut bibliyografyayı koru. Dış bağlantı, sürüm ve varsa lisans bilgisi yayın öncesinde son kez kontrol edilsin.
5. Kitapta bulunan gerçek sonuç, alıntılanmış araştırma bulgusu ve yeni kurgusal örneği etiketle. Örnekler için gerçek müşteri bilgisi veya işyeri içeriği kullanma.

## 6. Uygulama sırası ve İngilizceye hazırlık

Önce açılış, 1–4 ve 39’daki ortak hikâyeyi sabitle. Ardından 5–18’de deney verilerini, 19–30’da kanıt ve karar zincirini, 31–38’de işletim ve kontrol adımlarını düzenle. Son turda Ek A–F, künye ve kaynakçaya dön. Bölüm numaralarını değiştirmek gerekmiyor.

Her düzenlemenin sonunda şu satırı doldur. İngilizce aşamaya geldiğinde yalnız sözcük karşılığını değil, aynı öğrenme hedefinin korunmasını kontrol et.

| Bölüm ve çapa | Yeni öğrenme hedefi | TR örneği | EN için korunacak ilişki | Yeniden ölçülecek sayı | Görsel ve test |
|---|---|---|---|---|---|
| 02 · sec-metin-veri | Belge sıklığını terim sıklığından ayırma | Üç teslimat mesajı | Bir sözcük iki belgede, diğeri bir belgede | Gerçek tokenizer, IDF ve norm | Matris, sabit çıktılar, defter |
| 16 · sec-turkce-nlp | Türkçe harf dönüşümünü sınama | ISPARTA, İZMİR | Türkçe dizeleri koru, açıklamayı çevir | Unicode çıktısını aynı sürümle doğrula | Dört harf testi |

Kaynak deposunda önce `make check`, sonra `quarto render tr` çalıştır. Özellikle kod sonrasında figürleri, kaynakça anahtarlarını, çapaları ve Türkçe ekleri kontrol et. İngilizce klasörüne dokunan ortak dosyalarda bu aşamada yalnız değişiklik önerisi çıkar.

## 7. Kapsam ve doğrulama notu

Türkçe içindekiler, 39 bölümün Quarto kaynakları, altı ek, önsöz, giriş, künye, kaynakça düzeni ve ilgili defterler incelendi. Kaynak yapısı kodla tarandı. Başlıklar, metin örnekleri, deney koşulları, şekil tanımları, mülakatlar ve referanslar bölüm bazında değerlendirildi. Satırlar kaynak dosyasına aittir. Çevrimiçi ana dal değişebileceğinden başlık ve dosya sürümü de verildi.

39 yeni kısa Python örneği yerel olarak çalıştırıldı. Orijinal model eğitimleri, donanım karşılaştırmaları ve defterlerin tamamı yeniden çalıştırılmadı. Görseller için kaynak ve etkileşim tanımlarına dayalı tasarım notları verildi. Tarayıcıda bütün kontrollerin görünümü ve davranışı sınanmadı. Seçilmiş kaynak bağlantılarının hedefleri kontrol edildi. Bu, kitapta geçen tüm araçların kurulumu, her videonun izlenmesi veya bütün bilimsel ve hukuki iddiaların bağımsız doğrulaması anlamına gelmez. Yayındaki kitaba değişiklik yapılmadı.


## Bölüm dosyaları

### Temeller

| Bölüm | Önerilen odak |
|---|---|
| [01 · NLP: Neden ve Neden Şimdi](01-neden-nlp.md) | Bir müşteri mesajından neler öğrenebiliriz? |
| [02 · Veri Olarak Metin: Token'lar, Normalleştirme, Zipf](02-metin-veri.md) | Üç mesajı sayılarla nasıl karşılaştırırız? |
| [03 · Embedding'ler (Kelime Temsilleri): Koordinat Olarak Kelimeler](03-gommeler.md) | Ortak kelime yoksa benzerliği nasıl buluruz? |
| [04 · Metin Temsillerini Karşılaştırmak: Sayımlar ve Embedding'ler](04-karsilastirma.md) | Etiket sayısı değişince kazanan da değişiyor mu? |
| [05 · Veri, Etiketleme ve Referans Etiketler](05-veri-etiketleme.md) | Modeli puanlayan etiket ne kadar güvenilir? |

### Sinir ağı tabanlı dil modelleri

| Bölüm | Önerilen odak |
|---|---|
| [06 · Dil Modelleri: Saymaktan Sinir Ağlarına](06-dil-modelleri.md) | Hiç görmediğimiz bir kelime çifti neden bütün cümlenin puanını değiştirir? |
| [07 · Transformer'lar ve Attention](07-transformerlar.md) | Üç kelime birbirinden ne öğreniyor? |
| [08 · Ön Eğitim ve Model Manzarası](08-on-egitim.md) | Aynı metin iki modelde neden farklı yer kaplar? |
| [09 · Eğitim Sonrası: Uyarlama ve Hizalama](09-egitim-sonrasi.md) | Sorunu eğitim yapmadan çözebilir miyiz? |
| [10 · Akıl Yürüten Modeller ve Test Anında Hesaplama](10-akil-yuruten-modeller.md) | Hangi soruya biraz daha süre vermeli? |

### Temel NLP görevleri

| Bölüm | Önerilen odak |
|---|---|
| [11 · Benzerlik, Kümeleme ve Konu Keşfi](11-kumeleme-konu.md) | Kümeler incelemeyi hızlandırıyor mu? |
| [12 · Metin Sınıflandırma](12-siniflandirma.md) | Sadece çoğunluğu seçen bir sistem ne kadar başarılı görünür? |
| [13 · Dizi Etiketleme ve Bilgi Çıkarma](13-dizi-etiketleme.md) | Bir sözcük parçalandığında etiketi nereye gider? |
| [14 · Özetleme](14-ozetleme.md) | Özet kaynağın anlamını koruyor mu? |
| [15 · Makine Çevirisi](15-makine-cevirisi.md) | Türkçe ekler çeviri puanını nasıl etkiliyor? |
| [16 · Türkçe ve Morfolojik Olarak Zengin Diller](16-turkce-nlp.md) | İstanbul ve Isparta aramada neden kayboluyor? |

### LLM’lerle çalışmak

| Bölüm | Önerilen odak |
|---|---|
| [17 · Prompting ve Bağlam İçi Öğrenme](17-promptlama.md) | Puanı model mi, istemin yazılışı mı değiştirdi? |
| [18 · Kod Çözme ve Yapılandırılmış Çıktı](18-cozumleme.md) | Modelin yazabileceklerini nasıl sınırlarız? |
| [19 · Erişim: Üretimden Önce Arama](19-erisim.md) | Kodla aramak ve anlamla aramak ne zaman ayrışır? |
| [20 · Erişimle Zenginleştirilmiş Üretim (RAG)](20-erisimle-uretim.md) | Yanlış cevabın nedeni arama mı, üretim mi? |
| [21 · Çok Modlu Modeller](21-cok-modlu.md) | Bir belge sayfası modele nasıl girer? |
| [22 · LLM Sistemlerini Değerlendirmek](22-llm-degerlendirme.md) | Kaç örnek karar vermeye yeter? |

### Ajan sistemleri

| Bölüm | Önerilen odak |
|---|---|
| [23 · Ajan Anatomisi: Döngü, Durum ve Denetim](23-ajan-anatomisi.md) | Ajan bir sonraki adım için neyi saklamalı? |
| [24 · API Tasarımı Olarak Araç Tasarımı](24-arac-tasarimi.md) | Bir aracın açıklaması seçimi nasıl değiştirir? |
| [25 · Bağlam Mühendisliği](25-baglam-muhendisligi.md) | Pencereye sığan her şeyi göndermeli miyiz? |
| [26 · Bellek Mimarileri](26-bellek.md) | Hangi bilgi yarın da hatırlanmalı? |
| [27 · MCP ve Ajan Birlikte Çalışabilirliği](27-mcp-birlikte-calisabilirlik.md) | İstemci ve sunucu hangi bilgileri paylaşır? |
| [28 · Çok Ajanlı Örüntüler](28-cok-ajanli.md) | İş bölümü ne zaman ek maliyet getirir? |
| [29 · Ajan Tabanlı RAG](29-ajan-rag.md) | Bir arama hangi sorularda yetmez? |
| [30 · Ajanları Değerlendirmek](30-ajan-degerlendirme.md) | İzlenen adımlar nasıl puanlanır? |

### Üretimde ajanlar

| Bölüm | Önerilen odak |
|---|---|
| [31 · Servis ve Çıkarım Altyapısı](31-servis.md) | İlk kelime ve devamı ne kadar sürüyor? |
| [32 · Geçit Katmanı: Yönlendirme, Maliyet ve Yönetişim](32-gecit.md) | Benzer iki soruya aynı yanıt verilir mi? |
| [33 · Dağıtım Topolojileri ve Güvenilirlik](33-dagitim-guvenilirlik.md) | Bir işlem iki kez yürütülürse ne olur? |
| [34 · Ajanlar için Gözlemlenebilirlik](34-gozlemlenebilirlik.md) | Bir kullanıcı şikâyetini hangi işleme kadar izleyebiliriz? |
| [35 · Üretimde Değerlendirme](35-uretim-degerlendirme.md) | Yeni sürüm gerçekten kötüleşti mi? |
| [36 · Araç Kullanan Ajanlar için Güvenlik](36-ajan-guvenligi.md) | Bir dedektörün kaçırdığı durumda sistemi ne korur? |
| [37 · Korkuluklar ve İnsan Gözetimi](37-korkuluklar-gozetim.md) | İnsan hangi kararı neye bakarak onaylar? |
| [38 · Yönetişim, Uyum ve FinOps](38-yonetisim-finops.md) | Çözülen bir müşteri talebi ne kadara mal olur? |

### Bitirme projesi

| Bölüm | Önerilen odak |
|---|---|
| [39 · Vaka Çalışması: Kurumsal Bir Ajan Platformu Kurmak](39-vaka-calismasi.md) | İlk müşteri talebini baştan sona izleyelim |

### Ekler

- [Ek A · Ortam Kurulumu](Ek-A-kurulum.md)
- [Ek B · Matematik Hatırlatıcısı](Ek-B-matematik.md)
- [Ek C · Sözlük · Glossary (TR ↔ EN)](Ek-C-sozluk.md)
- [Ek D · Bitirme Projesi Görev Tanımı ve Değerlendirme Ölçütleri](Ek-D-bitirme-projesi.md)
- [Ek E · Ders Planı ve Hafta Haritası](Ek-E-ders-plani.md)
- [Ek F · Türkçe NLP Veri Kümeleri ve Araçları](Ek-F-turkce-kaynaklar.md)
