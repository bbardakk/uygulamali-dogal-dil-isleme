# 18 · Kod Çözme ve Yapılandırılmış Çıktı

**Türkçe revizyon talimatı · P1**  
[Yayımlanmış sayfa](https://bbardakk.github.io/uygulamali-dogal-dil-isleme/tr/chapters/18-cozumleme.html) · [Quarto kaynağı](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/18-cozumleme.qmd#L1) · İncelenen dosya sürümü `829ab0b828`

Yalnız `tr/chapters/18-cozumleme.qmd` üzerinde Türkçe revizyon yap. Önce güncel kaynağı aç. Satırlar kaydıysa başlık ve çapa üzerinden eşleştir. İngilizce metni değiştirme. Kaynağa erişemiyorsan bu notlardan ölçüm veya özgün pasaj uydurma. Düzenlenmiş Quarto metnini ve kısa değişiklik dökümünü teslim et.

## 1. Okur neyi yapabilmeli?

Sözdizimi, alan tipi ve alanın doğruluğu için ayrı test kurar. Ana okur bilgisayar mühendisliği öğrencisi veya uygulayıcı. Konuya başka bir alandan gelen okur da ilk örneği istatistik dersi almadan izleyebilmeli.

**Mevcut metne ilişkin karar** · Açılışta yarım JSON, yanlış tip ve doğru tipte yanlış değer içeren üç çıktı göster. Logit tanımına daha sonra geç. İki modelin kısıtlı üretim deneyini isimleri ve örneklemiyle koru. Sıcaklık ile şema kısıtının iki ayrı işlem olduğunu anlat.

### Önerilen açılış

> “İki bilet istiyorum.” Sistem düzgün biçimlendirilmiş bir kayıt verdi ve adet alanına 20 yazdı. Ayrıştırıcı bu kaydı kabul etti. Hangi kontrol hâlâ eksik?

**Başlık düzeltmesi** · [L369](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/18-cozumleme.qmd#L369) “Kısıtlı kod çözme” → **Modelin yazabileceklerini nasıl sınırlarız?**

## 2. Ana metni bu sırayla kur

Satırlar mevcut kaynak dosyasını gösterir. Tabloyu yukarıdan aşağıya izle. Önce örneğe karar verdir, sonra kavramı adlandır. Her adımda yalnız bir yeni karar ekle.

| Sıra | Satırlar | Mevcut alt başlık | Yapılacak düzenleme |
|---:|---|---|---|
| 1 | [56–301](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/18-cozumleme.qmd#L56-L301) | Greedy, beam, sıcaklık, top-k / top-p / min-p | Üç adaylı dağılımı değiştir |
| 2 | [369–647](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/18-cozumleme.qmd#L369-L647) | Kısıtlı kod çözme | İzinli devamları sınırla |
| 3 | [648–703](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/18-cozumleme.qmd#L648-L703) | Araç argümanlarını güvenilir kılmak | Alan ve iş kuralını doğrula |
| 4 | [1015–1056](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/18-cozumleme.qmd#L1015-L1056) | Akış ve artımlı ayrıştırma | Tamamlanmamış çıktıyı beklet |
| 5 | [704–1014](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/18-cozumleme.qmd#L704-L1014) | Logprob'lar, güven ve çekimserlik | Emin olmayan örneği insana aktar |

### Ayrıntıları yerleştir

| Satırlar | Mevcut alt başlık | Koru, kısalt veya taşı |
|---|---|---|
| [56–301](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/18-cozumleme.qmd#L56-L301) | Greedy, beam, sıcaklık, top-k / top-p / min-p | Beam ve min-p ayrıntılarını ikinci okumaya al |
| [302–368](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/18-cozumleme.qmd#L302-L368) | Tekrar ve yozlaşma | Tekrar örneğini tek paragrafta tut |
| [1240–1268](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/18-cozumleme.qmd#L1240-L1268) | 2026 alet çantası | Kitaplıkları kullanımına göre ayır |
| [1269–1337](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/18-cozumleme.qmd#L1269-L1337) | Lab: biçim hatalarını kısıtlı üretimle azaltan bir bilgi çıkarma hattı | Biçim ve anlam hata oranlarını ayrı raporlat |

## 3. Görseli bir soruyu yanıtlayacak biçimde tasarla

JSON gramer şeklinde aynı adımın öncesi ve sonrasını göster. Biçimce izinli 2 ve 20 yan yana kalsın. İkinci denetimde kaynak mesajla uyuşmayan 20 elensin. Okur hangi aşamanın model dışında olduğunu söylesin.

**Mevcut şekillerle ilişki** · [L408](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/18-cozumleme.qmd#L408) Temsili bir adımda, boşluksuz JSON gramerinin izin verdiği devamlar · [L912](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/18-cozumleme.qmd#L912) Kötü kalibre, doğru sıralanmış — ve ikinci kısım sayesinde kullanışlı. Aynı soruyu yanıtlayan şekli yerinde iyileştir. Yeni şekil gerekiyorsa mevcut figür numaralarını ve bağlantılarını koru.

**Etkileşim denetimi** · [`temperature`](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/18-cozumleme.qmd#L132), [`topK`](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/18-cozumleme.qmd#L136), [`topP`](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/18-cozumleme.qmd#L140). Her girişte varsayılanı ve bir uç durumu dene. Metinde ilk tıklamadan önce bir tahmin, sonrasında gözlenen farkın açıklaması bulunsun.

Ölçü ve etiketler okunur kalsın. Şemayı SVG, veri grafiğini hesaplanan değerlerle üret. Rengi tek ayırt edici işaret yapma. Dar ekranda ve koyu temada sınayıp görselin sonucunu Türkçe alternatif metinle aktar.

## 4. Kısa uygulama · Geçerli kaydı sınayın

Bu örneği ana metnin akışına göre bir “Kendin dene” kutusunda veya çözümde kullan. Ana fikri anlamak için Python çalıştırmak gerekmesin.

Aşağıdaki bağımsız Python örneği temsili verilerle çalıştırıldı. Kitaptaki deneylerin yerine geçmez. Okurdan çıktıyı görmeden önce tahmin iste.

```python
import json

for raw in ['{"adet":2}', '{"adet":20}', '{"adet":true}']:
    x = json.loads(raw)["adet"]
    print(type(x) is int, type(x) is int and x == 2)
```

Beklenen çıktı

```text
True True
True False
False False
```

Burada 2, insanın belirlediği beklenen alan değeri. Üretimde doğru değerin kendiliğinden bilindiğini varsayma. bool ile int ayrımını tartış.

## 5. Mülakat ve saha kararı

Mevcut [mülakat kısmını](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/18-cozumleme.qmd#L1157) koru. İlk soruyu gündelik örnekle cevaplat. Son soruda adayın kararını değiştirecek bir karşı örnek iste. [L1168](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/18-cozumleme.qmd#L1168) ve [L1229](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/18-cozumleme.qmd#L1229) bu iki düzenlemenin başlangıç noktalarıdır. Benzer soru varsa yeni sürümüyle birleştir. Şirket atfı ekleme. Aşağıdaki iki soru bu revizyon için özgün olarak hazırlandı. Cevapları kitapta açılır kutuda ver.

**1. Sıcaklığı sıfıra yaklaştırınca şema garanti mi?**

İyi yanıtta aranacaklar → En yüksek puanlı devam da geçersiz olabilir. Kısıt ve son doğrulama ayrı gerekir.

**2. Akışta ilk geçerli alan gelince işlem yapar mısın?**

İyi yanıtta aranacaklar → Tamamlanma, tip, yetki ve onay kontrollerini beklerim. Yarım çıktıyı yalnız önizleme olarak kullanırım.

### Bölüm sonu uygulaması

[Sezgi kontrollerinde](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/18-cozumleme.qmd#L1057) okura önce kararını yazdır. [Alıştırmalarda](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/18-cozumleme.qmd#L1338) aşağıdaki görevi ekle veya aynı hedefli bir alıştırmayla birleştir.

**Görev** · Eksik alan, yanlış tip ve yanlış adet için beklenen sonucu yaz.

**Başarı ölçütü** · Ayrıştırma, şema ve iş kuralının hangi hatayı yakaladığı belirtilir. Geçerli JSON doğruluğu tek başına göstermez.

**Bağlantı** · 24’te aynı alanı araç argümanı olarak doğrula.

## 6. Okuru doğru kaynağa götür

[Daha derine](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/18-cozumleme.qmd#L1355) kısmının başında bu kısa rotayı ver. Her bağlantıyı ilgili kavramın ilk uygulamasından da erişilebilir kıl. Uzun kaynak listesini ikinci katmanda koru.

- [Hugging Face · how-to-generate](https://huggingface.co/blog/how-to-generate) · Hugging Face üretim anlatımında greedy ile örneklemeyi karşılaştır.
- [GitHub · dottxt-ai/outlines](https://github.com/dottxt-ai/outlines) · Outlines deposunda izin verilen çıktı biçimlerini incele.

Metin içindeki dayanaklardan `@holtzman2020curious`, `@nguyen2024minp`, `@keskar2019ctrl` için kanıtladıkları iddiayı koru. Yeni atıf gerekiyorsa önce ortak `en/references.bib` içinde mevcut anahtarı ara. İngilizce sürüme dokunmadan gerekli eklemeleri teslim notunda öner.

## 7. Teslim kontrolü

- [ ] İlk okumada gerekli kavramları birer Türkçe cümleyle tanımladın. Formül varsa birimi, bir sayısal adımı ve koşulu yazdın. İleri ayrıntıyı açmadan görev çözülebiliyor.
- [ ] `#sec-cozumleme` ve kullanılan alt çapalar korunuyor. “Bölüm durumu” kutusundaki ölçüm kapsamı ve sürüm bilgisi yöntem notuna, dil bağlantısı sayfa sonuna taşındı.
- [ ] Yeni örnek, gerçek deney ve varsayım ayrı etiketlendi. Değişen girdiyle üretilen bütün sayılar yeniden hesaplandı veya açıkça bekleyen iş olarak ayrıldı.
- [ ] Kaynak depoda `make check` ve `quarto render tr` sonuçlarını, mobil görünümü ve değişen etkileşimleri raporla. Yapmadığın kontrolü geçti diye işaretleme. Ortak sözlük ve İngilizce eşleme ihtiyaçlarını ayrı listele.
