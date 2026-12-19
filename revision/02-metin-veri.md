# 02 · Veri Olarak Metin: Token'lar, Normalleştirme, Zipf

**Türkçe revizyon talimatı · P0**  
[Yayımlanmış sayfa](https://bbardakk.github.io/uygulamali-dogal-dil-isleme/tr/chapters/02-metin-veri.html) · [Quarto kaynağı](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/02-metin-veri.qmd#L1) · İncelenen dosya sürümü `7b24c6e613`

Yalnız `tr/chapters/02-metin-veri.qmd` üzerinde Türkçe revizyon yap. Önce güncel kaynağı aç. Satırlar kaydıysa başlık ve çapa üzerinden eşleştir. İngilizce metni değiştirme. Kaynağa erişemiyorsan bu notlardan ölçüm veya özgün pasaj uydurma. Düzenlenmiş Quarto metnini ve kısa değişiklik dökümünü teslim et.

## 1. Okur neyi yapabilmeli?

Kelime sayısından belge vektörü kurar ve ağırlığın neyi değiştirdiğini gösterir. Ana okur bilgisayar mühendisliği öğrencisi veya uygulayıcı. Konuya başka bir alandan gelen okur da ilk örneği istatistik dersi almadan izleyebilmeli.

**Mevcut metne ilişkin karar** · P-101, P-102, vana ve pompa, birden fazla hesapta aynı kelime ailesini taşıyor. Mesajları “paket yine gecikti”, “paket bugün geldi”, “otobüs yine gecikti” yap. Kimlik korumayı ayrı TR-42 örneğinde sına. Bu değişiklikten sonra her sözlük sütununu, IDF değerini, grafiği, OJS girdisini ve çözümü tekrar üret. 20 Newsgroups ölçümlerini ayrı tut.

**Örnek değişikliğinin izleri** · [L112](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/02-metin-veri.qmd#L112), [L117](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/02-metin-veri.qmd#L117), [L118](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/02-metin-veri.qmd#L118), [L121](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/02-metin-veri.qmd#L121), [L1017](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/02-metin-veri.qmd#L1017), [L1031](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/02-metin-veri.qmd#L1031), [L2157](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/02-metin-veri.qmd#L2157), [L2160](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/02-metin-veri.qmd#L2160), [L2605](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/02-metin-veri.qmd#L2605). Bunlar başlangıç noktaları. İlgili OJS, tablo, resim alt yazısı, kod ve çözümde eski örneğin kalan parçalarını ayrıca ara.

**Aritmetik kontrolü** · 991–1010’da açıklanan yumuşatılmış IDF ile aşağıdaki yalın IDF farklıdır. Yeni üç belgede “paket” için yalın değer ln(3/2) ≈ 0,405, yumuşatılmış değer 1 + ln(4/3) ≈ 1,288. Bu değerler satır normalleştirmesinden öncedir. İki sütunu aynı adla verme. Bölümdeki daha geniş örneklerin gerektirdiği satır sayısını koru.

### Önerilen açılış

> “TR-42 kodlu paketim gelmedi.” Kısa çizgiyi silerseniz aranan kodu, son heceyi atarsanız belki de şikâyeti kaybedersiniz. Bir arama sistemi hangi parçaları saklamalı?

**Başlık düzeltmesi** · [L693](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/02-metin-veri.qmd#L693) “Bir metin nasıl vektöre dönüşür” → **Üç mesajı sayılarla nasıl karşılaştırırız?**

## 2. Ana metni bu sırayla kur

Satırlar mevcut kaynak dosyasını gösterir. Tabloyu yukarıdan aşağıya izle. Önce örneğe karar verdir, sonra kavramı adlandır. Her adımda yalnız bir yeni karar ekle.

| Sıra | Satırlar | Mevcut alt başlık | Yapılacak düzenleme |
|---:|---|---|---|
| 1 | [24–71](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/02-metin-veri.qmd#L24-L71) | Problem, tek cümlede | Üç kısa mesajı yan yana ver |
| 2 | [72–340](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/02-metin-veri.qmd#L72-L340) | Karakterlerden token'lara | Boşluktan bölmeyi kod ve İstanbul üzerinde denetle |
| 3 | [693–1627](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/02-metin-veri.qmd#L693-L1627) | Bir metin nasıl vektöre dönüşür | Bir satırı sayımdan ağırlığa ve kosinüse kadar taşı |
| 4 | [341–692](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/02-metin-veri.qmd#L341-L692) | Zipf ve Heaps: kelimelerin uzun kuyruğu | Nadir kelimelerin neden bitmediğini bu deneyden sonra sor |
| 5 | [1628–1719](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/02-metin-veri.qmd#L1628-L1719) | Kelime torbasının yapamadıkları | “Ali Ayşe’yi aradı” yerine aynı kelimeleri koruyan kalite ve fiyat çiftini kullan |
| 6 | [1720–2054](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/02-metin-veri.qmd#L1720-L2054) | Bütün bunların hâlâ bir önemi var mı? | Arama kararını bağla |

### Ayrıntıları yerleştir

| Satırlar | Mevcut alt başlık | Koru, kısalt veya taşı |
|---|---|---|
| [341–692](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/02-metin-veri.qmd#L341-L692) | Zipf ve Heaps: kelimelerin uzun kuyruğu | Heaps parametre kestirimi ve uzun Zipf tartışmasını ikinci okumaya al |
| [1720–2054](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/02-metin-veri.qmd#L1720-L2054) | Bütün bunların hâlâ bir önemi var mı? | BM25 ayrıntısını 19’a, shingle ile kopya bulmayı 11’e bağla |

## 3. Görseli bir soruyu yanıtlayacak biçimde tasarla

Altı adım figürünü üç satırlı sabit matrisle birleştir. “paket” ve “bugün” sütunları sırayla vurgulansın. Ham sayım ve log(N/df) düğmesi olsun. Normalleştirmeden önce seyrek sözcüğün neden ağırlaştığını okura tahmin ettir.

**Mevcut şekillerle ilişki** · [L711](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/02-metin-veri.qmd#L711) Karakter dizisinden vektöre: bu bölümün altı adımı · [L1488](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/02-metin-veri.qmd#L1488) Neden kosinüs, neden Öklid uzaklığı değil. Aynı soruyu yanıtlayan şekli yerinde iyileştir. Yeni şekil gerekiyorsa mevcut figür numaralarını ve bağlantılarını koru.

**Etkileşim denetimi** · [`zipfScale`](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/02-metin-veri.qmd#L472), [`dfShare`](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/02-metin-veri.qmd#L1125), [`matrixMode`](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/02-metin-veri.qmd#L1302). Her girişte varsayılanı ve bir uç durumu dene. Metinde ilk tıklamadan önce bir tahmin, sonrasında gözlenen farkın açıklaması bulunsun.

Ölçü ve etiketler okunur kalsın. Şemayı SVG, veri grafiğini hesaplanan değerlerle üret. Rengi tek ayırt edici işaret yapma. Dar ekranda ve koyu temada sınayıp görselin sonucunu Türkçe alternatif metinle aktar.

## 4. Kısa uygulama · Belge sıklığını hesaplayın

Mevcut Python blokları → [111–114](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/02-metin-veri.qmd#L111-L114), [210–214](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/02-metin-veri.qmd#L210-L214), [370–380](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/02-metin-veri.qmd#L370-L380), [583–598](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/02-metin-veri.qmd#L583-L598), [700–707](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/02-metin-veri.qmd#L700-L707), [792–798](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/02-metin-veri.qmd#L792-L798), [1079–1085](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/02-metin-veri.qmd#L1079-L1085), [1208–1219](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/02-metin-veri.qmd#L1208-L1219), [1452–1458](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/02-metin-veri.qmd#L1452-L1458), [1637–1640](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/02-metin-veri.qmd#L1637-L1640), [1727–1754](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/02-metin-veri.qmd#L1727-L1754), [2148–2153](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/02-metin-veri.qmd#L2148-L2153). Girdi hazırlığını bir kez göster. Aynı işlemi tekrarlayan blokları ana metinden uygulamaya taşı.

**Eşlik eden uygulama** · [Türkçe Jupyter defteri](https://github.com/bbardakk/uygulamali-dogal-dil-isleme-notebooks/blob/main/tr/chapters/02-metin-veri/02-metin-veri.ipynb) · 88 hücre. Sanayi terimi içeren hücreleri dosyanın başından, Markdown dahil 1’den sayarak kontrol et → 7, 35, 37, 38, 40, 45, 53, 58, 60, 74, 75, 76, 79, 80, 81, 82, 83, 87. Metin, girdi, kayıtlı çıktı ve açıklama beraber güncellensin. Ayrı depoda yapılacak değişiklikleri teslim notuna yaz.

Aşağıdaki bağımsız Python örneği temsili verilerle çalıştırıldı. Kitaptaki deneylerin yerine geçmez. Okurdan çıktıyı görmeden önce tahmin iste.

```python
from math import log

d = ["paket yine gecikti", "paket bugün geldi", "otobüs yine gecikti"]
for w in ["paket", "bugün"]:
    df = sum(w in s.split() for s in d)
    print(w, df, round(log(len(d) / df), 3))
```

Beklenen çıktı

```text
paket 2 0.405
bugün 1 1.099
```

İlk mesaja bir “paket” daha ekle. Belge sıklığı değişmez, terim sıklığı artar. Kütüphanenin yumuşatma ve norm ayarlarını bu hesapla karıştırma.

## 5. Mülakat ve saha kararı

Mevcut [mülakat kısmını](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/02-metin-veri.qmd#L2192) koru. İlk soruyu gündelik örnekle cevaplat. Son soruda adayın kararını değiştirecek bir karşı örnek iste. [L2223](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/02-metin-veri.qmd#L2223) ve [L2461](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/02-metin-veri.qmd#L2461) bu iki düzenlemenin başlangıç noktalarıdır. Benzer soru varsa yeni sürümüyle birleştir. Şirket atfı ekleme. Aşağıdaki iki soru bu revizyon için özgün olarak hazırlandı. Cevapları kitapta açılır kutuda ver.

**1. Arama kodları niçin parçalanıyor?**

İyi yanıtta aranacaklar → Çözümleyicinin ürettiği token’ları indeks ve sorgu tarafında yan yana sınarım. Ham kod için ayrıca tam eşleşme alanı tutarım.

**2. Herkeste geçen sözcüğün ağırlığı sıfır mı?**

İyi yanıtta aranacaklar → Seçilen formüle bağlı. Buradaki sade IDF sıfır verir. Sabit ekleyen sürümde değeri tekrar hesaplarım.

### Bölüm sonu uygulaması

[Sezgi kontrollerinde](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/02-metin-veri.qmd#L2055) okura önce kararını yazdır. [Alıştırmalarda](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/02-metin-veri.qmd#L2548) aşağıdaki görevi ekle veya aynı hedefli bir alıştırmayla birleştir.

**Görev** · Bütün mesajlara “merhaba” ekle. Ham sayım ve sade IDF nasıl değişir?

**Başarı ölçütü** · Yeni sütun her satırda 1, sade IDF sıfır. Yumuşatılmış bir kütüphanede aynı sonuç şart değil.

**Bağlantı** · 3’e aynı anlama gelen ama hiç ortak kelimesi olmayan bir çift bırak.

## 6. Okuru doğru kaynağa götür

[Daha derine](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/02-metin-veri.qmd#L2474) kısmının başında bu kısa rotayı ver. Her bağlantıyı ilgili kavramın ilk uygulamasından da erişilebilir kıl. Uzun kaynak listesini ikinci katmanda koru.

- [3 Analyzing word and document frequency: tf-idf | Text Mining with R](https://www.tidytextmining.com/tfidf.html) · Tidy Text Mining’de belge sıklığı tanımını üç satıra uygula.
- [scikit-learn · feature extraction](https://scikit-learn.org/stable/modules/feature_extraction.html#text-feature-extraction) · scikit-learn metin özniteliklerinde varsayılan IDF ile el hesabındaki farkı bul.

Metin içindeki dayanaklardan `@porter1980algorithm`, `@akin2019zemberek`, `@lu2010zipf` için kanıtladıkları iddiayı koru. Yeni atıf gerekiyorsa önce ortak `en/references.bib` içinde mevcut anahtarı ara. İngilizce sürüme dokunmadan gerekli eklemeleri teslim notunda öner.

## 7. Teslim kontrolü

- [ ] İlk okumada gerekli kavramları birer Türkçe cümleyle tanımladın. Formül varsa birimi, bir sayısal adımı ve koşulu yazdın. İleri ayrıntıyı açmadan görev çözülebiliyor.
- [ ] `#sec-metin-veri` ve kullanılan alt çapalar korunuyor. “Bölüm durumu” kutusundaki ölçüm kapsamı ve sürüm bilgisi yöntem notuna, dil bağlantısı sayfa sonuna taşındı.
- [ ] Yeni örnek, gerçek deney ve varsayım ayrı etiketlendi. Değişen girdiyle üretilen bütün sayılar yeniden hesaplandı veya açıkça bekleyen iş olarak ayrıldı.
- [ ] Kaynak depoda `make check` ve `quarto render tr` sonuçlarını, mobil görünümü ve değişen etkileşimleri raporla. Yapmadığın kontrolü geçti diye işaretleme. Ortak sözlük ve İngilizce eşleme ihtiyaçlarını ayrı listele.
