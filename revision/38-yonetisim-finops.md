# 38 · Yönetişim, Uyum ve FinOps

**Türkçe revizyon talimatı · P0**  
[Yayımlanmış sayfa](https://bbardakk.github.io/uygulamali-dogal-dil-isleme/tr/chapters/38-yonetisim-finops.html) · [Quarto kaynağı](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/38-yonetisim-finops.qmd#L1) · İncelenen dosya sürümü `745e211202`

Yalnız `tr/chapters/38-yonetisim-finops.qmd` üzerinde Türkçe revizyon yap. Önce güncel kaynağı aç. Satırlar kaydıysa başlık ve çapa üzerinden eşleştir. İngilizce metni değiştirme. Kaynağa erişemiyorsan bu notlardan ölçüm veya özgün pasaj uydurma. Düzenlenmiş Quarto metnini ve kısa değişiklik dökümünü teslim et.

## 1. Okur neyi yapabilmeli?

Veri sorumlularını ve başarılı sonuç başına maliyeti aynı vakada gösterir. Ana okur bilgisayar mühendisliği öğrencisi veya uygulayıcı. Konuya başka bir alandan gelen okur da ilk örneği istatistik dersi almadan izleyebilmeli.

**Mevcut metne ilişkin karar** · Mevzuat ile maliyeti tek vakaya bağla. Eylül 2026 kontrol tarihini görünür tut. “Burada uygun dayanak nadiren rızadır” genellemesini çıkar. Her rejim için kapsam, amaç, veri akışı ve uzman incelemesi sorularını yaz. Yürürlük ve uygulama tarihlerini resmî metinden ayrı ayrı doğrulamadan güncelleme. Dört model ve 100 maddeyi 35’e bağla.

**Kaynak sınırı** · 231’den sonraki sınıflandırmaları kullanım amacı, rol, kapsam ve istisnalarla birlikte ele al. Yeni bir hukuki sonuç veya kesin yürürlük tarihi eklemeden önce ilgili güncel resmî metni kontrol et. Danışmanlık gerektiren yorumu açıkça işaretle.

### Önerilen açılış

> Müşteri bir kargo sorusu sordu. Mesajı kim gördü, hangi kayıt tutuldu ve soruyu çözmenin toplam maliyeti neydi? Bu üç sorunun cevabını aynı işlem üzerinden izleyelim.

**Başlık düzeltmesi** · [L382](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/38-yonetisim-finops.qmd#L382) “Birim ekonomisi: bir bütçe incelemesinin ihtiyaç duyduğu sayı” → **Çözülen bir müşteri talebi ne kadara mal olur?**

## 2. Ana metni bu sırayla kur

Satırlar mevcut kaynak dosyasını gösterir. Tabloyu yukarıdan aşağıya izle. Önce örneğe karar verdir, sonra kavramı adlandır. Her adımda yalnız bir yeni karar ekle.

| Sıra | Satırlar | Mevcut alt başlık | Yapılacak düzenleme |
|---:|---|---|---|
| 1 | [349–381](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/38-yonetisim-finops.qmd#L349-L381) | Denetim log'ları: kim, kimin verisine, kimin yetkisiyle ne yaptı | Önce veri akışını çiz |
| 2 | [44–190](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/38-yonetisim-finops.qmd#L44-L190) | Veri işleyen bir model olduğunda KVKK ve GDPR | İşleme amacı ve kapsam sorularını koy |
| 3 | [191–230](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/38-yonetisim-finops.qmd#L191-L230) | Bir sağlayıcı sözleşmesinin gerçekte vaat ettikleri | Sağlayıcıya giden alanları incele |
| 4 | [382–423](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/38-yonetisim-finops.qmd#L382-L423) | Birim ekonomisi: bir bütçe incelemesinin ihtiyaç duyduğu sayı | Çözülmüş görev başına maliyet hesapla |
| 5 | [424–563](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/38-yonetisim-finops.qmd#L424-L563) | Bir cascade gerçekte ne kazandırıyor | Üst modele aktarılan örneği izle |
| 6 | [564–596](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/38-yonetisim-finops.qmd#L564-L596) | Güvenli yolu hızlı yol yapmak | Ortak denetimleri bağla |

### Ayrıntıları yerleştir

| Satırlar | Mevcut alt başlık | Koru, kısalt veya taşı |
|---|---|---|
| [231–312](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/38-yonetisim-finops.qmd#L231-L312) | AB Yapay Zekâ Yasası ve kayan tarihler | Değişken tarihleri kaynaklı ve tarihli kutuya taşı |
| [313–348](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/38-yonetisim-finops.qmd#L313-L348) | Belgelendirme değil, kontrol listesi olarak çerçeveler | Çerçeveleri bağlayıcı mevzuattan ayır |
| [809–833](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/38-yonetisim-finops.qmd#L809-L833) | 2026 alet çantası | Araçları sorumlulukla eşleştir |
| [834–889](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/38-yonetisim-finops.qmd#L834-L889) | Lab: uyum ve maliyet geçişi | Uyum incelemesi ve maliyet hesabını ayrı değerlendir |

## 3. Görseli bir soruyu yanıtlayacak biçimde tasarla

Aynı kurgusal işlem kimliğiyle iki paralel çizelge kur. Üstte alan, alıcı, amaç, saklama sorumlusu. Altta ilk model, ek çağrı, insan süresi ve çözüm sonucu. Her maliyetin birimini yaz. Ham mesajı denetim tablosuna taşıma.

Ölçü ve etiketler okunur kalsın. Şemayı SVG, veri grafiğini hesaplanan değerlerle üret. Rengi tek ayırt edici işaret yapma. Dar ekranda ve koyu temada sınayıp görselin sonucunu Türkçe alternatif metinle aktar.

## 4. Kısa uygulama · Doğru paydayı seçin

Bu örneği ana metnin akışına göre bir “Kendin dene” kutusunda veya çözümde kullan. Ana fikri anlamak için Python çalıştırmak gerekmesin.

Aşağıdaki bağımsız Python örneği temsili verilerle çalıştırıldı. Kitaptaki deneylerin yerine geçmez. Okurdan çıktıyı görmeden önce tahmin iste.

```python
for adet, cozum, ek in [(100, 80, 20), (100, 90, 40)]:
    maliyet = adet * 1 + ek * 3
    print(round(maliyet / adet, 2), round(maliyet / cozum, 2))
```

Beklenen çıktı

```text
1.6 2.0
2.2 2.44
```

Ek çağrı aynı görevin maliyetine ekleniyor. Sentetik birimler kullanıldı. İnsan incelemesini ve sabit maliyetleri ekleyince kararı tekrar değerlendir.

## 5. Mülakat ve saha kararı

Mevcut [mülakat kısmını](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/38-yonetisim-finops.qmd#L730) koru. İlk soruyu gündelik örnekle cevaplat. Son soruda adayın kararını değiştirecek bir karşı örnek iste. [L740](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/38-yonetisim-finops.qmd#L740) ve [L798](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/38-yonetisim-finops.qmd#L798) bu iki düzenlemenin başlangıç noktalarıdır. Benzer soru varsa yeni sürümüyle birleştir. Şirket atfı ekleme. Aşağıdaki iki soru bu revizyon için özgün olarak hazırlandı. Cevapları kitapta açılır kutuda ver.

**1. İstek başı maliyet düştü, toplam gider neden arttı?**

İyi yanıtta aranacaklar → Çözüm başına çağrı, tekrar, üst modele geçiş ve insan müdahalesi artmış olabilir.

**2. Sağlayıcının “eğitimde kullanmıyoruz” beyanı hangi soruları açık bırakır?**

İyi yanıtta aranacaklar → Saklama, erişim, alt sağlayıcı, yer ve silme süreçlerini ayrıca belgelerim.

### Bölüm sonu uygulaması

[Sezgi kontrollerinde](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/38-yonetisim-finops.qmd#L597) okura önce kararını yazdır. [Alıştırmalarda](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/38-yonetisim-finops.qmd#L890) aşağıdaki görevi ekle veya aynı hedefli bir alıştırmayla birleştir.

**Görev** · İkinci örnekte ek çağrı sayısı 40 olarak kalsa, çözülen istek sayısı 90’dan 75’e düşse birim maliyet ne olur?

**Başarı ölçütü** · 100 başlangıç isteği ve 40 ek çağrıda 220 / 75 ≈ 2,93 birim. Ek çağrıların ayrı kullanıcı olmadığı açıklanır.

**Bağlantı** · 39’a maliyet, sorumlu ekip ve varsayım tablosunu taşı.

## 6. Okuru doğru kaynağa götür

[Daha derine](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/38-yonetisim-finops.qmd#L921) kısmının başında bu kısa rotayı ver. Her bağlantıyı ilgili kavramın ilk uygulamasından da erişilebilir kıl. Uzun kaynak listesini ikinci katmanda koru.

- [KVKK · 15 soruda üretken yapay zekâ](https://www.kvkk.gov.tr/Icerik/8547/uretken-yapay-zeka-ve-kisisel-verilerin-korunmasi-rehberi-15-soruda) · KVKK’nın üretken yapay zekâ rehberinde veri akışı sorularını incele.
- [FinOps Framework Overview](https://www.finops.org/framework/) · FinOps çerçevesinde maliyetin iş sonucuna bağlanmasını araştır.
- [EUR-Lex · 2024/1689](https://eur-lex.europa.eu/eli/reg/2024/1689/oj) · AB Yapay Zekâ Tüzüğü’nün özgün metninden başla, değişiklikleri ve konsolide sürümü ayrıca kontrol et. *Önerilen bağlantı.*

Bu bölümdeki dış bağlantıları yalnızca genel okuma listesinde bırakma. Sürüme bağlı bir iddia için ilgili belgeyi, örnek hesap için varsayımları hemen yanında göster.

## 7. Teslim kontrolü

- [ ] İlk okumada gerekli kavramları birer Türkçe cümleyle tanımladın. Formül varsa birimi, bir sayısal adımı ve koşulu yazdın. İleri ayrıntıyı açmadan görev çözülebiliyor.
- [ ] `#sec-yonetisim` ve kullanılan alt çapalar korunuyor. “Bölüm durumu” kutusundaki ölçüm kapsamı ve sürüm bilgisi yöntem notuna, dil bağlantısı sayfa sonuna taşındı.
- [ ] Yeni örnek, gerçek deney ve varsayım ayrı etiketlendi. Değişen girdiyle üretilen bütün sayılar yeniden hesaplandı veya açıkça bekleyen iş olarak ayrıldı.
- [ ] Kaynak depoda `make check` ve `quarto render tr` sonuçlarını, mobil görünümü ve değişen etkileşimleri raporla. Yapmadığın kontrolü geçti diye işaretleme. Ortak sözlük ve İngilizce eşleme ihtiyaçlarını ayrı listele.
