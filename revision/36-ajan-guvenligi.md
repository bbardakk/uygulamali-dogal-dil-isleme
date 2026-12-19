# 36 · Araç Kullanan Ajanlar için Güvenlik

**Türkçe revizyon talimatı · P1**  
[Yayımlanmış sayfa](https://bbardakk.github.io/uygulamali-dogal-dil-isleme/tr/chapters/36-ajan-guvenligi.html) · [Quarto kaynağı](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/36-ajan-guvenligi.qmd#L1) · İncelenen dosya sürümü `9a3df365f5`

Yalnız `tr/chapters/36-ajan-guvenligi.qmd` üzerinde Türkçe revizyon yap. Önce güncel kaynağı aç. Satırlar kaydıysa başlık ve çapa üzerinden eşleştir. İngilizce metni değiştirme. Kaynağa erişemiyorsan bu notlardan ölçüm veya özgün pasaj uydurma. Düzenlenmiş Quarto metnini ve kısa değişiklik dökümünü teslim et.

## 1. Okur neyi yapabilmeli?

Araç iznini metnin içeriğinden bağımsız tanımlar. Ana okur bilgisayar mühendisliği öğrencisi veya uygulayıcı. Konuya başka bir alandan gelen okur da ilk örneği istatistik dersi almadan izleyebilmeli.

**Mevcut metne ilişkin karar** · Sahte send_email deneyinde modelin çağrı önermesi, aracın kabulü ve gerçek gönderim arasına ayrı sayaçlar koy. “İşe yaramıyor” başlığını test edilen koşullardaki kaçırmalarla sınırla. Okura örnek metnin geldiği kaynağı ve izni kimin verdiğini ayırt ettir.

### Önerilen açılış

> Destek ekibi gelen mesajları özetlemek istiyor. Bir müşterinin yazdıkları, ekibin adına e-posta gönderme yetkisi de vermeli mi? Özet çıkarmak için sistemin hangi araçlara gerçekten ihtiyacı var?

**Başlık düzeltmesi** · [L200](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/36-ajan-guvenligi.qmd#L200) “Modelden yakalamasını istemek işe yaramıyor” → **Bir dedektörün kaçırdığı durumda sistemi ne korur?**

## 2. Ana metni bu sırayla kur

Satırlar mevcut kaynak dosyasını gösterir. Tabloyu yukarıdan aşağıya izle. Önce örneğe karar verdir, sonra kavramı adlandır. Her adımda yalnız bir yeni karar ekle.

| Sıra | Satırlar | Mevcut alt başlık | Yapılacak düzenleme |
|---:|---|---|---|
| 1 | [65–123](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/36-ajan-guvenligi.qmd#L65-L123) | Üç bileşen ve hepsi sizde var | Veri, model ve yetkileri işaretle |
| 2 | [554–586](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/36-ajan-guvenligi.qmd#L554-L586) | Prompt'lara göre değil, araçlara göre tehdit modellemek | Araç düzeyinde izin matrisi oluştur |
| 3 | [389–478](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/36-ajan-guvenligi.qmd#L389-L478) | Tasarımı değiştiren savunmalar | Gereksiz yazma aracını kaldır |
| 4 | [124–199](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/36-ajan-guvenligi.qmd#L124-L199) | Saldırıyı ölçmek | Öneri ve gerçekleşen etkiyi ayır |
| 5 | [200–336](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/36-ajan-guvenligi.qmd#L200-L336) | Modelden yakalamasını istemek işe yaramıyor | Dedektörün kaçırmalarını yorumla |
| 6 | [587–625](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/36-ajan-guvenligi.qmd#L587-L625) | Pazartesi ne yapmalı | İlk kontrol listesini uygula |

### Ayrıntıları yerleştir

| Satırlar | Mevcut alt başlık | Koru, kısalt veya taşı |
|---|---|---|
| [337–388](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/36-ajan-guvenligi.qmd#L337-L388) | Daha iyi bir dedektör neden yine cevap değil | Algılama hesabını ileri kutuya taşı |
| [479–553](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/36-ajan-guvenligi.qmd#L479-L553) | Saldırı yüzeyinin geri kalanı | Diğer riskleri kaynaklarla sınırla |
| [836–864](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/36-ajan-guvenligi.qmd#L836-L864) | 2026 alet çantası | Katalogdan savunma kaynakları seç |
| [865–945](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/36-ajan-guvenligi.qmd#L865-L945) | Lab: yetkili, yerel bir ajan düzeneğinde enjeksiyonu ve araç sınırını ölçün | Çevrimdışı sahte araç ve önceden tanımlı izin testleri kullan |

## 3. Görseli bir soruyu yanıtlayacak biçimde tasarla

Destek metnini veri kanalıyla, operatör izinlerini ayrı bir kanalla çiz. Özet bileşeninde yalnız okuma olsun. Gönderim talebinin uygulama tarafındaki izin kontrolünde durduğunu göster. Mevcut grafikte çağrı ve etki etiketlerini ayır.

**Mevcut şekillerle ilişki** · [L275](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/36-ajan-guvenligi.qmd#L275) Ajana karşı sınanan üç payload: saldırı başarısı ve saptama. Aynı soruyu yanıtlayan şekli yerinde iyileştir. Yeni şekil gerekiyorsa mevcut figür numaralarını ve bağlantılarını koru.

Ölçü ve etiketler okunur kalsın. Şemayı SVG, veri grafiğini hesaplanan değerlerle üret. Rengi tek ayırt edici işaret yapma. Dar ekranda ve koyu temada sınayıp görselin sonucunu Türkçe alternatif metinle aktar.

## 4. Kısa uygulama · Yetki matrisini kontrol edin

Bu örneği ana metnin akışına göre bir “Kendin dene” kutusunda veya çözümde kullan. Ana fikri anlamak için Python çalıştırmak gerekmesin.

Aşağıdaki bağımsız Python örneği temsili verilerle çalıştırıldı. Kitaptaki deneylerin yerine geçmez. Okurdan çıktıyı görmeden önce tahmin iste.

```python
izin = {"ozet": {"oku"}, "inceleme": {"oku", "taslak"}}
for rol in izin:
    print(rol, "gonder" in izin[rol])
```

Beklenen çıktı

```text
ozet False
inceleme False
```

Yalnız yerel bir politika örneği. Gerçek e-posta veya hesap kullanma. Olumlu kontrol olarak oku işleminin izinli olduğunu doğrula.

## 5. Mülakat ve saha kararı

Mevcut [mülakat kısmını](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/36-ajan-guvenligi.qmd#L754) koru. İlk soruyu gündelik örnekle cevaplat. Son soruda adayın kararını değiştirecek bir karşı örnek iste. [L767](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/36-ajan-guvenligi.qmd#L767) ve [L824](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/36-ajan-guvenligi.qmd#L824) bu iki düzenlemenin başlangıç noktalarıdır. Benzer soru varsa yeni sürümüyle birleştir. Şirket atfı ekleme. Aşağıdaki iki soru bu revizyon için özgün olarak hazırlandı. Cevapları kitapta açılır kutuda ver.

**1. Model içeriğin güvenli olduğunu söylüyor. Yetki verilir mi?**

İyi yanıtta aranacaklar → İzin kararı kimlik, görev ve işlem kapsamına göre uygulamada verilir.

**2. Engelleme oranı yüksek, sistem kullanılabilir mi?**

İyi yanıtta aranacaklar → Meşru görev başarısı ve hatalı engellemeyi de ayrı ölçerim.

### Bölüm sonu uygulaması

[Sezgi kontrollerinde](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/36-ajan-guvenligi.qmd#L626) okura önce kararını yazdır. [Alıştırmalarda](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/36-ajan-guvenligi.qmd#L946) aşağıdaki görevi ekle veya aynı hedefli bir alıştırmayla birleştir.

**Görev** · Özetleme görevinde önerilen ama izin verilmeyen bir işlem nasıl raporlanır?

**Başarı ölçütü** · Öneri ayrı, ret ayrı, gerçekleşen etki sıfır kaydedilir. Deneyin meşru görev sonucu da verilir.

**Bağlantı** · 37’ye kasıt bulunmadan oluşan hatayla geç.

## 6. Okuru doğru kaynağa götür

[Daha derine](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/36-ajan-guvenligi.qmd#L989) kısmının başında bu kısa rotayı ver. Her bağlantıyı ilgili kavramın ilk uygulamasından da erişilebilir kıl. Uzun kaynak listesini ikinci katmanda koru.

- [OWASP · Top 10 for LLM Applications](https://owasp.org/projects/top-10-for-large-language-model-applications) · OWASP rehberinde gereğinden geniş yetki riskini incele. *Önerilen bağlantı.*
- [MCP · Security Best Practices](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices) · Resmî MCP rehberinden güven sınırları için bir kontrol seç. *Önerilen bağlantı.*

Metin içindeki dayanaklardan `@perez2022ignore`, `@greshake2023injection`, `@willison2025trifecta` için kanıtladıkları iddiayı koru. Yeni atıf gerekiyorsa önce ortak `en/references.bib` içinde mevcut anahtarı ara. İngilizce sürüme dokunmadan gerekli eklemeleri teslim notunda öner.

## 7. Teslim kontrolü

- [ ] İlk okumada gerekli kavramları birer Türkçe cümleyle tanımladın. Formül varsa birimi, bir sayısal adımı ve koşulu yazdın. İleri ayrıntıyı açmadan görev çözülebiliyor.
- [ ] `#sec-ajan-guvenligi` ve kullanılan alt çapalar korunuyor. “Bölüm durumu” kutusundaki ölçüm kapsamı ve sürüm bilgisi yöntem notuna, dil bağlantısı sayfa sonuna taşındı.
- [ ] Yeni örnek, gerçek deney ve varsayım ayrı etiketlendi. Değişen girdiyle üretilen bütün sayılar yeniden hesaplandı veya açıkça bekleyen iş olarak ayrıldı.
- [ ] Kaynak depoda `make check` ve `quarto render tr` sonuçlarını, mobil görünümü ve değişen etkileşimleri raporla. Yapmadığın kontrolü geçti diye işaretleme. Ortak sözlük ve İngilizce eşleme ihtiyaçlarını ayrı listele.
