# 17 · Prompting ve Bağlam İçi Öğrenme

**Türkçe revizyon talimatı · P1**  
[Yayımlanmış sayfa](https://bbardakk.github.io/uygulamali-dogal-dil-isleme/tr/chapters/17-promptlama.html) · [Quarto kaynağı](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/17-promptlama.qmd#L1) · İncelenen dosya sürümü `0621136263`

Yalnız `tr/chapters/17-promptlama.qmd` üzerinde Türkçe revizyon yap. Önce güncel kaynağı aç. Satırlar kaydıysa başlık ve çapa üzerinden eşleştir. İngilizce metni değiştirme. Kaynağa erişemiyorsan bu notlardan ölçüm veya özgün pasaj uydurma. Düzenlenmiş Quarto metnini ve kısa değişiklik dökümünü teslim et.

## 1. Okur neyi yapabilmeli?

İstem etkisini örneklem değişiminden ayırır. Ana okur bilgisayar mühendisliği öğrencisi veya uygulayıcı. Konuya başka bir alandan gelen okur da ilk örneği istatistik dersi almadan izleyebilmeli.

**Mevcut metne ilişkin karar** · Görev, izinli etiketler ve sınır örneğini ilk ekranın soluna koy. Sağda ilk istemin hangi kararı açık bıraktığını göster. 150 yorum ile 42 örneklik kesiti ve dengeli veriyle doğal dağılım farkını koru. Bağlam içindeki örneklerin kalıcı eğitim izlenimi vermesini önle.

### Önerilen açılış

> “Bu yorumu değerlendir.” Model uzun bir cevap yazdı. Siz tek etiket bekliyordunuz. Okuyana söylemediğiniz hangi kuralı modelin kendiliğinden bulmasını istediniz?

**Başlık düzeltmesi** · [L338](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/17-promptlama.qmd#L338) “Puanınızın ne kadarı prompt?” → **Puanı model mi, istemin yazılışı mı değiştirdi?**

## 2. Ana metni bu sırayla kur

Satırlar mevcut kaynak dosyasını gösterir. Tabloyu yukarıdan aşağıya izle. Önce örneğe karar verdir, sonra kavramı adlandır. Her adımda yalnız bir yeni karar ekle.

| Sıra | Satırlar | Mevcut alt başlık | Yapılacak düzenleme |
|---:|---|---|---|
| 1 | [260–337](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/17-promptlama.qmd#L260-L337) | Şartname olarak prompt'lar | İstem v1 ve v2’yi yaz |
| 2 | [38–175](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/17-promptlama.qmd#L38-L175) | Prompting neden işe yarıyor | Ağırlık ve bağlamı ayır |
| 3 | [176–259](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/17-promptlama.qmd#L176-L259) | Bir örüntü kütüphanesi | Tek örneği ekle |
| 4 | [338–816](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/17-promptlama.qmd#L338-L816) | Puanınızın ne kadarı prompt? | Aynı girdilerde eşleşen ve değişen tahminleri say |
| 5 | [817–948](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/17-promptlama.qmd#L817-L948) | Prompt çalışmasını incelenebilir kılmak | Sürüm ve hata günlüğü tut |

### Ayrıntıları yerleştir

| Satırlar | Mevcut alt başlık | Koru, kısalt veya taşı |
|---|---|---|
| [176–259](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/17-promptlama.qmd#L176-L259) | Bir örüntü kütüphanesi | Örüntü kataloğunu üç kullanım amacıyla sınırla |
| [1137–1176](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/17-promptlama.qmd#L1137-L1176) | 2026 alet çantası | Araçları laboratuvara bağla |
| [1177–1272](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/17-promptlama.qmd#L1177-L1272) | Lab: bir prompt'u bileşene dönüştürün | Örnek sırasını tek değişken yap |

## 3. Görseli bir soruyu yanıtlayacak biçimde tasarla

Mevcut kesit grafiğine aynı örneklerin eski ve yeni tahminlerini gösteren 2×2 tablo ekle. Her hücreden bir yoruma geçilebilsin. Eşit toplam doğruluğun farklı kişileri etkileyebileceğini göster.

**Mevcut şekillerle ilişki** · [L653](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/17-promptlama.qmd#L653) Aynı 150 yorum, iki farklı kesit — ve soruyu belirleyen 42 tanesi. Aynı soruyu yanıtlayan şekli yerinde iyileştir. Yeni şekil gerekiyorsa mevcut figür numaralarını ve bağlantılarını koru.

**Etkileşim denetimi** · [`promptShowCI`](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/17-promptlama.qmd#L483). Her girişte varsayılanı ve bir uç durumu dene. Metinde ilk tıklamadan önce bir tahmin, sonrasında gözlenen farkın açıklaması bulunsun.

Ölçü ve etiketler okunur kalsın. Şemayı SVG, veri grafiğini hesaplanan değerlerle üret. Rengi tek ayırt edici işaret yapma. Dar ekranda ve koyu temada sınayıp görselin sonucunu Türkçe alternatif metinle aktar.

## 4. Kısa uygulama · Değişen tahminleri sayın

Mevcut Python blokları → [937–942](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/17-promptlama.qmd#L937-L942). Girdi hazırlığını bir kez göster. Aynı işlemi tekrarlayan blokları ana metinden uygulamaya taşı.

Aşağıdaki bağımsız Python örneği temsili verilerle çalıştırıldı. Kitaptaki deneylerin yerine geçmez. Okurdan çıktıyı görmeden önce tahmin iste.

```python
from collections import Counter

gold = [1, 0, 1, 0]
a = [1, 0, 0, 0]
b = [0, 0, 1, 0]
print(Counter((x == g, y == g) for g, x, y in zip(gold, a, b)))
```

Beklenen çıktı

```text
Counter({(True, True): 2, (True, False): 1, (False, True): 1})
```

İki istem aynı doğruluğu alıyor. Düzeltilen ve bozulan kayıtları kimlikleriyle listelet. Dört örnekten istatistiksel üstünlük çıkarma.

## 5. Mülakat ve saha kararı

Mevcut [mülakat kısmını](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/17-promptlama.qmd#L1061) koru. İlk soruyu gündelik örnekle cevaplat. Son soruda adayın kararını değiştirecek bir karşı örnek iste. [L1072](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/17-promptlama.qmd#L1072) ve [L1126](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/17-promptlama.qmd#L1126) bu iki düzenlemenin başlangıç noktalarıdır. Benzer soru varsa yeni sürümüyle birleştir. Şirket atfı ekleme. Aşağıdaki iki soru bu revizyon için özgün olarak hazırlandı. Cevapları kitapta açılır kutuda ver.

**1. Few-shot neden kötüleşti?**

İyi yanıtta aranacaklar → Örnek sırası, sınıf dengesi ve görev benzerliğini sabit bir doğrulama setinde tek tek değiştiririm.

**2. İstemi ne zaman sürümlersin?**

İyi yanıtta aranacaklar → Talimat, örnek, şablon, model ve çözümleme ayarlarını sonuçla birlikte kaydederim.

### Bölüm sonu uygulaması

[Sezgi kontrollerinde](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/17-promptlama.qmd#L949) okura önce kararını yazdır. [Alıştırmalarda](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/17-promptlama.qmd#L1273) aşağıdaki görevi ekle veya aynı hedefli bir alıştırmayla birleştir.

**Görev** · İki örneğin sırasını tersine çevirip farklılaşan kayıtları raporla.

**Başarı ölçütü** · Model, örnek içerikleri, çözümleme ve test satırları sabittir. İyileşen ve bozulan kayıtlar ayrı sayılır.

**Bağlantı** · 18’e çıktı sözleşmesi üzerinden bağla.

## 6. Okuru doğru kaynağa götür

[Daha derine](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/17-promptlama.qmd#L1317) kısmının başında bu kısa rotayı ver. Her bağlantıyı ilgili kavramın ilk uygulamasından da erişilebilir kıl. Uzun kaynak listesini ikinci katmanda koru.

- [GitHub · promptfoo/promptfoo](https://github.com/promptfoo/promptfoo) · promptfoo deposundan aynı girdide iki istemi sınayan bir yapı seç.
- [Makale · Language Models are Few-Shot Learners](https://arxiv.org/abs/2005.14165) · Few-shot deneyinde hangi bilgilerin bağlama konduğunu bul. *Önerilen bağlantı.*

Metin içindeki dayanaklardan `@reynolds2021prompt`, `@brown2020language`, `@min2022rethinking` için kanıtladıkları iddiayı koru. Yeni atıf gerekiyorsa önce ortak `en/references.bib` içinde mevcut anahtarı ara. İngilizce sürüme dokunmadan gerekli eklemeleri teslim notunda öner.

## 7. Teslim kontrolü

- [ ] İlk okumada gerekli kavramları birer Türkçe cümleyle tanımladın. Formül varsa birimi, bir sayısal adımı ve koşulu yazdın. İleri ayrıntıyı açmadan görev çözülebiliyor.
- [ ] `#sec-promptlama` ve kullanılan alt çapalar korunuyor. “Bölüm durumu” kutusundaki ölçüm kapsamı ve sürüm bilgisi yöntem notuna, dil bağlantısı sayfa sonuna taşındı.
- [ ] Yeni örnek, gerçek deney ve varsayım ayrı etiketlendi. Değişen girdiyle üretilen bütün sayılar yeniden hesaplandı veya açıkça bekleyen iş olarak ayrıldı.
- [ ] Kaynak depoda `make check` ve `quarto render tr` sonuçlarını, mobil görünümü ve değişen etkileşimleri raporla. Yapmadığın kontrolü geçti diye işaretleme. Ortak sözlük ve İngilizce eşleme ihtiyaçlarını ayrı listele.
