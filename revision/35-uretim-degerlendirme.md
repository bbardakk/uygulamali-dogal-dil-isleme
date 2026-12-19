# 35 · Üretimde Değerlendirme

**Türkçe revizyon talimatı · P1**  
[Yayımlanmış sayfa](https://bbardakk.github.io/uygulamali-dogal-dil-isleme/tr/chapters/35-uretim-degerlendirme.html) · [Quarto kaynağı](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/35-uretim-degerlendirme.qmd#L1) · İncelenen dosya sürümü `06745e30bf`

Yalnız `tr/chapters/35-uretim-degerlendirme.qmd` üzerinde Türkçe revizyon yap. Önce güncel kaynağı aç. Satırlar kaydıysa başlık ve çapa üzerinden eşleştir. İngilizce metni değiştirme. Kaynağa erişemiyorsan bu notlardan ölçüm veya özgün pasaj uydurma. Düzenlenmiş Quarto metnini ve kısa değişiklik dökümünü teslim et.

## 1. Okur neyi yapabilmeli?

Doğal oynaklık ile sürüm kaynaklı değişimi sınamak için karşılaştırma kurar. Ana okur bilgisayar mühendisliği öğrencisi veya uygulayıcı. Konuya başka bir alandan gelen okur da ilk örneği istatistik dersi almadan izleyebilmeli.

**Mevcut metne ilişkin karar** · 100 şablon örneği ve beş tekrarın gürültü deneyini açılışa getir. Bir kuralın silinmesi ile kuralların yer değiştirmesini ayır. Alan doğruluğu ve eksiksiz kayıt oranı için ayrı payda ver. Örnek açılışın sayıları temsili kalsın.

### Önerilen açılış

> Dün 100 kaydın 92’si doğruydu. Bugün 90. Ekip bir cümleyi değiştirdiği için mi sonuç düştü? Hiçbir şeyi değiştirmeden tekrar çalıştırdığınızda ne olacağını biliyor musunuz?

**Başlık düzeltmesi** · [L111](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/35-uretim-degerlendirme.qmd#L111) “Kapının gerçekte görebildiği” → **Yeni sürüm gerçekten kötüleşti mi?**

## 2. Ana metni bu sırayla kur

Satırlar mevcut kaynak dosyasını gösterir. Tabloyu yukarıdan aşağıya izle. Önce örneğe karar verdir, sonra kavramı adlandır. Her adımda yalnız bir yeni karar ekle.

| Sıra | Satırlar | Mevcut alt başlık | Yapılacak düzenleme |
|---:|---|---|---|
| 1 | [111–335](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/35-uretim-degerlendirme.qmd#L111-L335) | Kapının gerçekte görebildiği | Değişmeyen sürümde dağılım |
| 2 | [80–110](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/35-uretim-degerlendirme.qmd#L80-L110) | Bir prompt değişikliği bir kod değişikliğidir | İstem farkını göster |
| 3 | [336–455](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/35-uretim-degerlendirme.qmd#L336-L455) | Kapıyı doğru durumlarda tetiklenecek biçimde tasarlamak | Durdurma kuralını önceden yaz |
| 4 | [36–79](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/35-uretim-degerlendirme.qmd#L36-L79) | Merdiven ve her basamağın yakalayabildiği | Çevrimdışı, gölge ve kanarya sırası |
| 5 | [456–538](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/35-uretim-degerlendirme.qmd#L456-L538) | Altın kümenin bir yaşam döngüsü var | Hata örneğini test havuzuna kat |
| 6 | [672–717](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/35-uretim-degerlendirme.qmd#L672-L717) | Bir panoda birbirinin aynı görünen üç kayma türü | Kayma kaynağını ayır |
| 7 | [747–768](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/35-uretim-degerlendirme.qmd#L747-L768) | Bu kısmın kurmaya çalıştığı döngü | Döngüyü kapat |

### Ayrıntıları yerleştir

| Satırlar | Mevcut alt başlık | Koru, kısalt veya taşı |
|---|---|---|
| [539–578](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/35-uretim-degerlendirme.qmd#L539-L578) | Canlı trafiği tamamını puanlamadan puanlamak | Örnekleme ağırlıklarını ileri kutuya al |
| [579–671](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/35-uretim-degerlendirme.qmd#L579-L671) | Kullanıcı geri bildirimi ve A/B testleri | A/B ayrıntısını ayır |
| [718–746](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/35-uretim-degerlendirme.qmd#L718-L746) | Belirsiz vakaları insanlara yönlendirmek | İnsan kuyruğuna kapasite ekle |
| [1001–1030](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/35-uretim-degerlendirme.qmd#L1001-L1030) | 2026 alet çantası | Araçları sadeleştir |
| [1031–1104](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/35-uretim-degerlendirme.qmd#L1031-L1104) | Lab: değerlendirme kapısının yanlış engelleme ve yakalama oranını ölçün | Yanlış engelleme ile kaçırmayı ayrı ölç |

## 3. Görseli bir soruyu yanıtlayacak biçimde tasarla

Aynı sürümün beş noktasını ve iki değişikliğin beşer noktasını ham olarak göster. Üstüne karar sınırı ekle. Sınırın deneyden önce seçildiğini belirt. Kritik alan hataları için ayrı bir işaret kullan.

**Mevcut şekillerle ilişki** · [L382](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/35-uretim-degerlendirme.qmd#L382) Gürültü tabanına karşı sinyal, alan doğruluğu. Aynı soruyu yanıtlayan şekli yerinde iyileştir. Yeni şekil gerekiyorsa mevcut figür numaralarını ve bağlantılarını koru.

Ölçü ve etiketler okunur kalsın. Şemayı SVG, veri grafiğini hesaplanan değerlerle üret. Rengi tek ayırt edici işaret yapma. Dar ekranda ve koyu temada sınayıp görselin sonucunu Türkçe alternatif metinle aktar.

## 4. Kısa uygulama · Oynaklığı gözlemleyin

Bu örneği ana metnin akışına göre bir “Kendin dene” kutusunda veya çözümde kullan. Ana fikri anlamak için Python çalıştırmak gerekmesin.

Aşağıdaki bağımsız Python örneği temsili verilerle çalıştırıldı. Kitaptaki deneylerin yerine geçmez. Okurdan çıktıyı görmeden önce tahmin iste.

```python
runs = [91, 93, 90, 92, 92]
print(min(runs), max(runs), sum(runs) / len(runs))
```

Beklenen çıktı

```text
90 93 91.6
```

Beş sentetik tekrarın aralığı güven aralığı değildir. Bu örnekle dağıtım eşiği tahmin etme. Gerçek karşılaştırmada aynı kayıtları eşleştir.

## 5. Mülakat ve saha kararı

Mevcut [mülakat kısmını](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/35-uretim-degerlendirme.qmd#L905) koru. İlk soruyu gündelik örnekle cevaplat. Son soruda adayın kararını değiştirecek bir karşı örnek iste. [L918](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/35-uretim-degerlendirme.qmd#L918) ve [L989](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/35-uretim-degerlendirme.qmd#L989) bu iki düzenlemenin başlangıç noktalarıdır. Benzer soru varsa yeni sürümüyle birleştir. Şirket atfı ekleme. Aşağıdaki iki soru bu revizyon için özgün olarak hazırlandı. Cevapları kitapta açılır kutuda ver.

**1. Her düşüşte sürümü durdurur musun?**

İyi yanıtta aranacaklar → Önceden tanımlı pratik farkı, belirsizliği ve kritik ihlal kuralını ayrı uygularım.

**2. Olumsuz oy azaldı, sistem iyileşti mi?**

İyi yanıtta aranacaklar → Oy verenlerin ve trafik türlerinin değişimini, bağımsız rastgele denetimi ve yanıt oranını kontrol ederim.

### Bölüm sonu uygulaması

[Sezgi kontrollerinde](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/35-uretim-degerlendirme.qmd#L769) okura önce kararını yazdır. [Alıştırmalarda](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/35-uretim-degerlendirme.qmd#L1105) aşağıdaki görevi ekle veya aynı hedefli bir alıştırmayla birleştir.

**Görev** · Aynı model sabitken yalnız gelen soru türleri değişti. Hangi tabloyu istersin?

**Başarı ölçütü** · Dilim payları, dilim içi başarı ve sabit bileşimli karşılaştırma gerekir. Model değişimi varsayılmaz.

**Bağlantı** · 36 ve 37’ye iki farklı durdurma ölçütü taşı.

## 6. Okuru doğru kaynağa götür

[Daha derine](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/35-uretim-degerlendirme.qmd#L1155) kısmının başında bu kısa rotayı ver. Her bağlantıyı ilgili kavramın ilk uygulamasından da erişilebilir kıl. Uzun kaynak listesini ikinci katmanda koru.

- [GitHub · promptfoo/promptfoo](https://github.com/promptfoo/promptfoo) · promptfoo deposunda regresyon testi tanımını incele.
- [GitHub · Arize-ai/phoenix](https://github.com/Arize-ai/phoenix) · Phoenix deposunda iz ile değerlendirmeyi ilişkilendir.

Bu bölümdeki dış bağlantıları yalnızca genel okuma listesinde bırakma. Sürüme bağlı bir iddia için ilgili belgeyi, örnek hesap için varsayımları hemen yanında göster.

## 7. Teslim kontrolü

- [ ] İlk okumada gerekli kavramları birer Türkçe cümleyle tanımladın. Formül varsa birimi, bir sayısal adımı ve koşulu yazdın. İleri ayrıntıyı açmadan görev çözülebiliyor.
- [ ] `#sec-uretim-degerlendirme` ve kullanılan alt çapalar korunuyor. “Bölüm durumu” kutusundaki ölçüm kapsamı ve sürüm bilgisi yöntem notuna, dil bağlantısı sayfa sonuna taşındı.
- [ ] Yeni örnek, gerçek deney ve varsayım ayrı etiketlendi. Değişen girdiyle üretilen bütün sayılar yeniden hesaplandı veya açıkça bekleyen iş olarak ayrıldı.
- [ ] Kaynak depoda `make check` ve `quarto render tr` sonuçlarını, mobil görünümü ve değişen etkileşimleri raporla. Yapmadığın kontrolü geçti diye işaretleme. Ortak sözlük ve İngilizce eşleme ihtiyaçlarını ayrı listele.
