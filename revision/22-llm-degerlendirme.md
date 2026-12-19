# 22 · LLM Sistemlerini Değerlendirmek

**Türkçe revizyon talimatı · P1**  
[Yayımlanmış sayfa](https://bbardakk.github.io/uygulamali-dogal-dil-isleme/tr/chapters/22-llm-degerlendirme.html) · [Quarto kaynağı](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/22-llm-degerlendirme.qmd#L1) · İncelenen dosya sürümü `4ea6e87d22`

Yalnız `tr/chapters/22-llm-degerlendirme.qmd` üzerinde Türkçe revizyon yap. Önce güncel kaynağı aç. Satırlar kaydıysa başlık ve çapa üzerinden eşleştir. İngilizce metni değiştirme. Kaynağa erişemiyorsan bu notlardan ölçüm veya özgün pasaj uydurma. Düzenlenmiş Quarto metnini ve kısa değişiklik dökümünü teslim et.

## 1. Okur neyi yapabilmeli?

Bir farkı değerlendirmek için örneklem ve hakem planı kurar. Ana okur bilgisayar mühendisliği öğrencisi veya uygulayıcı. Konuya başka bir alandan gelen okur da ilk örneği istatistik dersi almadan izleyebilmeli.

**Mevcut metne ilişkin karar** · 60 haberlik hakem denetimini örneklem büyüklüğü hesaplarından ayır. Okurun önce kabul edilebilir hatayı ve önemli bulduğu farkı yazmasını sağla. Güç hesabını bu karardan sonra sun. Hakemin kendi içinde tutarlı olması doğruluğunu kanıtlamaz.

### Önerilen açılış

> İki özetleyici yüz haberin doksanında doğru. Yanlış yaptıkları on haber aynı mı? Yeni sürüme geçmek isteyen bir editör için bu fark neden önemli?

**Başlık düzeltmesi** · [L135](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/22-llm-degerlendirme.qmd#L135) “Değerlendirme kümeniz ne kadar büyük olmalı?” → **Kaç örnek karar vermeye yeter?**

## 2. Ana metni bu sırayla kur

Satırlar mevcut kaynak dosyasını gösterir. Tabloyu yukarıdan aşağıya izle. Önce örneğe karar verdir, sonra kavramı adlandır. Her adımda yalnız bir yeni karar ekle.

| Sıra | Satırlar | Mevcut alt başlık | Yapılacak düzenleme |
|---:|---|---|---|
| 1 | [37–134](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/22-llm-degerlendirme.qmd#L37-L134) | Benchmark'lar sizin değerlendirmeniz değildir | Yayına alma sorusunu yaz |
| 2 | [498–595](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/22-llm-degerlendirme.qmd#L498-L595) | Bir değerlendirme kümesi kurmak | Hata türlerine göre örnek seç |
| 3 | [596–918](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/22-llm-degerlendirme.qmd#L596-L918) | Hakem olarak LLM ve hakemin denetimi | İnsanla ve ters sırayla denetle |
| 4 | [135–497](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/22-llm-degerlendirme.qmd#L135-L497) | Değerlendirme kümeniz ne kadar büyük olmalı? | Gerekli örneklem sorusuna dön |
| 5 | [919–1053](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/22-llm-degerlendirme.qmd#L919-L1053) | Üzerine karar verilebilecek bir sonuç raporlamak | Karar ve belirsizliği raporla |

### Ayrıntıları yerleştir

| Satırlar | Mevcut alt başlık | Koru, kısalt veya taşı |
|---|---|---|
| [135–497](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/22-llm-degerlendirme.qmd#L135-L497) | Değerlendirme kümeniz ne kadar büyük olmalı? | McNemar toplamını açılır türetmeye taşı |
| [1218–1242](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/22-llm-degerlendirme.qmd#L1218-L1242) | 2026 alet çantası | Araçları kullanım amacına indir |
| [1243–1308](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/22-llm-degerlendirme.qmd#L1243-L1308) | Lab: bir hakemi denetleyin, sonra değerlendirmenizi boyutlandırın | Aynı veride hakem ayarlama ve nihai ölçümü ayır |

## 3. Görseli bir soruyu yanıtlayacak biçimde tasarla

İki hakemin karşılaştırmasına bir uyuşmazlık tablosu ekle. İkisinin de doğru ve ikisinin de yanlış olduğu hücreler soluk dursun. Sonucu değiştiren iki hücreyi çerçevele. Okur aynı toplam başarıda farklı hata örtüşmelerini görsün.

**Mevcut şekillerle ilişki** · [L769](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/22-llm-degerlendirme.qmd#L769) Dört ölçüm ve yalnızca üçü hakemleri birbirinden ayırıyor. Aynı soruyu yanıtlayan şekli yerinde iyileştir. Yeni şekil gerekiyorsa mevcut figür numaralarını ve bağlantılarını koru.

**Etkileşim denetimi** · [`evalBase`](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/22-llm-degerlendirme.qmd#L190), [`evalDiff`](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/22-llm-degerlendirme.qmd#L196), [`evalPower`](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/22-llm-degerlendirme.qmd#L202). Her girişte varsayılanı ve bir uç durumu dene. Metinde ilk tıklamadan önce bir tahmin, sonrasında gözlenen farkın açıklaması bulunsun.

Ölçü ve etiketler okunur kalsın. Şemayı SVG, veri grafiğini hesaplanan değerlerle üret. Rengi tek ayırt edici işaret yapma. Dar ekranda ve koyu temada sınayıp görselin sonucunu Türkçe alternatif metinle aktar.

## 4. Kısa uygulama · Aynı skoru ayrıştırın

Mevcut Python blokları → [934–940](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/22-llm-degerlendirme.qmd#L934-L940). Girdi hazırlığını bir kez göster. Aynı işlemi tekrarlayan blokları ana metinden uygulamaya taşı.

Aşağıdaki bağımsız Python örneği temsili verilerle çalıştırıldı. Kitaptaki deneylerin yerine geçmez. Okurdan çıktıyı görmeden önce tahmin iste.

```python
a = set(range(10))
for b in (a, set(range(10, 20))):
    print("ortak hata", len(a & b), "ayrışan", len(a ^ b))
```

Beklenen çıktı

```text
ortak hata 10 ayrışan 0
ortak hata 0 ayrışan 20
```

Kümeler yüz örnek içindeki hata kimlikleri. Bu hesap bir anlamlılık testi değildir. Hangi kayıtların insan denetimine gideceğini gösterir.

## 5. Mülakat ve saha kararı

Mevcut [mülakat kısmını](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/22-llm-degerlendirme.qmd#L1142) koru. İlk soruyu gündelik örnekle cevaplat. Son soruda adayın kararını değiştirecek bir karşı örnek iste. [L1153](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/22-llm-degerlendirme.qmd#L1153) ve [L1205](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/22-llm-degerlendirme.qmd#L1205) bu iki düzenlemenin başlangıç noktalarıdır. Benzer soru varsa yeni sürümüyle birleştir. Şirket atfı ekleme. Aşağıdaki iki soru bu revizyon için özgün olarak hazırlandı. Cevapları kitapta açılır kutuda ver.

**1. Hakem A’yı daha çok seçiyor. Ne kontrol edersin?**

İyi yanıtta aranacaklar → İsimleri gizler, sırayı ters çevirir, uzunluk ve insan etiketleriyle uyuşmayı incelerim.

**2. 100 örnek yeter mi?**

İyi yanıtta aranacaklar → Karar eşiği, beklenen fark, eşleşmiş uyuşmazlık ve kritik alt grupların sayısı olmadan karar vermem.

### Bölüm sonu uygulaması

[Sezgi kontrollerinde](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/22-llm-degerlendirme.qmd#L1054) okura önce kararını yazdır. [Alıştırmalarda](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/22-llm-degerlendirme.qmd#L1309) aşağıdaki görevi ekle veya aynı hedefli bir alıştırmayla birleştir.

**Görev** · Aynı sorulara verilen cevapları iki bağımsız örneklem gibi ele almak hangi bilgiyi kaybettirir?

**Başarı ölçütü** · Hangi maddelerde birlikte hata yapıldığı ve ayrışma sayısı kaybolur. Eşleştirme korunur.

**Bağlantı** · 30’da yanıt kalitesine eylem geçmişini ekle.

## 6. Okuru doğru kaynağa götür

[Daha derine](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/22-llm-degerlendirme.qmd#L1336) kısmının başında bu kısa rotayı ver. Her bağlantıyı ilgili kavramın ilk uygulamasından da erişilebilir kıl. Uzun kaynak listesini ikinci katmanda koru.

- [Using LLM-as-a-Judge For Evaluation: A Complete Guide – Hamel’s Blog](https://hamel.dev/blog/posts/llm-judge/) · Hamel Husain’in hakem yazısından insan referansı oluşturma adımını seç.
- [Holistic Evaluation of Language Models (HELM)](https://crfm.stanford.edu/helm/) · Stanford HELM’de senaryo ve ölçüm ayrımını incele.

Metin içindeki dayanaklardan `@sainz2023nlp`, `@oren2024proving`, `@white2025livebench` için kanıtladıkları iddiayı koru. Yeni atıf gerekiyorsa önce ortak `en/references.bib` içinde mevcut anahtarı ara. İngilizce sürüme dokunmadan gerekli eklemeleri teslim notunda öner.

## 7. Teslim kontrolü

- [ ] İlk okumada gerekli kavramları birer Türkçe cümleyle tanımladın. Formül varsa birimi, bir sayısal adımı ve koşulu yazdın. İleri ayrıntıyı açmadan görev çözülebiliyor.
- [ ] `#sec-llm-degerlendirme` ve kullanılan alt çapalar korunuyor. “Bölüm durumu” kutusundaki ölçüm kapsamı ve sürüm bilgisi yöntem notuna, dil bağlantısı sayfa sonuna taşındı.
- [ ] Yeni örnek, gerçek deney ve varsayım ayrı etiketlendi. Değişen girdiyle üretilen bütün sayılar yeniden hesaplandı veya açıkça bekleyen iş olarak ayrıldı.
- [ ] Kaynak depoda `make check` ve `quarto render tr` sonuçlarını, mobil görünümü ve değişen etkileşimleri raporla. Yapmadığın kontrolü geçti diye işaretleme. Ortak sözlük ve İngilizce eşleme ihtiyaçlarını ayrı listele.
