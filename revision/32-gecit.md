# 32 · Geçit Katmanı: Yönlendirme, Maliyet ve Yönetişim

**Türkçe revizyon talimatı · P0**  
[Yayımlanmış sayfa](https://bbardakk.github.io/uygulamali-dogal-dil-isleme/tr/chapters/32-gecit.html) · [Quarto kaynağı](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/32-gecit.qmd#L1) · İncelenen dosya sürümü `a50bde77dd`

Yalnız `tr/chapters/32-gecit.qmd` üzerinde Türkçe revizyon yap. Önce güncel kaynağı aç. Satırlar kaydıysa başlık ve çapa üzerinden eşleştir. İngilizce metni değiştirme. Kaynağa erişemiyorsan bu notlardan ölçüm veya özgün pasaj uydurma. Düzenlenmiş Quarto metnini ve kısa değişiklik dökümünü teslim et.

## 1. Okur neyi yapabilmeli?

Geçitte yeniden kullanım ve yönlendirme kararlarını ayırır. Ana okur bilgisayar mühendisliği öğrencisi veya uygulayıcı. Konuya başka bir alandan gelen okur da ilk örneği istatistik dersi almadan izleyebilmeli.

**Mevcut metne ilişkin karar** · 15 sorgu çiftinin içinde 447. satırdaki pompa garantisi çifti ölçülmüş. Yeni bilet çiftine 0,982 değerini taşıma. İlkini ayrı deney kaydına al veya yeni çifti aynı model ve ayarlarla ölç. Cevap önbelleği ile 31’deki ortak ön ek önbelleğini ayır.

**Örnek değişikliğinin izleri** · [L74](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/32-gecit.qmd#L74), [L75](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/32-gecit.qmd#L75), [L256](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/32-gecit.qmd#L256), [L447](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/32-gecit.qmd#L447), [L703](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/32-gecit.qmd#L703), [L807](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/32-gecit.qmd#L807), [L995](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/32-gecit.qmd#L995). Bunlar başlangıç noktaları. İlgili OJS, tablo, resim alt yazısı, kod ve çözümde eski örneğin kalan parçalarını ayrıca ara.

**Yeni karşılaştırma grubu** · Aynı anlam için “Bileti geri verebilir miyim?” ve “Bilet iadesi mümkün mü?” çiftini, niyet farkı için açılıştaki çifti kullan. Üçüncü kontrol aynı metnin iki farklı kişiden gelmesi olsun. Beklenen davranışı vektör benzerliği hesaplamadan önce yaz.

### Önerilen açılış

> “Biletim iade edilebilir mi?” ve “Biletim iade edildi mi?” Birbirine yakın iki soru. Biri genel kuralı, diğeri bir kişinin güncel kaydını istiyor. Aynı kayıtlı yanıtı kullanır mıydınız?

**Başlık düzeltmesi** · [L397](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/32-gecit.qmd#L397) “Tam eşleşmeli ve anlamsal cevap önbelleği: farklı riskler” → **Benzer iki soruya aynı yanıt verilir mi?**

## 2. Ana metni bu sırayla kur

Satırlar mevcut kaynak dosyasını gösterir. Tabloyu yukarıdan aşağıya izle. Önce örneğe karar verdir, sonra kavramı adlandır. Her adımda yalnız bir yeni karar ekle.

| Sıra | Satırlar | Mevcut alt başlık | Yapılacak düzenleme |
|---:|---|---|---|
| 1 | [34–78](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/32-gecit.qmd#L34-L78) | Geçit ne işe yarar | Tek isteğin geçitteki yolu |
| 2 | [397–627](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/32-gecit.qmd#L397-L627) | Tam eşleşmeli ve anlamsal cevap önbelleği: farklı riskler | Yanlış yeniden kullanım örneği |
| 3 | [79–191](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/32-gecit.qmd#L79-L191) | Bütçeler, kotalar ve önceden fiyatlandıramadığınız yarı | Bütçe ayırma ve kesinleştirme |
| 4 | [192–288](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/32-gecit.qmd#L192-L288) | Devretme ve durumu kötüleştiren yeniden deneme | Sınırlı yeniden deneme |
| 5 | [289–396](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/32-gecit.qmd#L289-L396) | Maliyete göre yönlendirme ve dayandığı sinyal | Yönlendirme sinyali |
| 6 | [671–710](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/32-gecit.qmd#L671-L710) | Politika için tek geçiş noktası | Politika ve denetim |

### Ayrıntıları yerleştir

| Satırlar | Mevcut alt başlık | Koru, kısalt veya taşı |
|---|---|---|
| [628–670](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/32-gecit.qmd#L628-L670) | Sürümleri sabitlemek ve bir kullanımdan kaldırmadan sağ çıkmak | Sürüm taşımasını kontrol listesine al |
| [937–965](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/32-gecit.qmd#L937-L965) | 2026 alet çantası | Sağlayıcı listesini kısalt |
| [966–1058](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/32-gecit.qmd#L966-L1058) | Lab: başıboş bir döngüyü durduran bir geçit | Bütçe aşımını sahte çağrılarla ölç |

## 3. Görseli bir soruyu yanıtlayacak biçimde tasarla

Genel tarife ve kullanıcı kaydı için iki yol çiz. Önce erişim kapsamı, güncellik ve yeniden kullanım izni sorulsun. Yalnız uygun dalda benzerlik karşılaştır. Başka kullanıcıya ait cevap herhangi bir eşikte aday olmasın.

Ölçü ve etiketler okunur kalsın. Şemayı SVG, veri grafiğini hesaplanan değerlerle üret. Rengi tek ayırt edici işaret yapma. Dar ekranda ve koyu temada sınayıp görselin sonucunu Türkçe alternatif metinle aktar.

## 4. Kısa uygulama · Bütçeyi koruyun

Bu örneği ana metnin akışına göre bir “Kendin dene” kutusunda veya çözümde kullan. Ana fikri anlamak için Python çalıştırmak gerekmesin.

Aşağıdaki bağımsız Python örneği temsili verilerle çalıştırıldı. Kitaptaki deneylerin yerine geçmez. Okurdan çıktıyı görmeden önce tahmin iste.

```python
kalan = 10
for ust, gercek in [(6, 4), (7, 3), (4, 2)]:
    if ust > kalan:
        print("beklet")
        continue
    kalan -= gercek
    print(kalan)
```

Beklenen çıktı

```text
6
beklet
4
```

Birimler kurgusal ve çağrılar seri. Eş zamanlı istekler için üst sınırı atomik ayırma ve kullanılmayan payı iade etme adımını ayrıca çiz.

## 5. Mülakat ve saha kararı

Mevcut [mülakat kısmını](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/32-gecit.qmd#L840) koru. İlk soruyu gündelik örnekle cevaplat. Son soruda adayın kararını değiştirecek bir karşı örnek iste. [L853](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/32-gecit.qmd#L853) ve [L924](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/32-gecit.qmd#L924) bu iki düzenlemenin başlangıç noktalarıdır. Benzer soru varsa yeni sürümüyle birleştir. Şirket atfı ekleme. Aşağıdaki iki soru bu revizyon için özgün olarak hazırlandı. Cevapları kitapta açılır kutuda ver.

**1. Anlamsal önbellekte yüksek eşik yeterli mi?**

İyi yanıtta aranacaklar → Kimlik, güncellik ve olumsuzluk farklılıkları yakın vektörler üretebilir. Kişisel işlem sonucunu ortak havuza almam.

**2. İki katmanda üçer toplam deneme kaç çağrı yapar?**

İyi yanıtta aranacaklar → Her dış denemede iç bütçe yenilenirse dokuz. Tek toplam sınır ve zaman bütçesi koyarım.

### Bölüm sonu uygulaması

[Sezgi kontrollerinde](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/32-gecit.qmd#L711) okura önce kararını yazdır. [Alıştırmalarda](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/32-gecit.qmd#L1059) aşağıdaki görevi ekle veya aynı hedefli bir alıştırmayla birleştir.

**Görev** · İki farklı hesaptan birebir aynı sorgu geldi. Önce hangi kontrol yapılmalı?

**Başarı ölçütü** · Kullanıcı, veri kapsamı, güncellik ve izin kontrolü yapılmadan ortak sonuç döndürülmez.

**Bağlantı** · 33’te model tekrarının işlem tekrarından farkını göster.

## 6. Okuru doğru kaynağa götür

[Daha derine](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/32-gecit.qmd#L1113) kısmının başında bu kısa rotayı ver. Her bağlantıyı ilgili kavramın ilk uygulamasından da erişilebilir kıl. Uzun kaynak listesini ikinci katmanda koru.

- [Google SRE - Cascading Failures: Reducing System Outage](https://sre.google/sre-book/addressing-cascading-failures/) · Google SRE kitabında yeniden deneme yükünü incele.
- [GitHub · BerriAI/litellm](https://github.com/BerriAI/litellm) · LiteLLM deposunda geçit ve istemci rollerini karşılaştır.

Metin içindeki dayanaklardan `@beyer2016sre`, `@chen2023frugalgpt`, `@ong2024routellm` için kanıtladıkları iddiayı koru. Yeni atıf gerekiyorsa önce ortak `en/references.bib` içinde mevcut anahtarı ara. İngilizce sürüme dokunmadan gerekli eklemeleri teslim notunda öner.

## 7. Teslim kontrolü

- [ ] İlk okumada gerekli kavramları birer Türkçe cümleyle tanımladın. Formül varsa birimi, bir sayısal adımı ve koşulu yazdın. İleri ayrıntıyı açmadan görev çözülebiliyor.
- [ ] `#sec-gecit` ve kullanılan alt çapalar korunuyor. “Bölüm durumu” kutusundaki ölçüm kapsamı ve sürüm bilgisi yöntem notuna, dil bağlantısı sayfa sonuna taşındı.
- [ ] Yeni örnek, gerçek deney ve varsayım ayrı etiketlendi. Değişen girdiyle üretilen bütün sayılar yeniden hesaplandı veya açıkça bekleyen iş olarak ayrıldı.
- [ ] Kaynak depoda `make check` ve `quarto render tr` sonuçlarını, mobil görünümü ve değişen etkileşimleri raporla. Yapmadığın kontrolü geçti diye işaretleme. Ortak sözlük ve İngilizce eşleme ihtiyaçlarını ayrı listele.
