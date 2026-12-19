# 09 · Eğitim Sonrası: Uyarlama ve Hizalama

**Türkçe revizyon talimatı · P1**  
[Yayımlanmış sayfa](https://bbardakk.github.io/uygulamali-dogal-dil-isleme/tr/chapters/09-egitim-sonrasi.html) · [Quarto kaynağı](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/09-egitim-sonrasi.qmd#L1) · İncelenen dosya sürümü `7850da5c33`

Yalnız `tr/chapters/09-egitim-sonrasi.qmd` üzerinde Türkçe revizyon yap. Önce güncel kaynağı aç. Satırlar kaydıysa başlık ve çapa üzerinden eşleştir. İngilizce metni değiştirme. Kaynağa erişemiyorsan bu notlardan ölçüm veya özgün pasaj uydurma. Düzenlenmiş Quarto metnini ve kısa değişiklik dökümünü teslim et.

## 1. Okur neyi yapabilmeli?

Davranış, bilgi güncelliği ve bellek kısıtı için farklı müdahaleler seçer. Ana okur bilgisayar mühendisliği öğrencisi veya uygulayıcı. Konuya başka bir alandan gelen okur da ilk örneği istatistik dersi almadan izleyebilmeli.

**Mevcut metne ilişkin karar** · Temel modelin metin tamamlama örneğini koru. SFT, LoRA ve DPO’yu rakip üç düğme gibi yan yana verme. İlki örneklerden öğrenme amacını, ikincisi hangi ağırlıkların güncelleneceğini, üçüncüsü tercih çiftlerini anlatıyor. Ölçülmüş yedi koşu ile tekrar koşusunun kimliklerini ayır.

### Önerilen açılış

> Bir asistan, “İade süresi nedir?” sorusunu cevaplarken her seferinde uzun bir reklam yazıyor. Üstelik verdiği gün sayısı geçen aya ait. Bu iki hata aynı yöntemle düzelir mi?

**Başlık düzeltmesi** · [L1579](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/09-egitim-sonrasi.qmd#L1579) “Ne zaman fine-tune edilmemeli” → **Sorunu eğitim yapmadan çözebilir miyiz?**

## 2. Ana metni bu sırayla kur

Satırlar mevcut kaynak dosyasını gösterir. Tabloyu yukarıdan aşağıya izle. Önce örneğe karar verdir, sonra kavramı adlandır. Her adımda yalnız bir yeni karar ekle.

| Sıra | Satırlar | Mevcut alt başlık | Yapılacak düzenleme |
|---:|---|---|---|
| 1 | [37–108](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/09-egitim-sonrasi.qmd#L37-L108) | Başka bir soruya cevap veren model | Davranış ve güncellik hatasını ayır |
| 2 | [1579–1715](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/09-egitim-sonrasi.qmd#L1579-L1715) | Ne zaman fine-tune edilmemeli | Önce talimat veya erişimin yeterli olup olmadığını sorgula |
| 3 | [109–218](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/09-egitim-sonrasi.qmd#L109-L218) | Aşamalar gerçekte ne yapıyor | Aşama haritası |
| 4 | [219–426](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/09-egitim-sonrasi.qmd#L219-L426) | Denetimli fine-tuning | İyi bir yanıt ve kayıp maskesi |
| 5 | [427–1000](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/09-egitim-sonrasi.qmd#L427-L1000) | Parametre-verimli fine-tuning | Donmuş matris ve düşük rank güncellemesi |
| 6 | [1001–1414](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/09-egitim-sonrasi.qmd#L1001-L1414) | Tercih ve ödül optimizasyonu | Aynı girdi için iki tercih |
| 7 | [1716–1903](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/09-egitim-sonrasi.qmd#L1716-L1903) | Yıkıcı unutma | Yeni görev yanında eski görev kontrolü |

### Ayrıntıları yerleştir

| Satırlar | Mevcut alt başlık | Koru, kısalt veya taşı |
|---|---|---|
| [1415–1462](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/09-egitim-sonrasi.qmd#L1415-L1462) | Constitutional AI ve insandan gelmeyen geri bildirim | Anayasal yaklaşımı okuma kutusuna al |
| [1463–1521](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/09-egitim-sonrasi.qmd#L1463-L1521) | Parasını ödeyebileceğiniz bir modele damıtma | Damıtmayı maliyet seçeneği olarak tut |
| [1522–1578](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/09-egitim-sonrasi.qmd#L1522-L1578) | Sürdürülen ön eğitim ve Türkçe meselesi | Devam eğitimini alan uyarlamasına bağla |
| [1904–2186](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/09-egitim-sonrasi.qmd#L1904-L2186) | Lab: Türkçe bir görevde LoRA, ölçülmüş hâliyle | LoRA deneyinde donanım ve tekrarlanabilirlik tablosu kullan |

## 3. Görseli bir soruyu yanıtlayacak biçimde tasarla

Aynı iade sorusunu üç panelde göster. Bir örnek yanıt, tercih edilen ve elenen iki yanıt, çalışma anında gelen tarihli belge. LoRA’yı ilk iki panelin altına uygulama seçeneği olarak yerleştir. Okur gün sayısını hangi panelde düzelteceğini seçsin.

**Mevcut şekillerle ilişki** · [L117](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/09-egitim-sonrasi.qmd#L117) Aynı üç aşama, neyi optimize ettiklerine göre çizili · [L305](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/09-egitim-sonrasi.qmd#L305) Kayıp maskeleme: gradyanın hangi token'lardan gelmesine izin var · [L590](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/09-egitim-sonrasi.qmd#L590) Donmuş yol ve eğitilebilir sapak · [L1069](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/09-egitim-sonrasi.qmd#L1069) RLHF ve hesaba katılması gereken bileşenler · [L1595](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/09-egitim-sonrasi.qmd#L1595) Hangi teknik ve neden — yukarıdan aşağı yürüyün. Aynı soruyu yanıtlayan şekli yerinde iyileştir. Yeni şekil gerekiyorsa mevcut figür numaralarını ve bağlantılarını koru.

**Etkileşim denetimi** · [`loraN`](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/09-egitim-sonrasi.qmd#L807), [`loraShare`](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/09-egitim-sonrasi.qmd#L812), [`loraMode`](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/09-egitim-sonrasi.qmd#L817). Her girişte varsayılanı ve bir uç durumu dene. Metinde ilk tıklamadan önce bir tahmin, sonrasında gözlenen farkın açıklaması bulunsun.

Ölçü ve etiketler okunur kalsın. Şemayı SVG, veri grafiğini hesaplanan değerlerle üret. Rengi tek ayırt edici işaret yapma. Dar ekranda ve koyu temada sınayıp görselin sonucunu Türkçe alternatif metinle aktar.

## 4. Kısa uygulama · Eğitilebilir ağırlıkları sayın

Bu örneği ana metnin akışına göre bir “Kendin dene” kutusunda veya çözümde kullan. Ana fikri anlamak için Python çalıştırmak gerekmesin.

Aşağıdaki bağımsız Python örneği temsili verilerle çalıştırıldı. Kitaptaki deneylerin yerine geçmez. Okurdan çıktıyı görmeden önce tahmin iste.

```python
m, n = 512, 768
for r in (4, 16):
    print(r, m * n, r * (m + n), round(100 * r * (m + n) / (m * n), 2))
```

Beklenen çıktı

```text
4 393216 5120 1.3
16 393216 20480 5.21
```

Tek doğrusal katman, bias yok. Yüzdeyi tüm modelin bellek tasarrufu olarak sunma. Aktivasyonlar ayrıca yer kaplar.

## 5. Mülakat ve saha kararı

Mevcut [mülakat kısmını](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/09-egitim-sonrasi.qmd#L2307) koru. İlk soruyu gündelik örnekle cevaplat. Son soruda adayın kararını değiştirecek bir karşı örnek iste. [L2319](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/09-egitim-sonrasi.qmd#L2319) ve [L2375](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/09-egitim-sonrasi.qmd#L2375) bu iki düzenlemenin başlangıç noktalarıdır. Benzer soru varsa yeni sürümüyle birleştir. Şirket atfı ekleme. Aşağıdaki iki soru bu revizyon için özgün olarak hazırlandı. Cevapları kitapta açılır kutuda ver.

**1. Haftalık değişen tarifeyi nasıl güncellersin?**

İyi yanıtta aranacaklar → Sürümlü kaynaktan alır, şablon davranışını ayrı değerlendiririm.

**2. LoRA eğitimi ucuzladı, çıkarım da hızlandı mı?**

İyi yanıtta aranacaklar → Güncellenen parametre sayısı çıkarım gecikmesini belirlemez. Birleştirilmiş ve ayrı adaptörü aynı yükte ölçerim.

### Bölüm sonu uygulaması

[Sezgi kontrollerinde](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/09-egitim-sonrasi.qmd#L2187) okura önce kararını yazdır. [Alıştırmalarda](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/09-egitim-sonrasi.qmd#L2431) aşağıdaki görevi ekle veya aynı hedefli bir alıştırmayla birleştir.

**Görev** · Yeni tarife, tutarsız yanıt biçimi ve sınırlı GPU için ayrı bir ilk adım yaz.

**Başarı ölçütü** · Tarife güncel kaynağa, biçim önce şablona bağlanır. Gerekirse ince ayar ve parametre maliyeti ayrı değerlendirilir.

**Bağlantı** · 10’da eğitim sonrasında istek başına ayrılan hesabı tartış.

## 6. Okuru doğru kaynağa götür

[Daha derine](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/09-egitim-sonrasi.qmd#L2388) kısmının başında bu kısa rotayı ver. Her bağlantıyı ilgili kavramın ilk uygulamasından da erişilebilir kıl. Uzun kaynak listesini ikinci katmanda koru.

- [GitHub · huggingface/peft](https://github.com/huggingface/peft) · PEFT’te hedef modülleri seçmenin etkisini incele.
- [GitHub · huggingface/trl](https://github.com/huggingface/trl) · TRL deposunda SFT ve tercih verilerinin biçimlerini karşılaştır.
- [Makale · LoRA: Low-Rank Adaptation of Large Language Models](https://arxiv.org/abs/2106.09685) · LoRA makalesinde düşük rank varsayımını oku. *Önerilen bağlantı.*

Metin içindeki dayanaklardan `@zhou2023lima`, `@ouyang2022training`, `@wang2023selfinstruct` için kanıtladıkları iddiayı koru. Yeni atıf gerekiyorsa önce ortak `en/references.bib` içinde mevcut anahtarı ara. İngilizce sürüme dokunmadan gerekli eklemeleri teslim notunda öner.

## 7. Teslim kontrolü

- [ ] İlk okumada gerekli kavramları birer Türkçe cümleyle tanımladın. Formül varsa birimi, bir sayısal adımı ve koşulu yazdın. İleri ayrıntıyı açmadan görev çözülebiliyor.
- [ ] `#sec-egitim-sonrasi` ve kullanılan alt çapalar korunuyor. “Bölüm durumu” kutusundaki ölçüm kapsamı ve sürüm bilgisi yöntem notuna, dil bağlantısı sayfa sonuna taşındı.
- [ ] Yeni örnek, gerçek deney ve varsayım ayrı etiketlendi. Değişen girdiyle üretilen bütün sayılar yeniden hesaplandı veya açıkça bekleyen iş olarak ayrıldı.
- [ ] Kaynak depoda `make check` ve `quarto render tr` sonuçlarını, mobil görünümü ve değişen etkileşimleri raporla. Yapmadığın kontrolü geçti diye işaretleme. Ortak sözlük ve İngilizce eşleme ihtiyaçlarını ayrı listele.
