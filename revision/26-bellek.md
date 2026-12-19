# 26 · Bellek Mimarileri

**Türkçe revizyon talimatı · P1**  
[Yayımlanmış sayfa](https://bbardakk.github.io/uygulamali-dogal-dil-isleme/tr/chapters/26-bellek.html) · [Quarto kaynağı](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/26-bellek.qmd#L1) · İncelenen dosya sürümü `10ae335c10`

Yalnız `tr/chapters/26-bellek.qmd` üzerinde Türkçe revizyon yap. Önce güncel kaynağı aç. Satırlar kaydıysa başlık ve çapa üzerinden eşleştir. İngilizce metni değiştirme. Kaynağa erişemiyorsan bu notlardan ölçüm veya özgün pasaj uydurma. Düzenlenmiş Quarto metnini ve kısa değişiklik dökümünü teslim et.

## 1. Okur neyi yapabilmeli?

Kapsamı ve geçerlilik süresi olan bir tercih kaydı tasarlar. Ana okur bilgisayar mühendisliği öğrencisi veya uygulayıcı. Konuya başka bir alandan gelen okur da ilk örneği istatistik dersi almadan izleyebilmeli.

**Mevcut metne ilişkin karar** · Üç bellek türü tablosunu iki günlük akışla eşleştir. Yerel çelişki yoklamasını gerçek uzun vadeli hatırlama kanıtı olarak genişletme. Tarih ile geçerlilik aralığı arasındaki farkı yazma politikasına bağla.

### Önerilen açılış

> “Genelde Merkez şubesine giderim. Bugün sadece Çankaya uygun.” Yarın hangi şubeyi önermeli? Bugünkü istisna kalıcı tercih hâline gelirse sistem sizi yanlış hatırlar.

**Başlık düzeltmesi** · [L150](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/26-bellek.qmd#L150) “Yazma politikaları: kimsenin bilerek vermediği karar” → **Hangi bilgi yarın da hatırlanmalı?**

## 2. Ana metni bu sırayla kur

Satırlar mevcut kaynak dosyasını gösterir. Tabloyu yukarıdan aşağıya izle. Önce örneğe karar verdir, sonra kavramı adlandır. Her adımda yalnız bir yeni karar ekle.

| Sıra | Satırlar | Mevcut alt başlık | Yapılacak düzenleme |
|---:|---|---|---|
| 1 | [33–88](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/26-bellek.qmd#L33-L88) | Üç tür bellek, üç farklı problem | Geçici ve kalıcı bilgiyi ayır |
| 2 | [150–218](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/26-bellek.qmd#L150-L218) | Yazma politikaları: kimsenin bilerek vermediği karar | Yazmadan kapsamı seç |
| 3 | [219–438](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/26-bellek.qmd#L219-L438) | Çelişki, ölçülmüş hâliyle | Çelişkiyi tarihle ve kuralla sınat |
| 4 | [439–461](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/26-bellek.qmd#L439-L461) | Unutmak bir özelliktir | Süre dolunca kaydı çıkar |
| 5 | [568–642](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/26-bellek.qmd#L568-L642) | Gizlilik, rıza ve silme | Silmeyi türetilmiş kayıtlarda denetle |
| 6 | [533–567](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/26-bellek.qmd#L533-L567) | Bir belleği değerlendirmek | Yanlış hatırlamayı puanla |

### Ayrıntıları yerleştir

| Satırlar | Mevcut alt başlık | Koru, kısalt veya taşı |
|---|---|---|
| [89–149](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/26-bellek.qmd#L89-L149) | Depolama: hemen vektör veritabanına koşmayın | Depo seçimini ihtiyacın arkasına taşı |
| [462–503](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/26-bellek.qmd#L462-L503) | Ajanın çağırdığı bir araç mı, hiç görmediği altyapı mı? | Otomatik ve araç yolunu karşılaştır |
| [504–532](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/26-bellek.qmd#L504-L532) | Oturumlar, checkpoint'ler ve devam | Checkpoint’i kullanıcı tercihiyle karıştırma |
| [806–830](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/26-bellek.qmd#L806-L830) | 2026 alet çantası | Ürün listesini sınırlı tut |
| [831–942](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/26-bellek.qmd#L831-L942) | Lab: güvenli biçimde yanılabilen bir bellek kurun | Çatışma ve silme vakaları ekle |

## 3. Görseli bir soruyu yanıtlayacak biçimde tasarla

Zaman ekseninde varsayılan şube, bir günlük istisna ve açık düzeltme için üç şerit kullan. Her kaydın kaynağını ve bitişini yaz. İkinci gün hangi kaydın geri geldiğini okura seçtir.

**Mevcut şekillerle ilişki** · [L335](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/26-bellek.qmd#L335) Bu testte tarih yetmedi; bir kural işin çoğunu gördü. Aynı soruyu yanıtlayan şekli yerinde iyileştir. Yeni şekil gerekiyorsa mevcut figür numaralarını ve bağlantılarını koru.

Ölçü ve etiketler okunur kalsın. Şemayı SVG, veri grafiğini hesaplanan değerlerle üret. Rengi tek ayırt edici işaret yapma. Dar ekranda ve koyu temada sınayıp görselin sonucunu Türkçe alternatif metinle aktar.

## 4. Kısa uygulama · Geçici tercihi sınayın

Bu örneği ana metnin akışına göre bir “Kendin dene” kutusunda veya çözümde kullan. Ana fikri anlamak için Python çalıştırmak gerekmesin.

Aşağıdaki bağımsız Python örneği temsili verilerle çalıştırıldı. Kitaptaki deneylerin yerine geçmez. Okurdan çıktıyı görmeden önce tahmin iste.

```python
kalici = "Merkez"
istisna = {1: "Çankaya"}
for gun in [1, 2]:
    print(gun, istisna.get(gun, kalici))
```

Beklenen çıktı

```text
1 Çankaya
2 Merkez
```

Ardından kalıcı tercihi silip ikinci günü tekrarla. Boş değerde eski oturumdan otomatik doldurma yapılmasın.

## 5. Mülakat ve saha kararı

Mevcut [mülakat kısmını](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/26-bellek.qmd#L742) koru. İlk soruyu gündelik örnekle cevaplat. Son soruda adayın kararını değiştirecek bir karşı örnek iste. [L755](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/26-bellek.qmd#L755) ve [L795](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/26-bellek.qmd#L795) bu iki düzenlemenin başlangıç noktalarıdır. Benzer soru varsa yeni sürümüyle birleştir. Şirket atfı ekleme. Aşağıdaki iki soru bu revizyon için özgün olarak hazırlandı. Cevapları kitapta açılır kutuda ver.

**1. Son kayıt her zaman kazanır mı?**

İyi yanıtta aranacaklar → Kapsamı ve geçerliliği kontrol ederim. Tek günlük istisna kalıcı tercihin üzerine yazılmaz.

**2. Bir kaydı sildim. Ne sınarım?**

İyi yanıtta aranacaklar → Sonraki oturum, arama indeksi, özet ve önbellekte görünmediğini ayrı denetlerim.

### Bölüm sonu uygulaması

[Sezgi kontrollerinde](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/26-bellek.qmd#L643) okura önce kararını yazdır. [Alıştırmalarda](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/26-bellek.qmd#L943) aşağıdaki görevi ekle veya aynı hedefli bir alıştırmayla birleştir.

**Görev** · Aynı kişinin geçici istisnası ile başka kişinin tercihini aynı anda sınat.

**Başarı ölçütü** · Oturum, kullanıcı ve geçerlilik ayrılır. İkinci kişiye ilk kişinin bilgisi gelmez.

**Bağlantı** · 25’teki pencereyi uzun ömürlü depodan ayır, 37’deki gizlilik denetimine bağla.

## 6. Okuru doğru kaynağa götür

[Daha derine](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/26-bellek.qmd#L967) kısmının başında bu kısa rotayı ver. Her bağlantıyı ilgili kavramın ilk uygulamasından da erişilebilir kıl. Uzun kaynak listesini ikinci katmanda koru.

- [GitHub · letta-ai/letta](https://github.com/letta-ai/letta) · Letta deposunda belleğin nasıl temsil edildiğini araştır.
- [GitHub · getzep/graphiti](https://github.com/getzep/graphiti) · Graphiti’de zamana bağlı bilgi modelini incele.

Metin içindeki dayanaklardan `@thakur2021beir`, `@rasmussen2025zep`, `@chhikara2025mem0` için kanıtladıkları iddiayı koru. Yeni atıf gerekiyorsa önce ortak `en/references.bib` içinde mevcut anahtarı ara. İngilizce sürüme dokunmadan gerekli eklemeleri teslim notunda öner.

## 7. Teslim kontrolü

- [ ] İlk okumada gerekli kavramları birer Türkçe cümleyle tanımladın. Formül varsa birimi, bir sayısal adımı ve koşulu yazdın. İleri ayrıntıyı açmadan görev çözülebiliyor.
- [ ] `#sec-bellek` ve kullanılan alt çapalar korunuyor. “Bölüm durumu” kutusundaki ölçüm kapsamı ve sürüm bilgisi yöntem notuna, dil bağlantısı sayfa sonuna taşındı.
- [ ] Yeni örnek, gerçek deney ve varsayım ayrı etiketlendi. Değişen girdiyle üretilen bütün sayılar yeniden hesaplandı veya açıkça bekleyen iş olarak ayrıldı.
- [ ] Kaynak depoda `make check` ve `quarto render tr` sonuçlarını, mobil görünümü ve değişen etkileşimleri raporla. Yapmadığın kontrolü geçti diye işaretleme. Ortak sözlük ve İngilizce eşleme ihtiyaçlarını ayrı listele.
