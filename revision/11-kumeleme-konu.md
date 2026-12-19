# 11 · Benzerlik, Kümeleme ve Konu Keşfi

**Türkçe revizyon talimatı · P0**  
[Yayımlanmış sayfa](https://bbardakk.github.io/uygulamali-dogal-dil-isleme/tr/chapters/11-kumeleme-konu.html) · [Quarto kaynağı](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/11-kumeleme-konu.qmd#L1) · İncelenen dosya sürümü `dffa865279`

Yalnız `tr/chapters/11-kumeleme-konu.qmd` üzerinde Türkçe revizyon yap. Önce güncel kaynağı aç. Satırlar kaydıysa başlık ve çapa üzerinden eşleştir. İngilizce metni değiştirme. Kaynağa erişemiyorsan bu notlardan ölçüm veya özgün pasaj uydurma. Düzenlenmiş Quarto metnini ve kısa değişiklik dökümünü teslim et.

## 1. Okur neyi yapabilmeli?

İyi bir kümelemeyi verilecek işe göre sınar. Ana okur bilgisayar mühendisliği öğrencisi veya uygulayıcı. Konuya başka bir alandan gelen okur da ilk örneği istatistik dersi almadan izleyebilmeli.

**Mevcut metne ilişkin karar** · Beş çiftlik elle hazırlanmış deneyi öne çek. 50.000 yorumun 4. bölümle aynı satırlar olmadığını görünür tut. Büyük harften bozulan sözlük vakasını ilk küme sonuçlarından hemen sonra ver. Etiketle yapılan triyajı etiketsiz keşiften ayır.

### Önerilen açılış

> “Kutu ezik ama ürün sağlam” ile “Kutu sağlam ama ürün ezik” aynı ekibe mi gitmeli? Paketleme sorunlarını arayan kişiyle duygu analizi yapan kişi aynı grupları istemeyebilir.

**Başlık düzeltmesi** · [L1925](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/11-kumeleme-konu.qmd#L1925) “Getiri: "başarısız" bir kümeleme ne işe yarar” → **Kümeler incelemeyi hızlandırıyor mu?**

## 2. Ana metni bu sırayla kur

Satırlar mevcut kaynak dosyasını gösterir. Tabloyu yukarıdan aşağıya izle. Önce örneğe karar verdir, sonra kavramı adlandır. Her adımda yalnız bir yeni karar ekle.

| Sıra | Satırlar | Mevcut alt başlık | Yapılacak düzenleme |
|---:|---|---|---|
| 1 | [35–134](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/11-kumeleme-konu.qmd#L35-L134) | Okuyamadığınız derlem | İnceleme bütçesini ver |
| 2 | [135–397](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/11-kumeleme-konu.qmd#L135-L397) | Kümeleyebilmeniz için "benzer"in ne anlama gelmesi gerekir | Benzerliğin amacını seç |
| 3 | [398–617](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/11-kumeleme-konu.qmd#L398-L617) | Yakın kopyalar: elde edilebilecek en ucuz kazanç | Kopyayı ayır |
| 4 | [618–729](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/11-kumeleme-konu.qmd#L618-L729) | Üç temsil ve maliyetleri | Aynı çifti temsillerde karşılaştır |
| 5 | [730–1075](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/11-kumeleme-konu.qmd#L730-L1075) | k-means ve sizin adınıza yaptığı dört varsayım | Bir merkez ataması yaptır |
| 6 | [1076–1263](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/11-kumeleme-konu.qmd#L1076-L1263) | Kaç küme? | Kararsız örneği tartış |
| 7 | [1655–1924](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/11-kumeleme-konu.qmd#L1655-L1924) | Kümelemenin bulduğu hata | Sözlük hatasını teşhis ettir |
| 8 | [1925–2182](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/11-kumeleme-konu.qmd#L1925-L2182) | Getiri: "başarısız" bir kümeleme ne işe yarar | İnceleme eğrisini yorumlat |
| 9 | [2183–2249](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/11-kumeleme-konu.qmd#L2183-L2249) | Kümeleri bir dil modeliyle adlandırmak | Adın uymadığı üyeyi göster |

### Ayrıntıları yerleştir

| Satırlar | Mevcut alt başlık | Koru, kısalt veya taşı |
|---|---|---|
| [1264–1448](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/11-kumeleme-konu.qmd#L1264-L1448) | Şekil yanlış olduğunda: yoğunluk tabanlı kümeleme | Yoğunluk kümelerini ikinci yöntem olarak katla |
| [1449–1654](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/11-kumeleme-konu.qmd#L1449-L1654) | Klasik ve embedding çağı konu modelleri | LDA ile BERTopic’i soru bazında karşılaştır |
| [2424–2485](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/11-kumeleme-konu.qmd#L2424-L2485) | 2026 alet çantası | Tarihli araç listesini kaynakçaya yaklaştır |
| [2486–2589](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/11-kumeleme-konu.qmd#L2486-L2589) | Lab: sahibi olduğunuz bir derlem için triyaj eğrisi kurun | Rastgele incelemeyi kontrol grubu yap |

## 3. Görseli bir soruyu yanıtlayacak biçimde tasarla

Var olan triyaj grafiğinde ilk 20 inceleme için dikey kesit ekle. Rastgele sıra ve küme sırası için bulunan hata sayısını yaz. Aynı panelde örnek yorumlar görünsün. İki boyutlu izdüşümü başarı kanıtı olarak kullanma.

**Mevcut şekillerle ilişki** · [L216](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/11-kumeleme-konu.qmd#L216) Aynı kosinüs dört farklı anlama geliyor · [L444](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/11-kumeleme-konu.qmd#L444) 1,25 milyar karşılaştırma neden hiç yapılmıyor · [L769](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/11-kumeleme-konu.qmd#L769) Dört varsayım, çizilmiş hâliyle · [L936](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/11-kumeleme-konu.qmd#L936) On dört $k$ değeri, üç temsil, dört puan ve küme büyüklüğü · [L1737](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/11-kumeleme-konu.qmd#L1737) Bir büyük harften bozuk bir sözlüğe dört adım · [L1970](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/11-kumeleme-konu.qmd#L1970) Aynı üç kümeleme, iki soru, zıt cevaplar · [L2051](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/11-kumeleme-konu.qmd#L2051) En kötü kümeden başlayarak okuyun; eğri köşegenden ayrılıyor. Aynı soruyu yanıtlayan şekli yerinde iyileştir. Yeni şekil gerekiyorsa mevcut figür numaralarını ve bağlantılarını koru.

**Etkileşim denetimi** · [`kmMetric`](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/11-kumeleme-konu.qmd#L905). Her girişte varsayılanı ve bir uç durumu dene. Metinde ilk tıklamadan önce bir tahmin, sonrasında gözlenen farkın açıklaması bulunsun.

Ölçü ve etiketler okunur kalsın. Şemayı SVG, veri grafiğini hesaplanan değerlerle üret. Rengi tek ayırt edici işaret yapma. Dar ekranda ve koyu temada sınayıp görselin sonucunu Türkçe alternatif metinle aktar.

## 4. Kısa uygulama · İnceleme sırasını ölçün

Bu örneği ana metnin akışına göre bir “Kendin dene” kutusunda veya çözümde kullan. Ana fikri anlamak için Python çalıştırmak gerekmesin.

Aşağıdaki bağımsız Python örneği temsili verilerle çalıştırıldı. Kitaptaki deneylerin yerine geçmez. Okurdan çıktıyı görmeden önce tahmin iste.

```python
for errors in [[1, 1, 0, 0, 0, 1], [0, 1, 0, 1, 1, 0]]:
    print([sum(errors[:k]) for k in (2, 4, 6)])
```

Beklenen çıktı

```text
[2, 2, 3]
[1, 2, 3]
```

İki sıralama aynı sayıda hata içeriyor. İki kayıtlık bütçede kazanan neden farklı? Gerçek çalışmada rastgele sırayı çok kez tekrarla.

## 5. Mülakat ve saha kararı

Mevcut [mülakat kısmını](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/11-kumeleme-konu.qmd#L2361) koru. İlk soruyu gündelik örnekle cevaplat. Son soruda adayın kararını değiştirecek bir karşı örnek iste. [L2375](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/11-kumeleme-konu.qmd#L2375) ve [L2416](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/11-kumeleme-konu.qmd#L2416) bu iki düzenlemenin başlangıç noktalarıdır. Benzer soru varsa yeni sürümüyle birleştir. Şirket atfı ekleme. Aşağıdaki iki soru bu revizyon için özgün olarak hazırlandı. Cevapları kitapta açılır kutuda ver.

**1. Küme içi benzerlik arttı, destek ekibi yarar gördü mü?**

İyi yanıtta aranacaklar → Sabit inceleme süresinde yakalanan farklı sorunlara ve tekrar oranına bakarım.

**2. En büyük küme yalnız “İ” içeriyor. Konu mu?**

İyi yanıtta aranacaklar → Ham metne dönüp büyük harf ve birleşen Unicode işaretlerini kontrol eder, dönüşümü düzelterek yeniden kümelerim.

### Bölüm sonu uygulaması

[Sezgi kontrollerinde](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/11-kumeleme-konu.qmd#L2250) okura önce kararını yazdır. [Alıştırmalarda](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/11-kumeleme-konu.qmd#L2590) aşağıdaki görevi ekle veya aynı hedefli bir alıştırmayla birleştir.

**Görev** · Aynı 20 yorumu konuya ve şikâyet türüne göre iki kez grupla.

**Başarı ölçütü** · Her gruba bir temsilci ve bir sınır örneği seçilir. Başarı hangi ekibin neyi bulmak istediğine bağlıdır.

**Bağlantı** · 12’ye yeterince etiket olduğunda değişen hedefle geç.

## 6. Okuru doğru kaynağa götür

[Daha derine](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/11-kumeleme-konu.qmd#L2672) kısmının başında bu kısa rotayı ver. Her bağlantıyı ilgili kavramın ilk uygulamasından da erişilebilir kıl. Uzun kaynak listesini ikinci katmanda koru.

- [scikit-learn · clustering](https://scikit-learn.org/stable/modules/clustering.html) · scikit-learn’de küme varsayımlarını veri biçimiyle eşleştir.
- [How to Use t-SNE Effectively](https://distill.pub/2016/misread-tsne/) · Distill yazısında izdüşümde uzaklık yorumunun sınırlarını oku.
- [BERTopic](https://maartengr.github.io/BERTopic/) · BERTopic adımlarında temsil ile konu adlandırmayı ayır.

Metin içindeki dayanaklardan `@steck2024cosine`, `@broder1997resemblance`, `@indyk1998approximate` için kanıtladıkları iddiayı koru. Yeni atıf gerekiyorsa önce ortak `en/references.bib` içinde mevcut anahtarı ara. İngilizce sürüme dokunmadan gerekli eklemeleri teslim notunda öner.

## 7. Teslim kontrolü

- [ ] İlk okumada gerekli kavramları birer Türkçe cümleyle tanımladın. Formül varsa birimi, bir sayısal adımı ve koşulu yazdın. İleri ayrıntıyı açmadan görev çözülebiliyor.
- [ ] `#sec-kumeleme-konu` ve kullanılan alt çapalar korunuyor. “Bölüm durumu” kutusundaki ölçüm kapsamı ve sürüm bilgisi yöntem notuna, dil bağlantısı sayfa sonuna taşındı.
- [ ] Yeni örnek, gerçek deney ve varsayım ayrı etiketlendi. Değişen girdiyle üretilen bütün sayılar yeniden hesaplandı veya açıkça bekleyen iş olarak ayrıldı.
- [ ] Kaynak depoda `make check` ve `quarto render tr` sonuçlarını, mobil görünümü ve değişen etkileşimleri raporla. Yapmadığın kontrolü geçti diye işaretleme. Ortak sözlük ve İngilizce eşleme ihtiyaçlarını ayrı listele.
