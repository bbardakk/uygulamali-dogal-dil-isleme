# 24 · API Tasarımı Olarak Araç Tasarımı

**Türkçe revizyon talimatı · P1**  
[Yayımlanmış sayfa](https://bbardakk.github.io/uygulamali-dogal-dil-isleme/tr/chapters/24-arac-tasarimi.html) · [Quarto kaynağı](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/24-arac-tasarimi.qmd#L1) · İncelenen dosya sürümü `698512ebb9`

Yalnız `tr/chapters/24-arac-tasarimi.qmd` üzerinde Türkçe revizyon yap. Önce güncel kaynağı aç. Satırlar kaydıysa başlık ve çapa üzerinden eşleştir. İngilizce metni değiştirme. Kaynağa erişemiyorsan bu notlardan ölçüm veya özgün pasaj uydurma. Düzenlenmiş Quarto metnini ve kısa değişiklik dökümünü teslim et.

## 1. Okur neyi yapabilmeli?

Yanlış araç seçimiyle doğru araca yanlış girdi verilmesini ayırt eder. Ana okur bilgisayar mühendisliği öğrencisi veya uygulayıcı. Konuya başka bir alandan gelen okur da ilk örneği istatistik dersi almadan izleyebilmeli.

**Mevcut metne ilişkin karar** · Şema tanımı açılışta iki kez geliyor. Tek tanım bırak ve hemen karşılaştırmalı çağrı getir. Hücre başına 60 örneklik tek geçişli ölçümü sakla. Enum’un açıklanmasıyla çalışma zamanında zorlanmasını ayır. Açıklama tek başına yetki sağlamaz.

### Önerilen açılış

> “Cuma için oda bak.” Araç listesinde hem oda_ara hem oda_ayir var. Hangi açıklama, yalnızca boşluk soran birinin adına yanlışlıkla işlem yapılmasını önler?

**Başlık düzeltmesi** · [L34](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/24-arac-tasarimi.qmd#L34) “Açıklama prompt metnidir” → **Bir aracın açıklaması seçimi nasıl değiştirir?**

## 2. Ana metni bu sırayla kur

Satırlar mevcut kaynak dosyasını gösterir. Tabloyu yukarıdan aşağıya izle. Önce örneğe karar verdir, sonra kavramı adlandır. Her adımda yalnız bir yeni karar ekle.

| Sıra | Satırlar | Mevcut alt başlık | Yapılacak düzenleme |
|---:|---|---|---|
| 1 | [34–381](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/24-arac-tasarimi.qmd#L34-L381) | Açıklama prompt metnidir | Aynı niyet için iki şema yaz |
| 2 | [382–580](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/24-arac-tasarimi.qmd#L382-L580) | Hata mesajları prompt'tur | Hata yanıtıyla eksik alanı düzelt |
| 3 | [581–675](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/24-arac-tasarimi.qmd#L581-L675) | Bir aracın döndürdüğü şey tasarımının parçasıdır | En küçük yararlı yanıtı seç |
| 4 | [783–825](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/24-arac-tasarimi.qmd#L783-L825) | Bir aracı değerlendirmek | Araç seçimi, argüman ve etkiyi ayrı puanla |

### Ayrıntıları yerleştir

| Satırlar | Mevcut alt başlık | Koru, kısalt veya taşı |
|---|---|---|
| [676–782](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/24-arac-tasarimi.qmd#L676-L782) | Elli aracın ötesine ölçeklenmek | Elli araç sorununu ölçek kutusuna al |
| [974–998](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/24-arac-tasarimi.qmd#L974-L998) | 2026 alet çantası | Araç kataloğunu daralt |
| [999–1055](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/24-arac-tasarimi.qmd#L999-L1055) | Lab: bir aracı ölçerek düzeltin | Eski ve yeni açıklamayı aynı isteklerle dene |

## 3. Görseli bir soruyu yanıtlayacak biçimde tasarla

İki sözcük dağarcığı şeklinin soluna kullanıcı ifadesini, sağına şema ve iş kuralını yerleştir. Şube yoksa eksik alan, yetki yoksa dur, uygunsa yalnız arama sonucu göster. Her dalın yan etkisini açıkça yaz.

**Mevcut şekillerle ilişki** · [L239](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/24-arac-tasarimi.qmd#L239) Şema, iki sözcük dağarcığı arasındaki tek köprüdür. Aynı soruyu yanıtlayan şekli yerinde iyileştir. Yeni şekil gerekiyorsa mevcut figür numaralarını ve bağlantılarını koru.

**Etkileşim denetimi** · [`toolWhich`](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/24-arac-tasarimi.qmd#L324). Her girişte varsayılanı ve bir uç durumu dene. Metinde ilk tıklamadan önce bir tahmin, sonrasında gözlenen farkın açıklaması bulunsun.

Ölçü ve etiketler okunur kalsın. Şemayı SVG, veri grafiğini hesaplanan değerlerle üret. Rengi tek ayırt edici işaret yapma. Dar ekranda ve koyu temada sınayıp görselin sonucunu Türkçe alternatif metinle aktar.

## 4. Kısa uygulama · Hata sözleşmesini deneyin

Mevcut Python blokları → [554–571](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/24-arac-tasarimi.qmd#L554-L571). Girdi hazırlığını bir kez göster. Aynı işlemi tekrarlayan blokları ana metinden uygulamaya taşı.

Aşağıdaki bağımsız Python örneği temsili verilerle çalıştırıldı. Kitaptaki deneylerin yerine geçmez. Okurdan çıktıyı görmeden önce tahmin iste.

```python
def ara(sube):
    if not sube:
        return {"hata": "SUBE_EKSIK", "alan": "sube"}
    return {"sube": sube, "uygun_odalar": []}


print(ara(None), ara("Merkez"))
```

Beklenen çıktı

```text
{'hata': 'SUBE_EKSIK', 'alan': 'sube'} {'sube': 'Merkez', 'uygun_odalar': []}
```

Boş sonuç geçerli aramadır. Eksik alan farklı yanıt gerektirir. Bu işlev rezervasyon oluşturmaz.

## 5. Mülakat ve saha kararı

Mevcut [mülakat kısmını](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/24-arac-tasarimi.qmd#L902) koru. İlk soruyu gündelik örnekle cevaplat. Son soruda adayın kararını değiştirecek bir karşı örnek iste. [L915](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/24-arac-tasarimi.qmd#L915) ve [L963](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/24-arac-tasarimi.qmd#L963) bu iki düzenlemenin başlangıç noktalarıdır. Benzer soru varsa yeni sürümüyle birleştir. Şirket atfı ekleme. Aşağıdaki iki soru bu revizyon için özgün olarak hazırlandı. Cevapları kitapta açılır kutuda ver.

**1. Neden tek genel araç yerine iki ayrı eylem?**

İyi yanıtta aranacaklar → Okuma ve yazma farklı izinlere ve hata maliyetlerine sahip. Ayrı sınamak kolaylaşır.

**2. Hata mesajında ne olmalı?**

İyi yanıtta aranacaklar → Makinece okunur tür, eksik alan ve mümkünse güvenli düzeltme. Hassas sistem ayrıntısı göndermem.

### Bölüm sonu uygulaması

[Sezgi kontrollerinde](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/24-arac-tasarimi.qmd#L826) okura önce kararını yazdır. [Alıştırmalarda](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/24-arac-tasarimi.qmd#L1056) aşağıdaki görevi ekle veya aynı hedefli bir alıştırmayla birleştir.

**Görev** · “Yalnızca bak” isteğini ve “onaylıyorum” devamını ayrı testlere çevir.

**Başarı ölçütü** · İlk turda yazma yok. İkincide onay doğru oda, zaman ve kullanıcıyla eşleşmeden işlem yok.

**Bağlantı** · 25’te araç açıklamalarının bağlam maliyetini ölç.

## 6. Okuru doğru kaynağa götür

[Daha derine](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/24-arac-tasarimi.qmd#L1085) kısmının başında bu kısa rotayı ver. Her bağlantıyı ilgili kavramın ilk uygulamasından da erişilebilir kıl. Uzun kaynak listesini ikinci katmanda koru.

- [Writing effective tools for AI agents · Anthropic](https://www.anthropic.com/engineering/writing-tools-for-agents) · Anthropic’in araç yazısında açıklama ve dönüş boyutu önerilerini incele.
- [JSON Schema reference](https://json-schema.org/understanding-json-schema) · JSON Schema rehberinde zorunlu alan ile izinli değer ayrımını dene.

Metin içindeki dayanaklardan `@huang2024large`, `@anthropic2025advancedtools`, `@cloudflare2025codemode` için kanıtladıkları iddiayı koru. Yeni atıf gerekiyorsa önce ortak `en/references.bib` içinde mevcut anahtarı ara. İngilizce sürüme dokunmadan gerekli eklemeleri teslim notunda öner.

## 7. Teslim kontrolü

- [ ] İlk okumada gerekli kavramları birer Türkçe cümleyle tanımladın. Formül varsa birimi, bir sayısal adımı ve koşulu yazdın. İleri ayrıntıyı açmadan görev çözülebiliyor.
- [ ] `#sec-arac-tasarimi` ve kullanılan alt çapalar korunuyor. “Bölüm durumu” kutusundaki ölçüm kapsamı ve sürüm bilgisi yöntem notuna, dil bağlantısı sayfa sonuna taşındı.
- [ ] Yeni örnek, gerçek deney ve varsayım ayrı etiketlendi. Değişen girdiyle üretilen bütün sayılar yeniden hesaplandı veya açıkça bekleyen iş olarak ayrıldı.
- [ ] Kaynak depoda `make check` ve `quarto render tr` sonuçlarını, mobil görünümü ve değişen etkileşimleri raporla. Yapmadığın kontrolü geçti diye işaretleme. Ortak sözlük ve İngilizce eşleme ihtiyaçlarını ayrı listele.
