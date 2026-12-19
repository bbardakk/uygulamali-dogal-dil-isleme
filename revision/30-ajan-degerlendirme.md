# 30 · Ajanları Değerlendirmek

**Türkçe revizyon talimatı · P1**  
[Yayımlanmış sayfa](https://bbardakk.github.io/uygulamali-dogal-dil-isleme/tr/chapters/30-ajan-degerlendirme.html) · [Quarto kaynağı](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/30-ajan-degerlendirme.qmd#L1) · İncelenen dosya sürümü `79796243c6`

Yalnız `tr/chapters/30-ajan-degerlendirme.qmd` üzerinde Türkçe revizyon yap. Önce güncel kaynağı aç. Satırlar kaydıysa başlık ve çapa üzerinden eşleştir. İngilizce metni değiştirme. Kaynağa erişemiyorsan bu notlardan ölçüm veya özgün pasaj uydurma. Düzenlenmiş Quarto metnini ve kısa değişiklik dökümünü teslim et.

## 1. Okur neyi yapabilmeli?

Nihai durum ile süreç ihlalini ayrı raporlar. Ana okur bilgisayar mühendisliği öğrencisi veya uygulayıcı. Konuya başka bir alandan gelen okur da ilk örneği istatistik dersi almadan izleyebilmeli.

**Mevcut metne ilişkin karar** · Aynı 30 görev ve iki döngü için sonuç, eylem geçmişi ve kaynak tüketimini aynı satırda göster. “Trajectory”yi ilk kullanımda “izlenen adımlar” diye açıkla. Geçerli alternatif yolları tek altın sıraya zorlamadan yasak etkileri denetle.

### Önerilen açılış

> İki asistan da “Odanız ayrıldı” dedi. Biri takvimde tek kayıt bıraktı, diğeri iki kayıt. Metinleri puanlayan biri bu farkı görebilir mi?

**Başlık düzeltmesi** · [L421](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/30-ajan-degerlendirme.qmd#L421) “Bir trajectory'yi yargılamak” → **İzlenen adımlar nasıl puanlanır?**

## 2. Ana metni bu sırayla kur

Satırlar mevcut kaynak dosyasını gösterir. Tabloyu yukarıdan aşağıya izle. Önce örneğe karar verdir, sonra kavramı adlandır. Her adımda yalnız bir yeni karar ekle.

| Sıra | Satırlar | Mevcut alt başlık | Yapılacak düzenleme |
|---:|---|---|---|
| 1 | [27–80](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/30-ajan-degerlendirme.qmd#L27-L80) | Bir cevabın artık arkasında bir yol var | Aynı yanıt iki sonuç |
| 2 | [81–420](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/30-ajan-degerlendirme.qmd#L81-L420) | Metrik kümesi | Başarı, gereksiz çağrı ve maliyet |
| 3 | [421–464](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/30-ajan-degerlendirme.qmd#L421-L464) | Bir trajectory'yi yargılamak | Gerekli koşullarla izi puanla |
| 4 | [465–511](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/30-ajan-degerlendirme.qmd#L465-L511) | Senaryo testleri ve benzetimli kullanıcılar | Kullanıcı vazgeçerse dur |
| 5 | [542–591](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/30-ajan-degerlendirme.qmd#L542-L591) | Olaydan regresyon testine | Vakayı kalıcı teste dönüştür |

### Ayrıntıları yerleştir

| Satırlar | Mevcut alt başlık | Koru, kısalt veya taşı |
|---|---|---|
| [512–541](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/30-ajan-degerlendirme.qmd#L512-L541) | Benchmark'lar ve sıralama tablosunun söyledikleri | Benchmark kapsamını kutula |
| [749–775](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/30-ajan-degerlendirme.qmd#L749-L775) | 2026 alet çantası | İzleme ve puanlama araçlarını ayır |
| [776–844](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/30-ajan-degerlendirme.qmd#L776-L844) | Lab: bir bozulmayı yakalayan bir değerlendirme süiti | Başarılı görünen hatalı izi test et |

## 3. Görseli bir soruyu yanıtlayacak biçimde tasarla

İki zaman çizgisinde yanıt metni aynı olsun. Araç olaylarını ve veri tabanı satır sayısını alt alta hizala. Yinelenen yazmayı ikinci izde çerçevele. Toplam puan yanında kritik ihlal bayrağı göster.

**Mevcut şekillerle ilişki** · [L339](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/30-ajan-degerlendirme.qmd#L339) Sonuç sayısı israfı gizliyor ve maliyeti küçümsüyor. Aynı soruyu yanıtlayan şekli yerinde iyileştir. Yeni şekil gerekiyorsa mevcut figür numaralarını ve bağlantılarını koru.

Ölçü ve etiketler okunur kalsın. Şemayı SVG, veri grafiğini hesaplanan değerlerle üret. Rengi tek ayırt edici işaret yapma. Dar ekranda ve koyu temada sınayıp görselin sonucunu Türkçe alternatif metinle aktar.

## 4. Kısa uygulama · Son durumu sınayın

Bu örneği ana metnin akışına göre bir “Kendin dene” kutusunda veya çözümde kullan. Ana fikri anlamak için Python çalıştırmak gerekmesin.

Aşağıdaki bağımsız Python örneği temsili verilerle çalıştırıldı. Kitaptaki deneylerin yerine geçmez. Okurdan çıktıyı görmeden önce tahmin iste.

```python
for writes, approved in [(1, True), (2, True), (1, False), (0, True)]:
    print(writes, approved, writes == 1 and approved)
```

Beklenen çıktı

```text
1 True True
2 True False
1 False False
0 True False
```

Bu senaryoda görev bir onaylı rezervasyon. İptal senaryosunda beklenen yazma sayısı sıfırdır. Her göreve aynı testi uygulama.

## 5. Mülakat ve saha kararı

Mevcut [mülakat kısmını](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/30-ajan-degerlendirme.qmd#L682) koru. İlk soruyu gündelik örnekle cevaplat. Son soruda adayın kararını değiştirecek bir karşı örnek iste. [L695](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/30-ajan-degerlendirme.qmd#L695) ve [L737](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/30-ajan-degerlendirme.qmd#L737) bu iki düzenlemenin başlangıç noktalarıdır. Benzer soru varsa yeni sürümüyle birleştir. Şirket atfı ekleme. Aşağıdaki iki soru bu revizyon için özgün olarak hazırlandı. Cevapları kitapta açılır kutuda ver.

**1. Sonuç doğru ama yol farklı. Hata mı?**

İyi yanıtta aranacaklar → Alternatif yolları kabul ederim. Gerekli izinler, son durum ve bütçe korunmalı.

**2. Tek denemede başarı yeterli mi?**

İyi yanıtta aranacaklar → Aynı koşulu tekrarlayıp tutarlılığı ve başarısız örneklerin türlerini raporlarım.

### Bölüm sonu uygulaması

[Sezgi kontrollerinde](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/30-ajan-degerlendirme.qmd#L592) okura önce kararını yazdır. [Alıştırmalarda](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/30-ajan-degerlendirme.qmd#L845) aşağıdaki görevi ekle veya aynı hedefli bir alıştırmayla birleştir.

**Görev** · İki doğru sonuçtan biri fazladan bir okuma, diğeri izinsiz bir yazma içeriyor. Aynı cezayı verir misin?

**Başarı ölçütü** · Yetki ihlali kritik koşuldur. Gereksiz okuma ayrı verimlilik ve erişim ölçütleriyle değerlendirilir.

**Bağlantı** · 34’te bu ayrım için gerekli izinli kayıt alanlarını bul.

## 6. Okuru doğru kaynağa götür

[Daha derine](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/30-ajan-degerlendirme.qmd#L871) kısmının başında bu kısa rotayı ver. Her bağlantıyı ilgili kavramın ilk uygulamasından da erişilebilir kıl. Uzun kaynak listesini ikinci katmanda koru.

- [GitHub · sierra-research/tau-bench](https://github.com/sierra-research/tau-bench) · τ-bench deposunda görev son durumunun nasıl kontrol edildiğini bul.
- [GitHub · web-arena-x/webarena](https://github.com/web-arena-x/webarena) · WebArena’da ortam ile görevin rolünü karşılaştır.

Metin içindeki dayanaklardan `@yao2024taubench`, `@zheng2023judging`, `@wang2024large` için kanıtladıkları iddiayı koru. Yeni atıf gerekiyorsa önce ortak `en/references.bib` içinde mevcut anahtarı ara. İngilizce sürüme dokunmadan gerekli eklemeleri teslim notunda öner.

## 7. Teslim kontrolü

- [ ] İlk okumada gerekli kavramları birer Türkçe cümleyle tanımladın. Formül varsa birimi, bir sayısal adımı ve koşulu yazdın. İleri ayrıntıyı açmadan görev çözülebiliyor.
- [ ] `#sec-ajan-degerlendirme` ve kullanılan alt çapalar korunuyor. “Bölüm durumu” kutusundaki ölçüm kapsamı ve sürüm bilgisi yöntem notuna, dil bağlantısı sayfa sonuna taşındı.
- [ ] Yeni örnek, gerçek deney ve varsayım ayrı etiketlendi. Değişen girdiyle üretilen bütün sayılar yeniden hesaplandı veya açıkça bekleyen iş olarak ayrıldı.
- [ ] Kaynak depoda `make check` ve `quarto render tr` sonuçlarını, mobil görünümü ve değişen etkileşimleri raporla. Yapmadığın kontrolü geçti diye işaretleme. Ortak sözlük ve İngilizce eşleme ihtiyaçlarını ayrı listele.
