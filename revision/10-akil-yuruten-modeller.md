# 10 · Akıl Yürüten Modeller ve Test Anında Hesaplama

**Türkçe revizyon talimatı · P1**  
[Yayımlanmış sayfa](https://bbardakk.github.io/uygulamali-dogal-dil-isleme/tr/chapters/10-akil-yuruten-modeller.html) · [Quarto kaynağı](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/10-akil-yuruten-modeller.qmd#L1) · İncelenen dosya sürümü `2ce077f193`

Yalnız `tr/chapters/10-akil-yuruten-modeller.qmd` üzerinde Türkçe revizyon yap. Önce güncel kaynağı aç. Satırlar kaydıysa başlık ve çapa üzerinden eşleştir. İngilizce metni değiştirme. Kaynağa erişemiyorsan bu notlardan ölçüm veya özgün pasaj uydurma. Düzenlenmiş Quarto metnini ve kısa değişiklik dökümünü teslim et.

## 1. Okur neyi yapabilmeli?

Aynı görevde ek hesaplama ile gelen marjinal kazancı yorumlar. Ana okur bilgisayar mühendisliği öğrencisi veya uygulayıcı. Konuya başka bir alandan gelen okur da ilk örneği istatistik dersi almadan izleyebilmeli.

**Mevcut metne ilişkin karar** · Bütçe grafiğini yöntem adlarından önce getir. Apple MPS üzerinde ölçülmüş koşullar ile fiyat kaydırıcısındaki varsayımları ayır. Uzun açıklamayı modelin iç sürecinin kaydı gibi sunma. Çözümü dışarıdan kontrol edilebilir kalkış ve varış saatleriyle değerlendir.

### Önerilen açılış

> Otobüs saatini tablodan okumakla iki aktarmayı yetiştirecek en erken rotayı bulmak eşit süreyi hak eder mi? İkinci deneme için yalnız bir soruya bütçeniz var.

**Başlık düzeltmesi** · [L1582](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/10-akil-yuruten-modeller.qmd#L1582) “Akıl yürütme nerede yardım eder, nerede sadece token yakar” → **Hangi soruya biraz daha süre vermeli?**

## 2. Ana metni bu sırayla kur

Satırlar mevcut kaynak dosyasını gösterir. Tabloyu yukarıdan aşağıya izle. Önce örneğe karar verdir, sonra kavramı adlandır. Her adımda yalnız bir yeni karar ekle.

| Sıra | Satırlar | Mevcut alt başlık | Yapılacak düzenleme |
|---:|---|---|---|
| 1 | [40–189](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/10-akil-yuruten-modeller.qmd#L40-L189) | Daha fazla token yazmak neden daha fazla hesaplama kazandırır | Ek üretimin maliyetini bir istekle göster |
| 2 | [423–1028](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/10-akil-yuruten-modeller.qmd#L423-L1028) | Düşünme bütçeleri, gecikme ve maliyet eğrisinin biçimi | Doğruluk, süre ve bütçeyi birlikte okut |
| 3 | [1029–1581](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/10-akil-yuruten-modeller.qmd#L1029-L1581) | Bütçeyi enine harcamak: self-consistency, doğrulayıcılar ve arama | Tek uzun denemeyi birkaç kısa denemeyle karşılaştır |
| 4 | [1582–1942](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/10-akil-yuruten-modeller.qmd#L1582-L1942) | Akıl yürütme nerede yardım eder, nerede sadece token yakar | Göreve göre seçim yap |
| 5 | [1943–2382](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/10-akil-yuruten-modeller.qmd#L1943-L2382) | Sadakat: iz bir günlük kaydı değildir | İkna edici ama yanlış aktarmayı yakalat |

### Ayrıntıları yerleştir

| Satırlar | Mevcut alt başlık | Koru, kısalt veya taşı |
|---|---|---|
| [190–422](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/10-akil-yuruten-modeller.qmd#L190-L422) | Düşünce zinciri: önce prompt'la, sonra eğitimle | Tarihçe ve eğitim çeşitlerini ikinci okumaya al |
| [1029–1581](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/10-akil-yuruten-modeller.qmd#L1029-L1581) | Bütçeyi enine harcamak: self-consistency, doğrulayıcılar ve arama | Arama ağacı ayrıntılarını katla |
| [2383–2557](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/10-akil-yuruten-modeller.qmd#L2383-L2557) | Lab: kendi maliyet eğrinizde dirsek noktasını bulun | Aynı soru kimlikleriyle tekrarlı ölçüm ve belirsizlik iste |

## 3. Görseli bir soruyu yanıtlayacak biçimde tasarla

Bütçe eğrisinde x toplam üretilen token, y doğrulanmış doğru sayısı olsun. Kolay ve zor soruları ayrı çiz. Kesilmiş yanıtları farklı işaretle. Son artışın maliyetini iki nokta arasındaki farkla göster. Doğrusal iyileşmeyi varsayma.

**Mevcut şekillerle ilişki** · [L98](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/10-akil-yuruten-modeller.qmd#L98) Fazladan hesaplama gerçekte nereden geliyor · [L343](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/10-akil-yuruten-modeller.qmd#L343) Aynı çıktı, iki farklı yoldan üretilmiş · [L474](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/10-akil-yuruten-modeller.qmd#L474) Düşünen bir cevabın anatomisi ve bir bütçenin ona yaptığı · [L1099](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/10-akil-yuruten-modeller.qmd#L1099) Aynı token bütçesini harcamanın iki yolu · [L1624](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/10-akil-yuruten-modeller.qmd#L1624) İki soru, dört bölge, dört farklı cevap · [L1978](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/10-akil-yuruten-modeller.qmd#L1978) Bir izin ne olduğu varsayılıyor, ölçüldüğünde ne çıkıyor. Aynı soruyu yanıtlayan şekli yerinde iyileştir. Yeni şekil gerekiyorsa mevcut figür numaralarını ve bağlantılarını koru.

**Etkileşim denetimi** · [`tokPrice`](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/10-akil-yuruten-modeller.qmd#L907), [`tps`](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/10-akil-yuruten-modeller.qmd#L912). Her girişte varsayılanı ve bir uç durumu dene. Metinde ilk tıklamadan önce bir tahmin, sonrasında gözlenen farkın açıklaması bulunsun.

Ölçü ve etiketler okunur kalsın. Şemayı SVG, veri grafiğini hesaplanan değerlerle üret. Rengi tek ayırt edici işaret yapma. Dar ekranda ve koyu temada sınayıp görselin sonucunu Türkçe alternatif metinle aktar.

## 4. Kısa uygulama · Ek başarıya ödenen bedeli bulun

Mevcut Python blokları → [2442–2456](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/10-akil-yuruten-modeller.qmd#L2442-L2456). Girdi hazırlığını bir kez göster. Aynı işlemi tekrarlayan blokları ana metinden uygulamaya taşı.

Aşağıdaki bağımsız Python örneği temsili verilerle çalıştırıldı. Kitaptaki deneylerin yerine geçmez. Okurdan çıktıyı görmeden önce tahmin iste.

```python
runs = [(1000, 70), (2000, 78), (4000, 79)]
for (a, x), (b, y) in zip(runs, runs[1:]):
    print((b - a) / (y - x))
```

Beklenen çıktı

```text
125.0
2000.0
```

Aynı 100 sentetik soru için toplam token ve doğru adedi. Kazanç sıfırsa bölme yapma. Örnekler ölçülmüş eğriye eklenmesin.

## 5. Mülakat ve saha kararı

Mevcut [mülakat kısmını](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/10-akil-yuruten-modeller.qmd#L2746) koru. İlk soruyu gündelik örnekle cevaplat. Son soruda adayın kararını değiştirecek bir karşı örnek iste. [L2759](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/10-akil-yuruten-modeller.qmd#L2759) ve [L2808](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/10-akil-yuruten-modeller.qmd#L2808) bu iki düzenlemenin başlangıç noktalarıdır. Benzer soru varsa yeni sürümüyle birleştir. Şirket atfı ekleme. Aşağıdaki iki soru bu revizyon için özgün olarak hazırlandı. Cevapları kitapta açılır kutuda ver.

**1. Beş yanıtın dördü aynıysa güvenilir mi?**

İyi yanıtta aranacaklar → Aynı model ortak hatayı tekrarlayabilir. Bağımsız bir doğrulayıcıyla sınarım.

**2. Ek bütçeyi kime verirsin?**

İyi yanıtta aranacaklar → Doğrulama setinde görev türüne göre ek başarı ve kuyruk gecikmesini ölçer, süre sınırı koyarım.

### Bölüm sonu uygulaması

[Sezgi kontrollerinde](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/10-akil-yuruten-modeller.qmd#L2621) okura önce kararını yazdır. [Alıştırmalarda](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/10-akil-yuruten-modeller.qmd#L2558) aşağıdaki görevi ekle veya aynı hedefli bir alıştırmayla birleştir.

**Görev** · İki kat bütçede bir ek doğru cevap ve üç yeni zaman aşımı var. Kararı açıkla.

**Başarı ölçütü** · Zaman aşımı ve hataların ayrı maliyetleri gerekir. Bir doğru cevap tek başına geçiş gerekçesi olamaz.

**Bağlantı** · 22’ye tekrarlı karşılaştırma ve belirsizlik için bağlantı ver.

## 6. Okuru doğru kaynağa götür

[Daha derine](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/10-akil-yuruten-modeller.qmd#L2817) kısmının başında bu kısa rotayı ver. Her bağlantıyı ilgili kavramın ilk uygulamasından da erişilebilir kıl. Uzun kaynak listesini ikinci katmanda koru.

- [GitHub · EleutherAI/lm-evaluation-harness](https://github.com/EleutherAI/lm-evaluation-harness) · lm-evaluation-harness üzerinde görev ve puanlayıcı tanımını ayır.
- [Makale · Self-Consistency Improves Chain of Thought Reasoning in Language Models](https://arxiv.org/abs/2203.11171) · Self-consistency çalışmasında örnekleme ile birleştirme adımlarını bul. *Önerilen bağlantı.*

Metin içindeki dayanaklardan `@pfau2024letsthink`, `@wei2022chain`, `@kojima2022zeroshot` için kanıtladıkları iddiayı koru. Yeni atıf gerekiyorsa önce ortak `en/references.bib` içinde mevcut anahtarı ara. İngilizce sürüme dokunmadan gerekli eklemeleri teslim notunda öner.

## 7. Teslim kontrolü

- [ ] İlk okumada gerekli kavramları birer Türkçe cümleyle tanımladın. Formül varsa birimi, bir sayısal adımı ve koşulu yazdın. İleri ayrıntıyı açmadan görev çözülebiliyor.
- [ ] `#sec-akil-yuruten` ve kullanılan alt çapalar korunuyor. “Bölüm durumu” kutusundaki ölçüm kapsamı ve sürüm bilgisi yöntem notuna, dil bağlantısı sayfa sonuna taşındı.
- [ ] Yeni örnek, gerçek deney ve varsayım ayrı etiketlendi. Değişen girdiyle üretilen bütün sayılar yeniden hesaplandı veya açıkça bekleyen iş olarak ayrıldı.
- [ ] Kaynak depoda `make check` ve `quarto render tr` sonuçlarını, mobil görünümü ve değişen etkileşimleri raporla. Yapmadığın kontrolü geçti diye işaretleme. Ortak sözlük ve İngilizce eşleme ihtiyaçlarını ayrı listele.
