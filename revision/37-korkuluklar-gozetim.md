# 37 · Korkuluklar ve İnsan Gözetimi

**Türkçe revizyon talimatı · P1**  
[Yayımlanmış sayfa](https://bbardakk.github.io/uygulamali-dogal-dil-isleme/tr/chapters/37-korkuluklar-gozetim.html) · [Quarto kaynağı](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/37-korkuluklar-gozetim.qmd#L1) · İncelenen dosya sürümü `6f20f036c2`

Yalnız `tr/chapters/37-korkuluklar-gozetim.qmd` üzerinde Türkçe revizyon yap. Önce güncel kaynağı aç. Satırlar kaydıysa başlık ve çapa üzerinden eşleştir. İngilizce metni değiştirme. Kaynağa erişemiyorsan bu notlardan ölçüm veya özgün pasaj uydurma. Düzenlenmiş Quarto metnini ve kısa değişiklik dökümünü teslim et.

## 1. Okur neyi yapabilmeli?

Eylemin etkisine göre anlamlı insan incelemesi tasarlar. Ana okur bilgisayar mühendisliği öğrencisi veya uygulayıcı. Konuya başka bir alandan gelen okur da ilk örneği istatistik dersi almadan izleyebilmeli.

**Mevcut metne ilişkin karar** · 480 sentetik mesaj ve dört kurala ait sonuçları aynen kapsamıyla sun. Bu deney ad, adres ve serbest metnin tamamını test etmiyor. “Korkuluk” terimini ilk geçtiği yerde hata azaltıcı kontrol diye açıkla. İnsan onayını ayrı karar noktası yap.

### Önerilen açılış

> Bir destek kaydında sipariş numarası ve kişisel bir tanımlayıcı yan yana. İkisini de gizlerseniz çalışan siparişi bulamıyor. Birini gözden kaçırırsanız gereksiz veri açığa çıkıyor. Neyi nasıl ölçersiniz?

**Başlık düzeltmesi** · [L503](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/37-korkuluklar-gozetim.qmd#L503) “Onay kapıları: kes, incele, devam et” → **İnsan hangi kararı neye bakarak onaylar?**

## 2. Ana metni bu sırayla kur

Satırlar mevcut kaynak dosyasını gösterir. Tabloyu yukarıdan aşağıya izle. Önce örneğe karar verdir, sonra kavramı adlandır. Her adımda yalnız bir yeni karar ekle.

| Sıra | Satırlar | Mevcut alt başlık | Yapılacak düzenleme |
|---:|---|---|---|
| 1 | [34–90](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/37-korkuluklar-gozetim.qmd#L34-L90) | Korkuluklar risk azaltmadır, güvenlik sınırı değil | Yanlışlıkla oluşan zararı 36’dan ayır |
| 2 | [91–345](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/37-korkuluklar-gozetim.qmd#L91-L345) | Bir kişisel veri dedektörünün gerçekte yapması gereken | Kaçan ve gereksiz maskeyi say |
| 3 | [346–404](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/37-korkuluklar-gozetim.qmd#L346-L404) | Geri alabileceğiniz maskeleme | Yer tutucuyla çalış |
| 4 | [473–502](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/37-korkuluklar-gozetim.qmd#L473-L502) | Her eylemi geri alınıp alınamayacağına göre sınıflandırın | Geri alınabilirliği sor |
| 5 | [503–570](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/37-korkuluklar-gozetim.qmd#L503-L570) | Onay kapıları: kes, incele, devam et | Karar verene özet göster |
| 6 | [571–601](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/37-korkuluklar-gozetim.qmd#L571-L601) | Acil durdurma düğmeleri ve olanı geri almak | Durdurma ve telafiyi ayır |
| 7 | [645–678](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/37-korkuluklar-gozetim.qmd#L645-L678) | Test üreten postmortem'ler | Olayı teste ekle |

### Ayrıntıları yerleştir

| Satırlar | Mevcut alt başlık | Koru, kısalt veya taşı |
|---|---|---|
| [405–472](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/37-korkuluklar-gozetim.qmd#L405-L472) | Konu korkulukları ve yanılmanın maliyeti | Konu denetimini ek vakaya taşı |
| [602–644](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/37-korkuluklar-gozetim.qmd#L602-L644) | Ajanlar için nöbet | Nöbeti kısa kontrol listesi yap |
| [899–928](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/37-korkuluklar-gozetim.qmd#L899-L928) | 2026 alet çantası | Paketleri işlevle eşleştir |
| [929–1005](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/37-korkuluklar-gozetim.qmd#L929-L1005) | Lab: kişisel veri dedektörünün kaçırma ve gereksiz maskeleme maliyetini ölçün | Gerçek kimlik kullanmadan test üret |

## 3. Görseli bir soruyu yanıtlayacak biçimde tasarla

Dört dedektör grafiğinin yanına tamamen uydurma [SİPARİŞ_A] ve [KİŞİ_B] içeren tek satır ekle. Yanlış pozitif ile yanlış negatifi farklı şekillerle göster. Onay ekranında eylem, kapsam, geri alınabilirlik ve reddetme seçeneği görünsün.

**Mevcut şekillerle ilişki** · [L255](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/37-korkuluklar-gozetim.qmd#L255) Dört Türkçe kişisel veri dedektörü: precision ve recall. Aynı soruyu yanıtlayan şekli yerinde iyileştir. Yeni şekil gerekiyorsa mevcut figür numaralarını ve bağlantılarını koru.

Ölçü ve etiketler okunur kalsın. Şemayı SVG, veri grafiğini hesaplanan değerlerle üret. Rengi tek ayırt edici işaret yapma. Dar ekranda ve koyu temada sınayıp görselin sonucunu Türkçe alternatif metinle aktar.

## 4. Kısa uygulama · İki hata maliyetini sayın

Bu örneği ana metnin akışına göre bir “Kendin dene” kutusunda veya çözümde kullan. Ana fikri anlamak için Python çalıştırmak gerekmesin.

Aşağıdaki bağımsız Python örneği temsili verilerle çalıştırıldı. Kitaptaki deneylerin yerine geçmez. Okurdan çıktıyı görmeden önce tahmin iste.

```python
hedef = {1, 3, 5}
for bulunan in [{1, 3}, {1, 2, 3, 5}]:
    print("kaçan", len(hedef - bulunan), "fazla", len(bulunan - hedef))
```

Beklenen çıktı

```text
kaçan 1 fazla 0
kaçan 0 fazla 1
```

Sayılar yalnız konum kimliği. Kaçırmaya 10, fazladan maskelemeye 1 birim verirsen hangi yöntem seçilir? Katsayıları tersine çevir.

## 5. Mülakat ve saha kararı

Mevcut [mülakat kısmını](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/37-korkuluklar-gozetim.qmd#L813) koru. İlk soruyu gündelik örnekle cevaplat. Son soruda adayın kararını değiştirecek bir karşı örnek iste. [L825](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/37-korkuluklar-gozetim.qmd#L825) ve [L888](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/37-korkuluklar-gozetim.qmd#L888) bu iki düzenlemenin başlangıç noktalarıdır. Benzer soru varsa yeni sürümüyle birleştir. Şirket atfı ekleme. Aşağıdaki iki soru bu revizyon için özgün olarak hazırlandı. Cevapları kitapta açılır kutuda ver.

**1. İnsan onayı ne zaman anlamsızlaşır?**

İyi yanıtta aranacaklar → Kişi etkileri göremiyorsa veya her adımda aynı uyarıyla karşılaşıyorsa. Yüksek etkili ve değişen işlemleri öne alırım.

**2. Maskeleme geri alınabiliyorsa neyi korursun?**

İyi yanıtta aranacaklar → Eşleme tablosunu ayrı yetkilendirir, gereksiz geri açmayı ve kayıtları denetlerim.

### Bölüm sonu uygulaması

[Sezgi kontrollerinde](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/37-korkuluklar-gozetim.qmd#L679) okura önce kararını yazdır. [Alıştırmalarda](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/37-korkuluklar-gozetim.qmd#L1006) aşağıdaki görevi ekle veya aynı hedefli bir alıştırmayla birleştir.

**Görev** · Onaydan sonra hedef veya tutar değişirse ne yapılır?

**Başarı ölçütü** · Önceki onay yeni işleme taşınmaz. Güncel kapsam yeniden gösterilir ve yeni karar alınır.

**Bağlantı** · 38’de denetim kaydının kapsamını tartış.

## 6. Okuru doğru kaynağa götür

[Daha derine](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/37-korkuluklar-gozetim.qmd#L1053) kısmının başında bu kısa rotayı ver. Her bağlantıyı ilgili kavramın ilk uygulamasından da erişilebilir kıl. Uzun kaynak listesini ikinci katmanda koru.

- [GitHub · data-privacy-stack/presidio](https://github.com/data-privacy-stack/presidio) · Presidio deposunda tanıma ve maskeleme görevlerini ayır. *Önerilen bağlantı.*
- [GitHub · NVIDIA-NeMo/Guardrails](https://github.com/NVIDIA-NeMo/Guardrails) · NeMo Guardrails örneklerini denetledikleri aşamaya göre sınıflandır. *Önerilen bağlantı.*

Bu bölümdeki dış bağlantıları yalnızca genel okuma listesinde bırakma. Sürüme bağlı bir iddia için ilgili belgeyi, örnek hesap için varsayımları hemen yanında göster.

## 7. Teslim kontrolü

- [ ] İlk okumada gerekli kavramları birer Türkçe cümleyle tanımladın. Formül varsa birimi, bir sayısal adımı ve koşulu yazdın. İleri ayrıntıyı açmadan görev çözülebiliyor.
- [ ] `#sec-korkuluklar` ve kullanılan alt çapalar korunuyor. “Bölüm durumu” kutusundaki ölçüm kapsamı ve sürüm bilgisi yöntem notuna, dil bağlantısı sayfa sonuna taşındı.
- [ ] Yeni örnek, gerçek deney ve varsayım ayrı etiketlendi. Değişen girdiyle üretilen bütün sayılar yeniden hesaplandı veya açıkça bekleyen iş olarak ayrıldı.
- [ ] Kaynak depoda `make check` ve `quarto render tr` sonuçlarını, mobil görünümü ve değişen etkileşimleri raporla. Yapmadığın kontrolü geçti diye işaretleme. Ortak sözlük ve İngilizce eşleme ihtiyaçlarını ayrı listele.
