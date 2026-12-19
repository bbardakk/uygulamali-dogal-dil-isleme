# 25 · Bağlam Mühendisliği

**Türkçe revizyon talimatı · P1**  
[Yayımlanmış sayfa](https://bbardakk.github.io/uygulamali-dogal-dil-isleme/tr/chapters/25-baglam-muhendisligi.html) · [Quarto kaynağı](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/25-baglam-muhendisligi.qmd#L1) · İncelenen dosya sürümü `aa06aa4c79`

Yalnız `tr/chapters/25-baglam-muhendisligi.qmd` üzerinde Türkçe revizyon yap. Önce güncel kaynağı aç. Satırlar kaydıysa başlık ve çapa üzerinden eşleştir. İngilizce metni değiştirme. Kaynağa erişemiyorsan bu notlardan ölçüm veya özgün pasaj uydurma. Düzenlenmiş Quarto metnini ve kısa değişiklik dökümünü teslim et.

## 1. Okur neyi yapabilmeli?

Bağlamda tutulacak ve ihtiyaç olunca alınacak bilgiyi seçer. Ana okur bilgisayar mühendisliği öğrencisi veya uygulayıcı. Konuya başka bir alandan gelen okur da ilk örneği istatistik dersi almadan izleyebilmeli.

**Mevcut metne ilişkin karar** · Bütçe hesabını bu zorunlu koşulla aç. Türkçe haberlere ekilen olgular deneyinde sunucunun gerçek token sayısı ve kesilme kontrolü yayımlanmamış. Başarısızlıkları tek başına konuma bağlama. İlk kontrolün girdinin gerçekten modele ulaşıp ulaşmadığı olsun.

### Önerilen açılış

> Bir oda arıyorsunuz. Konuşma üç sayfa sürmüş, ilk mesajda “tekerlekli sandalye erişimi gerekli” yazıyor. Geçmişi kısaltırken bu cümlenin kaybolmadığını nasıl anlarsınız?

**Başlık düzeltmesi** · [L37](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/25-baglam-muhendisligi.qmd#L37) “Kapasite ve bütçe” → **Pencereye sığan her şeyi göndermeli miyiz?**

## 2. Ana metni bu sırayla kur

Satırlar mevcut kaynak dosyasını gösterir. Tabloyu yukarıdan aşağıya izle. Önce örneğe karar verdir, sonra kavramı adlandır. Her adımda yalnız bir yeni karar ekle.

| Sıra | Satırlar | Mevcut alt başlık | Yapılacak düzenleme |
|---:|---|---|---|
| 1 | [37–156](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/25-baglam-muhendisligi.qmd#L37-L156) | Kapasite ve bütçe | Girdi ve yanıt paylarını ayır |
| 2 | [403–506](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/25-baglam-muhendisligi.qmd#L403-L506) | Sıkıştırma: neyi tutmak, neyi özetlemek, neyi düşürmek | Sabit koşulları özetten çıkarıp ayrı sakla |
| 3 | [157–402](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/25-baglam-muhendisligi.qmd#L157-L402) | Uzun bağlam gerçekten bozuluyor mu? | Aynı bilgiyi başta, ortada ve sonda dene |
| 4 | [585–629](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/25-baglam-muhendisligi.qmd#L585-L629) | Tam zamanında erişim mi, önceden yükleme mi? | Güncel takvimi gerektiğinde yükle |

### Ayrıntıları yerleştir

| Satırlar | Mevcut alt başlık | Koru, kısalt veya taşı |
|---|---|---|
| [507–584](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/25-baglam-muhendisligi.qmd#L507-L584) | Yalıtım: uzmana temiz bir pencere verin | Uzman yalıtımını 28’e bağla |
| [630–665](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/25-baglam-muhendisligi.qmd#L630-L665) | Dış bellek olarak dosya sistemi | Dosya erişimini izinli örnekle sınırla |
| [666–708](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/25-baglam-muhendisligi.qmd#L666-L708) | Metin erişimi yetmediğinde | Yapısal sorguyu karşı örnek ver |
| [878–904](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/25-baglam-muhendisligi.qmd#L878-L904) | 2026 alet çantası | Araç listesi yerine seçim koşulu |
| [905–989](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/25-baglam-muhendisligi.qmd#L905-L989) | Lab: bir ajanın token kullanımını kaliteyi izleyerek kısın | Kısaltma sonrası kayıp ölç |

## 3. Görseli bir soruyu yanıtlayacak biçimde tasarla

Yatay çubukta kurallar, araçlar, geçmiş, kanıt ve yanıt payını göster. Önce ve sonra toplamları yaz. Koşulun yeri değişse de metni sabit tut. Sığmayan veri ile görüldüğü hâlde kullanılmayan veriyi iki ayrı panelde incele.

**Mevcut şekillerle ilişki** · [L343](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/25-baglam-muhendisligi.qmd#L343) İki biçim: hangisini göreceğiniz göreve bağlı. Aynı soruyu yanıtlayan şekli yerinde iyileştir. Yeni şekil gerekiyorsa mevcut figür numaralarını ve bağlantılarını koru.

Ölçü ve etiketler okunur kalsın. Şemayı SVG, veri grafiğini hesaplanan değerlerle üret. Rengi tek ayırt edici işaret yapma. Dar ekranda ve koyu temada sınayıp görselin sonucunu Türkçe alternatif metinle aktar.

## 4. Kısa uygulama · Kalan alanı hesaplayın

Bu örneği ana metnin akışına göre bir “Kendin dene” kutusunda veya çözümde kullan. Ana fikri anlamak için Python çalıştırmak gerekmesin.

Aşağıdaki bağımsız Python örneği temsili verilerle çalıştırıldı. Kitaptaki deneylerin yerine geçmez. Okurdan çıktıyı görmeden önce tahmin iste.

```python
limit = 4096
for gecmis in (2500, 1000):
    print(limit - sum([400, 600, gecmis, 800]))
```

Beklenen çıktı

```text
-204
1296
```

400 kural, 600 araç, 800 yanıt için ayrıldı. Negatif sonuçta sessiz kesme yapma. Mesaj biçimlendirme yükünü gerçek sayaçta ekle.

## 5. Mülakat ve saha kararı

Mevcut [mülakat kısmını](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/25-baglam-muhendisligi.qmd#L799) koru. İlk soruyu gündelik örnekle cevaplat. Son soruda adayın kararını değiştirecek bir karşı örnek iste. [L812](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/25-baglam-muhendisligi.qmd#L812) ve [L861](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/25-baglam-muhendisligi.qmd#L861) bu iki düzenlemenin başlangıç noktalarıdır. Benzer soru varsa yeni sürümüyle birleştir. Şirket atfı ekleme. Aşağıdaki iki soru bu revizyon için özgün olarak hazırlandı. Cevapları kitapta açılır kutuda ver.

**1. Bağlamı yarıya indirmek başarı mı?**

İyi yanıtta aranacaklar → Kritik kısıtların korunmasını, toplam çağrı maliyetini ve çözüm oranını ölçerim.

**2. Ortadaki bilgi kayboldu. Modeli suçlar mısın?**

İyi yanıtta aranacaklar → Önce nihai girdi, kesme politikası ve token sayısını doğrular, sonra konumu kontrollü değiştiririm.

### Bölüm sonu uygulaması

[Sezgi kontrollerinde](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/25-baglam-muhendisligi.qmd#L709) okura önce kararını yazdır. [Alıştırmalarda](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/25-baglam-muhendisligi.qmd#L990) aşağıdaki görevi ekle veya aynı hedefli bir alıştırmayla birleştir.

**Görev** · Sekiz turluk görüşmeyi özetle. Sonra erişilebilirlik koşulunu ölçen tek test yaz.

**Başarı ölçütü** · Koşul açık biçimde kalır ve uygun olmayan seçenek elenir. Salt metin kısalığı puan değildir.

**Bağlantı** · 26’da oturum sınırını aşan tercihe geç.

## 6. Okuru doğru kaynağa götür

[Daha derine](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/25-baglam-muhendisligi.qmd#L1019) kısmının başında bu kısa rotayı ver. Her bağlantıyı ilgili kavramın ilk uygulamasından da erişilebilir kıl. Uzun kaynak listesini ikinci katmanda koru.

- [GitHub · NVIDIA/RULER](https://github.com/NVIDIA/RULER) · RULER görevlerinde uzunluk ile görev biçimini ayır.
- [GitHub · adobe-research/NoLiMa](https://github.com/adobe-research/NoLiMa) · NoLiMa deposundan sözcük eşleşmesi zayıf bir örnek seç.

Metin içindeki dayanaklardan `@hong2025contextrot`, `@modarressi2025nolima`, `@hsieh2024ruler` için kanıtladıkları iddiayı koru. Yeni atıf gerekiyorsa önce ortak `en/references.bib` içinde mevcut anahtarı ara. İngilizce sürüme dokunmadan gerekli eklemeleri teslim notunda öner.

## 7. Teslim kontrolü

- [ ] İlk okumada gerekli kavramları birer Türkçe cümleyle tanımladın. Formül varsa birimi, bir sayısal adımı ve koşulu yazdın. İleri ayrıntıyı açmadan görev çözülebiliyor.
- [ ] `#sec-baglam-muhendisligi` ve kullanılan alt çapalar korunuyor. “Bölüm durumu” kutusundaki ölçüm kapsamı ve sürüm bilgisi yöntem notuna, dil bağlantısı sayfa sonuna taşındı.
- [ ] Yeni örnek, gerçek deney ve varsayım ayrı etiketlendi. Değişen girdiyle üretilen bütün sayılar yeniden hesaplandı veya açıkça bekleyen iş olarak ayrıldı.
- [ ] Kaynak depoda `make check` ve `quarto render tr` sonuçlarını, mobil görünümü ve değişen etkileşimleri raporla. Yapmadığın kontrolü geçti diye işaretleme. Ortak sözlük ve İngilizce eşleme ihtiyaçlarını ayrı listele.
