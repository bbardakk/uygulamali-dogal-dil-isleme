# 03 · Embedding'ler (Kelime Temsilleri): Koordinat Olarak Kelimeler

**Türkçe revizyon talimatı · P0**  
[Yayımlanmış sayfa](https://bbardakk.github.io/uygulamali-dogal-dil-isleme/tr/chapters/03-gommeler.html) · [Quarto kaynağı](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/03-gommeler.qmd#L1) · İncelenen dosya sürümü `7bbce873e4`

Yalnız `tr/chapters/03-gommeler.qmd` üzerinde Türkçe revizyon yap. Önce güncel kaynağı aç. Satırlar kaydıysa başlık ve çapa üzerinden eşleştir. İngilizce metni değiştirme. Kaynağa erişemiyorsan bu notlardan ölçüm veya özgün pasaj uydurma. Düzenlenmiş Quarto metnini ve kısa değişiklik dökümünü teslim et.

## 1. Okur neyi yapabilmeli?

Yakın bağlamların nasıl yakın temsillere dönüşebildiğini anlatır. Ana okur bilgisayar mühendisliği öğrencisi veya uygulayıcı. Konuya başka bir alandan gelen okur da ilk örneği istatistik dersi almadan izleyebilmeli.

**Mevcut metne ilişkin karar** · Açılışta pump, pumps ve impeller ile başlayan örnek İngilizce eğitim derlemi ve çıktı tablosuna yayılıyor. Sezgiyi tren, otobüs ve kahve ile kur. Biçim ilişkisi için tren–trenler, işlev için tren–peron, ilgisiz çift için tren–kahve kullan. Küçük eğitim derlemini de dönüştürürsen önce eş-oluşum çiftlerini, sonra en yakın komşuları yeniden üret. Gerçek İngilizce kıyas verisini çevirmeden bırak. İlk derinleşme kutusu tanımdan sonra gelsin.

**Örnek değişikliğinin izleri** · [L28](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/03-gommeler.qmd#L28), [L29](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/03-gommeler.qmd#L29), [L33](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/03-gommeler.qmd#L33), [L34](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/03-gommeler.qmd#L34), [L1586](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/03-gommeler.qmd#L1586), [L1590](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/03-gommeler.qmd#L1590), [L2835](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/03-gommeler.qmd#L2835), [L3107](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/03-gommeler.qmd#L3107), [L3864](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/03-gommeler.qmd#L3864). Bunlar başlangıç noktaları. İlgili OJS, tablo, resim alt yazısı, kod ve çözümde eski örneğin kalan parçalarını ayrıca ara.

**Şekil ile metni eşleştir** · 734, 751 ve 803’teki SVG sözcükleri, 837’deki örnek cümle ve 992 civarındaki sayısal hesabı ayrı ayrı denetle. İngilizce çekim örneği gerekiyorsa train–trains kullan. Birden çok anlama gelebilen “train” için bağlamı demiryolu ile sınırla. Gerçek eğitim çıktısını sözcük değiştirerek taklit etme.

### Önerilen açılış

> “Tren perona yanaştı.” Şimdi treni silin. Yerine “vapur” mu, “lokomotif” mi koyardınız? Kelimeyi tanımlamadan komşularından bir şey öğrendiniz.

**Başlık düzeltmesi** · [L24](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/03-gommeler.qmd#L24) “Problem, tek cümlede” → **Ortak kelime yoksa benzerliği nasıl buluruz?**

## 2. Ana metni bu sırayla kur

Satırlar mevcut kaynak dosyasını gösterir. Tabloyu yukarıdan aşağıya izle. Önce örneğe karar verdir, sonra kavramı adlandır. Her adımda yalnız bir yeni karar ekle.

| Sıra | Satırlar | Mevcut alt başlık | Yapılacak düzenleme |
|---:|---|---|---|
| 1 | [24–109](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/03-gommeler.qmd#L24-L109) | Problem, tek cümlede | Tek-sıcak gösterimin iki yakın sözcüğü neden ayıramadığını göster |
| 2 | [110–139](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/03-gommeler.qmd#L110-L139) | Dağılımsal hipotez | Boşluğu tahmin ettir |
| 3 | [140–643](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/03-gommeler.qmd#L140-L643) | Önce sayalım: eş-oluşum, PPMI, SVD | İki bağlam sütununu say |
| 4 | [644–1860](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/03-gommeler.qmd#L644-L1860) | Saymaktan tahmin etmeye: word2vec | Komşu tahminine geç ve tek yanlış örnek seç |
| 5 | [2233–2589](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/03-gommeler.qmd#L2233-L2589) | fastText: parçalardan yapılmış kelimeler | Görülmemiş bir ekli biçimi dene |
| 6 | [2590–2870](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/03-gommeler.qmd#L2590-L2870) | Belgeler vektör olarak | Cümle ortalamasına geç |
| 7 | [3590–3632](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/03-gommeler.qmd#L3590-L3632) | Statik embedding'lerin yapamadıkları | “yüz”ün iki anlamıyla sınırı göster |

### Ayrıntıları yerleştir

| Satırlar | Mevcut alt başlık | Koru, kısalt veya taşı |
|---|---|---|
| [644–1860](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/03-gommeler.qmd#L644-L1860) | Saymaktan tahmin etmeye: word2vec | Gradyan, np.add.at ve kaydırılmış PMI ispatını tek laboratuvara taşı |
| [1861–2028](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/03-gommeler.qmd#L1861-L2028) | GloVe: sayma, ama kayıp fonksiyonuyla | GloVe’u karşılaştırma satırına indir |
| [2029–2232](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/03-gommeler.qmd#L2029-L2232) | Kelime analojileri ve değerlendirme koşulları | Analojiyi başarı ölçüsü saymanın sınırını koru |
| [2871–3296](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/03-gommeler.qmd#L2871-L3296) | Geometrinin sorunları var | İzotropi türetmesini katla |
| [3297–3380](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/03-gommeler.qmd#L3297-L3380) | Toplumsal yanlılık verinin içinde, geometri onu kayda geçiriyor | Yanlılık örneğini ana metinde tut |
| [3381–3502](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/03-gommeler.qmd#L3381-L3502) | Bir embedding'in iyi olup olmadığını nereden bilirsiniz? | Komşuluk ile görev sonucunu ayır |
| [3503–3532](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/03-gommeler.qmd#L3503-L3532) | Aralarında seçim yapmak | Seçim tablosunu sadeleştir |
| [3533–3589](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/03-gommeler.qmd#L3533-L3589) | Üretim sistemlerindeki uygulamalar | Bir doğrulanabilir kullanım bırak |

## 3. Görseli bir soruyu yanıtlayacak biçimde tasarla

Eş-oluşum tablosunda sütunlar “yolcu / fincan”, satırlar tren, otobüs, kahve olsun. Hücreden noktaya geçerken koordinatları sabit tut. Bunlar elle atanmış sayımlar. İzdüşüm veya öğrenilmiş vektör izlenimi verme. Okur uzunlukları farklı ama yönü aynı oku bulsun.

**Mevcut şekillerle ilişki** · [L718](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/03-gommeler.qmd#L718) Tek bir cümle üzerinde iki word2vec mimarisi · [L1137](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/03-gommeler.qmd#L1137) Negatif örnekleme neden var: 400.000 iç çarpım mı, altı mı · [L1717](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/03-gommeler.qmd#L1717) İki güzergâh, tek varış noktası · [L2324](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/03-gommeler.qmd#L2324) fastText: bir kelime, parçalarının toplamıdır · [L2665](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/03-gommeler.qmd#L2665) doc2vec: belgeye kendi vektörünü verin, sonra word2vec'i yeniden kullanın. Aynı soruyu yanıtlayan şekli yerinde iyileştir. Yeni şekil gerekiyorsa mevcut figür numaralarını ve bağlantılarını koru.

**Etkileşim denetimi** · [`sgSentence`](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/03-gommeler.qmd#L835), [`sgWindow`](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/03-gommeler.qmd#L844), [`sgCentre`](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/03-gommeler.qmd#L854), [`nsDot`](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/03-gommeler.qmd#L1249), [`anaPick`](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/03-gommeler.qmd#L2128), [`anaHide`](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/03-gommeler.qmd#L2134), [`ftWord`](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/03-gommeler.qmd#L2424), [`ftN`](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/03-gommeler.qmd#L2432), [`ftOther`](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/03-gommeler.qmd#L2448), [`anisoShow`](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/03-gommeler.qmd#L3014). Her girişte varsayılanı ve bir uç durumu dene. Metinde ilk tıklamadan önce bir tahmin, sonrasında gözlenen farkın açıklaması bulunsun.

Ölçü ve etiketler okunur kalsın. Şemayı SVG, veri grafiğini hesaplanan değerlerle üret. Rengi tek ayırt edici işaret yapma. Dar ekranda ve koyu temada sınayıp görselin sonucunu Türkçe alternatif metinle aktar.

## 4. Kısa uygulama · Yönü ve büyüklüğü ayırın

Mevcut Python blokları → [162–184](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/03-gommeler.qmd#L162-L184), [198–206](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/03-gommeler.qmd#L198-L206), [345–353](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/03-gommeler.qmd#L345-L353), [465–469](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/03-gommeler.qmd#L465-L469), [1481–1559](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/03-gommeler.qmd#L1481-L1559), [1959–1968](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/03-gommeler.qmd#L1959-L1968), [1979–1983](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/03-gommeler.qmd#L1979-L1983), [2036–2038](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/03-gommeler.qmd#L2036-L2038), [2058–2067](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/03-gommeler.qmd#L2058-L2067), [2599–2611](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/03-gommeler.qmd#L2599-L2611), [2833–2838](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/03-gommeler.qmd#L2833-L2838), [2952–2958](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/03-gommeler.qmd#L2952-L2958), [3133–3150](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/03-gommeler.qmd#L3133-L3150), [3179–3240](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/03-gommeler.qmd#L3179-L3240), [3301–3309](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/03-gommeler.qmd#L3301-L3309), [3406–3416](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/03-gommeler.qmd#L3406-L3416). Girdi hazırlığını bir kez göster. Aynı işlemi tekrarlayan blokları ana metinden uygulamaya taşı.

**Eşlik eden uygulama** · [Türkçe Jupyter defteri](https://github.com/bbardakk/uygulamali-dogal-dil-isleme-notebooks/blob/main/tr/chapters/03-gommeler/03-gommeler.ipynb) · 97 hücre. Sanayi terimi içeren hücreleri dosyanın başından, Markdown dahil 1’den sayarak kontrol et → 19, 20, 21, 23, 33, 34, 43, 74, 80, 82, 83. Metin, girdi, kayıtlı çıktı ve açıklama beraber güncellensin. Ayrı depoda yapılacak değişiklikleri teslim notuna yaz.

Aşağıdaki bağımsız Python örneği temsili verilerle çalıştırıldı. Kitaptaki deneylerin yerine geçmez. Okurdan çıktıyı görmeden önce tahmin iste.

```python
from math import hypot

a = (2, 0)
for b in [(4, 0), (0, 3), (2, 1)]:
    print(
        round(sum(x * y for x, y in zip(a, b)) / (hypot(*a) * hypot(*b)), 3)
    )
```

Beklenen çıktı

```text
1.0
0.0
0.894
```

Boş bağlam satırının normu sıfırsa kosinüs tanımsızdır. Sıfıra bölmeden önce bu satırı işaretle. Hücreler ham sayım, word2vec çıktısı değil.

## 5. Mülakat ve saha kararı

Mevcut [mülakat kısmını](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/03-gommeler.qmd#L3744) koru. İlk sorudaki regresyon ön bilgisini kaldır. Adaydan önce giriş örneğiyle konuşmasını, ardından teknik tanıma geçmesini iste. [L3766](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/03-gommeler.qmd#L3766) ve [L3888](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/03-gommeler.qmd#L3888) bu iki düzenlemenin başlangıç noktalarıdır. Benzer soru varsa yeni sürümüyle birleştir. Şirket atfı ekleme. Aşağıdaki iki soru bu revizyon için özgün olarak hazırlandı. Cevapları kitapta açılır kutuda ver.

**1. “İyi” ile “kötü” neden komşu çıkabilir?**

İyi yanıtta aranacaklar → Aynı kelimelerle kullanılabilirler. Yakınlık duygu yönünü garanti etmez. Zıt etiketli örnekler üzerinde sınarım.

**2. Yeni bir çekimli biçime vektör üretebilmek yeterli mi?**

İyi yanıtta aranacaklar → Karakter parçaları kapsama sağlar. Benzer yazılan ilgisiz sözcükleri ve görev başarısını ayrıca ölçerim.

### Bölüm sonu uygulaması

[Sezgi kontrollerinde](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/03-gommeler.qmd#L3633) okura önce kararını yazdır. [Alıştırmalarda](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/03-gommeler.qmd#L3984) aşağıdaki görevi ekle veya aynı hedefli bir alıştırmayla birleştir.

**Görev** · Tren ile otobüse aynı bağlamları ver. Sonra ikisine ayrı birer durak türü ekle.

**Başarı ölçütü** · İlkinde sayım yönü aynı olabilir. Ayrıştırıcı bağlamların etkisi yeniden ölçülür. Yakınlık tek başına eş anlamlılık kanıtı sayılmaz.

**Bağlantı** · 4’te bu yakınlığın sınıflandırmada işe yarayıp yaramadığını ölç.

## 6. Okuru doğru kaynağa götür

[Daha derine](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/03-gommeler.qmd#L3900) kısmının başında bu kısa rotayı ver. Her bağlantıyı ilgili kavramın ilk uygulamasından da erişilebilir kıl. Uzun kaynak listesini ikinci katmanda koru.

- [Word Embeddings](https://lena-voita.github.io/nlp_course/word_embeddings.html) · Lena Voita’nın görsel anlatımında komşu tahmini görevini takip et.
- [Word2Vec Model — gensim](https://radimrehurek.com/gensim/auto_examples/tutorials/run_word2vec.html) · Gensim örneğinde pencereyi değiştirip komşuları karşılaştır.
- [Makale · Enriching Word Vectors with Subword Information](https://arxiv.org/abs/1607.04606) · fastText makalesinde alt kelimelerin temsilini bul.

Metin içindeki dayanaklardan `@firth1957synopsis`, `@harris1954distributional`, `@levy2014neural` için kanıtladıkları iddiayı koru. Yeni atıf gerekiyorsa önce ortak `en/references.bib` içinde mevcut anahtarı ara. İngilizce sürüme dokunmadan gerekli eklemeleri teslim notunda öner.

## 7. Teslim kontrolü

- [ ] İlk okumada gerekli kavramları birer Türkçe cümleyle tanımladın. Formül varsa birimi, bir sayısal adımı ve koşulu yazdın. İleri ayrıntıyı açmadan görev çözülebiliyor.
- [ ] `#sec-gommeler` ve kullanılan alt çapalar korunuyor. “Bölüm durumu” kutusundaki ölçüm kapsamı ve sürüm bilgisi yöntem notuna, dil bağlantısı sayfa sonuna taşındı.
- [ ] Yeni örnek, gerçek deney ve varsayım ayrı etiketlendi. Değişen girdiyle üretilen bütün sayılar yeniden hesaplandı veya açıkça bekleyen iş olarak ayrıldı.
- [ ] Kaynak depoda `make check` ve `quarto render tr` sonuçlarını, mobil görünümü ve değişen etkileşimleri raporla. Yapmadığın kontrolü geçti diye işaretleme. Ortak sözlük ve İngilizce eşleme ihtiyaçlarını ayrı listele.
