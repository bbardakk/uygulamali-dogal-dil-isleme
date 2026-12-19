# 04 · Metin Temsillerini Karşılaştırmak: Sayımlar ve Embedding'ler

**Türkçe revizyon talimatı · P0**  
[Yayımlanmış sayfa](https://bbardakk.github.io/uygulamali-dogal-dil-isleme/tr/chapters/04-karsilastirma.html) · [Quarto kaynağı](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/04-karsilastirma.qmd#L1) · İncelenen dosya sürümü `d8ab733bcb`

Yalnız `tr/chapters/04-karsilastirma.qmd` üzerinde Türkçe revizyon yap. Önce güncel kaynağı aç. Satırlar kaydıysa başlık ve çapa üzerinden eşleştir. İngilizce metni değiştirme. Kaynağa erişemiyorsan bu notlardan ölçüm veya özgün pasaj uydurma. Düzenlenmiş Quarto metnini ve kısa değişiklik dökümünü teslim et.

## 1. Okur neyi yapabilmeli?

İki temsili aynı bölme ve aynı başarı ölçüsüyle karşılaştırır. Ana okur bilgisayar mühendisliği öğrencisi veya uygulayıcı. Konuya başka bir alandan gelen okur da ilk örneği istatistik dersi almadan izleyebilmeli.

**Mevcut metne ilişkin karar** · Buradaki Türkçe ürün yorumları kitabın en iyi ortak veri omurgalarından biri. Yedi yöntemin sıralamasını ilk ekranda verme. 10.000 test yorumu, çoğunluk kuralı ve azınlık hatasından başla. “Raunt” yerine “Aynı sınıflandırıcıyla sayımlar” ve “Aynı sınıflandırıcıyla vektörler” başlıklarını dene. Sondaki pompa cümlesini uzun bir teslimat yorumuna çevir.

**Örnek değişikliğinin izleri** · [L1080](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/04-karsilastirma.qmd#L1080), [L1921](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/04-karsilastirma.qmd#L1921), [L1922](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/04-karsilastirma.qmd#L1922). Bunlar başlangıç noktaları. İlgili OJS, tablo, resim alt yazısı, kod ve çözümde eski örneğin kalan parçalarını ayrıca ara.

**Doğrudan kullanılabilecek cümle** · 1921–1925’te “Paket mağazadan geçen hafta yola çıkmasına rağmen gecikti” örneğini kullan. Boşluktan ayrıldığında sekiz sözcük, özne ve yüklem arasında altı sözcük var. Harf ve noktalama ayarlarını önceden açıkla.

### Önerilen açılış

> Her yoruma “memnun” diyen bir sistem, çoğu üründe şaşırtıcı derecede başarılı görünür. İade ekibinde çalışsaydınız hangi yanlışları ilk gün fark ederdiniz?

**Başlık düzeltmesi** · [L1498](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/04-karsilastirma.qmd#L1498) “Kesişim noktası: embedding'ler ne zaman kazanır” → **Etiket sayısı değişince kazanan da değişiyor mu?**

## 2. Ana metni bu sırayla kur

Satırlar mevcut kaynak dosyasını gösterir. Tabloyu yukarıdan aşağıya izle. Önce örneğe karar verdir, sonra kavramı adlandır. Her adımda yalnız bir yeni karar ekle.

| Sıra | Satırlar | Mevcut alt başlık | Yapılacak düzenleme |
|---:|---|---|---|
| 1 | [34–186](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/04-karsilastirma.qmd#L34-L186) | İki temsil ailesini aynı görevde karşılaştırmak | Sabit ve değişen deney bileşenlerini ayır |
| 2 | [187–355](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/04-karsilastirma.qmd#L187-L355) | Problem | Bölme, tekrar temizliği ve etiketleri tanıt |
| 3 | [356–475](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/04-karsilastirma.qmd#L356-L475) | İlk skorun sakladığı sınıf hatası | Önce kaçırılan sınıfı say |
| 4 | [476–637](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/04-karsilastirma.qmd#L476-L637) | Türkçeyi token'lara ayırmak ve oradaki tuzak | I/İ tuzağını birim test yap |
| 5 | [638–932](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/04-karsilastirma.qmd#L638-L932) | 1. raunt — 2. bölümün yöntemleri | Kelime ve karakteri karşılaştır |
| 6 | [933–1128](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/04-karsilastirma.qmd#L933-L1128) | 2. raunt — 3. bölümün yöntemleri | Ortalamayı aynı koşullarda ekle |
| 7 | [1342–1497](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/04-karsilastirma.qmd#L1342-L1497) | Skor farkını anlamak için hata örnekleri | İki yönlü hata çifti göster |
| 8 | [1826–1874](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/04-karsilastirma.qmd#L1826-L1874) | Bilerek seçmek | Veri bütçesine göre karar ver |
| 9 | [1875–1943](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/04-karsilastirma.qmd#L1875-L1943) | Unigram torbasının ve ortalamanın ortak sınırı: kelime sırası | Kalite ve fiyat çiftini 6’ya bağla |

### Ayrıntıları yerleştir

| Satırlar | Mevcut alt başlık | Koru, kısalt veya taşı |
|---|---|---|
| [1129–1341](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/04-karsilastirma.qmd#L1129-L1341) | Sözlük dışı (out-of-vocabulary) sınavı | OOV eşik taramasını ek deneye ayır |
| [1498–1722](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/04-karsilastirma.qmd#L1498-L1722) | Kesişim noktası: embedding'ler ne zaman kazanır | Öğrenme eğrisinin ana sonucunu koru, bootstrap ayrıntısını katla |
| [1723–1825](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/04-karsilastirma.qmd#L1723-L1825) | Bunun bedeli ne | Bellek hesabına birimler ekle |

## 3. Görseli bir soruyu yanıtlayacak biçimde tasarla

Aynı testte çoğunluk ve TF-IDF için doğruluk ve makro F1’i iki ayrı sütun grafiğinde çiz. Her ikisinde 0–100 kullan. Kesişim grafiğinde farklı eğitim büyüklüklerindeki kazananları ayrı görselde tut. Okur hangi ölçütte sıralamanın döndüğünü işaretlesin.

**Mevcut şekillerle ilişki** · [L105](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/04-karsilastirma.qmd#L105) Tek veri kümesi, iki yol, tek sınıflandırıcı · [L1241](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/04-karsilastirma.qmd#L1241) Alt kelimeler ne satın alıyor, karşılığında ne ödetiyor · [L1560](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/04-karsilastirma.qmd#L1560) Bu kurulumda sıralama etiket sayısıyla değişiyor. Aynı soruyu yanıtlayan şekli yerinde iyileştir. Yeni şekil gerekiyorsa mevcut figür numaralarını ve bağlantılarını koru.

Ölçü ve etiketler okunur kalsın. Şemayı SVG, veri grafiğini hesaplanan değerlerle üret. Rengi tek ayırt edici işaret yapma. Dar ekranda ve koyu temada sınayıp görselin sonucunu Türkçe alternatif metinle aktar.

## 4. Kısa uygulama · Çoğunluk yanılsamasını kurun

Mevcut Python blokları → [211–226](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/04-karsilastirma.qmd#L211-L226), [283–297](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/04-karsilastirma.qmd#L283-L297), [484–487](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/04-karsilastirma.qmd#L484-L487), [499–506](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/04-karsilastirma.qmd#L499-L506), [538–543](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/04-karsilastirma.qmd#L538-L543), [645–663](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/04-karsilastirma.qmd#L645-L663), [942–954](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/04-karsilastirma.qmd#L942-L954). Girdi hazırlığını bir kez göster. Aynı işlemi tekrarlayan blokları ana metinden uygulamaya taşı.

**Eşlik eden uygulama** · [Türkçe Jupyter defteri](https://github.com/bbardakk/uygulamali-dogal-dil-isleme-notebooks/blob/main/tr/chapters/04-karsilastirma/04-karsilastirma.ipynb) · 75 hücre. Kitapta bağlantısını göster. Deneyi değiştirirsen defterdeki giriş ve beklenen sonuçları da karşılaştır.

Aşağıdaki bağımsız Python örneği temsili verilerle çalıştırıldı. Kitaptaki deneylerin yerine geçmez. Okurdan çıktıyı görmeden önce tahmin iste.

```python
y = [1] * 94 + [0] * 6
print(sum(t == 1 for t in y) / len(y))
print(
    "yakalanan olumsuz", sum(t == 0 and p == 0 for t, p in zip(y, [1] * 100))
)
```

Beklenen çıktı

```text
0.94
yakalanan olumsuz 0
```

Bu 100 sentetik kaydı yayımlanmış sonuç tablosundan ayrı göster. Çoğunluk tahmininin olumsuz sınıf duyarlılığını ayrıca yazdır.

## 5. Mülakat ve saha kararı

Mevcut [mülakat kısmını](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/04-karsilastirma.qmd#L2038) koru. İlk soruyu gündelik örnekle cevaplat. Son soruda adayın kararını değiştirecek bir karşı örnek iste. [L2052](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/04-karsilastirma.qmd#L2052) ve [L2117](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/04-karsilastirma.qmd#L2117) bu iki düzenlemenin başlangıç noktalarıdır. Benzer soru varsa yeni sürümüyle birleştir. Şirket atfı ekleme. Aşağıdaki iki soru bu revizyon için özgün olarak hazırlandı. Cevapları kitapta açılır kutuda ver.

**1. Bir yöntem diğerini bir puan geçti. Yayımlar mısın?**

İyi yanıtta aranacaklar → Aynı test örnekleri üzerindeki farkın belirsizliğini, alt grupları ve sorgu maliyetini incelerim.

**2. Testte az görülen kelimeleri sözlüğe ekler misin?**

İyi yanıtta aranacaklar → Dönüşümü eğitimde öğrenir, doğrulamada seçer, testte yalnız uygularım. Sözlük kapsamını ayrıca raporlarım.

### Bölüm sonu uygulaması

[Sezgi kontrollerinde](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/04-karsilastirma.qmd#L1944) okura önce kararını yazdır. [Alıştırmalarda](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/04-karsilastirma.qmd#L2172) aşağıdaki görevi ekle veya aynı hedefli bir alıştırmayla birleştir.

**Görev** · Yeni yöntemi yalnız 500 yorumda, eskisini 10.000 yorumda puanlayan tabloyu onar.

**Başarı ölçütü** · İki yöntem ortak satırlarda yeniden ölçülür. Doğal sınıf oranı ve seçimde kullanılan doğrulama kümesi yazılır.

**Bağlantı** · 5’te aynı satırların etiketlerini sorgula.

## 6. Okuru doğru kaynağa götür

[Daha derine](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/04-karsilastirma.qmd#L2129) kısmının başında bu kısa rotayı ver. Her bağlantıyı ilgili kavramın ilk uygulamasından da erişilebilir kıl. Uzun kaynak listesini ikinci katmanda koru.

- [Hugging Face · turkish_product_reviews](https://huggingface.co/datasets/fthbrmnby/turkish_product_reviews/) · Kullanılan Türkçe yorum derleminin etiket kökeni ve lisans açıklamasını incele.
- [scikit-learn · model selection](https://scikit-learn.org/stable/model_selection.html) · scikit-learn model seçiminde ayrılmış testin rolünü kontrol et.
- [GitHub · facebookresearch/fastText](https://github.com/facebookresearch/fastText) · fastText deposunda sözcük vektörüyle denetimli sınıflandırma komutlarını ayır.

Metin içindeki dayanaklardan `@barmanbay2020turkishreviews`, `@oflazer1994two`, `@dror2018hitchhikers` için kanıtladıkları iddiayı koru. Yeni atıf gerekiyorsa önce ortak `en/references.bib` içinde mevcut anahtarı ara. İngilizce sürüme dokunmadan gerekli eklemeleri teslim notunda öner.

## 7. Teslim kontrolü

- [ ] İlk okumada gerekli kavramları birer Türkçe cümleyle tanımladın. Formül varsa birimi, bir sayısal adımı ve koşulu yazdın. İleri ayrıntıyı açmadan görev çözülebiliyor.
- [ ] `#sec-karsilastirma` ve kullanılan alt çapalar korunuyor. “Bölüm durumu” kutusundaki ölçüm kapsamı ve sürüm bilgisi yöntem notuna, dil bağlantısı sayfa sonuna taşındı.
- [ ] Yeni örnek, gerçek deney ve varsayım ayrı etiketlendi. Değişen girdiyle üretilen bütün sayılar yeniden hesaplandı veya açıkça bekleyen iş olarak ayrıldı.
- [ ] Kaynak depoda `make check` ve `quarto render tr` sonuçlarını, mobil görünümü ve değişen etkileşimleri raporla. Yapmadığın kontrolü geçti diye işaretleme. Ortak sözlük ve İngilizce eşleme ihtiyaçlarını ayrı listele.
