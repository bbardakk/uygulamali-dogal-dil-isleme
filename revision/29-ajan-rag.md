# 29 · Ajan Tabanlı RAG

**Türkçe revizyon talimatı · P1**  
[Yayımlanmış sayfa](https://bbardakk.github.io/uygulamali-dogal-dil-isleme/tr/chapters/29-ajan-rag.html) · [Quarto kaynağı](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/29-ajan-rag.qmd#L1) · İncelenen dosya sürümü `981d4776cc`

Yalnız `tr/chapters/29-ajan-rag.qmd` üzerinde Türkçe revizyon yap. Önce güncel kaynağı aç. Satırlar kaydıysa başlık ve çapa üzerinden eşleştir. İngilizce metni değiştirme. Kaynağa erişemiyorsan bu notlardan ölçüm veya özgün pasaj uydurma. Düzenlenmiş Quarto metnini ve kısa değişiklik dökümünü teslim et.

## 1. Okur neyi yapabilmeli?

İkinci erişimi gerektiren bilgi açığını bulur. Ana okur bilgisayar mühendisliği öğrencisi veya uygulayıcı. Konuya başka bir alandan gelen okur da ilk örneği istatistik dersi almadan izleyebilmeli.

**Mevcut metne ilişkin karar** · 660 gerçek haber ve kurgu olguların sınırını koru. Tek adım kontrol grubunu iki adımlı grubun yanında göster. İlk belgede bulunan ara anahtarı görünür kıl. Önceden belli iki sorguyla kurulan sabit akışı da karşılaştırmaya kat.

### Önerilen açılış

> “Masal saatinin yapıldığı şubeye hangi otobüs gider?” Etkinlik duyurusu şubeyi söylüyor. Ulaşım sayfasında ise yalnızca şube adı var. İkinci aramayı yapabilmek için ilkinde neyi öğrenmelisiniz?

**Başlık düzeltmesi** · [L72](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/29-ajan-rag.qmd#L72) “Klasik RAG'in tırmanamadığı tavan” → **Bir arama hangi sorularda yetmez?**

## 2. Ana metni bu sırayla kur

Satırlar mevcut kaynak dosyasını gösterir. Tabloyu yukarıdan aşağıya izle. Önce örneğe karar verdir, sonra kavramı adlandır. Her adımda yalnız bir yeni karar ekle.

| Sıra | Satırlar | Mevcut alt başlık | Yapılacak düzenleme |
|---:|---|---|---|
| 1 | [28–71](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/29-ajan-rag.qmd#L28-L71) | Hattan politikaya | Bilinmeyen ara anahtarı göster |
| 2 | [72–370](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/29-ajan-rag.qmd#L72-L370) | Klasik RAG'in tırmanamadığı tavan | Tek sorguda eksik kanıtı bul |
| 3 | [371–464](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/29-ajan-rag.qmd#L371-L464) | Planlama ve ne zaman atlanacağı | İkinci aramayı gerekçelendir |
| 4 | [465–497](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/29-ajan-rag.qmd#L465-L497) | Kaynaklar arası yönlendirme | Doğru kaynağa yönel |
| 5 | [498–522](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/29-ajan-rag.qmd#L498-L522) | Döngüyü sınırlamak | Yeni kanıt yoksa dur |
| 6 | [523–553](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/29-ajan-rag.qmd#L523-L553) | Birini diğerine karşı değerlendirmek | Tek ve çift adımı ayrı ölç |

### Ayrıntıları yerleştir

| Satırlar | Mevcut alt başlık | Koru, kısalt veya taşı |
|---|---|---|
| [371–464](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/29-ajan-rag.qmd#L371-L464) | Planlama ve ne zaman atlanacağı | Ayrıntılı planlama örüntülerini kutula |
| [712–736](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/29-ajan-rag.qmd#L712-L736) | 2026 alet çantası | Araç adlarını azalt |
| [737–791](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/29-ajan-rag.qmd#L737-L791) | Lab: yönlendirin, değiştirmeyin | Tek adım, sabit iki adım ve dinamik seçim deneyi iste |

## 3. Görseli bir soruyu yanıtlayacak biçimde tasarla

Etkinlik → şube → hat zincirinde ikinci okun etiketi ilk belgeden kopyalansın. Ulaşım belgesini kaldırınca yanıtın “bilinmiyor”a dönmesini göster. Alt panelde tek soruluk kontrol yolu olsun.

**Mevcut şekillerle ilişki** · [L186](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/29-ajan-rag.qmd#L186) Bu deneyde yineleme yalnızca iki adımlı kümede işe yaradı. Aynı soruyu yanıtlayan şekli yerinde iyileştir. Yeni şekil gerekiyorsa mevcut figür numaralarını ve bağlantılarını koru.

Ölçü ve etiketler okunur kalsın. Şemayı SVG, veri grafiğini hesaplanan değerlerle üret. Rengi tek ayırt edici işaret yapma. Dar ekranda ve koyu temada sınayıp görselin sonucunu Türkçe alternatif metinle aktar.

## 4. Kısa uygulama · İki kanıtı bağlayın

Bu örneği ana metnin akışına göre bir “Kendin dene” kutusunda veya çözümde kullan. Ana fikri anlamak için Python çalıştırmak gerekmesin.

Aşağıdaki bağımsız Python örneği temsili verilerle çalıştırıldı. Kitaptaki deneylerin yerine geçmez. Okurdan çıktıyı görmeden önce tahmin iste.

```python
yer = {"Masal": "Merkez"}
hat = {"Merkez": "42"}
for etkinlik in ["Masal", "Müzik"]:
    sube = yer.get(etkinlik)
    print(sube, hat.get(sube, "bilinmiyor"))
```

Beklenen çıktı

```text
Merkez 42
None bilinmiyor
```

Bu belirlenmiş iki adımlı kontrol akışıdır. Ajanın hangi ek kararı vermesi gerektiğini yazdır. Hat numarası kurgusaldır.

## 5. Mülakat ve saha kararı

Mevcut [mülakat kısmını](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/29-ajan-rag.qmd#L653) koru. İlk soruyu gündelik örnekle cevaplat. Son soruda adayın kararını değiştirecek bir karşı örnek iste. [L665](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/29-ajan-rag.qmd#L665) ve [L699](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/29-ajan-rag.qmd#L699) bu iki düzenlemenin başlangıç noktalarıdır. Benzer soru varsa yeni sürümüyle birleştir. Şirket atfı ekleme. Aşağıdaki iki soru bu revizyon için özgün olarak hazırlandı. Cevapları kitapta açılır kutuda ver.

**1. Her iki adımlı iş ajan gerektirir mi?**

İyi yanıtta aranacaklar → Yol önceden belliyse sabit sorgu zinciri yeterli olabilir. Değişken bilgi açığını ayrıca ölçerim.

**2. İlk arama yanlış şube getirdi. Nasıl yakalarsın?**

İyi yanıtta aranacaklar → Ara varlık doğruluğu ve kaynak kapsamını nihai yanıttan ayrı ölçerim.

### Bölüm sonu uygulaması

[Sezgi kontrollerinde](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/29-ajan-rag.qmd#L554) okura önce kararını yazdır. [Alıştırmalarda](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/29-ajan-rag.qmd#L792) aşağıdaki görevi ekle veya aynı hedefli bir alıştırmayla birleştir.

**Görev** · Şube ilk soruda zaten verilmişse kaç arama yeterli?

**Başarı ölçütü** · Hat bilgisini içeren güvenilir kaynağa bir arama yeterli olabilir. Güncellik ve kapsam kontrol edilir.

**Bağlantı** · 30’da fazla araç çağrısını görev sonucundan ayrı say.

## 6. Okuru doğru kaynağa götür

[Daha derine](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/29-ajan-rag.qmd#L822) kısmının başında bu kısa rotayı ver. Her bağlantıyı ilgili kavramın ilk uygulamasından da erişilebilir kıl. Uzun kaynak listesini ikinci katmanda koru.

- [Makale · Self-RAG: Learning to Retrieve, Generate, and Critique through Self-Reflection](https://arxiv.org/abs/2310.11511) · Self-RAG’de erişim ihtiyacının nasıl belirlendiğini incele. *Önerilen bağlantı.*
- [GitHub · langchain-ai/langgraph](https://github.com/langchain-ai/langgraph) · LangGraph deposunda koşullu geçiş ve bitiş fikrini takip et.

Metin içindeki dayanaklardan `@asai2024selfrag`, `@lewis2020rag`, `@gao2023rag` için kanıtladıkları iddiayı koru. Yeni atıf gerekiyorsa önce ortak `en/references.bib` içinde mevcut anahtarı ara. İngilizce sürüme dokunmadan gerekli eklemeleri teslim notunda öner.

## 7. Teslim kontrolü

- [ ] İlk okumada gerekli kavramları birer Türkçe cümleyle tanımladın. Formül varsa birimi, bir sayısal adımı ve koşulu yazdın. İleri ayrıntıyı açmadan görev çözülebiliyor.
- [ ] `#sec-ajan-rag` ve kullanılan alt çapalar korunuyor. “Bölüm durumu” kutusundaki ölçüm kapsamı ve sürüm bilgisi yöntem notuna, dil bağlantısı sayfa sonuna taşındı.
- [ ] Yeni örnek, gerçek deney ve varsayım ayrı etiketlendi. Değişen girdiyle üretilen bütün sayılar yeniden hesaplandı veya açıkça bekleyen iş olarak ayrıldı.
- [ ] Kaynak depoda `make check` ve `quarto render tr` sonuçlarını, mobil görünümü ve değişen etkileşimleri raporla. Yapmadığın kontrolü geçti diye işaretleme. Ortak sözlük ve İngilizce eşleme ihtiyaçlarını ayrı listele.
