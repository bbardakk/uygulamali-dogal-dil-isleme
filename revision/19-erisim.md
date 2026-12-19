# 19 · Erişim: Üretimden Önce Arama

**Türkçe revizyon talimatı · P1**  
[Yayımlanmış sayfa](https://bbardakk.github.io/uygulamali-dogal-dil-isleme/tr/chapters/19-erisim.html) · [Quarto kaynağı](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/19-erisim.qmd#L1) · İncelenen dosya sürümü `f0450fbf68`

Yalnız `tr/chapters/19-erisim.qmd` üzerinde Türkçe revizyon yap. Önce güncel kaynağı aç. Satırlar kaydıysa başlık ve çapa üzerinden eşleştir. İngilizce metni değiştirme. Kaynağa erişemiyorsan bu notlardan ölçüm veya özgün pasaj uydurma. Düzenlenmiş Quarto metnini ve kısa değişiklik dökümünü teslim et.

## 1. Okur neyi yapabilmeli?

Arama yöntemini sorgu türü ve ilk sonuçların kalitesiyle seçer. Ana okur bilgisayar mühendisliği öğrencisi veya uygulayıcı. Konuya başka bir alandan gelen okur da ilk örneği istatistik dersi almadan izleyebilmeli.

**Mevcut metne ilişkin karar** · 7.165 belge ve koşul başına 800 sorgunun 16’daki deneyle farkını başta görünür tut. Birleştirmenin iki koşulda da güçlü yöntemi geçememesi bölümün en öğretici bulgusu. Tek ilgili belge varsa Recall@1’in isabetle örtüştüğünü belirt. Gerçek aramada birden çok doğru olabilir.

### Önerilen açılış

> “TR-42 paketim nerede?” ile “Kargom gelmedi” aynı arama kutusuna yazılıyor. İlkinde tek bir kod, ikincisinde farklı kelimelerle yazılmış bir açıklama aranıyor. İkisine de aynı sıralama yeter mi?

**Başlık düzeltmesi** · [L35](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/19-erisim.qmd#L35) “İki aile ve aralarında karar veren soru” → **Kodla aramak ve anlamla aramak ne zaman ayrışır?**

## 2. Ana metni bu sırayla kur

Satırlar mevcut kaynak dosyasını gösterir. Tabloyu yukarıdan aşağıya izle. Önce örneğe karar verdir, sonra kavramı adlandır. Her adımda yalnız bir yeni karar ekle.

| Sıra | Satırlar | Mevcut alt başlık | Yapılacak düzenleme |
|---:|---|---|---|
| 1 | [35–102](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/19-erisim.qmd#L35-L102) | İki aile ve aralarında karar veren soru | İki sorguda sözcük ve anlam eşleşmesi |
| 2 | [896–984](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/19-erisim.qmd#L896-L984) | Erişimi ölçmek | İlk üç sonucu elle puanla |
| 3 | [103–191](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/19-erisim.qmd#L103-L191) | Deney ve neden iki koşulu olduğu | Koşullardaki sorgu dilini ayır |
| 4 | [192–635](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/19-erisim.qmd#L192-L635) | Ölçümler ne diyor | Kazananın nasıl değiştiğini göster |
| 5 | [700–835](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/19-erisim.qmd#L700-L835) | Yeniden sıralama | Yeniden sıralamanın aday sınırını kur |

### Ayrıntıları yerleştir

| Satırlar | Mevcut alt başlık | Koru, kısalt veya taşı |
|---|---|---|
| [636–699](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/19-erisim.qmd#L636-L699) | Yoğun bir retriever'ı eğitmek | Zor negatifleri ileri laboratuvara taşı |
| [836–895](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/19-erisim.qmd#L836-L895) | Yaklaşık en yakın komşu: hız ve kalite ayarını seçmek | ANN ölçümünü tam aramaya karşı yap |
| [985–1022](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/19-erisim.qmd#L985-L1022) | Vektör veritabanı mı, değil mi? | Ürün seçimini gecikme ve filtre gereksinimine bağla |
| [1236–1265](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/19-erisim.qmd#L1236-L1265) | 2026 alet çantası | Listeyi kısalt |
| [1266–1355](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/19-erisim.qmd#L1266-L1355) | Lab: sözcüksel ve yoğun erişimi karşılaştırıp uygun hattı seçin | Sorgu türü bazında karar verdir |

## 3. Görseli bir soruyu yanıtlayacak biçimde tasarla

RRF aracının yanına iki üçlü liste ve birleşik sırayı koy. Ortak ama ikinci sıradaki belgenin nasıl yükseldiğini adım adım göster. İlgili belgeye yıldız ekle. Okur ilk sıranın hangi durumda kötüleştiğini işaretlesin.

**Mevcut şekillerle ilişki** · [L494](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/19-erisim.qmd#L494) Tek bir derlemde recall@1: kazanan yer değiştiriyor ve birleştirme her iki koşulda da daha iyi sisteme kaybediyor · [L733](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/19-erisim.qmd#L733) İki aşamalı hattın neden yaygın olduğu. Aynı soruyu yanıtlayan şekli yerinde iyileştir. Yeni şekil gerekiyorsa mevcut figür numaralarını ve bağlantılarını koru.

**Etkileşim denetimi** · [`rrfGoldStrong`](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/19-erisim.qmd#L405), [`rrfGoldWeak`](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/19-erisim.qmd#L411), [`rrfK`](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/19-erisim.qmd#L417). Her girişte varsayılanı ve bir uç durumu dene. Metinde ilk tıklamadan önce bir tahmin, sonrasında gözlenen farkın açıklaması bulunsun.

Ölçü ve etiketler okunur kalsın. Şemayı SVG, veri grafiğini hesaplanan değerlerle üret. Rengi tek ayırt edici işaret yapma. Dar ekranda ve koyu temada sınayıp görselin sonucunu Türkçe alternatif metinle aktar.

## 4. Kısa uygulama · Sıraları birleştirin

Bu örneği ana metnin akışına göre bir “Kendin dene” kutusunda veya çözümde kullan. Ana fikri anlamak için Python çalıştırmak gerekmesin.

Aşağıdaki bağımsız Python örneği temsili verilerle çalıştırıldı. Kitaptaki deneylerin yerine geçmez. Okurdan çıktıyı görmeden önce tahmin iste.

```python
from collections import Counter

s = Counter()
for ranking in ["ABC", "DBE"]:
    for r, key in enumerate(ranking, 1):
        s[key] += 1 / (60 + r)
print([k for k, v in s.most_common()])
```

Beklenen çıktı

```text
['B', 'A', 'D', 'C', 'E']
```

A tek doğruysa ilk listede bulunan doğru cevap birleşimde geriler. A ve D eşitliğinde bu kodun ekleme sırasını kullandığını açıkla.

## 5. Mülakat ve saha kararı

Mevcut [mülakat kısmını](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/19-erisim.qmd#L1131) koru. İlk soruyu gündelik örnekle cevaplat. Son soruda adayın kararını değiştirecek bir karşı örnek iste. [L1142](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/19-erisim.qmd#L1142) ve [L1226](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/19-erisim.qmd#L1226) bu iki düzenlemenin başlangıç noktalarıdır. Benzer soru varsa yeni sürümüyle birleştir. Şirket atfı ekleme. Aşağıdaki iki soru bu revizyon için özgün olarak hazırlandı. Cevapları kitapta açılır kutuda ver.

**1. Yeniden sıralayıcı doğru belgeyi niye bulamadı?**

İyi yanıtta aranacaklar → Önce aday havuzunda olup olmadığını denetlerim. Aday geri çağırma ile sıralama kalitesini ayırırım.

**2. Ürün kodları kötü, doğal sorular iyi. Ne değiştirirsin?**

İyi yanıtta aranacaklar → Kod çözümleyicisini sınar, tam eşleşme ve sorgu türüne göre ayrı ölçüm eklerim.

### Bölüm sonu uygulaması

[Sezgi kontrollerinde](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/19-erisim.qmd#L1023) okura önce kararını yazdır. [Alıştırmalarda](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/19-erisim.qmd#L1356) aşağıdaki görevi ekle veya aynı hedefli bir alıştırmayla birleştir.

**Görev** · Tek doğru belge ikinci sırada. Recall@1, Recall@3 ve karşılıklı sıra nedir?

**Başarı ölçütü** · 0, 1 ve 0,5. Tek sorgunun bütün sistemin ortalaması olmadığı açıklanır.

**Bağlantı** · 20’de doğru pasajın cevaba taşınıp taşınmadığını göster.

## 6. Okuru doğru kaynağa götür

[Daha derine](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/19-erisim.qmd#L1391) kısmının başında bu kısa rotayı ver. Her bağlantıyı ilgili kavramın ilk uygulamasından da erişilebilir kıl. Uzun kaynak listesini ikinci katmanda koru.

- [GitHub · facebookresearch/faiss](https://github.com/facebookresearch/faiss) · FAISS deposunda kesin ve yaklaşık arama seçimini incele.
- [GitHub · stanford-futuredata/ColBERT](https://github.com/stanford-futuredata/ColBERT) · ColBERT’te geç etkileşimin hangi karşılaştırmaları sakladığını bul.
- [Makale · Dense Passage Retrieval for Open-Domain Question Answering](https://arxiv.org/abs/2004.04906) · DPR makalesinde çift kodlayıcıyı incele. *Önerilen bağlantı.*

Metin içindeki dayanaklardan `@robertson2009probabilistic`, `@karpukhin2020dense`, `@wang2024e5` için kanıtladıkları iddiayı koru. Yeni atıf gerekiyorsa önce ortak `en/references.bib` içinde mevcut anahtarı ara. İngilizce sürüme dokunmadan gerekli eklemeleri teslim notunda öner.

## 7. Teslim kontrolü

- [ ] İlk okumada gerekli kavramları birer Türkçe cümleyle tanımladın. Formül varsa birimi, bir sayısal adımı ve koşulu yazdın. İleri ayrıntıyı açmadan görev çözülebiliyor.
- [ ] `#sec-erisim` ve kullanılan alt çapalar korunuyor. “Bölüm durumu” kutusundaki ölçüm kapsamı ve sürüm bilgisi yöntem notuna, dil bağlantısı sayfa sonuna taşındı.
- [ ] Yeni örnek, gerçek deney ve varsayım ayrı etiketlendi. Değişen girdiyle üretilen bütün sayılar yeniden hesaplandı veya açıkça bekleyen iş olarak ayrıldı.
- [ ] Kaynak depoda `make check` ve `quarto render tr` sonuçlarını, mobil görünümü ve değişen etkileşimleri raporla. Yapmadığın kontrolü geçti diye işaretleme. Ortak sözlük ve İngilizce eşleme ihtiyaçlarını ayrı listele.
