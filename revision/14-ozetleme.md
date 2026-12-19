# 14 · Özetleme

**Türkçe revizyon talimatı · P1**  
[Yayımlanmış sayfa](https://bbardakk.github.io/uygulamali-dogal-dil-isleme/tr/chapters/14-ozetleme.html) · [Quarto kaynağı](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/14-ozetleme.qmd#L1) · İncelenen dosya sürümü `5ee9839762`

Yalnız `tr/chapters/14-ozetleme.qmd` üzerinde Türkçe revizyon yap. Önce güncel kaynağı aç. Satırlar kaydıysa başlık ve çapa üzerinden eşleştir. İngilizce metni değiştirme. Kaynağa erişemiyorsan bu notlardan ölçüm veya özgün pasaj uydurma. Düzenlenmiş Quarto metnini ve kısa değişiklik dökümünü teslim et.

## 1. Okur neyi yapabilmeli?

Özetin her iddiasına kaynakta dayanak bulur. Ana okur bilgisayar mühendisliği öğrencisi veya uygulayıcı. Konuya başka bir alandan gelen okur da ilk örneği istatistik dersi almadan izleyebilmeli.

**Mevcut metne ilişkin karar** · Dört eksenli görev tablosunu örnekten sonra göster. “Çıkarımsal” yerine ilk geçişte “metinden cümle seçerek özetleme” de. XL-Sum’da 3.397 haber ile LLM için seçilen 500 haberi ayır. Karşılaştırmayı ortak kimliklerde yaptığını açıkla ya da sonuçları ayrı sun.

### Önerilen açılış

> “Kütüphane hafta sonu açık. Ancak pazar günü çocuk bölümü kapalı.” Pazar günü çocuğuyla gidecek biri için ilk cümleyi seçmek iyi bir özet mi?

**Başlık düzeltmesi** · [L997](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/14-ozetleme.qmd#L997) “Kaynağa sadakat” → **Özet kaynağın anlamını koruyor mu?**

## 2. Ana metni bu sırayla kur

Satırlar mevcut kaynak dosyasını gösterir. Tabloyu yukarıdan aşağıya izle. Önce örneğe karar verdir, sonra kavramı adlandır. Her adımda yalnız bir yeni karar ekle.

| Sıra | Satırlar | Mevcut alt başlık | Yapılacak düzenleme |
|---:|---|---|---|
| 1 | [42–92](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/14-ozetleme.qmd#L42-L92) | "Şunu özetle" tek bir görev değildir | Okur ve uzunluğu belirle |
| 2 | [257–362](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/14-ozetleme.qmd#L257-L362) | Çıkarımsal baseline'lar ve tavanları | İlk cümleyi seç |
| 3 | [997–1250](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/14-ozetleme.qmd#L997-L1250) | Kaynağa sadakat | Kaybolan istisnayı işaretle |
| 4 | [363–708](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/14-ozetleme.qmd#L363-L708) | ROUGE neyi ölçer, neyi bozar | ROUGE ile ters örneği ölç |
| 5 | [709–809](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/14-ozetleme.qmd#L709-L809) | Soyutlayıcı özetleme | Yeniden yazdır |
| 6 | [810–996](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/14-ozetleme.qmd#L810-L996) | Uzun belgeler | Bölünen belgeyi birleştir |
| 7 | [1416–1487](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/14-ozetleme.qmd#L1416-L1487) | Üretimde özetleme | Yayın öncesi doğrulama ekle |

### Ayrıntıları yerleştir

| Satırlar | Mevcut alt başlık | Koru, kısalt veya taşı |
|---|---|---|
| [93–256](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/14-ozetleme.qmd#L93-L256) | Derlemi modellemeden önce betimlemek | Derlem tablosunun ayrıntısını katla |
| [1251–1415](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/14-ozetleme.qmd#L1251-L1415) | LLM'in hakemliği ve size neye mal olduğu | Hakem tasarımını 22’ye bağla |
| [1700–1731](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/14-ozetleme.qmd#L1700-L1731) | 2026 alet çantası | Araçları işleve göre seç |
| [1732–1808](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/14-ozetleme.qmd#L1732-L1808) | Lab: bir derlemi özetleyin ve ona güvenilip güvenilemeyeceğini bulun | Tek tek iddia denetimi iste |

## 3. Görseli bir soruyu yanıtlayacak biçimde tasarla

Mevcut üç hattın istisna kaybı şekline cümle kimlikleri ekle. Aday özetteki her iddiadan destekleyen cümleye ok çiz. Kaybolan “pazar” için boş bağlantı bırak. Okur istisnayı kurtaran en kısa özeti yazsın.

**Mevcut şekillerle ilişki** · [L858](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/14-ozetleme.qmd#L858) Aynı belge üzerinde üç hat ve her birinin istisnayı yitirdiği yer. Aynı soruyu yanıtlayan şekli yerinde iyileştir. Yeni şekil gerekiyorsa mevcut figür numaralarını ve bağlantılarını koru.

**Etkileşim denetimi** · [`rougeTokInput`](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/14-ozetleme.qmd#L444). Her girişte varsayılanı ve bir uç durumu dene. Metinde ilk tıklamadan önce bir tahmin, sonrasında gözlenen farkın açıklaması bulunsun.

Ölçü ve etiketler okunur kalsın. Şemayı SVG, veri grafiğini hesaplanan değerlerle üret. Rengi tek ayırt edici işaret yapma. Dar ekranda ve koyu temada sınayıp görselin sonucunu Türkçe alternatif metinle aktar.

## 4. Kısa uygulama · Kelime örtüşmesini yanıltın

Mevcut Python blokları → [99–103](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/14-ozetleme.qmd#L99-L103), [417–421](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/14-ozetleme.qmd#L417-L421), [591–606](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/14-ozetleme.qmd#L591-L606), [740–752](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/14-ozetleme.qmd#L740-L752). Girdi hazırlığını bir kez göster. Aynı işlemi tekrarlayan blokları ana metinden uygulamaya taşı.

Aşağıdaki bağımsız Python örneği temsili verilerle çalıştırıldı. Kitaptaki deneylerin yerine geçmez. Okurdan çıktıyı görmeden önce tahmin iste.

```python
ref = "pazar günü çocuk bölümü kapalı".split()
for s in [
    "pazar günü çocuk bölümü açık",
    "pazar çocuk salonu hizmet vermiyor",
]:
    print(len(set(ref) & set(s.split())))
```

Beklenen çıktı

```text
4
2
```

Bu benzersiz sözcük kesişimi yalnız sezgi deneyidir. ROUGE adı verme. Ardından gerçek ROUGE aracında ve insan denetiminde sıralamaları karşılaştır.

## 5. Mülakat ve saha kararı

Mevcut [mülakat kısmını](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/14-ozetleme.qmd#L1613) koru. İlk soruyu gündelik örnekle cevaplat. Son soruda adayın kararını değiştirecek bir karşı örnek iste. [L1628](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/14-ozetleme.qmd#L1628) ve [L1689](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/14-ozetleme.qmd#L1689) bu iki düzenlemenin başlangıç noktalarıdır. Benzer soru varsa yeni sürümüyle birleştir. Şirket atfı ekleme. Aşağıdaki iki soru bu revizyon için özgün olarak hazırlandı. Cevapları kitapta açılır kutuda ver.

**1. Haber özetinde neyi yayıma engel sayarsın?**

İyi yanıtta aranacaklar → Kaynaksız tarih, sayı ve ters çevrilen olumsuzluk için ayrı hata kategorileri tanımlarım.

**2. Parçalı özetler tutarlı, bütün yanlış. Nereye bakarsın?**

İyi yanıtta aranacaklar → Koşul ile istisnanın farklı parçalarda kalıp kalmadığını ve birleşimde düşen kanıtı izlerim.

### Bölüm sonu uygulaması

[Sezgi kontrollerinde](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/14-ozetleme.qmd#L1488) okura önce kararını yazdır. [Alıştırmalarda](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/14-ozetleme.qmd#L1809) aşağıdaki görevi ekle veya aynı hedefli bir alıştırmayla birleştir.

**Görev** · Bir duyurudan tarih, olumsuzluk ve istisna içeren tek cümlelik özet yaz.

**Başarı ölçütü** · Her iddianın belge konumu gösterilir. Genel kural istisnayı yanlış biçimde kapsamamalı.

**Bağlantı** · 15’te benzer bir anlam kaybını çeviride izlet.

## 6. Okuru doğru kaynağa götür

[Daha derine](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/14-ozetleme.qmd#L1856) kısmının başında bu kısa rotayı ver. Her bağlantıyı ilgili kavramın ilk uygulamasından da erişilebilir kıl. Uzun kaynak listesini ikinci katmanda koru.

- [GitHub · csebuetnlp/xl-sum](https://github.com/csebuetnlp/xl-sum) · XL-Sum deposunda dil ve bölme bilgisini doğrula.
- [Makale · ROUGE](https://aclanthology.org/W04-1013/) · ROUGE makalesinden örtüşme ölçüsünü seç. *Önerilen bağlantı.*

Metin içindeki dayanaklardan `@hasan2021xlsum`, `@grusky2018newsroom`, `@narayan2018xsum` için kanıtladıkları iddiayı koru. Yeni atıf gerekiyorsa önce ortak `en/references.bib` içinde mevcut anahtarı ara. İngilizce sürüme dokunmadan gerekli eklemeleri teslim notunda öner.

## 7. Teslim kontrolü

- [ ] İlk okumada gerekli kavramları birer Türkçe cümleyle tanımladın. Formül varsa birimi, bir sayısal adımı ve koşulu yazdın. İleri ayrıntıyı açmadan görev çözülebiliyor.
- [ ] `#sec-ozetleme` ve kullanılan alt çapalar korunuyor. “Bölüm durumu” kutusundaki ölçüm kapsamı ve sürüm bilgisi yöntem notuna, dil bağlantısı sayfa sonuna taşındı.
- [ ] Yeni örnek, gerçek deney ve varsayım ayrı etiketlendi. Değişen girdiyle üretilen bütün sayılar yeniden hesaplandı veya açıkça bekleyen iş olarak ayrıldı.
- [ ] Kaynak depoda `make check` ve `quarto render tr` sonuçlarını, mobil görünümü ve değişen etkileşimleri raporla. Yapmadığın kontrolü geçti diye işaretleme. Ortak sözlük ve İngilizce eşleme ihtiyaçlarını ayrı listele.
