# 28 · Çok Ajanlı Örüntüler

**Türkçe revizyon talimatı · P1**  
[Yayımlanmış sayfa](https://bbardakk.github.io/uygulamali-dogal-dil-isleme/tr/chapters/28-cok-ajanli.html) · [Quarto kaynağı](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/28-cok-ajanli.qmd#L1) · İncelenen dosya sürümü `06ca0ebc3f`

Yalnız `tr/chapters/28-cok-ajanli.qmd` üzerinde Türkçe revizyon yap. Önce güncel kaynağı aç. Satırlar kaydıysa başlık ve çapa üzerinden eşleştir. İngilizce metni değiştirme. Kaynağa erişemiyorsan bu notlardan ölçüm veya özgün pasaj uydurma. Düzenlenmiş Quarto metnini ve kısa değişiklik dökümünü teslim et.

## 1. Okur neyi yapabilmeli?

Paralellik ile toplam hesap tüketimini farklı ölçer. Ana okur bilgisayar mühendisliği öğrencisi veya uygulayıcı. Konuya başka bir alandan gelen okur da ilk örneği istatistik dersi almadan izleyebilmeli.

**Mevcut metne ilişkin karar** · Tek ajan karşılaştırmasını koru. Hacim ile zorluk ayrımını bağımsız programlar ve ortak saat kısıtıyla somutlaştır. 89 token sayısını tek sunucudan gelen örnek parametre olarak bırak. Hesap modelinden doğruluk veya hız sonucu çıkarma.

### Önerilen açılış

> Üç şubenin programını inceleyip bir aile etkinliği önereceksiniz. Programlar ayrı ayrı okunabilir. Fakat aynı saatte iki yerde olunamayacağını kim kontrol edecek?

**Başlık düzeltmesi** · [L140](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/28-cok-ajanli.qmd#L140) “Bölmek gerçekten bağlam kazandırıyor mu?” → **İş bölümü ne zaman ek maliyet getirir?**

## 2. Ana metni bu sırayla kur

Satırlar mevcut kaynak dosyasını gösterir. Tabloyu yukarıdan aşağıya izle. Önce örneğe karar verdir, sonra kavramı adlandır. Her adımda yalnız bir yeni karar ekle.

| Sıra | Satırlar | Mevcut alt başlık | Yapılacak düzenleme |
|---:|---|---|---|
| 1 | [23–63](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/28-cok-ajanli.qmd#L23-L63) | Tek ajan baseline'dır | Tek ajanla başla |
| 2 | [64–139](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/28-cok-ajanli.qmd#L64-L139) | Topolojiler ve her birinin ne işe yaradığı | Paralel iş ve bağlı işi ayır |
| 3 | [140–405](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/28-cok-ajanli.qmd#L140-L405) | Bölmek gerçekten bağlam kazandırıyor mu? | Tekrarlanan girdiyi hesapla |
| 4 | [406–501](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/28-cok-ajanli.qmd#L406-L501) | Kazanç bilgiyle ödenir | Devir sırasında kaybolan koşulu göster |
| 5 | [502–579](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/28-cok-ajanli.qmd#L502-L579) | En zor kısım paylaşılan durumdur | Son yazma sorumlusunu belirle |

### Ayrıntıları yerleştir

| Satırlar | Mevcut alt başlık | Koru, kısalt veya taşı |
|---|---|---|
| [580–624](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/28-cok-ajanli.qmd#L580-L624) | Kuyruklar ve zehirli bir mesajla ne yapılacağı | Kuyruk davranışını 33’e bağla |
| [625–658](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/28-cok-ajanli.qmd#L625-L658) | Çatılar, 2026 itibarıyla | Çatı değerlendirmelerini tarihle |
| [808–833](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/28-cok-ajanli.qmd#L808-L833) | 2026 alet çantası | İki araç listesini birleştir |
| [834–898](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/28-cok-ajanli.qmd#L834-L898) | Lab: ikinci ajanı hak edin | Eş bütçeli karşılaştırma kur |

## 3. Görseli bir soruyu yanıtlayacak biçimde tasarla

Solda tek okuyucu, sağda üç şube okuyucusu ve bir birleştirici. Aynı program bloklarını kullan. Tekrarlanan kuralları taralı göster. Kritik yolun süresiyle toplam token miktarına ayrı satır ver.

**Mevcut şekillerle ilişki** · [L252](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/28-cok-ajanli.qmd#L252) Bölmek hacimde kazandırır, zorlukta değil. Aynı soruyu yanıtlayan şekli yerinde iyileştir. Yeni şekil gerekiyorsa mevcut figür numaralarını ve bağlantılarını koru.

Ölçü ve etiketler okunur kalsın. Şemayı SVG, veri grafiğini hesaplanan değerlerle üret. Rengi tek ayırt edici işaret yapma. Dar ekranda ve koyu temada sınayıp görselin sonucunu Türkçe alternatif metinle aktar.

## 4. Kısa uygulama · Tekrarlanan bağlamı sayın

Bu örneği ana metnin akışına göre bir “Kendin dene” kutusunda veya çözümde kullan. Ana fikri anlamak için Python çalıştırmak gerekmesin.

Aşağıdaki bağımsız Python örneği temsili verilerle çalıştırıldı. Kitaptaki deneylerin yerine geçmez. Okurdan çıktıyı görmeden önce tahmin iste.

```python
for n in [1, 3, 5]:
    print(n, 3000 + 200 * n + 100 * (n - 1))
```

Beklenen çıktı

```text
1 3200
3 3800
5 4400
```

Toplam belge 3.000, çalışan başına ek girdi 200, ilave devir başına 100. Çıktı ve gecikme dahil değil. Paylaşımın ne zaman yararlı olacağını tartış.

## 5. Mülakat ve saha kararı

Mevcut [mülakat kısmını](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/28-cok-ajanli.qmd#L747) koru. İlk soruyu gündelik örnekle cevaplat. Son soruda adayın kararını değiştirecek bir karşı örnek iste. [L760](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/28-cok-ajanli.qmd#L760) ve [L796](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/28-cok-ajanli.qmd#L796) bu iki düzenlemenin başlangıç noktalarıdır. Benzer soru varsa yeni sürümüyle birleştir. Şirket atfı ekleme. Aşağıdaki iki soru bu revizyon için özgün olarak hazırlandı. Cevapları kitapta açılır kutuda ver.

**1. Paralel görev hızlı, neden daha pahalı?**

İyi yanıtta aranacaklar → Duvar saati kısalırken her çalışan aynı kuralları tekrar okuyabilir. Toplam tüketimi ölçerim.

**2. İki ajan aynı kaydı değiştirmek istiyor. Ne yaparsın?**

İyi yanıtta aranacaklar → Tek yazıcı veya sürüm kontrolü ile çatışmayı görünür kılar, birleştirmeyi denetlerim.

### Bölüm sonu uygulaması

[Sezgi kontrollerinde](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/28-cok-ajanli.qmd#L659) okura önce kararını yazdır. [Alıştırmalarda](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/28-cok-ajanli.qmd#L899) aşağıdaki görevi ekle veya aynı hedefli bir alıştırmayla birleştir.

**Görev** · İki bağımsız iş 4 ve 6 saniye, birleştirme 2 saniye. İdeal geçen süre ne?

**Başarı ölçütü** · Başka maliyet yoksa paralel 8, ardışık ve aynı birleştirmeyle 12 saniye. Toplam iş ile süre farklıdır.

**Bağlantı** · 30’a tek ve çok çalışanlı iki izi karşılaştırma görevi bırak.

## 6. Okuru doğru kaynağa götür

[Daha derine](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/28-cok-ajanli.qmd#L923) kısmının başında bu kısa rotayı ver. Her bağlantıyı ilgili kavramın ilk uygulamasından da erişilebilir kıl. Uzun kaynak listesini ikinci katmanda koru.

- [How we built our multi-agent research system · Anthropic](https://www.anthropic.com/engineering/multi-agent-research-system) · Anthropic araştırma sistemi yazısındaki iş bölümünü incele.
- [GitHub · google/adk-python](https://github.com/google/adk-python) · Google ADK deposunda ajan bileşimini bul.

Metin içindeki dayanaklardan `@anthropic2025multiagent`, `@cemri2025whyfail`, `@yao2023react` için kanıtladıkları iddiayı koru. Yeni atıf gerekiyorsa önce ortak `en/references.bib` içinde mevcut anahtarı ara. İngilizce sürüme dokunmadan gerekli eklemeleri teslim notunda öner.

## 7. Teslim kontrolü

- [ ] İlk okumada gerekli kavramları birer Türkçe cümleyle tanımladın. Formül varsa birimi, bir sayısal adımı ve koşulu yazdın. İleri ayrıntıyı açmadan görev çözülebiliyor.
- [ ] `#sec-cok-ajanli` ve kullanılan alt çapalar korunuyor. “Bölüm durumu” kutusundaki ölçüm kapsamı ve sürüm bilgisi yöntem notuna, dil bağlantısı sayfa sonuna taşındı.
- [ ] Yeni örnek, gerçek deney ve varsayım ayrı etiketlendi. Değişen girdiyle üretilen bütün sayılar yeniden hesaplandı veya açıkça bekleyen iş olarak ayrıldı.
- [ ] Kaynak depoda `make check` ve `quarto render tr` sonuçlarını, mobil görünümü ve değişen etkileşimleri raporla. Yapmadığın kontrolü geçti diye işaretleme. Ortak sözlük ve İngilizce eşleme ihtiyaçlarını ayrı listele.
