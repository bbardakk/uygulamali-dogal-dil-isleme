# 15 · Makine Çevirisi

**Türkçe revizyon talimatı · P1**  
[Yayımlanmış sayfa](https://bbardakk.github.io/uygulamali-dogal-dil-isleme/tr/chapters/15-makine-cevirisi.html) · [Quarto kaynağı](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/15-makine-cevirisi.qmd#L1) · İncelenen dosya sürümü `05fd4102af`

Yalnız `tr/chapters/15-makine-cevirisi.qmd` üzerinde Türkçe revizyon yap. Önce güncel kaynağı aç. Satırlar kaydıysa başlık ve çapa üzerinden eşleştir. İngilizce metni değiştirme. Kaynağa erişemiyorsan bu notlardan ölçüm veya özgün pasaj uydurma. Düzenlenmiş Quarto metnini ve kısa değişiklik dökümünü teslim et.

## 1. Okur neyi yapabilmeli?

Yüzeydeki eşleşmeyle anlamı korumayı ayrı test eder. Ana okur bilgisayar mühendisliği öğrencisi veya uygulayıcı. Konuya başka bir alandan gelen okur da ilk örneği istatistik dersi almadan izleyebilmeli.

**Mevcut metne ilişkin karar** · Attention tarihçesini bu hatadan sonra ver. WMT16’daki her yön için 3.000 çifti ve test imzasını koru. Türkçede ek değişikliği ile yanlış anlamı ayrı ölç. Bölüm başlığındaki BLEU genellemesini bu deney ve ayarlarla sınırla.

### Önerilen açılış

> “The train will not stop in Ankara.” Çeviride yalnızca olumsuzluk kayboldu. Cümledeki kelimelerin büyük kısmı yerinde. Bu çeviriyle yolculuk planlar mıydınız?

**Başlık düzeltmesi** · [L586](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/15-makine-cevirisi.qmd#L586) “BLEU Türkçe için neden her zamankinden kötü” → **Türkçe ekler çeviri puanını nasıl etkiliyor?**

## 2. Ana metni bu sırayla kur

Satırlar mevcut kaynak dosyasını gösterir. Tabloyu yukarıdan aşağıya izle. Önce örneğe karar verdir, sonra kavramı adlandır. Her adımda yalnız bir yeni karar ekle.

| Sıra | Satırlar | Mevcut alt başlık | Yapılacak düzenleme |
|---:|---|---|---|
| 1 | [160–420](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/15-makine-cevirisi.qmd#L160-L420) | Değerlendirme ve BLEU'nun gerçekte nasıl çalıştığı | Olumsuzluk örneğinde eşleşen parçalar |
| 2 | [43–111](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/15-makine-cevirisi.qmd#L43-L111) | Attention çeviriden çıktı | Kaynak ve hedef arasındaki hizalama |
| 3 | [421–585](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/15-makine-cevirisi.qmd#L421-L585) | Çeviri için kod çözme | İki adayın seçimi |
| 4 | [586–831](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/15-makine-cevirisi.qmd#L586-L831) | BLEU Türkçe için neden her zamankinden kötü | Türkçedeki bozma deneyleri |
| 5 | [832–1014](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/15-makine-cevirisi.qmd#L832-L1014) | Çevirmen olarak LLM'ler | Terim ve sayı koruması |
| 6 | [1064–1125](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/15-makine-cevirisi.qmd#L1064-L1125) | Translate-train, translate-test ya da hiçbiri | Uygulama diline göre karar |

### Ayrıntıları yerleştir

| Satırlar | Mevcut alt başlık | Koru, kısalt veya taşı |
|---|---|---|
| [112–159](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/15-makine-cevirisi.qmd#L112-L159) | Üç dönem ve her birinin doğru yaptığı | Tarihçeyi üç satıra indir |
| [160–420](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/15-makine-cevirisi.qmd#L160-L420) | Değerlendirme ve BLEU'nun gerçekte nasıl çalıştığı | Uzunluk cezası ve geometrik ortalamayı ikinci katmana al |
| [1015–1063](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/15-makine-cevirisi.qmd#L1015-L1063) | Düşük kaynaklı çeviri | Düşük kaynak varsayımını belirt |
| [1325–1355](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/15-makine-cevirisi.qmd#L1325-L1355) | 2026 alet çantası | Araç listesini deneyle sınırla |
| [1356–1429](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/15-makine-cevirisi.qmd#L1356-L1429) | Lab: bir Türkçe–İngilizce hattı kurun ve değerlendirin | SacreBLEU imzası iste |

## 3. Görseli bir soruyu yanıtlayacak biçimde tasarla

İngilizce “not” ile Türkçe “durmayacak” içindeki olumsuzluk ekini bağla. Alt sırada “duracak” göster. Referans ve geçerli eşdeğer çeviri için ikinci satır aç. Yalnız yüzey farkı ile kritik anlam farkını ayrı işaretle.

**Mevcut şekillerle ilişki** · [L701](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/15-makine-cevirisi.qmd#L701) Türkçe ve İngilizcede iki farklı bozmanın metrik puanlarına etkisi. Aynı soruyu yanıtlayan şekli yerinde iyileştir. Yeni şekil gerekiyorsa mevcut figür numaralarını ve bağlantılarını koru.

**Etkileşim denetimi** · [`bleuRef`](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/15-makine-cevirisi.qmd#L251), [`bleuHyp`](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/15-makine-cevirisi.qmd#L257), [`bleuLower`](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/15-makine-cevirisi.qmd#L263). Her girişte varsayılanı ve bir uç durumu dene. Metinde ilk tıklamadan önce bir tahmin, sonrasında gözlenen farkın açıklaması bulunsun.

Ölçü ve etiketler okunur kalsın. Şemayı SVG, veri grafiğini hesaplanan değerlerle üret. Rengi tek ayırt edici işaret yapma. Dar ekranda ve koyu temada sınayıp görselin sonucunu Türkçe alternatif metinle aktar.

## 4. Kısa uygulama · Eksilen parçayı görün

Bu örneği ana metnin akışına göre bir “Kendin dene” kutusunda veya çözümde kullan. Ana fikri anlamak için Python çalıştırmak gerekmesin.

Aşağıdaki bağımsız Python örneği temsili verilerle çalıştırıldı. Kitaptaki deneylerin yerine geçmez. Okurdan çıktıyı görmeden önce tahmin iste.

```python
from difflib import ndiff

a = "Tren Ankara’da durmayacak"
b = "Tren Ankara’da duracak"
print([x for x in ndiff(a, b) if x.startswith("- ")])
```

Beklenen çıktı

```text
['- m', '- a', '- y']
```

Karakter farkı anlamı puanlamaz. Bu çiftin neden kritik olduğunu insan notuyla açıkla. Derlem BLEU’sunu bu tek çiftle tahmin etme.

## 5. Mülakat ve saha kararı

Mevcut [mülakat kısmını](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/15-makine-cevirisi.qmd#L1234) koru. İlk soruyu gündelik örnekle cevaplat. Son soruda adayın kararını değiştirecek bir karşı örnek iste. [L1249](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/15-makine-cevirisi.qmd#L1249) ve [L1314](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/15-makine-cevirisi.qmd#L1314) bu iki düzenlemenin başlangıç noktalarıdır. Benzer soru varsa yeni sürümüyle birleştir. Şirket atfı ekleme. Aşağıdaki iki soru bu revizyon için özgün olarak hazırlandı. Cevapları kitapta açılır kutuda ver.

**1. BLEU arttı ama şikâyet çoğaldı. Neye bakarsın?**

İyi yanıtta aranacaklar → Aynı sürüm ve testle yeniden ölçer, sayı, özel ad ve olumsuzluk hatalarını ayrı değerlendiririm.

**2. Beam genişletilince kalite garanti mi?**

İyi yanıtta aranacaklar → Arama model puanını hedefler. İnsan tercihini ve uzunluk etkisini aynı örneklerle kontrol ederim.

### Bölüm sonu uygulaması

[Sezgi kontrollerinde](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/15-makine-cevirisi.qmd#L1126) okura önce kararını yazdır. [Alıştırmalarda](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/15-makine-cevirisi.qmd#L1430) aşağıdaki görevi ekle veya aynı hedefli bir alıştırmayla birleştir.

**Görev** · Bir doğru serbest çeviri ve bir akıcı yanlış çeviri üretip iki ölçüm öner.

**Başarı ölçütü** · Aynı test imzasıyla derlem metriği ve örnek düzeyinde insan hata türleri birlikte verilir.

**Bağlantı** · 16’da iki dildeki biçim farkının aramaya etkisine dön.

## 6. Okuru doğru kaynağa götür

[Daha derine](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/15-makine-cevirisi.qmd#L1474) kısmının başında bu kısa rotayı ver. Her bağlantıyı ilgili kavramın ilk uygulamasından da erişilebilir kıl. Uzun kaynak listesini ikinci katmanda koru.

- [GitHub · mjpost/sacrebleu](https://github.com/mjpost/sacrebleu) · SacreBLEU deposundan bir değerlendirme imzası oku.
- [GitHub · Helsinki-NLP/Opus-MT](https://github.com/Helsinki-NLP/Opus-MT) · OPUS-MT ile dil yönü seçimini incele.

Metin içindeki dayanaklardan `@sutskever2014sequence`, `@bahdanau2015neural`, `@vaswani2017attention` için kanıtladıkları iddiayı koru. Yeni atıf gerekiyorsa önce ortak `en/references.bib` içinde mevcut anahtarı ara. İngilizce sürüme dokunmadan gerekli eklemeleri teslim notunda öner.

## 7. Teslim kontrolü

- [ ] İlk okumada gerekli kavramları birer Türkçe cümleyle tanımladın. Formül varsa birimi, bir sayısal adımı ve koşulu yazdın. İleri ayrıntıyı açmadan görev çözülebiliyor.
- [ ] `#sec-makine-cevirisi` ve kullanılan alt çapalar korunuyor. “Bölüm durumu” kutusundaki ölçüm kapsamı ve sürüm bilgisi yöntem notuna, dil bağlantısı sayfa sonuna taşındı.
- [ ] Yeni örnek, gerçek deney ve varsayım ayrı etiketlendi. Değişen girdiyle üretilen bütün sayılar yeniden hesaplandı veya açıkça bekleyen iş olarak ayrıldı.
- [ ] Kaynak depoda `make check` ve `quarto render tr` sonuçlarını, mobil görünümü ve değişen etkileşimleri raporla. Yapmadığın kontrolü geçti diye işaretleme. Ortak sözlük ve İngilizce eşleme ihtiyaçlarını ayrı listele.
