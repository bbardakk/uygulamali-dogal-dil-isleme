# 08 · Ön Eğitim ve Model Manzarası

**Türkçe revizyon talimatı · P0**  
[Yayımlanmış sayfa](https://bbardakk.github.io/uygulamali-dogal-dil-isleme/tr/chapters/08-on-egitim.html) · [Quarto kaynağı](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/08-on-egitim.qmd#L1) · İncelenen dosya sürümü `c5244fa3c2`

Yalnız `tr/chapters/08-on-egitim.qmd` üzerinde Türkçe revizyon yap. Önce güncel kaynağı aç. Satırlar kaydıysa başlık ve çapa üzerinden eşleştir. İngilizce metni değiştirme. Kaynağa erişemiyorsan bu notlardan ölçüm veya özgün pasaj uydurma. Düzenlenmiş Quarto metnini ve kısa değişiklik dökümünü teslim et.

## 1. Okur neyi yapabilmeli?

Token sayısının bağlam ve hesap üzerindeki etkisini karşılaştırır. Ana okur bilgisayar mühendisliği öğrencisi veya uygulayıcı. Konuya başka bir alandan gelen okur da ilk örneği istatistik dersi almadan izleyebilmeli.

**Mevcut metne ilişkin karar** · Rastgele ağırlıklar ve “kedi sütü” girişini koru. Bir eğitim örneğini kaynaktan model girdisine kadar takip et. BPE kodunun çok sayıda varyantı, bütçe sorusunu geciktiriyor. “Tavlama” öğrenme oranı bağlamında teknik bir terim, sanayi örneği sanıp silme.

### Önerilen açılış

> Aynı mesajı iki farklı telefon tarifesiyle gönderdiğinizi düşünün. Biri kelimeyi, diğeri parçalarını sayıyor. Eğitim verisi olarak aldığınız bir milyon mesaj, iki model için aynı büyüklükte mi?

**Başlık düzeltmesi** · [L2144](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/08-on-egitim.qmd#L2144) “Tokenizer bir bütçe kararıdır” → **Aynı metin iki modelde neden farklı yer kaplar?**

## 2. Ana metni bu sırayla kur

Satırlar mevcut kaynak dosyasını gösterir. Tabloyu yukarıdan aşağıya izle. Önce örneğe karar verdir, sonra kavramı adlandır. Her adımda yalnız bir yeni karar ekle.

| Sıra | Satırlar | Mevcut alt başlık | Yapılacak düzenleme |
|---:|---|---|---|
| 1 | [39–278](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/08-on-egitim.qmd#L39-L278) | Hesap yapabilen ve hiçbir şey bilmeyen bir model | Başlangıç tahminiyle eğitilmiş tahmini ayır |
| 2 | [279–659](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/08-on-egitim.qmd#L279-L659) | Veri nereden geliyor | Bir metnin filtre ve tekilleştirme yolunu izle |
| 3 | [660–2143](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/08-on-egitim.qmd#L660-L2143) | Alt kelime tokenleştirmesi: model metni nasıl görür | En sık komşu çifti birleştir |
| 4 | [2144–2698](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/08-on-egitim.qmd#L2144-L2698) | Tokenizer bir bütçe kararıdır | Aynı anlamı taşıyan TR ve EN metinleri say |
| 5 | [2699–3313](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/08-on-egitim.qmd#L2699-L3313) | Bir koşu neye mal olur | Yaklaşık hesap yükünü göster |
| 6 | [3314–3575](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/08-on-egitim.qmd#L3314-L3575) | Model manzarası | Ağırlık, veri, kod ve lisansı ayrı sor |

### Ayrıntıları yerleştir

| Satırlar | Mevcut alt başlık | Koru, kısalt veya taşı |
|---|---|---|
| [660–2143](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/08-on-egitim.qmd#L660-L2143) | Alt kelime tokenleştirmesi: model metni nasıl görür | Byte düzeyi istisnalar ve üç kütüphane uygulamasını laboratuvara al |
| [2699–3313](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/08-on-egitim.qmd#L2699-L3313) | Bir koşu neye mal olur | Donanım verimi varsayımlarını kutula |
| [3576–3656](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/08-on-egitim.qmd#L3576-L3656) | Lab: Türkçe bir ön eğitim koşusunu fiyatlandırın | Fiyatlandırmada tarih ve birim zorunlu olsun |

## 3. Görseli bir soruyu yanıtlayacak biçimde tasarla

İki şeritte aynı içeriğin token sınırlarını göster. Harf sayısı, UTF-8 bayt sayısı ve token sayısı ayrı hizalansın. Her şeritte tokenizer adı ve sürümü bulunsun. Biçimbirim ile BPE parçasının çakışmadığı yeri işaretle.

**Mevcut şekillerle ilişki** · [L89](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/08-on-egitim.qmd#L89) Üç aşama ve her birinin çalıştığı ölçek · [L325](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/08-on-egitim.qmd#L325) 96 tarama anlık görüntüsünden kullanılabilir bir derleme · [L822](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/08-on-egitim.qmd#L822) Byte-pair encoding ne öğreniyor ve onu nasıl kullanıyor · [L1356](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/08-on-egitim.qmd#L1356) Bir Türkçe kelimede biçimbirimler ve BPE parçaları · [L2400](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/08-on-egitim.qmd#L2400) Bir Türkçe kelime, üç farklı biçimde tokenleştirilmiş · [L2744](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/08-on-egitim.qmd#L2744) Parametre başına, token başına altı kayan noktalı işlem · [L3329](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/08-on-egitim.qmd#L3329) Bir yayımın açabileceği dört şey, ayrı ayrı kararlaştırılır. Aynı soruyu yanıtlayan şekli yerinde iyileştir. Yeni şekil gerekiyorsa mevcut figür numaralarını ve bağlantılarını koru.

**Etkileşim denetimi** · [`bpeWord`](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/08-on-egitim.qmd#L912), [`fertMetric`](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/08-on-egitim.qmd#L2246), [`preN`](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/08-on-egitim.qmd#L3041), [`preD`](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/08-on-egitim.qmd#L3046), [`preMfu`](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/08-on-egitim.qmd#L3051), [`preGpu`](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/08-on-egitim.qmd#L3056), [`preFleet`](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/08-on-egitim.qmd#L3064), [`prePrice`](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/08-on-egitim.qmd#L3069). Her girişte varsayılanı ve bir uç durumu dene. Metinde ilk tıklamadan önce bir tahmin, sonrasında gözlenen farkın açıklaması bulunsun.

Ölçü ve etiketler okunur kalsın. Şemayı SVG, veri grafiğini hesaplanan değerlerle üret. Rengi tek ayırt edici işaret yapma. Dar ekranda ve koyu temada sınayıp görselin sonucunu Türkçe alternatif metinle aktar.

## 4. Kısa uygulama · Birleştirme adayını bulun

Mevcut Python blokları → [727–762](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/08-on-egitim.qmd#L727-L762), [789–798](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/08-on-egitim.qmd#L789-L798), [1104–1108](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/08-on-egitim.qmd#L1104-L1108), [1139–1146](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/08-on-egitim.qmd#L1139-L1146), [1190–1207](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/08-on-egitim.qmd#L1190-L1207), [1285–1304](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/08-on-egitim.qmd#L1285-L1304), [1494–1506](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/08-on-egitim.qmd#L1494-L1506), [1573–1577](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/08-on-egitim.qmd#L1573-L1577), [1620–1632](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/08-on-egitim.qmd#L1620-L1632), [1702–1729](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/08-on-egitim.qmd#L1702-L1729), [1868–1947](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/08-on-egitim.qmd#L1868-L1947), [1950–1966](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/08-on-egitim.qmd#L1950-L1966), [2021–2033](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/08-on-egitim.qmd#L2021-L2033), [2072–2086](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/08-on-egitim.qmd#L2072-L2086), [2507–2517](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/08-on-egitim.qmd#L2507-L2517). Girdi hazırlığını bir kez göster. Aynı işlemi tekrarlayan blokları ana metinden uygulamaya taşı.

**Eşlik eden uygulama** · [Türkçe Jupyter defteri](https://github.com/bbardakk/uygulamali-dogal-dil-isleme-notebooks/blob/main/tr/chapters/08-on-egitim/08-on-egitim.ipynb) · 54 hücre. Kitapta bağlantısını göster. Deneyi değiştirirsen defterdeki giriş ve beklenen sonuçları da karşılaştır.

Aşağıdaki bağımsız Python örneği temsili verilerle çalıştırıldı. Kitaptaki deneylerin yerine geçmez. Okurdan çıktıyı görmeden önce tahmin iste.

```python
from collections import Counter

words = ["ev", "evde", "evler"]
print(Counter(p for w in words for p in zip(w, w[1:])).most_common(1))
```

Beklenen çıktı

```text
[(('e', 'v'), 3)]
```

Bu yalnızca ilk çift seçimi. Sözcük sınırları aşılmıyor. Gerçek tokenizer sonucunu bölümdeki sürümlenmiş örnekten al.

## 5. Mülakat ve saha kararı

Mevcut [mülakat kısmını](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/08-on-egitim.qmd#L3806) koru. İlk soruyu gündelik örnekle cevaplat. Son soruda adayın kararını değiştirecek bir karşı örnek iste. [L3820](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/08-on-egitim.qmd#L3820) ve [L3917](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/08-on-egitim.qmd#L3917) bu iki düzenlemenin başlangıç noktalarıdır. Benzer soru varsa yeni sürümüyle birleştir. Şirket atfı ekleme. Aşağıdaki iki soru bu revizyon için özgün olarak hazırlandı. Cevapları kitapta açılır kutuda ver.

**1. Aynı 8 bin token iki dilde aynı sayfayı taşır mı?**

İyi yanıtta aranacaklar → Eşlenmiş belgelerde dağılımı ve kesilen örneklerin oranını ölçerim.

**2. Açık ağırlıklarla eğitimi tekrarlayabilir miyiz?**

İyi yanıtta aranacaklar → Veri, filtreler, eğitim ayarları ve hesap erişimi ayrıca gerekir. Model kartında açıklananları ayırırım.

### Bölüm sonu uygulaması

[Sezgi kontrollerinde](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/08-on-egitim.qmd#L3657) okura önce kararını yazdır. [Alıştırmalarda](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/08-on-egitim.qmd#L3997) aşağıdaki görevi ekle veya aynı hedefli bir alıştırmayla birleştir.

**Görev** · İki eşlenmiş cümlenin toplam token ve sözcük başına token oranları farklı kazananlar veriyor. Bütçe için hangisini seçersin?

**Başarı ölçütü** · Bütçede toplam ve fiyat, dil karşılaştırmasında tanımlanmış payda gerekir. İki cümleyle bütün dile genelleme yapılmaz.

**Bağlantı** · 9’a metni tamamlayan modelin talimat izlemeyi nasıl öğrendiğiyle geç.

## 6. Okuru doğru kaynağa götür

[Daha derine](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/08-on-egitim.qmd#L3936) kısmının başında bu kısa rotayı ver. Her bağlantıyı ilgili kavramın ilk uygulamasından da erişilebilir kıl. Uzun kaynak listesini ikinci katmanda koru.

- [GitHub · karpathy/minbpe](https://github.com/karpathy/minbpe) · minbpe deposunda çift seçimiyle kodlamayı karşılaştır.
- [Stanford CS336 | Language Modeling from Scratch (2025)](https://stanford-cs336.github.io/spring2025/) · Stanford CS336 dersinde veri ve eğitim maliyeti konularını izle.

Metin içindeki dayanaklardan `@brown2020language`, `@ouyang2022training`, `@penedo2024fineweb` için kanıtladıkları iddiayı koru. Yeni atıf gerekiyorsa önce ortak `en/references.bib` içinde mevcut anahtarı ara. İngilizce sürüme dokunmadan gerekli eklemeleri teslim notunda öner.

## 7. Teslim kontrolü

- [ ] İlk okumada gerekli kavramları birer Türkçe cümleyle tanımladın. Formül varsa birimi, bir sayısal adımı ve koşulu yazdın. İleri ayrıntıyı açmadan görev çözülebiliyor.
- [ ] `#sec-on-egitim` ve kullanılan alt çapalar korunuyor. “Bölüm durumu” kutusundaki ölçüm kapsamı ve sürüm bilgisi yöntem notuna, dil bağlantısı sayfa sonuna taşındı.
- [ ] Yeni örnek, gerçek deney ve varsayım ayrı etiketlendi. Değişen girdiyle üretilen bütün sayılar yeniden hesaplandı veya açıkça bekleyen iş olarak ayrıldı.
- [ ] Kaynak depoda `make check` ve `quarto render tr` sonuçlarını, mobil görünümü ve değişen etkileşimleri raporla. Yapmadığın kontrolü geçti diye işaretleme. Ortak sözlük ve İngilizce eşleme ihtiyaçlarını ayrı listele.
