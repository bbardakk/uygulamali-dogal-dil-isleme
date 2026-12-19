# 33 · Dağıtım Topolojileri ve Güvenilirlik

**Türkçe revizyon talimatı · P0**  
[Yayımlanmış sayfa](https://bbardakk.github.io/uygulamali-dogal-dil-isleme/tr/chapters/33-dagitim-guvenilirlik.html) · [Quarto kaynağı](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/33-dagitim-guvenilirlik.qmd#L1) · İncelenen dosya sürümü `19f247a932`

Yalnız `tr/chapters/33-dagitim-guvenilirlik.qmd` üzerinde Türkçe revizyon yap. Önce güncel kaynağı aç. Satırlar kaydıysa başlık ve çapa üzerinden eşleştir. İngilizce metni değiştirme. Kaynağa erişemiyorsan bu notlardan ölçüm veya özgün pasaj uydurma. Düzenlenmiş Quarto metnini ve kısa değişiklik dökümünü teslim et.

## 1. Okur neyi yapabilmeli?

Ağ hatasından sonra güvenli devamı tasarlar. Ana okur bilgisayar mühendisliği öğrencisi veya uygulayıcı. Konuya başka bir alandan gelen okur da ilk örneği istatistik dersi almadan izleyebilmeli.

**Mevcut metne ilişkin karar** · ArizaBildirimi, ariza-bildirimi ve pump_repair_team geçen yerleri birlikte ele al. Öğretici kodu RezervasyonBildirimi yap. 72 çağrıda ölçülen argüman değişimi gerçek çift işlem oranı değildir. Pompa girdisi ve çıktısı değişecekse deney yeniden koşulana kadar eski ölçümü ayrı koru. Çalışan iş akışının kimliklerini geriye dönük değiştirmeyi önerme.

**Örnek değişikliğinin izleri** · [L203](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/33-dagitim-guvenilirlik.qmd#L203), [L233](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/33-dagitim-guvenilirlik.qmd#L233), [L236](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/33-dagitim-guvenilirlik.qmd#L236), [L272](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/33-dagitim-guvenilirlik.qmd#L272), [L279](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/33-dagitim-guvenilirlik.qmd#L279), [L395](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/33-dagitim-guvenilirlik.qmd#L395), [L521](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/33-dagitim-guvenilirlik.qmd#L521), [L671](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/33-dagitim-guvenilirlik.qmd#L671), [L998](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/33-dagitim-guvenilirlik.qmd#L998). Bunlar başlangıç noktaları. İlgili OJS, tablo, resim alt yazısı, kod ve çözümde eski örneğin kalan parçalarını ayrıca ara.

**İfade doğruluğu** · 272–288’deki sekiz bağımsız üretim beş farklı alıcı önerdi. “Farklı bir eylem gerçekleştirdi” yerine “Aynı görevle yeniden çağrılan model farklı alıcılar önerdi” yaz. Model çıktısı, uygulama kararı ve dış etkiyi üç ayrı satırda tut.

### Önerilen açılış

> Biletiniz ayrıldı fakat ağ kesildi. Ekranda “tekrar dene” yazıyor. Düğmeye basınca ikinci bir bilet almamak için sistem ilk denemeden neyi hatırlamalı?

**Başlık düzeltmesi** · [L374](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/33-dagitim-guvenilirlik.qmd#L374) “Idempotency (tekrar güvenliği) anahtarları ve anahtarın nereden geldiği” → **Bir işlem iki kez yürütülürse ne olur?**

## 2. Ana metni bu sırayla kur

Satırlar mevcut kaynak dosyasını gösterir. Tabloyu yukarıdan aşağıya izle. Önce örneğe karar verdir, sonra kavramı adlandır. Her adımda yalnız bir yeni karar ekle.

| Sıra | Satırlar | Mevcut alt başlık | Yapılacak düzenleme |
|---:|---|---|---|
| 1 | [231–373](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/33-dagitim-guvenilirlik.qmd#L231-L373) | Bir adımı yeniden denemek, bir isteği yeniden denemek değildir | Yanıt kaybıyla başla |
| 2 | [374–468](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/33-dagitim-guvenilirlik.qmd#L374-L468) | Idempotency (tekrar güvenliği) anahtarları ve anahtarın nereden geldiği | Tek mantıksal işleme sabit anahtar ver |
| 3 | [64–115](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/33-dagitim-guvenilirlik.qmd#L64-L115) | Konuşma nerede yaşıyor | Oturum ve işlem durumunu ayır |
| 4 | [116–145](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/33-dagitim-guvenilirlik.qmd#L116-L145) | Bir isteğin ömrünü aşan ajanlar | Uzun işte kesintiyi göster |
| 5 | [146–230](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/33-dagitim-guvenilirlik.qmd#L146-L230) | Dayanıklı yürütme ve tekrar oynatmanın kodunuzdan istedikleri | Tekrar oynatma ile dış etkiyi ayır |
| 6 | [469–505](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/33-dagitim-guvenilirlik.qmd#L469-L505) | Telafi: gönderilmiş e-posta geri alınamaz | Telafinin sınırı |
| 7 | [506–538](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/33-dagitim-guvenilirlik.qmd#L506-L538) | Her ajanın ihtiyaç duyduğu üç tavan | Üç tavanı koy |

### Ayrıntıları yerleştir

| Satırlar | Mevcut alt başlık | Koru, kısalt veya taşı |
|---|---|---|
| [34–63](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/33-dagitim-guvenilirlik.qmd#L34-L63) | Ajan gerçekte nerede koşuyor | Barındırma seçeneklerini karardan sonra ver |
| [539–617](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/33-dagitim-guvenilirlik.qmd#L539-L617) | Bir değişikliği yayına almak: sürümler, kanaryalar ve geri alma | Kanarya ve geri dönüşü 35’e bağla |
| [827–855](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/33-dagitim-guvenilirlik.qmd#L827-L855) | 2026 alet çantası | Çatıları ihtiyaca göre daralt |
| [856–928](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/33-dagitim-guvenilirlik.qmd#L856-L928) | Lab: bir adımı güvenle yeniden denenebilir kılın | Aynı niyet ile yeni niyeti ayrı test et |

## 3. Görseli bir soruyu yanıtlayacak biçimde tasarla

İstemci ve rezervasyon hizmeti arasında ilk yazmayı, kaybolan yanıtı ve aynı anahtarla tekrarı çiz. Son sütunda kayıt sayısı 1 kalsın. Yeni bir kullanıcı isteği için farklı anahtar ve ikinci kayıt göster.

Ölçü ve etiketler okunur kalsın. Şemayı SVG, veri grafiğini hesaplanan değerlerle üret. Rengi tek ayırt edici işaret yapma. Dar ekranda ve koyu temada sınayıp görselin sonucunu Türkçe alternatif metinle aktar.

## 4. Kısa uygulama · İşlem kimliğini koruyun

Mevcut Python blokları → [190–208](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/33-dagitim-guvenilirlik.qmd#L190-L208). Girdi hazırlığını bir kez göster. Aynı işlemi tekrarlayan blokları ana metinden uygulamaya taşı.

Aşağıdaki bağımsız Python örneği temsili verilerle çalıştırıldı. Kitaptaki deneylerin yerine geçmez. Okurdan çıktıyı görmeden önce tahmin iste.

```python
kayit = {}
for key in ["R1", "R1", "R2"]:
    if key not in kayit:
        kayit[key] = len(kayit) + 1
    print(key, kayit[key])
```

Beklenen çıktı

```text
R1 1
R1 1
R2 2
```

Tek süreçli temsil. Üretimde eşzamanlılık, kalıcı benzersizlik ve aynı anahtarla farklı içerik reddi ayrıca gerekli. Sözlük tek başına yeterli olmaz.

## 5. Mülakat ve saha kararı

Mevcut [mülakat kısmını](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/33-dagitim-guvenilirlik.qmd#L735) koru. İlk soruyu gündelik örnekle cevaplat. Son soruda adayın kararını değiştirecek bir karşı örnek iste. [L748](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/33-dagitim-guvenilirlik.qmd#L748) ve [L816](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/33-dagitim-guvenilirlik.qmd#L816) bu iki düzenlemenin başlangıç noktalarıdır. Benzer soru varsa yeni sürümüyle birleştir. Şirket atfı ekleme. Aşağıdaki iki soru bu revizyon için özgün olarak hazırlandı. Cevapları kitapta açılır kutuda ver.

**1. Anahtarı modelin ürettiği argümanlardan çıkarır mısın?**

İyi yanıtta aranacaklar → Aynı niyet farklı metinle üretilebilir. Yetkili uygulama mantıksal işlem kimliğini saklamalı.

**2. Zaman aşımı başarısızlık mı?**

İyi yanıtta aranacaklar → Sonuç bilinmiyor olabilir. Durumu sorgular veya karşı tarafın tekrar güvenliği sözleşmesini kullanırım.

### Bölüm sonu uygulaması

[Sezgi kontrollerinde](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/33-dagitim-guvenilirlik.qmd#L618) okura önce kararını yazdır. [Alıştırmalarda](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/33-dagitim-guvenilirlik.qmd#L929) aşağıdaki görevi ekle veya aynı hedefli bir alıştırmayla birleştir.

**Görev** · Aynı anahtarla bu kez farklı oda numarası geldi. Önceki başarıyı döndürür müsün?

**Başarı ölçütü** · İçerik uyuşmazlığı açıkça reddedilir veya çözülür. Yeni niyet yeni anahtar gerektirir.

**Bağlantı** · 34’te aynı mantıksal işleme ait denemeleri ilişkilendir.

## 6. Okuru doğru kaynağa götür

[Daha derine](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/33-dagitim-guvenilirlik.qmd#L977) kısmının başında bu kısa rotayı ver. Her bağlantıyı ilgili kavramın ilk uygulamasından da erişilebilir kıl. Uzun kaynak listesini ikinci katmanda koru.

- [AWS · Making retries safe with idempotent APIs](https://aws.amazon.com/builders-library/making-retries-safe-with-idempotent-APIs/) · AWS Builders’ Library yazısında istemci niyetini ve tekrarı incele.
- [Stripe · Idempotent requests](https://docs.stripe.com/api/idempotent_requests) · Stripe API kılavuzunda anahtarın yeniden kullanım koşullarını bul.

Metin içindeki dayanaklardan `@he2025nondeterminism` için kanıtladıkları iddiayı koru. Yeni atıf gerekiyorsa önce ortak `en/references.bib` içinde mevcut anahtarı ara. İngilizce sürüme dokunmadan gerekli eklemeleri teslim notunda öner.

## 7. Teslim kontrolü

- [ ] İlk okumada gerekli kavramları birer Türkçe cümleyle tanımladın. Formül varsa birimi, bir sayısal adımı ve koşulu yazdın. İleri ayrıntıyı açmadan görev çözülebiliyor.
- [ ] `#sec-dagitim` ve kullanılan alt çapalar korunuyor. “Bölüm durumu” kutusundaki ölçüm kapsamı ve sürüm bilgisi yöntem notuna, dil bağlantısı sayfa sonuna taşındı.
- [ ] Yeni örnek, gerçek deney ve varsayım ayrı etiketlendi. Değişen girdiyle üretilen bütün sayılar yeniden hesaplandı veya açıkça bekleyen iş olarak ayrıldı.
- [ ] Kaynak depoda `make check` ve `quarto render tr` sonuçlarını, mobil görünümü ve değişen etkileşimleri raporla. Yapmadığın kontrolü geçti diye işaretleme. Ortak sözlük ve İngilizce eşleme ihtiyaçlarını ayrı listele.
