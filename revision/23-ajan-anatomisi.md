# 23 · Ajan Anatomisi: Döngü, Durum ve Denetim

**Türkçe revizyon talimatı · P1**  
[Yayımlanmış sayfa](https://bbardakk.github.io/uygulamali-dogal-dil-isleme/tr/chapters/23-ajan-anatomisi.html) · [Quarto kaynağı](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/23-ajan-anatomisi.qmd#L1) · İncelenen dosya sürümü `d0a05eee9d`

Yalnız `tr/chapters/23-ajan-anatomisi.qmd` üzerinde Türkçe revizyon yap. Önce güncel kaynağı aç. Satırlar kaydıysa başlık ve çapa üzerinden eşleştir. İngilizce metni değiştirme. Kaynağa erişemiyorsan bu notlardan ölçüm veya özgün pasaj uydurma. Düzenlenmiş Quarto metnini ve kısa değişiklik dökümünü teslim et.

## 1. Okur neyi yapabilmeli?

Bir ajan adımında öneri, yürütme, gözlem ve bitişi ayırır. Ana okur bilgisayar mühendisliği öğrencisi veya uygulayıcı. Konuya başka bir alandan gelen okur da ilk örneği istatistik dersi almadan izleyebilmeli.

**Mevcut metne ilişkin karar** · Uydurma proje ve bütçe deneyi özgün ölçüm olarak kalsın. Okur anlatımında proje kodu yerine oda kodu kullan. Ölçümün eksik görev kimlikleri ve günlüklerini uydurma. “Durum bir transkripttir” başlığını bu basit uygulamayla sınırla. Oda bulundu ile oda ayrıldı ayrımını koru.

### Önerilen açılış

> “Yarın kütüphanede iki kişilik boş oda bul.” Hangi şube olduğu belli değil. Sistem hemen arama mı yapmalı, önce şubeyi mi sormalı? Bir sonraki adımı seçme işi burada başlıyor.

**Başlık düzeltmesi** · [L304](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/23-ajan-anatomisi.qmd#L304) “Durum bir transkripttir ve asıl problem budur” → **Ajan bir sonraki adım için neyi saklamalı?**

## 2. Ana metni bu sırayla kur

Satırlar mevcut kaynak dosyasını gösterir. Tabloyu yukarıdan aşağıya izle. Önce örneğe karar verdir, sonra kavramı adlandır. Her adımda yalnız bir yeni karar ekle.

| Sıra | Satırlar | Mevcut alt başlık | Yapılacak düzenleme |
|---:|---|---|---|
| 1 | [26–303](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/23-ajan-anatomisi.qmd#L26-L303) | Döngü ve başka hiçbir şey | Karar, araç ve gözlemi tek turda göster |
| 2 | [304–415](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/23-ajan-anatomisi.qmd#L304-L415) | Durum bir transkripttir ve asıl problem budur | Konuşma ile gerçek oda durumunu ayır |
| 3 | [416–829](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/23-ajan-anatomisi.qmd#L416-L829) | Döngü ne kadar ilerliyor? | Tekrar ve bütçe sınırlarını koy |
| 4 | [830–903](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/23-ajan-anatomisi.qmd#L830-L903) | Ajan mı hat mı? | Aynı işi sabit akışla karşılaştır |

### Ayrıntıları yerleştir

| Satırlar | Mevcut alt başlık | Koru, kısalt veya taşı |
|---|---|---|
| [416–829](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/23-ajan-anatomisi.qmd#L416-L829) | Döngü ne kadar ilerliyor? | İki protokolün ayrıntılı sayılarını ikinci rotaya al |
| [1053–1077](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/23-ajan-anatomisi.qmd#L1053-L1077) | 2026 alet çantası | Çerçeve adlarını sona bırak |
| [1078–1136](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/23-ajan-anatomisi.qmd#L1078-L1136) | Lab: döngüyü kurun, sonra bozun | Sahte veriyle durma testi ekle |

## 3. Görseli bir soruyu yanıtlayacak biçimde tasarla

Döngü figüründe modele, çalışma ortamına ve takvime ayrı sütun ver. Şube eksik, arama yapıldı ve oda bulundu adımlarında son bilinen durumu yaz. Kullanıcıya soru sorma ve bütçe bitişini ayrı çıkış olarak çiz.

**Mevcut şekillerle ilişki** · [L115](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/23-ajan-anatomisi.qmd#L115) Döngü ve kusurların ortaya çıktığı yerler · [L737](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/23-ajan-anatomisi.qmd#L737) Durmak neden bir protokolde kolay, diğerinde zor. Aynı soruyu yanıtlayan şekli yerinde iyileştir. Yeni şekil gerekiyorsa mevcut figür numaralarını ve bağlantılarını koru.

**Etkileşim denetimi** · [`agentMetric`](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/23-ajan-anatomisi.qmd#L486). Her girişte varsayılanı ve bir uç durumu dene. Metinde ilk tıklamadan önce bir tahmin, sonrasında gözlenen farkın açıklaması bulunsun.

Ölçü ve etiketler okunur kalsın. Şemayı SVG, veri grafiğini hesaplanan değerlerle üret. Rengi tek ayırt edici işaret yapma. Dar ekranda ve koyu temada sınayıp görselin sonucunu Türkçe alternatif metinle aktar.

## 4. Kısa uygulama · Döngüyü sonlandırın

Mevcut Python blokları → [46–69](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/23-ajan-anatomisi.qmd#L46-L69). Girdi hazırlığını bir kez göster. Aynı işlemi tekrarlayan blokları ana metinden uygulamaya taşı.

Aşağıdaki bağımsız Python örneği temsili verilerle çalıştırıldı. Kitaptaki deneylerin yerine geçmez. Okurdan çıktıyı görmeden önce tahmin iste.

```python
seen = set()
for action in ["oda_ara(A)", "oda_ara(A)", "oda_ayir(A)"]:
    if action in seen:
        print("dur ve bilgi iste")
        break
    seen.add(action)
```

Beklenen çıktı

```text
dur ve bilgi iste
```

Bu sabit izde işlem yürütülmüyor. Gerçek sistemde durum değişimi ve geçici hatayı hesaba kat. Her yinelenen çağrı hatalı sayılmaz.

## 5. Mülakat ve saha kararı

Mevcut [mülakat kısmını](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/23-ajan-anatomisi.qmd#L985) koru. İlk soruyu gündelik örnekle cevaplat. Son soruda adayın kararını değiştirecek bir karşı örnek iste. [L996](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/23-ajan-anatomisi.qmd#L996) ve [L1042](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/23-ajan-anatomisi.qmd#L1042) bu iki düzenlemenin başlangıç noktalarıdır. Benzer soru varsa yeni sürümüyle birleştir. Şirket atfı ekleme. Aşağıdaki iki soru bu revizyon için özgün olarak hazırlandı. Cevapları kitapta açılır kutuda ver.

**1. Bu işte ajan gerekli mi?**

İyi yanıtta aranacaklar → Adımlar ve seçimler sabitse iş akışı yeterli olabilir. Değişken bilgi ihtiyacında maliyetle başarıyı karşılaştırırım.

**2. Ajan “ayırtıldı” dedi, yeterli mi?**

İyi yanıtta aranacaklar → Yetkili durum kaynağında kayıt ve kimlik ararım. Arama sonucundan rezervasyon sonucu çıkmaz.

### Bölüm sonu uygulaması

[Sezgi kontrollerinde](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/23-ajan-anatomisi.qmd#L904) okura önce kararını yazdır. [Alıştırmalarda](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/23-ajan-anatomisi.qmd#L1137) aşağıdaki görevi ekle veya aynı hedefli bir alıştırmayla birleştir.

**Görev** · İlk aramada oda yok, ikinci aramada aynı sorgu seçildi. Hangi koşulda tekrar anlamlı?

**Başarı ölçütü** · Takvim veya girdi değişmişse ya da geçici hata varsa sınırlı tekrar gerekebilir. Aynı sonuçta yeni bilgi veya durma gerekir.

**Bağlantı** · 24’te daha anlaşılır araç tanımına geç.

## 6. Okuru doğru kaynağa götür

[Daha derine](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/23-ajan-anatomisi.qmd#L1166) kısmının başında bu kısa rotayı ver. Her bağlantıyı ilgili kavramın ilk uygulamasından da erişilebilir kıl. Uzun kaynak listesini ikinci katmanda koru.

- [Building effective AI agents · Anthropic](https://www.anthropic.com/engineering/building-effective-agents) · Anthropic yazısında iş akışı ve ajan örneklerini sınıflandır.
- [GitHub · huggingface/smolagents](https://github.com/huggingface/smolagents) · smolagents deposunda araç sonucunun döngüye dönüşünü izle.

Metin içindeki dayanaklardan `@kwa2025timehorizon`, `@yao2024taubench`, `@yao2023react` için kanıtladıkları iddiayı koru. Yeni atıf gerekiyorsa önce ortak `en/references.bib` içinde mevcut anahtarı ara. İngilizce sürüme dokunmadan gerekli eklemeleri teslim notunda öner.

## 7. Teslim kontrolü

- [ ] İlk okumada gerekli kavramları birer Türkçe cümleyle tanımladın. Formül varsa birimi, bir sayısal adımı ve koşulu yazdın. İleri ayrıntıyı açmadan görev çözülebiliyor.
- [ ] `#sec-ajan-anatomisi` ve kullanılan alt çapalar korunuyor. “Bölüm durumu” kutusundaki ölçüm kapsamı ve sürüm bilgisi yöntem notuna, dil bağlantısı sayfa sonuna taşındı.
- [ ] Yeni örnek, gerçek deney ve varsayım ayrı etiketlendi. Değişen girdiyle üretilen bütün sayılar yeniden hesaplandı veya açıkça bekleyen iş olarak ayrıldı.
- [ ] Kaynak depoda `make check` ve `quarto render tr` sonuçlarını, mobil görünümü ve değişen etkileşimleri raporla. Yapmadığın kontrolü geçti diye işaretleme. Ortak sözlük ve İngilizce eşleme ihtiyaçlarını ayrı listele.
