# 16 · Türkçe ve Morfolojik Olarak Zengin Diller

**Türkçe revizyon talimatı · P1**  
[Yayımlanmış sayfa](https://bbardakk.github.io/uygulamali-dogal-dil-isleme/tr/chapters/16-turkce-nlp.html) · [Quarto kaynağı](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/16-turkce-nlp.qmd#L1) · İncelenen dosya sürümü `23b9736877`

Yalnız `tr/chapters/16-turkce-nlp.qmd` üzerinde Türkçe revizyon yap. Önce güncel kaynağı aç. Satırlar kaydıysa başlık ve çapa üzerinden eşleştir. İngilizce metni değiştirme. Kaynağa erişemiyorsan bu notlardan ölçüm veya özgün pasaj uydurma. Düzenlenmiş Quarto metnini ve kısa değişiklik dökümünü teslim et.

## 1. Okur neyi yapabilmeli?

Yerel harf eşleme sorununu ek çeşitliliğinden ayırır. Ana okur bilgisayar mühendisliği öğrencisi veya uygulayıcı. Konuya başka bir alandan gelen okur da ilk örneği istatistik dersi almadan izleyebilmeli.

**Mevcut metne ilişkin karar** · 9.007 eşlenmiş cümleyle yapılan dil karşılaştırması güçlü. Önce trCaseInput aracını çalıştır. Ardından eklemeliliği ayrı sorun olarak ele al. Yazım dönüşümü, biçimbirim ve tokenizer maliyetini tek nedene indirme.

### Önerilen açılış

> “ISPARTA” ve “İZMİR” sözcüklerini küçük harfle yazın. Şimdi Python’a yaptırın. Görüntü aynı görünse bile arama neden sonuç vermeyebilir?

**Başlık düzeltmesi** · [L327](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/16-turkce-nlp.qmd#L327) “Türkçe normalleştirme ve incelemede gözden kaçan iki hata” → **İstanbul ve Isparta aramada neden kayboluyor?**

## 2. Ana metni bu sırayla kur

Satırlar mevcut kaynak dosyasını gösterir. Tabloyu yukarıdan aşağıya izle. Önce örneğe karar verdir, sonra kavramı adlandır. Her adımda yalnız bir yeni karar ekle.

| Sıra | Satırlar | Mevcut alt başlık | Yapılacak düzenleme |
|---:|---|---|---|
| 1 | [327–608](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/16-turkce-nlp.qmd#L327-L608) | Türkçe normalleştirme ve incelemede gözden kaçan iki hata | I ve İ ile ilk hatayı üret |
| 2 | [30–326](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/16-turkce-nlp.qmd#L30-L326) | Eklemelilik gerçekte neye mal oluyor | Bir kökten biçimler türet |
| 3 | [609–710](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/16-turkce-nlp.qmd#L609-L710) | Morfolojik çözümleme ve hâlâ gerekli olup olmadığı | “Yazar”ı iki bağlama yerleştir |
| 4 | [711–837](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/16-turkce-nlp.qmd#L711-L837) | Türkçe erişim: farkın ne kadarı morfoloji | Arama sonucu değişimini ölç |
| 5 | [979–1103](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/16-turkce-nlp.qmd#L979-L1103) | Çok dilli mi tek dilli mi: bir ölçümle karar vermek | Aynı dilimlerde model seç |

### Ayrıntıları yerleştir

| Satırlar | Mevcut alt başlık | Koru, kısalt veya taşı |
|---|---|---|
| [838–895](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/16-turkce-nlp.qmd#L838-L895) | Beş bölümlük örüntü | Önceki ölçümlere tabloyla dön |
| [896–978](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/16-turkce-nlp.qmd#L896-L978) | Türkçe derlemler, modeller ve benchmark'lar | Kaynak kataloğunu Ek F’ye taşı |
| [1354–1385](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/16-turkce-nlp.qmd#L1354-L1385) | 2026 alet çantası | Araçları seçim sorularına bağla |
| [1386–1464](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/16-turkce-nlp.qmd#L1386-L1464) | Lab: güvenebileceğiniz bir Türkçe değerlendirme süiti | Olumsuzluk ve özel ad testlerini sabitle |

## 3. Görseli bir soruyu yanıtlayacak biçimde tasarla

Metin, kod noktası ve indeks anahtarı satırlarıyla İ harfinin noktasını büyüt. Ayrı panelde “evlerimizden” sözcüğünün biçimbirimleriyle gerçekten ölçülen token sınırlarını üst üste göster. İki sınır türünü çizgi deseniyle ayır.

**Mevcut şekillerle ilişki** · [L98](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/16-turkce-nlp.qmd#L98) Eşit sayıda token okunduktan sonra Türkçe ve İngilizce farklı biçimler. Aynı soruyu yanıtlayan şekli yerinde iyileştir. Yeni şekil gerekiyorsa mevcut figür numaralarını ve bağlantılarını koru.

**Etkileşim denetimi** · [`trCaseInput`](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/16-turkce-nlp.qmd#L394). Her girişte varsayılanı ve bir uç durumu dene. Metinde ilk tıklamadan önce bir tahmin, sonrasında gözlenen farkın açıklaması bulunsun.

Ölçü ve etiketler okunur kalsın. Şemayı SVG, veri grafiğini hesaplanan değerlerle üret. Rengi tek ayırt edici işaret yapma. Dar ekranda ve koyu temada sınayıp görselin sonucunu Türkçe alternatif metinle aktar.

## 4. Kısa uygulama · Görünmeyen karakteri bulun

Mevcut Python blokları → [491–503](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/16-turkce-nlp.qmd#L491-L503). Girdi hazırlığını bir kez göster. Aynı işlemi tekrarlayan blokları ana metinden uygulamaya taşı.

Aşağıdaki bağımsız Python örneği temsili verilerle çalıştırıldı. Kitaptaki deneylerin yerine geçmez. Okurdan çıktıyı görmeden önce tahmin iste.

```python
import unicodedata as u

for w in ["ISPARTA", "İZMİR"]:
    s = u.normalize("NFC", w)
    print(ascii(s.lower()), s.translate(str.maketrans("Iİ", "ıi")).lower())
```

Beklenen çıktı

```text
'isparta' ısparta
'i\u0307zmi\u0307r' izmir
```

Bu örnek iki harfe odaklanır. Üretim için eksiksiz yerel ayar çözümü sayma. Ayrışık I ve nokta dizisini de test kümesine ekle.

## 5. Mülakat ve saha kararı

Mevcut [mülakat kısmını](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/16-turkce-nlp.qmd#L1231) koru. İlk soruyu gündelik örnekle cevaplat. Son soruda adayın kararını değiştirecek bir karşı örnek iste. [L1241](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/16-turkce-nlp.qmd#L1241) ve [L1341](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/16-turkce-nlp.qmd#L1341) bu iki düzenlemenin başlangıç noktalarıdır. Benzer soru varsa yeni sürümüyle birleştir. Şirket atfı ekleme. Aşağıdaki iki soru bu revizyon için özgün olarak hazırlandı. Cevapları kitapta açılır kutuda ver.

**1. Tüm aksanları silmek erişimi iyileştirir mi?**

İyi yanıtta aranacaklar → Bazı sorgular eşleşir, “kar” ve “kâr” gibi farklı diziler birleşebilir. Ham ve sade alanları ayrı tutup yanlış birleşmeleri ölçerim.

**2. Çok dilli model Türkçede zayıf. Sorun kesin token sayısı mı?**

İyi yanıtta aranacaklar → Alan, eğitim verisi ve görev farklılıklarını kontrol eder, eşlenmiş örneklerde hata dilimlerini karşılaştırırım.

### Bölüm sonu uygulaması

[Sezgi kontrollerinde](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/16-turkce-nlp.qmd#L1104) okura önce kararını yazdır. [Alıştırmalarda](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/16-turkce-nlp.qmd#L1465) aşağıdaki görevi ekle veya aynı hedefli bir alıştırmayla birleştir.

**Görev** · I, İ, ı ve i için indeks ve sorgu dönüşümü tablosu hazırla.

**Başarı ölçütü** · Türkçe küçük harfte I ile ı ve İ ile i eşleşir. Kod noktaları ile iki ayrı işlem hattı kontrol edilir.

**Bağlantı** · 17’de Türkçe örnekleri ve etiket sözcüklerini değiştirerek sınat.

## 6. Okuru doğru kaynağa götür

[Daha derine](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/16-turkce-nlp.qmd#L1513) kısmının başında bu kısa rotayı ver. Her bağlantıyı ilgili kavramın ilk uygulamasından da erişilebilir kıl. Uzun kaynak listesini ikinci katmanda koru.

- [GitHub · ahmetaa/zemberek-nlp](https://github.com/ahmetaa/zemberek-nlp) · Zemberek’te çözümleme ile belirsizlik giderme adımlarını ayır.
- [Hugging Face · bert-base-turkish-cased](https://huggingface.co/dbmdz/bert-base-turkish-cased) · BERTurk kartında büyük harf duyarlılığını kontrol et.

Metin içindeki dayanaklardan `@oflazer1994two`, `@schweter2020berturk`, `@conneau2020unsupervised` için kanıtladıkları iddiayı koru. Yeni atıf gerekiyorsa önce ortak `en/references.bib` içinde mevcut anahtarı ara. İngilizce sürüme dokunmadan gerekli eklemeleri teslim notunda öner.

## 7. Teslim kontrolü

- [ ] İlk okumada gerekli kavramları birer Türkçe cümleyle tanımladın. Formül varsa birimi, bir sayısal adımı ve koşulu yazdın. İleri ayrıntıyı açmadan görev çözülebiliyor.
- [ ] `#sec-turkce-nlp` ve kullanılan alt çapalar korunuyor. “Bölüm durumu” kutusundaki ölçüm kapsamı ve sürüm bilgisi yöntem notuna, dil bağlantısı sayfa sonuna taşındı.
- [ ] Yeni örnek, gerçek deney ve varsayım ayrı etiketlendi. Değişen girdiyle üretilen bütün sayılar yeniden hesaplandı veya açıkça bekleyen iş olarak ayrıldı.
- [ ] Kaynak depoda `make check` ve `quarto render tr` sonuçlarını, mobil görünümü ve değişen etkileşimleri raporla. Yapmadığın kontrolü geçti diye işaretleme. Ortak sözlük ve İngilizce eşleme ihtiyaçlarını ayrı listele.
