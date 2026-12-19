# 06 · Dil Modelleri: Saymaktan Sinir Ağlarına

**Türkçe revizyon talimatı · P1**  
[Yayımlanmış sayfa](https://bbardakk.github.io/uygulamali-dogal-dil-isleme/tr/chapters/06-dil-modelleri.html) · [Quarto kaynağı](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/06-dil-modelleri.qmd#L1) · İncelenen dosya sürümü `33c82550c2`

Yalnız `tr/chapters/06-dil-modelleri.qmd` üzerinde Türkçe revizyon yap. Önce güncel kaynağı aç. Satırlar kaydıysa başlık ve çapa üzerinden eşleştir. İngilizce metni değiştirme. Kaynağa erişemiyorsan bu notlardan ölçüm veya özgün pasaj uydurma. Düzenlenmiş Quarto metnini ve kısa değişiklik dökümünü teslim et.

## 1. Okur neyi yapabilmeli?

Görülmeyen geçişte sıfır olasılığın etkisini açıklar. Ana okur bilgisayar mühendisliği öğrencisi veya uygulayıcı. Konuya başka bir alandan gelen okur da ilk örneği istatistik dersi almadan izleyebilmeli.

**Mevcut metne ilişkin karar** · Kalite ve fiyat çiftini koru. “Aynı kelime kümesi” ifadesini “her sözcük iki cümlede de aynı sayıda geçiyor” diye netleştir. İlk olasılık tablosunu 38.000 yorumdan önce elle doldurt. Sinir ağı denemesindeki ilk başarısızlığı koru, bu bulgu yöntemi adil sınamayı öğretiyor.

### Önerilen açılış

> “Kargo bugün …” cümlesini tamamlayın. Şimdi yalnızca üç eski mesajınız olduğunu düşünün. “Gecikti” bu mesajlarda hiç geçmiyorsa yarın da hiç geçmeyecek mi?

**Başlık düzeltmesi** · [L688](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/06-dil-modelleri.qmd#L688) “Felaket: görülmemiş n-gram'lar ve sonsuz perplexity” → **Hiç görmediğimiz bir kelime çifti neden bütün cümlenin puanını değiştirir?**

## 2. Ana metni bu sırayla kur

Satırlar mevcut kaynak dosyasını gösterir. Tabloyu yukarıdan aşağıya izle. Önce örneğe karar verdir, sonra kavramı adlandır. Her adımda yalnız bir yeni karar ekle.

| Sıra | Satırlar | Mevcut alt başlık | Yapılacak düzenleme |
|---:|---|---|---|
| 1 | [44–144](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/06-dil-modelleri.qmd#L44-L144) | 4. bölümün cevaplayamadığı soru | Sıra bilgisini kaybetme sorununu hatırlat |
| 2 | [145–275](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/06-dil-modelleri.qmd#L145-L275) | Dil modeli nedir | Bir sonraki sözcüğü üç sayımdan tahmin et |
| 3 | [688–842](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/06-dil-modelleri.qmd#L688-L842) | Felaket: görülmemiş n-gram'lar ve sonsuz perplexity | Tek görünmeyen geçişle zinciri kır |
| 4 | [843–1132](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/06-dil-modelleri.qmd#L843-L1132) | Düzleştirme bir tür düzenlileştirmedir | Sabit sözlükte olasılık paylaştır |
| 5 | [465–687](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/06-dil-modelleri.qmd#L465-L687) | Perplexity | Perplexity’yi eş olasılıklı seçeneklerle tanıt |
| 6 | [276–464](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/06-dil-modelleri.qmd#L276-L464) | 38.000 yorum üzerinde saymak | Gerçek derlemde aynı testi yap |
| 7 | [1338–1925](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/06-dil-modelleri.qmd#L1338-L1925) | Yapay sinir ağı tabanlı dil modelleri | Benzer bağlamların bilgi paylaşımına geç |
| 8 | [1926–1998](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/06-dil-modelleri.qmd#L1926-L1998) | Pencereden duruma | Sabit pencerenin sınırını 7’ye taşı |

### Ayrıntıları yerleştir

| Satırlar | Mevcut alt başlık | Koru, kısalt veya taşı |
|---|---|---|
| [843–1132](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/06-dil-modelleri.qmd#L843-L1132) | Düzleştirme bir tür düzenlileştirmedir | Kneser–Ney ayrıntılarını ikinci rotaya al |
| [1133–1259](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/06-dil-modelleri.qmd#L1133-L1259) | Modelin gerçekte bildiği şey | Ezberlenen sekizlileri uygulamaya taşı |
| [1260–1337](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/06-dil-modelleri.qmd#L1260-L1337) | Perplexity'nin size söylemedikleri | Farklı sözlüklerle puan karşılaştırma uyarısını koru |
| [1999–2038](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/06-dil-modelleri.qmd#L1999-L2038) | Aralarında seçim yapmak | Seçenekleri bir karar tablosunda toparla |

## 3. Görseli bir soruyu yanıtlayacak biçimde tasarla

Üç mesajdan başlayan dallı ağaçta “geldi, kayboldu, gecikti” yapraklarına 2, 1, 0 yaz. İkinci panelde her sayıya bir ekle, yeni paydayı göster. Üç dalın toplamı her panelde 1 olsun. Okur kazanılan olasılığın nereden geldiğini söylesin.

**Mevcut şekillerle ilişki** · [L214](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/06-dil-modelleri.qmd#L214) İmkânsız bir nicelikten sayım tablosuna üç adım · [L765](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/06-dil-modelleri.qmd#L765) Daha çok bağlam, daha az kanıt — her n-gram modelin yaptığı ödünleşim · [L1429](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/06-dil-modelleri.qmd#L1429) Ortak parametreler, tablonun ayrı tuttuğu bağlamlar arasında bilgi paylaşabilir. Aynı soruyu yanıtlayan şekli yerinde iyileştir. Yeni şekil gerekiyorsa mevcut figür numaralarını ve bağlantılarını koru.

**Etkileşim denetimi** · [`sentence`](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/06-dil-modelleri.qmd#L632), [`order`](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/06-dil-modelleri.qmd#L639). Her girişte varsayılanı ve bir uç durumu dene. Metinde ilk tıklamadan önce bir tahmin, sonrasında gözlenen farkın açıklaması bulunsun.

Ölçü ve etiketler okunur kalsın. Şemayı SVG, veri grafiğini hesaplanan değerlerle üret. Rengi tek ayırt edici işaret yapma. Dar ekranda ve koyu temada sınayıp görselin sonucunu Türkçe alternatif metinle aktar.

## 4. Kısa uygulama · Sıfır olasılığı düzeltin

Mevcut Python blokları → [389–402](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/06-dil-modelleri.qmd#L389-L402), [1386–1397](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/06-dil-modelleri.qmd#L1386-L1397), [1413–1418](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/06-dil-modelleri.qmd#L1413-L1418). Girdi hazırlığını bir kez göster. Aynı işlemi tekrarlayan blokları ana metinden uygulamaya taşı.

Aşağıdaki bağımsız Python örneği temsili verilerle çalıştırıldı. Kitaptaki deneylerin yerine geçmez. Okurdan çıktıyı görmeden önce tahmin iste.

```python
for k in (0, 1):
    p = [(n + k) / (3 + 3 * k) for n in (2, 1, 0)]
    print([round(x, 3) for x in p])
```

Beklenen çıktı

```text
[0.667, 0.333, 0.0]
[0.5, 0.333, 0.167]
```

Önceden belirlenmiş üç olası devam var. İlk dağılımda üçüncü sözcüğü gözlemek sonsuz log kaybı verir. İkinci dağılımda en sık sözcüğün payı düşer.

## 5. Mülakat ve saha kararı

Mevcut [mülakat kısmını](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/06-dil-modelleri.qmd#L2122) koru. İlk soruyu gündelik örnekle cevaplat. Son soruda adayın kararını değiştirecek bir karşı örnek iste. [L2136](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/06-dil-modelleri.qmd#L2136) ve [L2184](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/06-dil-modelleri.qmd#L2184) bu iki düzenlemenin başlangıç noktalarıdır. Benzer soru varsa yeni sürümüyle birleştir. Şirket atfı ekleme. Aşağıdaki iki soru bu revizyon için özgün olarak hazırlandı. Cevapları kitapta açılır kutuda ver.

**1. İki tokenizer arasında daha düşük perplexity yeterli mi?**

İyi yanıtta aranacaklar → Ölçü birimi değişmiştir. Aynı metinde ortak bayt başına log kaybı ya da aynı görev metriğini kullanırım.

**2. Daha uzun bağlam ekledim, sonuç bozuldu. Neden?**

İyi yanıtta aranacaklar → Eşleşen geçmiş sayısı seyrelmiş olabilir. Görülmeyen geçişleri sayar, kısa geçmişe dönüşü sınarım.

### Bölüm sonu uygulaması

[Sezgi kontrollerinde](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/06-dil-modelleri.qmd#L2039) okura önce kararını yazdır. [Alıştırmalarda](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/06-dil-modelleri.qmd#L2232) aşağıdaki görevi ekle veya aynı hedefli bir alıştırmayla birleştir.

**Görev** · İki eş olasılıklı devamda hep doğru devamı 1/2 olasılıkla tahmin et. Perplexity nedir?

**Başarı ölçütü** · Aynı birimde ortalama negatif log olasılığın üssü 2 çıkar. Bir geçişe sıfır verilirse sonucun neden değiştiği açıklanır.

**Bağlantı** · 7’ye uzaktaki bir kelimeye erişme ihtiyacıyla geç.

## 6. Okuru doğru kaynağa götür

[Daha derine](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/06-dil-modelleri.qmd#L2192) kısmının başında bu kısa rotayı ver. Her bağlantıyı ilgili kavramın ilk uygulamasından da erişilebilir kıl. Uzun kaynak listesini ikinci katmanda koru.

- [GitHub · karpathy/makemore](https://github.com/karpathy/makemore) · Karpathy’nin bigram uygulamasında karakter birimini kelimeyle karşılaştır. *Önerilen bağlantı.*
- [GitHub · kpu/kenlm](https://github.com/kpu/kenlm) · KenLM’de sayım modelinin kurulumu ile sorgulanmasını ayır.

Metin içindeki dayanaklardan `@shannon1951prediction`, `@jelinek1980interpolated`, `@kneser1995improved` için kanıtladıkları iddiayı koru. Yeni atıf gerekiyorsa önce ortak `en/references.bib` içinde mevcut anahtarı ara. İngilizce sürüme dokunmadan gerekli eklemeleri teslim notunda öner.

## 7. Teslim kontrolü

- [ ] İlk okumada gerekli kavramları birer Türkçe cümleyle tanımladın. Formül varsa birimi, bir sayısal adımı ve koşulu yazdın. İleri ayrıntıyı açmadan görev çözülebiliyor.
- [ ] `#sec-dil-modelleri` ve kullanılan alt çapalar korunuyor. “Bölüm durumu” kutusundaki ölçüm kapsamı ve sürüm bilgisi yöntem notuna, dil bağlantısı sayfa sonuna taşındı.
- [ ] Yeni örnek, gerçek deney ve varsayım ayrı etiketlendi. Değişen girdiyle üretilen bütün sayılar yeniden hesaplandı veya açıkça bekleyen iş olarak ayrıldı.
- [ ] Kaynak depoda `make check` ve `quarto render tr` sonuçlarını, mobil görünümü ve değişen etkileşimleri raporla. Yapmadığın kontrolü geçti diye işaretleme. Ortak sözlük ve İngilizce eşleme ihtiyaçlarını ayrı listele.
