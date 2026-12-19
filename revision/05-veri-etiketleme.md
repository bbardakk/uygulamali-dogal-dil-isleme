# 05 · Veri, Etiketleme ve Referans Etiketler

**Türkçe revizyon talimatı · P1**  
[Yayımlanmış sayfa](https://bbardakk.github.io/uygulamali-dogal-dil-isleme/tr/chapters/05-veri-etiketleme.html) · [Quarto kaynağı](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/05-veri-etiketleme.qmd#L1) · İncelenen dosya sürümü `ea37b6688f`

Yalnız `tr/chapters/05-veri-etiketleme.qmd` üzerinde Türkçe revizyon yap. Önce güncel kaynağı aç. Satırlar kaydıysa başlık ve çapa üzerinden eşleştir. İngilizce metni değiştirme. Kaynağa erişemiyorsan bu notlardan ölçüm veya özgün pasaj uydurma. Düzenlenmiş Quarto metnini ve kısa değişiklik dökümünü teslim et.

## 1. Okur neyi yapabilmeli?

Etiket hatasıyla belirsiz hedefi birbirinden ayırır. Ana okur bilgisayar mühendisliği öğrencisi veya uygulayıcı. Konuya başka bir alandan gelen okur da ilk örneği istatistik dersi almadan izleyebilmeli.

**Mevcut metne ilişkin karar** · Önceki bölümün puanlarıyla açılış, etiketin neyi temsil ettiği sorusunu geciktiriyor. Aynı yorum için ürün, satıcı ve genel deneyimi ayrı hedefler olarak göster. %93 uyum deneyindeki referans ve sözlük kuralını iki bağımsız insan gibi anlatma. Elle okunan 100 satırın örnekleme ve tek okuyucu sınırını koru.

### Önerilen açılış

> “Ürün harika ama bir daha bu satıcıdan almam.” İki kişi bu yoruma farklı etiket verdi. Birinin hatalı olduğundan emin misiniz? Önce neyi etiketlediğinizi yazın.

**Başlık düzeltmesi** · [L30](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/05-veri-etiketleme.qmd#L30) “Şimdiye kadar güvendiğiniz sayı” → **Modeli puanlayan etiket ne kadar güvenilir?**

## 2. Ana metni bu sırayla kur

Satırlar mevcut kaynak dosyasını gösterir. Tabloyu yukarıdan aşağıya izle. Önce örneğe karar verdir, sonra kavramı adlandır. Her adımda yalnız bir yeni karar ekle.

| Sıra | Satırlar | Mevcut alt başlık | Yapılacak düzenleme |
|---:|---|---|---|
| 1 | [69–206](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/05-veri-etiketleme.qmd#L69-L206) | Bir etiket gerçekte nereden gelir | Etiketin kaynağını açıkla |
| 2 | [266–371](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/05-veri-etiketleme.qmd#L266-L371) | Şema da etiketleyiciler kadar zarar verebilir | Kılavuz v1 ve v2 ile aynı yorumu tekrar kodla |
| 3 | [207–265](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/05-veri-etiketleme.qmd#L207-L265) | Yüz satır okuyun. Kendiniz. | Kör okuma yaptır |
| 4 | [372–736](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/05-veri-etiketleme.qmd#L372-L736) | Uyum: %93 tek başına ne anlatır? | Bir uyum tablosunu birlikte doldur |
| 5 | [737–893](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/05-veri-etiketleme.qmd#L737-L893) | Etiketleri ölçekte denetlemek | Uyuşmazlığı inceleme kuyruğuna al |
| 6 | [1111–1210](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/05-veri-etiketleme.qmd#L1111-L1210) | Sızıntı: sizi iyi gösteren hatalar | Yinelenen yorumları ayır |
| 7 | [1464–1519](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/05-veri-etiketleme.qmd#L1464-L1519) | Yazın: datasheet'ler ve model kartları | Tek sayfalık veri kartını doldur |
| 8 | [1721–1735](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/05-veri-etiketleme.qmd#L1721-L1735) | Uygulama: küçük bir etiketleme projesini baştan sona yürütün | İki kişiyle küçük proje ver |

### Ayrıntıları yerleştir

| Satırlar | Mevcut alt başlık | Koru, kısalt veya taşı |
|---|---|---|
| [30–68](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/05-veri-etiketleme.qmd#L30-L68) | Şimdiye kadar güvendiğiniz sayı | 76,21 puanı sorudan sonra anımsat |
| [372–736](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/05-veri-etiketleme.qmd#L372-L736) | Uyum: %93 tek başına ne anlatır? | Beş katsayının türevlerini katla |
| [894–1035](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/05-veri-etiketleme.qmd#L894-L1035) | Etiket gürültüsünün bedeli ne ve hangi yönde | Gürültünün yönünü tek deneyde tut |
| [1036–1110](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/05-veri-etiketleme.qmd#L1036-L1110) | Test etiketleriniz ölçümün anlamını değiştirir | Test etiket bozulmasını eğitimden ayır |
| [1211–1409](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/05-veri-etiketleme.qmd#L1211-L1409) | Sonraki bin etiketi nereye harcamalı | Bütçe taramasını laboratuvara al |
| [1410–1463](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/05-veri-etiketleme.qmd#L1410-L1463) | Elle yazmadığınız etiketler | Zayıf gözetimi isteğe bağlı yap |
| [1520–1540](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/05-veri-etiketleme.qmd#L1520-L1540) | Emek gerçekte nereye gidiyor | Maliyete uzlaştırma süresini ekle |
| [1541–1575](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/05-veri-etiketleme.qmd#L1541-L1575) | Bu bölüm aslında neyle ilgili | Sonucu tek paragrafta birleştir |

## 3. Görseli bir soruyu yanıtlayacak biçimde tasarla

Etiket sürecinin ilk şekline bir karar dalı ekle. Ürün olumlu, satıcı olumsuz, genel deneyim belirsiz. Ardından aynı gözlenen uyumda sınıf dağılımı değişen iki 2×2 tablo göster. Her kutuda kişi sayısı olsun. Okur çoğunluk hücresinin katkısını hesaplasın.

**Mevcut şekillerle ilişki** · [L76](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/05-veri-etiketleme.qmd#L76) Bir etiket hangi adımlardan geçer ve nerede bozulabilir · [L915](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/05-veri-etiketleme.qmd#L915) Aynı hata oranı, zıt sonuçlar. Aynı soruyu yanıtlayan şekli yerinde iyileştir. Yeni şekil gerekiyorsa mevcut figür numaralarını ve bağlantılarını koru.

**Etkileşim denetimi** · [`prevalence`](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/05-veri-etiketleme.qmd#L567), [`rawAgreement`](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/05-veri-etiketleme.qmd#L568), [`bias`](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/05-veri-etiketleme.qmd#L569), [`budgetN`](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/05-veri-etiketleme.qmd#L1288), [`budgetR`](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/05-veri-etiketleme.qmd#L1289). Her girişte varsayılanı ve bir uç durumu dene. Metinde ilk tıklamadan önce bir tahmin, sonrasında gözlenen farkın açıklaması bulunsun.

Ölçü ve etiketler okunur kalsın. Şemayı SVG, veri grafiğini hesaplanan değerlerle üret. Rengi tek ayırt edici işaret yapma. Dar ekranda ve koyu temada sınayıp görselin sonucunu Türkçe alternatif metinle aktar.

## 4. Kısa uygulama · Uyumun kaynağını ayırın

Mevcut Python blokları → [272–277](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/05-veri-etiketleme.qmd#L272-L277), [390–398](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/05-veri-etiketleme.qmd#L390-L398), [743–755](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/05-veri-etiketleme.qmd#L743-L755), [1339–1344](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/05-veri-etiketleme.qmd#L1339-L1344). Girdi hazırlığını bir kez göster. Aynı işlemi tekrarlayan blokları ana metinden uygulamaya taşı.

**Eşlik eden uygulama** · [Türkçe Jupyter defteri](https://github.com/bbardakk/uygulamali-dogal-dil-isleme-notebooks/blob/main/tr/chapters/05-veri-etiketleme/05-veri-etiketleme.ipynb) · 72 hücre. Kitapta bağlantısını göster. Deneyi değiştirirsen defterdeki giriş ve beklenen sonuçları da karşılaştır.

Aşağıdaki bağımsız Python örneği temsili verilerle çalıştırıldı. Kitaptaki deneylerin yerine geçmez. Okurdan çıktıyı görmeden önce tahmin iste.

```python
for a, b, c, d in [(9, 1, 0, 0), (5, 1, 0, 4)]:
    n = a + b + c + d
    po = (a + d) / n
    pe = ((a + b) * (a + c) + (c + d) * (b + d)) / n**2
    print(round(po, 2), round((po - pe) / (1 - pe), 2))
```

Beklenen çıktı

```text
0.9 0.0
0.9 0.8
```

Satırlar A’nın, sütunlar B’nin kararları. Aynı ham uyumda beklenen uyum değişir. Her iki taraf hep aynı tek sınıfı seçerse payda sıfır olur.

## 5. Mülakat ve saha kararı

Mevcut [mülakat kısmını](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/05-veri-etiketleme.qmd#L1608) koru. İlk soruyu gündelik örnekle cevaplat. Son soruda adayın kararını değiştirecek bir karşı örnek iste. [L1620](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/05-veri-etiketleme.qmd#L1620) ve [L1686](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/05-veri-etiketleme.qmd#L1686) bu iki düzenlemenin başlangıç noktalarıdır. Benzer soru varsa yeni sürümüyle birleştir. Şirket atfı ekleme. Aşağıdaki iki soru bu revizyon için özgün olarak hazırlandı. Cevapları kitapta açılır kutuda ver.

**1. Etiketçiler ayrışınca kimi değiştirirsin?**

İyi yanıtta aranacaklar → Önce hedef tanımını ve sınır örneklerini inceler, bağımsız ikinci turdan sonra uzlaştırırım.

**2. Modelin itiraz ettiği etiketi otomatik düzeltir misin?**

İyi yanıtta aranacaklar → Tahmin yalnız inceleme önceliği sağlar. Bağımsız kontrol ve rastgele örnekle kalan hata payını ölçerim.

### Bölüm sonu uygulaması

[Sezgi kontrollerinde](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/05-veri-etiketleme.qmd#L1576) okura önce kararını yazdır. [Alıştırmalarda](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/05-veri-etiketleme.qmd#L1736) aşağıdaki görevi ekle veya aynı hedefli bir alıştırmayla birleştir.

**Görev** · Karışık duygulu beş yorum için iki kişinin ayrı karar verebileceği bir kılavuz yaz.

**Başarı ölçütü** · Hedef birimi, belirsizlik seçeneği, karşı örnek ve uzlaştırma yöntemi vardır. İlk tur kararları saklanır.

**Bağlantı** · 6’da aynı derlemin etiket kullanmadan nasıl değerlendirildiğini göster.

## 6. Okuru doğru kaynağa götür

[Daha derine](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/05-veri-etiketleme.qmd#L1698) kısmının başında bu kısa rotayı ver. Her bağlantıyı ilgili kavramın ilk uygulamasından da erişilebilir kıl. Uzun kaynak listesini ikinci katmanda koru.

- [Introduction to Data-Centric AI](https://dcai.csail.mit.edu/) · MIT veri merkezli yapay zekâ dersinde etiket kalitesi konusunu seç.
- [GitHub · doccano/doccano](https://github.com/doccano/doccano) · doccano ile iki bağımsız etiketleme turunun nasıl kurulacağını tasarla.
- [GitHub · cleanlab/cleanlab](https://github.com/cleanlab/cleanlab) · Cleanlab sıralamasını inceleme kuyruğu olarak yorumla.

Metin içindeki dayanaklardan `@snow2008cheap`, `@dodge2021documenting`, `@longpre2024audit` için kanıtladıkları iddiayı koru. Yeni atıf gerekiyorsa önce ortak `en/references.bib` içinde mevcut anahtarı ara. İngilizce sürüme dokunmadan gerekli eklemeleri teslim notunda öner.

## 7. Teslim kontrolü

- [ ] İlk okumada gerekli kavramları birer Türkçe cümleyle tanımladın. Formül varsa birimi, bir sayısal adımı ve koşulu yazdın. İleri ayrıntıyı açmadan görev çözülebiliyor.
- [ ] `#sec-veri-etiketleme` ve kullanılan alt çapalar korunuyor. “Bölüm durumu” kutusundaki ölçüm kapsamı ve sürüm bilgisi yöntem notuna, dil bağlantısı sayfa sonuna taşındı.
- [ ] Yeni örnek, gerçek deney ve varsayım ayrı etiketlendi. Değişen girdiyle üretilen bütün sayılar yeniden hesaplandı veya açıkça bekleyen iş olarak ayrıldı.
- [ ] Kaynak depoda `make check` ve `quarto render tr` sonuçlarını, mobil görünümü ve değişen etkileşimleri raporla. Yapmadığın kontrolü geçti diye işaretleme. Ortak sözlük ve İngilizce eşleme ihtiyaçlarını ayrı listele.
