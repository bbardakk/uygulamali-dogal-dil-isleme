# 21 · Çok Modlu Modeller

**Türkçe revizyon talimatı · P1**  
[Yayımlanmış sayfa](https://bbardakk.github.io/uygulamali-dogal-dil-isleme/tr/chapters/21-cok-modlu.html) · [Quarto kaynağı](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/21-cok-modlu.qmd#L1) · İncelenen dosya sürümü `f9e00dfe43`

Yalnız `tr/chapters/21-cok-modlu.qmd` üzerinde Türkçe revizyon yap. Önce güncel kaynağı aç. Satırlar kaydıysa başlık ve çapa üzerinden eşleştir. İngilizce metni değiştirme. Kaynağa erişemiyorsan bu notlardan ölçüm veya özgün pasaj uydurma. Düzenlenmiş Quarto metnini ve kısa değişiklik dökümünü teslim et.

## 1. Okur neyi yapabilmeli?

Belgeyi okumayla bağlamdan tahmin etmeyi kontrol deneyleriyle ayırır. Ana okur bilgisayar mühendisliği öğrencisi veya uygulayıcı. Konuya başka bir alandan gelen okur da ilk örneği istatistik dersi almadan izleyebilmeli.

**Mevcut metne ilişkin karar** · Gemma ve Pillow ile üretilmiş WMT sayfalarının kontrollü dizgi olduğunu belirt. Gerçek kamera görüntülerine genelleme sınırını yaz. “Alan yok” ve “alan okunamıyor” ayrımını çözünürlük aracından önce tanıt.

### Önerilen açılış

> Bir otobüs biletindeki küçük “18:40” yazısı silik. Model “18:10” dedi. Yazıyı gerçekten okuduğunu anlamak için bileti nasıl değiştirirdiniz?

**Başlık düzeltmesi** · [L45](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/21-cok-modlu.qmd#L45) “Bu modelde bir görüntü sabit sayıda vektöre dönüşür” → **Bir belge sayfası modele nasıl girer?**

## 2. Ana metni bu sırayla kur

Satırlar mevcut kaynak dosyasını gösterir. Tabloyu yukarıdan aşağıya izle. Önce örneğe karar verdir, sonra kavramı adlandır. Her adımda yalnız bir yeni karar ekle.

| Sıra | Satırlar | Mevcut alt başlık | Yapılacak düzenleme |
|---:|---|---|---|
| 1 | [414–635](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/21-cok-modlu.qmd#L414-L635) | Belge okuma, ölçülmüş hâliyle | Belgeyi iki boyutta okut |
| 2 | [45–285](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/21-cok-modlu.qmd#L45-L285) | Bu modelde bir görüntü sabit sayıda vektöre dönüşür | Tek yamanın model girdisine yolunu göster |
| 3 | [636–809](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/21-cok-modlu.qmd#L636-L809) | Görüntüyü mü okuyor, yoksa makul bir cevap mı veriyor? | Rakam değişimiyle tahmini sına |
| 4 | [810–870](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/21-cok-modlu.qmd#L810-L870) | VLM mi OCR mı? | OCR, görsel model ve birlikte kullanım kararı |

### Ayrıntıları yerleştir

| Satırlar | Mevcut alt başlık | Koru, kısalt veya taşı |
|---|---|---|
| [286–413](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/21-cok-modlu.qmd#L286-L413) | Hizalama nereden geliyor | Hizalama kaybını isteğe bağlı ver |
| [1016–1043](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/21-cok-modlu.qmd#L1016-L1043) | 2026 alet çantası | Araçları yerleşim ve metin ihtiyacına göre grupla |
| [1044–1102](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/21-cok-modlu.qmd#L1044-L1102) | Lab: kendi belgelerinizde çözünürlük sınırını ölçün | Aynı sayfa üzerinde çözünürlük deneyi iste |

## 3. Görseli bir soruyu yanıtlayacak biçimde tasarla

Aynı biletin okunur, bulanık, alanı kaldırılmış ve saati değiştirilmiş sürümlerini eş ölçekte çiz. Gerçek etiket ve sistem yanıtını ayrı göster. Yakınlaştırma yalnız inceleme içindir, modele verilen piksel değişmesin.

**Mevcut şekillerle ilişki** · [L81](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/21-cok-modlu.qmd#L81) Bir sayfa soruyla aynı diziye nasıl katılır · [L742](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/21-cok-modlu.qmd#L742) Yokluk neden kontrol edilebilir, okunamazlık neden değil. Aynı soruyu yanıtlayan şekli yerinde iyileştir. Yeni şekil gerekiyorsa mevcut figür numaralarını ve bağlantılarını koru.

**Etkileşim denetimi** · [`vlmScale`](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/21-cok-modlu.qmd#L485). Her girişte varsayılanı ve bir uç durumu dene. Metinde ilk tıklamadan önce bir tahmin, sonrasında gözlenen farkın açıklaması bulunsun.

Ölçü ve etiketler okunur kalsın. Şemayı SVG, veri grafiğini hesaplanan değerlerle üret. Rengi tek ayırt edici işaret yapma. Dar ekranda ve koyu temada sınayıp görselin sonucunu Türkçe alternatif metinle aktar.

## 4. Kısa uygulama · Doğruluk ile kapsama ayrımını yapın

Bu örneği ana metnin akışına göre bir “Kendin dene” kutusunda veya çözümde kullan. Ana fikri anlamak için Python çalıştırmak gerekmesin.

Aşağıdaki bağımsız Python örneği temsili verilerle çalıştırıldı. Kitaptaki deneylerin yerine geçmez. Okurdan çıktıyı görmeden önce tahmin iste.

```python
y = ["18:40", "18:10", "19:20"]
p = ["18:40", None, "19:10"]
n = sum(v is not None for v in p)
print(round(n / len(y), 2), sum(x == z for x, z in zip(y, p)) / n)
```

Beklenen çıktı

```text
0.67 0.5
```

Bir örnekte çekimser. Tümünde çekimserse yanıtlananlar üzerindeki doğruluğu tanımsız raporla. Olmayan alan testi ayrı yürüsün.

## 5. Mülakat ve saha kararı

Mevcut [mülakat kısmını](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/21-cok-modlu.qmd#L955) koru. İlk soruyu gündelik örnekle cevaplat. Son soruda adayın kararını değiştirecek bir karşı örnek iste. [L967](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/21-cok-modlu.qmd#L967) ve [L1006](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/21-cok-modlu.qmd#L1006) bu iki düzenlemenin başlangıç noktalarıdır. Benzer soru varsa yeni sürümüyle birleştir. Şirket atfı ekleme. Aşağıdaki iki soru bu revizyon için özgün olarak hazırlandı. Cevapları kitapta açılır kutuda ver.

**1. Model belgeyi okumadan doğru söylüyor olabilir mi?**

İyi yanıtta aranacaklar → Aynı yerleşimde rastgele değer değiştirir ve boş kontrol kullanırım.

**2. OCR mı VLM mi?**

İyi yanıtta aranacaklar → Karakter doğruluğu, alan eşleştirme, maliyet ve okunamayan örnekte çekimserliği aynı belgelerde ölçerim.

### Bölüm sonu uygulaması

[Sezgi kontrollerinde](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/21-cok-modlu.qmd#L871) okura önce kararını yazdır. [Alıştırmalarda](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/21-cok-modlu.qmd#L1103) aşağıdaki görevi ekle veya aynı hedefli bir alıştırmayla birleştir.

**Görev** · Bir alanı kaldır, diğerini bulanıklaştır. Aynı “boş” cevabı iki durumda da kabul eder misin?

**Başarı ölçütü** · Yok ile okunamıyor farklı etiketlerdir. Biri alan varlığı, diğeri algı sınırıdır.

**Bağlantı** · 22’de bu ayrımı hakem kılavuzuna taşı.

## 6. Okuru doğru kaynağa götür

[Daha derine](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/21-cok-modlu.qmd#L1133) kısmının başında bu kısa rotayı ver. Her bağlantıyı ilgili kavramın ilk uygulamasından da erişilebilir kıl. Uzun kaynak listesini ikinci katmanda koru.

- [GitHub · openai/CLIP](https://github.com/openai/CLIP) · CLIP deposunda görüntü ve metin eşleştirmesini incele.
- [GitHub · PaddlePaddle/PaddleOCR](https://github.com/PaddlePaddle/PaddleOCR) · PaddleOCR ile belge okuma adımlarını ayır.

Metin içindeki dayanaklardan `@radford2021clip`, `@dosovitskiy2021image`, `@zhai2023sigmoid` için kanıtladıkları iddiayı koru. Yeni atıf gerekiyorsa önce ortak `en/references.bib` içinde mevcut anahtarı ara. İngilizce sürüme dokunmadan gerekli eklemeleri teslim notunda öner.

## 7. Teslim kontrolü

- [ ] İlk okumada gerekli kavramları birer Türkçe cümleyle tanımladın. Formül varsa birimi, bir sayısal adımı ve koşulu yazdın. İleri ayrıntıyı açmadan görev çözülebiliyor.
- [ ] `#sec-cok-modlu` ve kullanılan alt çapalar korunuyor. “Bölüm durumu” kutusundaki ölçüm kapsamı ve sürüm bilgisi yöntem notuna, dil bağlantısı sayfa sonuna taşındı.
- [ ] Yeni örnek, gerçek deney ve varsayım ayrı etiketlendi. Değişen girdiyle üretilen bütün sayılar yeniden hesaplandı veya açıkça bekleyen iş olarak ayrıldı.
- [ ] Kaynak depoda `make check` ve `quarto render tr` sonuçlarını, mobil görünümü ve değişen etkileşimleri raporla. Yapmadığın kontrolü geçti diye işaretleme. Ortak sözlük ve İngilizce eşleme ihtiyaçlarını ayrı listele.
