# 34 · Ajanlar için Gözlemlenebilirlik

**Türkçe revizyon talimatı · P1**  
[Yayımlanmış sayfa](https://bbardakk.github.io/uygulamali-dogal-dil-isleme/tr/chapters/34-gozlemlenebilirlik.html) · [Quarto kaynağı](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/34-gozlemlenebilirlik.qmd#L1) · İncelenen dosya sürümü `bf8afec47c`

Yalnız `tr/chapters/34-gozlemlenebilirlik.qmd` üzerinde Türkçe revizyon yap. Önce güncel kaynağı aç. Satırlar kaydıysa başlık ve çapa üzerinden eşleştir. İngilizce metni değiştirme. Kaynağa erişemiyorsan bu notlardan ölçüm veya özgün pasaj uydurma. Düzenlenmiş Quarto metnini ve kısa değişiklik dökümünü teslim et.

## 1. Okur neyi yapabilmeli?

İz kayıtlarıyla iş sonucunu ilişkilendirir. Ana okur bilgisayar mühendisliği öğrencisi veya uygulayıcı. Konuya başka bir alandan gelen okur da ilk örneği istatistik dersi almadan izleyebilmeli.

**Mevcut metne ilişkin karar** · “Bir şikâyetten arızalı span’e” vakasını önce göster. Beş koşuluk ölçümde iz boyutunu depolama faturasıyla karıştırma. Alan adları için kullanılan OpenTelemetry sürümünü ve deneysel kısımları ayır. “Arıza” burada genel yazılım terimi, sektörel örnek sayma.

### Önerilen açılış

> Kullanıcı “İadem nerede?” diye sordu. Ekranda hata yok, bütün çağrılar başarılı, cevap yine yanlış. Hangi kaydın peşinden gidersiniz?

**Başlık düzeltmesi** · [L534](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/34-gozlemlenebilirlik.qmd#L534) “Bir şikâyetten arızalı span'e” → **Bir kullanıcı şikâyetini hangi işleme kadar izleyebiliriz?**

## 2. Ana metni bu sırayla kur

Satırlar mevcut kaynak dosyasını gösterir. Tabloyu yukarıdan aşağıya izle. Önce örneğe karar verdir, sonra kavramı adlandır. Her adımda yalnız bir yeni karar ekle.

| Sıra | Satırlar | Mevcut alt başlık | Yapılacak düzenleme |
|---:|---|---|---|
| 1 | [534–564](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/34-gozlemlenebilirlik.qmd#L534-L564) | Bir şikâyetten arızalı span'e | Şikâyet ve kurgusal istek kimliği |
| 2 | [37–103](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/34-gozlemlenebilirlik.qmd#L37-L103) | Bir ajan izi, üç farkla, bir dağıtık izdir | Kök iz ve alt işlemler |
| 3 | [264–355](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/34-gozlemlenebilirlik.qmd#L264-L355) | Hiyerarşi ve her kimliğin hangi düzeyde kaydedileceği | Konuşma, koşu ve çağrı kimliği |
| 4 | [584–623](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/34-gozlemlenebilirlik.qmd#L584-L623) | Telemetride hassas veri | Kayda girmemesi gereken veriler |
| 5 | [356–461](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/34-gozlemlenebilirlik.qmd#L356-L461) | Bir iz neye mal olur | Boyut hesabı |
| 6 | [462–533](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/34-gozlemlenebilirlik.qmd#L462-L533) | Maliyeti kullanıcıya, takıma ve özelliğe bağlamak | Maliyet ilişkilendirme |

### Ayrıntıları yerleştir

| Satırlar | Mevcut alt başlık | Koru, kısalt veya taşı |
|---|---|---|
| [104–263](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/34-gozlemlenebilirlik.qmd#L104-L263) | Uzlaşımlar ve ne kadarının oturmuş olduğu | Alan adı kataloğunu katla |
| [565–583](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/34-gozlemlenebilirlik.qmd#L565-L583) | OpenTelemetry'nin kapsamadıkları | Ürün sonucunu ayrı olayla ölç |
| [823–855](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/34-gozlemlenebilirlik.qmd#L823-L855) | 2026 alet çantası | Araçları işlev tablosuna taşı |
| [856–932](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/34-gozlemlenebilirlik.qmd#L856-L932) | Lab: ajan izini kurun ve bir arızayı izlerden başlayarak araştırın | Başarılı durum kodlu hatayı buldur |

## 3. Görseli bir soruyu yanıtlayacak biçimde tasarla

Mevcut span ağacını sağda süre çubuklarıyla hizala. İki paralel çağrı aynı anda başlasın. Birinin yanlış sipariş döndürdüğünü kurgusal referansla işaretle. Ham müşteri mesajı göstermeden sorunlu alt işlemi buldur.

**Mevcut şekillerle ilişki** · [L277](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/34-gozlemlenebilirlik.qmd#L277) Bir ajan koşusu, span'ler olarak. Aynı soruyu yanıtlayan şekli yerinde iyileştir. Yeni şekil gerekiyorsa mevcut figür numaralarını ve bağlantılarını koru.

Ölçü ve etiketler okunur kalsın. Şemayı SVG, veri grafiğini hesaplanan değerlerle üret. Rengi tek ayırt edici işaret yapma. Dar ekranda ve koyu temada sınayıp görselin sonucunu Türkçe alternatif metinle aktar.

## 4. Kısa uygulama · Paralel süreyi okuyun

Bu örneği ana metnin akışına göre bir “Kendin dene” kutusunda veya çözümde kullan. Ana fikri anlamak için Python çalıştırmak gerekmesin.

Aşağıdaki bağımsız Python örneği temsili verilerle çalıştırıldı. Kitaptaki deneylerin yerine geçmez. Okurdan çıktıyı görmeden önce tahmin iste.

```python
spans = [("arama", 0, 80), ("kural", 0, 50), ("yanıt", 80, 120)]
print(
    sum(b - a for _, a, b in spans),
    max(b for _, a, b in spans) - min(a for _, a, b in spans),
)
```

Beklenen çıktı

```text
170 120
```

Tüm değerler milisaniye. İç süre toplamıyla duvar saati ayrılır. Kök işlem süresini çocuklara yeniden ekleme.

## 5. Mülakat ve saha kararı

Mevcut [mülakat kısmını](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/34-gozlemlenebilirlik.qmd#L743) koru. İlk soruyu gündelik örnekle cevaplat. Son soruda adayın kararını değiştirecek bir karşı örnek iste. [L756](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/34-gozlemlenebilirlik.qmd#L756) ve [L809](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/34-gozlemlenebilirlik.qmd#L809) bu iki düzenlemenin başlangıç noktalarıdır. Benzer soru varsa yeni sürümüyle birleştir. Şirket atfı ekleme. Aşağıdaki iki soru bu revizyon için özgün olarak hazırlandı. Cevapları kitapta açılır kutuda ver.

**1. Bütün span’ler başarılı, kullanıcı mutsuz. Ne eksik?**

İyi yanıtta aranacaklar → Dış sistemdeki görev sonucu ve doğruluk sinyalini aynı koşu kimliğiyle ilişkilendiririm.

**2. İz maliyetini nasıl azaltırsın?**

İyi yanıtta aranacaklar → Alanları sınırlar, hassas veriyi kayıttan önce ayıklar, nadir hata örneklerinin korunmasını ayrıca denetlerim.

### Bölüm sonu uygulaması

[Sezgi kontrollerinde](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/34-gozlemlenebilirlik.qmd#L624) okura önce kararını yazdır. [Alıştırmalarda](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/34-gozlemlenebilirlik.qmd#L933) aşağıdaki görevi ekle veya aynı hedefli bir alıştırmayla birleştir.

**Görev** · Bir konuşmada iki koşu ve her birinde üç araç var. Kaç farklı kimlik düzeyi gerekir?

**Başarı ölçütü** · Konuşma, koşu ve araç çağrısı ayrı tutulur. Aynı koşuya ait olaylar ham mesaj olmadan bağlanır.

**Bağlantı** · 35’te tek şikâyeti sürüm testine dönüştür.

## 6. Okuru doğru kaynağa götür

[Daha derine](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/34-gozlemlenebilirlik.qmd#L967) kısmının başında bu kısa rotayı ver. Her bağlantıyı ilgili kavramın ilk uygulamasından da erişilebilir kıl. Uzun kaynak listesini ikinci katmanda koru.

- [Traces | OpenTelemetry](https://opentelemetry.io/docs/concepts/signals/traces/) · OpenTelemetry’de iz ve alt işlem ilişkisini incele.
- [Sampling | OpenTelemetry](https://opentelemetry.io/docs/concepts/sampling/) · Örnekleme belgesinde hangi kayıtların kaybolabileceğini tartış.

Bu bölümdeki dış bağlantıları yalnızca genel okuma listesinde bırakma. Sürüme bağlı bir iddia için ilgili belgeyi, örnek hesap için varsayımları hemen yanında göster.

## 7. Teslim kontrolü

- [ ] İlk okumada gerekli kavramları birer Türkçe cümleyle tanımladın. Formül varsa birimi, bir sayısal adımı ve koşulu yazdın. İleri ayrıntıyı açmadan görev çözülebiliyor.
- [ ] `#sec-gozlemlenebilirlik` ve kullanılan alt çapalar korunuyor. “Bölüm durumu” kutusundaki ölçüm kapsamı ve sürüm bilgisi yöntem notuna, dil bağlantısı sayfa sonuna taşındı.
- [ ] Yeni örnek, gerçek deney ve varsayım ayrı etiketlendi. Değişen girdiyle üretilen bütün sayılar yeniden hesaplandı veya açıkça bekleyen iş olarak ayrıldı.
- [ ] Kaynak depoda `make check` ve `quarto render tr` sonuçlarını, mobil görünümü ve değişen etkileşimleri raporla. Yapmadığın kontrolü geçti diye işaretleme. Ortak sözlük ve İngilizce eşleme ihtiyaçlarını ayrı listele.
