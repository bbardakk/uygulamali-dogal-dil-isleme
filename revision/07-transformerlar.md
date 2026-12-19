# 07 · Transformer'lar ve Attention

**Türkçe revizyon talimatı · P0**  
[Yayımlanmış sayfa](https://bbardakk.github.io/uygulamali-dogal-dil-isleme/tr/chapters/07-transformerlar.html) · [Quarto kaynağı](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/07-transformerlar.qmd#L1) · İncelenen dosya sürümü `82aa0786c6`

Yalnız `tr/chapters/07-transformerlar.qmd` üzerinde Türkçe revizyon yap. Önce güncel kaynağı aç. Satırlar kaydıysa başlık ve çapa üzerinden eşleştir. İngilizce metni değiştirme. Kaynağa erişemiyorsan bu notlardan ölçüm veya özgün pasaj uydurma. Düzenlenmiş Quarto metnini ve kısa değişiklik dökümünü teslim et.

## 1. Okur neyi yapabilmeli?

Tek sorgu için puanı, ağırlığı ve taşınan değeri ayrı hesaplar. Ana okur bilgisayar mühendisliği öğrencisi veya uygulayıcı. Konuya başka bir alandan gelen okur da ilk örneği istatistik dersi almadan izleyebilmeli.

**Mevcut metne ilişkin karar** · Hedef listesindeki tam denklemi okura ilk ekranda yükleme. Önce mevcut üç token aracının Türkçe cümlesini kullan. Robot ve kahve örneğiyle yapılan elle kurulmuş zamir gösterimini ikinci bir yorumlama deneyi olarak etiketle. Tek bir dikkat başının sürekli aynı dilbilgisel görevi öğrendiğini ima etme.

**Tek bir notasyon kullan** · 797. satırdaki kelimeleri koru. İlk geçişte Q için “hangi bilgi aranıyor”, K için “hangi bilgiyle eşleşebilirim”, V için “hangi bilgi taşınacak” de. Ardından matris adlarını ve boyutları ver. Katkıların ağırlıklı toplamını gördükten sonra ölçek etkenine dön.

### Önerilen açılış

> “Kedi sütü içti.” Son kelimeye geldiğinizde neyin içildiğini ve kimin içtiğini söyleyebilirsiniz. Bir kelimenin temsiline, yanındaki iki kelimeden farklı bilgiler nasıl girer?

**Başlık düzeltmesi** · [L539](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/07-transformerlar.qmd#L539) “Tek katman, üç token, bütün sayılar” → **Üç kelime birbirinden ne öğreniyor?**

## 2. Ana metni bu sırayla kur

Satırlar mevcut kaynak dosyasını gösterir. Tabloyu yukarıdan aşağıya izle. Önce örneğe karar verdir, sonra kavramı adlandır. Her adımda yalnız bir yeni karar ekle.

| Sıra | Satırlar | Mevcut alt başlık | Yapılacak düzenleme |
|---:|---|---|---|
| 1 | [23–538](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/07-transformerlar.qmd#L23-L538) | Temel ilkelerden self-attention | İlgili kelimeye daha çok ağırlık verme fikri |
| 2 | [539–1041](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/07-transformerlar.qmd#L539-L1041) | Tek katman, üç token, bütün sayılar | Tek satırda soru, eşleşme, taşınan bilgi sırasını takip et |
| 3 | [1042–1946](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/07-transformerlar.qmd#L1042-L1946) | Multi-head attention ve transformer bloğu | İki dikkat başının çıktılarını birleştir, artık bağlantıyı göster |
| 4 | [1947–2316](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/07-transformerlar.qmd#L1947-L2316) | Konum bilgisi: mutlak, öğrenilmiş, RoPE, ALiBi | Sıra bilgisini kaldırıp ne kaybolduğunu sor |
| 5 | [2317–2601](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/07-transformerlar.qmd#L2317-L2601) | Encoder-only, decoder-only, encoder-decoder | Aynı matriste maskeyi değiştir |

### Ayrıntıları yerleştir

| Satırlar | Mevcut alt başlık | Koru, kısalt veya taşı |
|---|---|---|
| [2602–2966](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/07-transformerlar.qmd#L2602-L2966) | Verimlilik: FlashAttention, GQA/MQA, KV önbelleği | GQA ve bellek hesabını 31’e bağla |
| [2967–3129](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/07-transformerlar.qmd#L2967-L3129) | Mixture of Experts | Uzman seçimini bağımsız kutuya taşı |
| [3130–3193](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/07-transformerlar.qmd#L3130-L3193) | Ölçekleme yasaları ve neyi öngördükleri | Ölçeklemeyi 8’e devret |
| [3194–3248](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/07-transformerlar.qmd#L3194-L3248) | Laboratuvar: attention'ı yazın, sonra profilini çıkarın | İlk görev olarak şekil ve satır toplamı testi koy |

## 3. Görseli bir soruyu yanıtlayacak biçimde tasarla

Mevcut qkvWho seçimiyle tek sorgu satırını aydınlat. Üstte puan, altında softmax ağırlığı, altta değer katkısı. İkinci token’ı seçince gelecekteki hücreyi tarayarak kapat. Maskenin normalleştirmeden önce uygulandığını göster.

**Mevcut şekillerle ilişki** · [L80](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/07-transformerlar.qmd#L80) Attention modelin bütününde nerede duruyor · [L326](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/07-transformerlar.qmd#L326) Bir sözlük tek anahtarı arar; attention hepsini birden arar · [L1123](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/07-transformerlar.qmd#L1123) Head'lere böl, paralel çalıştır, sonuçları geri yapıştır · [L1655](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/07-transformerlar.qmd#L1655) Tek bir pre-norm transformer bloğu · [L2435](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/07-transformerlar.qmd#L2435) Üç aile, tek fark: hangi hücrelere izin veriliyor · [L2720](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/07-transformerlar.qmd#L2720) Önbellek neyi kazandırıyor, neye mal oluyor · [L2989](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/07-transformerlar.qmd#L2989) Bir token, sekiz uzman, ikisi çalışıyor. Aynı soruyu yanıtlayan şekli yerinde iyileştir. Yeni şekil gerekiyorsa mevcut figür numaralarını ve bağlantılarını koru.

**Etkileşim denetimi** · [`headChoice`](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/07-transformerlar.qmd#L445), [`qkvStage`](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/07-transformerlar.qmd#L849), [`qkvScaleOn`](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/07-transformerlar.qmd#L861), [`qkvMaskOn`](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/07-transformerlar.qmd#L868), [`qkvWho`](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/07-transformerlar.qmd#L985), [`blkStage`](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/07-transformerlar.qmd#L1803), [`peDim`](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/07-transformerlar.qmd#L2098), [`peN`](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/07-transformerlar.qmd#L2103), [`mskKind`](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/07-transformerlar.qmd#L2355), [`mskPrefix`](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/07-transformerlar.qmd#L2363), [`kvLayers`](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/07-transformerlar.qmd#L2832), [`kvQHeads`](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/07-transformerlar.qmd#L2837), [`kvScheme`](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/07-transformerlar.qmd#L2842), [`kvCtx`](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/07-transformerlar.qmd#L2850), [`kvBytes`](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/07-transformerlar.qmd#L2855). Her girişte varsayılanı ve bir uç durumu dene. Metinde ilk tıklamadan önce bir tahmin, sonrasında gözlenen farkın açıklaması bulunsun.

Ölçü ve etiketler okunur kalsın. Şemayı SVG, veri grafiğini hesaplanan değerlerle üret. Rengi tek ayırt edici işaret yapma. Dar ekranda ve koyu temada sınayıp görselin sonucunu Türkçe alternatif metinle aktar.

## 4. Kısa uygulama · Tek bir dikkat başını elle kontrol edin

Bu örneği ana metnin akışına göre bir “Kendin dene” kutusunda veya çözümde kullan. Ana fikri anlamak için Python çalıştırmak gerekmesin.

Aşağıdaki bağımsız Python örneği temsili verilerle çalıştırıldı. Kitaptaki deneylerin yerine geçmez. Okurdan çıktıyı görmeden önce tahmin iste.

```python
from math import exp

for scores in [[0, 1, 2], [0, 1, float("-inf")]]:
    a = [exp(x) / sum(map(exp, scores)) for x in scores]
    print(
        [round(x, 3) for x in a],
        round(sum(w * v for w, v in zip(a, [1, 2, 5])), 3),
    )
```

Beklenen çıktı

```text
[0.09, 0.245, 0.665] 3.906
[0.269, 0.731, 0.0] 1.731
```

Puanlar ölçeklenmiş ve temsili. Maske açıldığında son değerin katkısı sıfır olur, kalan ağırlıklar yeniden dağılır.

## 5. Mülakat ve saha kararı

Mevcut [mülakat kısmını](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/07-transformerlar.qmd#L3380) koru. İlk sorudaki regresyon ön bilgisini kaldır. Adaydan önce giriş örneğiyle konuşmasını, ardından teknik tanıma geçmesini iste. [L3394](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/07-transformerlar.qmd#L3394) ve [L3456](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/07-transformerlar.qmd#L3456) bu iki düzenlemenin başlangıç noktalarıdır. Benzer soru varsa yeni sürümüyle birleştir. Şirket atfı ekleme. Aşağıdaki iki soru bu revizyon için özgün olarak hazırlandı. Cevapları kitapta açılır kutuda ver.

**1. Maske uygulandıktan sonra satır neden yine 1?**

İyi yanıtta aranacaklar → Yasak konumun payı sıfırlandı ve kalanlar yeniden normalize edildi. Tamamı kapalı satırı ayrıca ele alırım.

**2. En yüksek ağırlık model kararını açıklar mı?**

İyi yanıtta aranacaklar → Tek bir dikkat başının etkisi değer vektörü, diğer dikkat başları ve sonraki katmanlarla değişir. Bir müdahale testi isterim.

### Bölüm sonu uygulaması

[Sezgi kontrollerinde](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/07-transformerlar.qmd#L3249) okura önce kararını yazdır. [Alıştırmalarda](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/07-transformerlar.qmd#L3502) aşağıdaki görevi ekle veya aynı hedefli bir alıştırmayla birleştir.

**Görev** · İki izinli puan eşit, değerler 2 ve 8. Sonra ikinci anahtarı maskele.

**Başarı ölçütü** · İlk değer 5, ikincisi 2. Okur maskelenmiş konumun katkısının neden kaybolduğunu anlatır.

**Bağlantı** · 8’de bu ağırlıkları hangi verinin değiştirdiğini sor.

## 6. Okuru doğru kaynağa götür

[Daha derine](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/07-transformerlar.qmd#L3467) kısmının başında bu kısa rotayı ver. Her bağlantıyı ilgili kavramın ilk uygulamasından da erişilebilir kıl. Uzun kaynak listesini ikinci katmanda koru.

- [Transformer Explainer: LLM Transformer Model Visually Explained](https://poloclub.github.io/transformer-explainer/) · Transformer Explainer’da bir dikkat başının puanlarını izle.
- [Makale · Attention Is All You Need](https://arxiv.org/abs/1706.03762) · Özgün makalenin 3.2 bölümünü şekille eşleştir. *Önerilen bağlantı.*
- [The Illustrated Transformer – Jay Alammar – Visualizing machine learning one concept at a time.](https://jalammar.github.io/illustrated-transformer/) · Illustrated Transformer üzerinden artık bağlantının yerini bul.

Metin içindeki dayanaklardan `@sutskever2014sequence`, `@bahdanau2015neural`, `@vaswani2017attention` için kanıtladıkları iddiayı koru. Yeni atıf gerekiyorsa önce ortak `en/references.bib` içinde mevcut anahtarı ara. İngilizce sürüme dokunmadan gerekli eklemeleri teslim notunda öner.

## 7. Teslim kontrolü

- [ ] İlk okumada gerekli kavramları birer Türkçe cümleyle tanımladın. Formül varsa birimi, bir sayısal adımı ve koşulu yazdın. İleri ayrıntıyı açmadan görev çözülebiliyor.
- [ ] `#sec-transformerlar` ve kullanılan alt çapalar korunuyor. “Bölüm durumu” kutusundaki ölçüm kapsamı ve sürüm bilgisi yöntem notuna, dil bağlantısı sayfa sonuna taşındı.
- [ ] Yeni örnek, gerçek deney ve varsayım ayrı etiketlendi. Değişen girdiyle üretilen bütün sayılar yeniden hesaplandı veya açıkça bekleyen iş olarak ayrıldı.
- [ ] Kaynak depoda `make check` ve `quarto render tr` sonuçlarını, mobil görünümü ve değişen etkileşimleri raporla. Yapmadığın kontrolü geçti diye işaretleme. Ortak sözlük ve İngilizce eşleme ihtiyaçlarını ayrı listele.
