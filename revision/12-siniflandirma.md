# 12 · Metin Sınıflandırma

**Türkçe revizyon talimatı · P0**  
[Yayımlanmış sayfa](https://bbardakk.github.io/uygulamali-dogal-dil-isleme/tr/chapters/12-siniflandirma.html) · [Quarto kaynağı](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/12-siniflandirma.qmd#L1) · İncelenen dosya sürümü `c9609ad0ad`

Yalnız `tr/chapters/12-siniflandirma.qmd` üzerinde Türkçe revizyon yap. Önce güncel kaynağı aç. Satırlar kaydıysa başlık ve çapa üzerinden eşleştir. İngilizce metni değiştirme. Kaynağa erişemiyorsan bu notlardan ölçüm veya özgün pasaj uydurma. Düzenlenmiş Quarto metnini ve kısa değişiklik dökümünü teslim et.

## 1. Okur neyi yapabilmeli?

Yanlış karar bedeline göre bir eşik seçer ve ayrı veride sınar. Ana okur bilgisayar mühendisliği öğrencisi veya uygulayıcı. Konuya başka bir alandan gelen okur da ilk örneği istatistik dersi almadan izleyebilmeli.

**Mevcut metne ilişkin karar** · 76,21 makro F1 ve %93,68 doğruluk farklı hedefleri temsil ediyor. Önce tek bir karar verdir. Ardından 40.000 eğitim kaydının 32.000 ve 8.000 ayrımını ve 2.000’lik ortak LLM örneğini görünür yap. 10.000’lik sonuçla alt örneği tek sıralamada birleştirme.

### Önerilen açılış

> Bir olumsuz yorumu kaçırmak beş gereksiz incelemeye bedel. Model bir yoruma %30 olumsuzluk olasılığı verdi. Yorumu bir çalışana aktarır mıydınız?

**Başlık düzeltmesi** · [L41](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/12-siniflandirma.qmd#L41) “Yenilmesi gereken tek sayı” → **Sadece çoğunluğu seçen bir sistem ne kadar başarılı görünür?**

## 2. Ana metni bu sırayla kur

Satırlar mevcut kaynak dosyasını gösterir. Tabloyu yukarıdan aşağıya izle. Önce örneğe karar verdir, sonra kavramı adlandır. Her adımda yalnız bir yeni karar ekle.

| Sıra | Satırlar | Mevcut alt başlık | Yapılacak düzenleme |
|---:|---|---|---|
| 1 | [41–319](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/12-siniflandirma.qmd#L41-L319) | Yenilmesi gereken tek sayı | Çoğunluğun kaçırdığı sınıf |
| 2 | [667–1066](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/12-siniflandirma.qmd#L667-L1066) | Doğruluğun ötesindeki metrikler | Bir hata matrisinden iki oran |
| 3 | [320–377](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/12-siniflandirma.qmd#L320-L377) | Geçilmesi zor baseline'lar | Basit model |
| 4 | [1067–1254](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/12-siniflandirma.qmd#L1067-L1254) | Sınıf dengesizliği | Azınlık hatasının nedeni |
| 5 | [1255–1624](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/12-siniflandirma.qmd#L1255-L1624) | O sayı bir olasılık mı? | Kalibrasyon kovası |
| 6 | [1625–1765](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/12-siniflandirma.qmd#L1625-L1765) | Eşiği bir maliyet matrisinden seçmek | Eşik seçimi |
| 7 | [2671–2979](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/12-siniflandirma.qmd#L2671-L2979) | Bir disiplin olarak hata analizi | Yanlış örneklerin dökümü |

### Ayrıntıları yerleştir

| Satırlar | Mevcut alt başlık | Koru, kısalt veya taşı |
|---|---|---|
| [378–666](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/12-siniflandirma.qmd#L378-L666) | Encoder modelleri fine-tune etmek | Encoder ayarlarını laboratuvara taşı |
| [1766–2352](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/12-siniflandirma.qmd#L1766-L2352) | LLM'lerle zero-shot ve few-shot | LLM karşılaştırmasının örneklem notunu tablo üzerine koy |
| [2353–2670](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/12-siniflandirma.qmd#L2353-L2670) | Küçük model mi, LLM mi: kesişim | Birim maliyet ve hacim varsayımını ayır |
| [3292–3345](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/12-siniflandirma.qmd#L3292-L3345) | 2026 alet çantası | Araçları tarihleyerek daralt |
| [3346–3483](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/12-siniflandirma.qmd#L3346-L3483) | Lab: gerçek bir servis bütçesiyle bir sınıflandırıcı yayına alın | Yayın kararını bağımsız testle bağla |

## 3. Görseli bir soruyu yanıtlayacak biçimde tasarla

Eşik aracında her noktada kaç şikâyet kaçıyor ve kaç kayıt gereksiz gidiyor göster. Pozitif sınıfı “olumsuz yorum” diye sabitle. Maliyet katsayısı değişince aynı puanlar için seçilen eşik hareket etsin. Kalibrasyon grafiğini ayrı tut.

**Mevcut şekillerle ilişki** · [L208](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/12-siniflandirma.qmd#L208) Hangi dilim neye karar vermeye yetkili · [L1101](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/12-siniflandirma.qmd#L1101) Dört yöntem sıralamayı değiştiriyor. Biri kararı değiştiriyor. · [L2699](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/12-siniflandirma.qmd#L2699) Model değiştirmek bir ödünleşim, bir yükseltme değil. Aynı soruyu yanıtlayan şekli yerinde iyileştir. Yeni şekil gerekiyorsa mevcut figür numaralarını ve bağlantılarını koru.

**Etkileşim denetimi** · [`curveMetric`](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/12-siniflandirma.qmd#L535), [`threshMetric`](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/12-siniflandirma.qmd#L752), [`rocSpace`](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/12-siniflandirma.qmd#L1008), [`relModel`](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/12-siniflandirma.qmd#L1406), [`relPick`](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/12-siniflandirma.qmd#L1418), [`costRatio`](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/12-siniflandirma.qmd#L1688), [`llmMetric`](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/12-siniflandirma.qmd#L2050). Her girişte varsayılanı ve bir uç durumu dene. Metinde ilk tıklamadan önce bir tahmin, sonrasında gözlenen farkın açıklaması bulunsun.

Ölçü ve etiketler okunur kalsın. Şemayı SVG, veri grafiğini hesaplanan değerlerle üret. Rengi tek ayırt edici işaret yapma. Dar ekranda ve koyu temada sınayıp görselin sonucunu Türkçe alternatif metinle aktar.

## 4. Kısa uygulama · Beklenen kayıpla karar verin

Mevcut Python blokları → [138–143](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/12-siniflandirma.qmd#L138-L143), [3437–3450](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/12-siniflandirma.qmd#L3437-L3450). Girdi hazırlığını bir kez göster. Aynı işlemi tekrarlayan blokları ana metinden uygulamaya taşı.

Aşağıdaki bağımsız Python örneği temsili verilerle çalıştırıldı. Kitaptaki deneylerin yerine geçmez. Okurdan çıktıyı görmeden önce tahmin iste.

```python
for p in (0.1, 0.3, 0.8):
    incele = 1 * (1 - p)
    kacir = 5 * p
    print(p, "incele" if incele < kacir else "beklet")
```

Beklenen çıktı

```text
0.1 beklet
0.3 incele
0.8 incele
```

Doğru karara maliyet sıfır. Kalibre olasılık, sabit maliyet ve sınırsız kapasite varsayımıyla sınır 1/6. Günlük kapasite dolarsa sıralama gerekir.

## 5. Mülakat ve saha kararı

Mevcut [mülakat kısmını](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/12-siniflandirma.qmd#L3133) koru. İlk soruyu gündelik örnekle cevaplat. Son soruda adayın kararını değiştirecek bir karşı örnek iste. [L3147](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/12-siniflandirma.qmd#L3147) ve [L3241](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/12-siniflandirma.qmd#L3241) bu iki düzenlemenin başlangıç noktalarıdır. Benzer soru varsa yeni sürümüyle birleştir. Şirket atfı ekleme. Aşağıdaki iki soru bu revizyon için özgün olarak hazırlandı. Cevapları kitapta açılır kutuda ver.

**1. Eşik neden 0,5 olmasın?**

İyi yanıtta aranacaklar → Hata maliyetleri ve kapasite farklıdır. Eşiği doğrulama verisinde seçerim.

**2. AUC değişmeden iş yükü arttı. Neyi kontrol edersin?**

İyi yanıtta aranacaklar → Dağılımı, kalibrasyonu ve eşik üstü hacmi zaman dilimlerinde incelerim.

### Bölüm sonu uygulaması

[Sezgi kontrollerinde](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/12-siniflandirma.qmd#L2980) okura önce kararını yazdır. [Alıştırmalarda](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/12-siniflandirma.qmd#L3484) aşağıdaki görevi ekle veya aynı hedefli bir alıştırmayla birleştir.

**Görev** · Bir kaçırma iki yanlış alarm değerindeyken yeni teorik eşiği bul.

**Başarı ölçütü** · Doğru kararlar bedelsizse eşik 1/3 olur. Tahmin olasılığının kalibre olması gerektiği yazılır.

**Bağlantı** · 13’te bir belgenin tek sınıfından kelime aralıklarına geç.

## 6. Okuru doğru kaynağa götür

[Daha derine](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/12-siniflandirma.qmd#L3561) kısmının başında bu kısa rotayı ver. Her bağlantıyı ilgili kavramın ilk uygulamasından da erişilebilir kıl. Uzun kaynak listesini ikinci katmanda koru.

- [scikit-learn · calibration](https://scikit-learn.org/stable/modules/calibration.html) · Kalibrasyon eğrisinde tahmin ile gözlenen oranı ayır.
- [GitHub · huggingface/setfit](https://github.com/huggingface/setfit) · SetFit deposunda az örnekli kurulumun karşılaştırma koşullarını belirle.

Metin içindeki dayanaklardan `@niculescu2005predicting`, `@schweter2020berturk`, `@warner2025modernbert` için kanıtladıkları iddiayı koru. Yeni atıf gerekiyorsa önce ortak `en/references.bib` içinde mevcut anahtarı ara. İngilizce sürüme dokunmadan gerekli eklemeleri teslim notunda öner.

## 7. Teslim kontrolü

- [ ] İlk okumada gerekli kavramları birer Türkçe cümleyle tanımladın. Formül varsa birimi, bir sayısal adımı ve koşulu yazdın. İleri ayrıntıyı açmadan görev çözülebiliyor.
- [ ] `#sec-siniflandirma` ve kullanılan alt çapalar korunuyor. “Bölüm durumu” kutusundaki ölçüm kapsamı ve sürüm bilgisi yöntem notuna, dil bağlantısı sayfa sonuna taşındı.
- [ ] Yeni örnek, gerçek deney ve varsayım ayrı etiketlendi. Değişen girdiyle üretilen bütün sayılar yeniden hesaplandı veya açıkça bekleyen iş olarak ayrıldı.
- [ ] Kaynak depoda `make check` ve `quarto render tr` sonuçlarını, mobil görünümü ve değişen etkileşimleri raporla. Yapmadığın kontrolü geçti diye işaretleme. Ortak sözlük ve İngilizce eşleme ihtiyaçlarını ayrı listele.
