# 31 · Servis ve Çıkarım Altyapısı

**Türkçe revizyon talimatı · P1**  
[Yayımlanmış sayfa](https://bbardakk.github.io/uygulamali-dogal-dil-isleme/tr/chapters/31-servis.html) · [Quarto kaynağı](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/31-servis.qmd#L1) · İncelenen dosya sürümü `bdcb419674`

Yalnız `tr/chapters/31-servis.qmd` üzerinde Türkçe revizyon yap. Önce güncel kaynağı aç. Satırlar kaydıysa başlık ve çapa üzerinden eşleştir. İngilizce metni değiştirme. Kaynağa erişemiyorsan bu notlardan ölçüm veya özgün pasaj uydurma. Düzenlenmiş Quarto metnini ve kısa değişiklik dökümünü teslim et.

## 1. Okur neyi yapabilmeli?

İlk token süresi, üretim hızı ve KV belleğini ayırır. Ana okur bilgisayar mühendisliği öğrencisi veya uygulayıcı. Konuya başka bir alandan gelen okur da ilk örneği istatistik dersi almadan izleyebilmeli.

**Mevcut metne ilişkin karar** · Dizüstünde yaklaşık 150 kısa istek içeren 3B model ölçümünü gözlem olarak koru. Prefill ve decode darboğazlarını evrensel kural gibi verme. İlk token süresine kuyruk ve iletişim de girebilir. İlk çıktı token’ını hem prefill hem decode süresine iki kez yazma.

### Önerilen açılış

> Uzun bir belgeyi özetleyen asistan ilk kelime için beş saniye bekletiyor, sonra akıcı yazıyor. Başka bir asistan hemen başlayıp her kelimede duraklıyor. Hangi süreyi kısaltmak istersiniz?

**Başlık düzeltmesi** · [L226](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/31-servis.qmd#L226) “Wall-clock süresi gerçekte nereye gidiyor” → **İlk kelime ve devamı ne kadar sürüyor?**

## 2. Ana metni bu sırayla kur

Satırlar mevcut kaynak dosyasını gösterir. Tabloyu yukarıdan aşağıya izle. Önce örneğe karar verdir, sonra kavramı adlandır. Her adımda yalnız bir yeni karar ekle.

| Sıra | Satırlar | Mevcut alt başlık | Yapılacak düzenleme |
|---:|---|---|---|
| 1 | [63–225](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/31-servis.qmd#L63-L225) | Bir istek, birbirinden çok farklı iki yarı | Belgeyi okuma ile devam üretimini ayır |
| 2 | [226–308](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/31-servis.qmd#L226-L308) | Wall-clock süresi gerçekte nereye gidiyor | Gerçek istek zamanını parçala |
| 3 | [309–428](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/31-servis.qmd#L309-L428) | KV önbelleği ve bağlamın gigabayt cinsinden bedeli | Tek token’ın KV yükünü bul |
| 4 | [429–548](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/31-servis.qmd#L429-L548) | Batchleme: işlem hacmi ile istek gecikmesi arasındaki denge | Aynı yükte toplu işlemeyi karşılaştır |
| 5 | [549–639](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/31-servis.qmd#L549-L639) | Prompt önbellekleme: ilk başvurulacak kol | Ortak ön ekin etkisini göster |
| 6 | [803–883](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/31-servis.qmd#L803-L883) | Kollar, başvurulacak sırayla | Belirtiye göre ilk deneyi seç |

### Ayrıntıları yerleştir

| Satırlar | Mevcut alt başlık | Koru, kısalt veya taşı |
|---|---|---|
| [309–428](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/31-servis.qmd#L309-L428) | KV önbelleği ve bağlamın gigabayt cinsinden bedeli | GQA ayrıntısını 7’ye bağla |
| [640–802](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/31-servis.qmd#L640-L802) | Maliyet çizelgesi | Fiyat varsayımlarını tarihli ek yap |
| [1102–1133](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/31-servis.qmd#L1102-L1133) | 2026 alet çantası | Araç listesini azalt |
| [1134–1198](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/31-servis.qmd#L1134-L1198) | Lab: kendi iki yarınızı ölçün | Isınma sonrası p50 ve p95 ölçtür |

## 3. Görseli bir soruyu yanıtlayacak biçimde tasarla

Zaman çizgisinde kuyruk, prefill, ilk token ve sonraki aralıkları hizala. Alt satırda biriken KV belleğini bloklarla göster. Ortak ön ek isabetinde hangi kısmın kısaldığını işaretle. Akış hızıyla ilk bekleme ayrı okunsun.

**Mevcut şekillerle ilişki** · [L140](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/31-servis.qmd#L140) Bir istek: bir paralel geçiş, sonra seri bir döngü. Aynı soruyu yanıtlayan şekli yerinde iyileştir. Yeni şekil gerekiyorsa mevcut figür numaralarını ve bağlantılarını koru.

**Etkileşim denetimi** · [`srvPrompt`](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/31-servis.qmd#L727), [`srvOutput`](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/31-servis.qmd#L733), [`srvHit`](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/31-servis.qmd#L739). Her girişte varsayılanı ve bir uç durumu dene. Metinde ilk tıklamadan önce bir tahmin, sonrasında gözlenen farkın açıklaması bulunsun.

Ölçü ve etiketler okunur kalsın. Şemayı SVG, veri grafiğini hesaplanan değerlerle üret. Rengi tek ayırt edici işaret yapma. Dar ekranda ve koyu temada sınayıp görselin sonucunu Türkçe alternatif metinle aktar.

## 4. Kısa uygulama · KV belleğini tahmin edin

Bu örneği ana metnin akışına göre bir “Kendin dene” kutusunda veya çözümde kullan. Ana fikri anlamak için Python çalıştırmak gerekmesin.

Aşağıdaki bağımsız Python örneği temsili verilerle çalıştırıldı. Kitaptaki deneylerin yerine geçmez. Okurdan çıktıyı görmeden önce tahmin iste.

```python
for t in (1024, 4096):
    b = 2 * 32 * 8 * 128 * 2 * t
    print(t, b // 2**20, "MiB")
```

Beklenen çıktı

```text
1024 128 MiB
4096 512 MiB
```

K ve V, 32 katman, 8 KV başı, 128 boyut, eleman başına 2 bayt, tek istek. Ağırlık ve ayırıcı ek yükü hariç. Baş sayısını sorgu başıyla karıştırma.

## 5. Mülakat ve saha kararı

Mevcut [mülakat kısmını](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/31-servis.qmd#L1016) koru. İlk soruyu gündelik örnekle cevaplat. Son soruda adayın kararını değiştirecek bir karşı örnek iste. [L1029](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/31-servis.qmd#L1029) ve [L1091](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/31-servis.qmd#L1091) bu iki düzenlemenin başlangıç noktalarıdır. Benzer soru varsa yeni sürümüyle birleştir. Şirket atfı ekleme. Aşağıdaki iki soru bu revizyon için özgün olarak hazırlandı. Cevapları kitapta açılır kutuda ver.

**1. İlk yanıt yavaşsa daha büyük batch çözüm mü?**

İyi yanıtta aranacaklar → Kuyruk ve prefill’i ayrı ölçerim. Toplam verim artarken tek istek gecikebilir.

**2. Aynı modelde bağlam dört katına çıktı. Bellek ne olur?**

İyi yanıtta aranacaklar → Tam geçmiş tutan bu örnekte KV dört katına çıkar. Ağırlık belleği sabit kalır.

### Bölüm sonu uygulaması

[Sezgi kontrollerinde](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/31-servis.qmd#L884) okura önce kararını yazdır. [Alıştırmalarda](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/31-servis.qmd#L1199) aşağıdaki görevi ekle veya aynı hedefli bir alıştırmayla birleştir.

**Görev** · İlk token 0,8 saniyede, sonraki 20 token saniyede 10 token hızla geliyor. Toplam süre nedir?

**Başarı ölçütü** · Sabit hız varsayımıyla 2,8 saniye. İlk token ikinci kez sayılmaz.

**Bağlantı** · 32’de tek istekten tüm kullanıcıların bütçesine geç.

## 6. Okuru doğru kaynağa götür

[Daha derine](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/31-servis.qmd#L1234) kısmının başında bu kısa rotayı ver. Her bağlantıyı ilgili kavramın ilk uygulamasından da erişilebilir kıl. Uzun kaynak listesini ikinci katmanda koru.

- [GitHub · vllm-project/vllm](https://github.com/vllm-project/vllm) · vLLM deposunda sunum ve toplu işleme seçeneklerini incele.
- [Makale · Efficient Memory Management for Large Language Model Serving with PagedAttention](https://arxiv.org/abs/2309.06180) · PagedAttention çalışmasında bellek bloklarını takip et. *Önerilen bağlantı.*

Metin içindeki dayanaklardan `@kwon2023pagedattention`, `@yu2022orca`, `@frantar2023gptq` için kanıtladıkları iddiayı koru. Yeni atıf gerekiyorsa önce ortak `en/references.bib` içinde mevcut anahtarı ara. İngilizce sürüme dokunmadan gerekli eklemeleri teslim notunda öner.

## 7. Teslim kontrolü

- [ ] İlk okumada gerekli kavramları birer Türkçe cümleyle tanımladın. Formül varsa birimi, bir sayısal adımı ve koşulu yazdın. İleri ayrıntıyı açmadan görev çözülebiliyor.
- [ ] `#sec-servis` ve kullanılan alt çapalar korunuyor. “Bölüm durumu” kutusundaki ölçüm kapsamı ve sürüm bilgisi yöntem notuna, dil bağlantısı sayfa sonuna taşındı.
- [ ] Yeni örnek, gerçek deney ve varsayım ayrı etiketlendi. Değişen girdiyle üretilen bütün sayılar yeniden hesaplandı veya açıkça bekleyen iş olarak ayrıldı.
- [ ] Kaynak depoda `make check` ve `quarto render tr` sonuçlarını, mobil görünümü ve değişen etkileşimleri raporla. Yapmadığın kontrolü geçti diye işaretleme. Ortak sözlük ve İngilizce eşleme ihtiyaçlarını ayrı listele.
