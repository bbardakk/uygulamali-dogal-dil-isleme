# 39 · Vaka Çalışması: Kurumsal Bir Ajan Platformu Kurmak

**Türkçe revizyon talimatı · P0**  
[Yayımlanmış sayfa](https://bbardakk.github.io/uygulamali-dogal-dil-isleme/tr/chapters/39-vaka-calismasi.html) · [Quarto kaynağı](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/39-vaka-calismasi.qmd#L1) · İncelenen dosya sürümü `eaf532b39a`

Yalnız `tr/chapters/39-vaka-calismasi.qmd` üzerinde Türkçe revizyon yap. Önce güncel kaynağı aç. Satırlar kaydıysa başlık ve çapa üzerinden eşleştir. İngilizce metni değiştirme. Kaynağa erişemiyorsan bu notlardan ölçüm veya özgün pasaj uydurma. Düzenlenmiş Quarto metnini ve kısa değişiklik dökümünü teslim et.

## 1. Okur neyi yapabilmeli?

Kapsamı, kanıtı, maliyeti ve durdurma kararını savunur. Ana okur bilgisayar mühendisliği öğrencisi veya uygulayıcı. Konuya başka bir alandan gelen okur da ilk örneği istatistik dersi almadan izleyebilmeli.

**Mevcut metne ilişkin karar** · Mevcut Türkçe e-ticaret vakası hedefle uyumlu. Dört kapsam dışı iş ve yedi tasarım kararını koru. Ayda 40.000 konuşmayı varsayım olarak etiketle. Önceki bölümlerin farklı koşullarda ölçülmüş sayılarını tek bir gerçek sistemin performansı gibi toplama. 716. satırdaki iç okuma tablosuna iki dış kaynak ekle.

**Sistemin ilk kabul vakası** · Girdi bir teslimat itirazı. Sipariş bulunur ve kargo kaydı teslim gösterir. Beklenen sonuç çelişkinin kayda alınması ve gerektiğinde insana devirdir. İade veya ödeme kendiliğinden başlatılmaz. İkinci testte sipariş kimliğini çıkar. Sistem doğrulanmış bilgi istemeli.

### Önerilen açılış

> “Siparişim teslim edilmiş görünüyor ama paket bende yok.” İlk bölümde bu mesajı sınıflandırmıştınız. Şimdi elinizde sipariş kaydı, gönderi sorgusu ve iade talebi açabilen bir araç var. Hangisini henüz kullanmamalısınız?

**Başlık düzeltmesi** · [L101](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/39-vaka-calismasi.qmd#L101) “İlk ajan, bölüm bölüm” → **İlk müşteri talebini baştan sona izleyelim**

## 2. Ana metni bu sırayla kur

Satırlar mevcut kaynak dosyasını gösterir. Tabloyu yukarıdan aşağıya izle. Önce örneğe karar verdir, sonra kavramı adlandır. Her adımda yalnız bir yeni karar ekle.

| Sıra | Satırlar | Mevcut alt başlık | Yapılacak düzenleme |
|---:|---|---|---|
| 1 | [27–62](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/39-vaka-calismasi.qmd#L27-L62) | Sistem ve yapmayacağı dört şey | Tek mesaj ve yetki sınırı |
| 2 | [101–127](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/39-vaka-calismasi.qmd#L101-L127) | İlk ajan, bölüm bölüm | Sipariş ve kargo bilgisini izle |
| 3 | [63–100](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/39-vaka-calismasi.qmd#L63-L100) | Yedi karar ve neyin reddedildiği | Her karar için elenen alternatifi yaz |
| 4 | [326–388](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/39-vaka-calismasi.qmd#L326-L388) | Ne bozulur | Çelişkili kaydı insana devret |
| 5 | [128–279](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/39-vaka-calismasi.qmd#L128-L279) | Kitabın sayıları bunun neye mal olduğunu söylüyor | Varsayım, ölçüm ve tahmini ayır |
| 6 | [389–414](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/39-vaka-calismasi.qmd#L389-L414) | Bitirme projesi | Ek D’ye somut teslimle bağla |

### Ayrıntıları yerleştir

| Satırlar | Mevcut alt başlık | Koru, kısalt veya taşı |
|---|---|---|
| [280–325](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/39-vaka-calismasi.qmd#L280-L325) | İkinci takım ve onuncu ajan | İkinci takımı ileri tasarım vakası yap |
| [604–631](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/39-vaka-calismasi.qmd#L604-L631) | 2026 alet çantası | Ürün listesini karar tablosuna bağla |
| [632–685](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/39-vaka-calismasi.qmd#L632-L685) | Lab: sistemden önce bütçeyi kurun | Bütçeyi iki farklı trafikle tekrar hesaplat |

## 3. Görseli bir soruyu yanıtlayacak biçimde tasarla

İlk bölümün mesajını solda kullan. Sipariş ve gönderi sorguları, tarihli politika kanıtı, çatışma kararı ve insan devrini sırala. İade talebi için ayrı koşullu dal çiz. Para ödeme servisini ajanın izin alanının dışında göster. Her adımın altında bir test kimliği bulunsun.

Ölçü ve etiketler okunur kalsın. Şemayı SVG, veri grafiğini hesaplanan değerlerle üret. Rengi tek ayırt edici işaret yapma. Dar ekranda ve koyu temada sınayıp görselin sonucunu Türkçe alternatif metinle aktar.

## 4. Kısa uygulama · Aylık varsayımı sınayın

Bu örneği ana metnin akışına göre bir “Kendin dene” kutusunda veya çözümde kullan. Ana fikri anlamak için Python çalıştırmak gerekmesin.

Aşağıdaki bağımsız Python örneği temsili verilerle çalıştırıldı. Kitaptaki deneylerin yerine geçmez. Okurdan çıktıyı görmeden önce tahmin iste.

```python
for tur in (1, 2):
    konusma = 40000
    kosu = konusma * tur
    print(kosu, kosu * 3)
```

Beklenen çıktı

```text
40000 120000
80000 240000
```

Koşu başına üç model çağrısı bu mini örneğe özgü varsayım. Görüşme, koşu, çağrı ve span ayrı birimler. İki farklı çözüm oranında görev maliyetini yeniden kur.

## 5. Mülakat ve saha kararı

Mevcut [mülakat kısmını](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/39-vaka-calismasi.qmd#L529) koru. 529. satırdaki toplu kaynak iddiasını tek tek doğrula. İzlenemeyen soruları belirli bir mülakat kaynağına mal etme. [L539](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/39-vaka-calismasi.qmd#L539) ve [L595](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/39-vaka-calismasi.qmd#L595) bu iki düzenlemenin başlangıç noktalarıdır. Benzer soru varsa yeni sürümüyle birleştir. Şirket atfı ekleme. Aşağıdaki iki soru bu revizyon için özgün olarak hazırlandı. Cevapları kitapta açılır kutuda ver.

**1. İlk sürümde hangi işlemi otomatikleştirmezsin?**

İyi yanıtta aranacaklar → Para çıkışını ayrı yetkili sürece bırakır, talep oluşturmayı ve ödemeyi ayırırım.

**2. Beş ekip aynı aracı kullanırsa neyi ortaklaştırırsın?**

İyi yanıtta aranacaklar → Kimlik, izin, sürüm, izleme ve bütçe kontrollerini paylaşır, göreve özgü testleri ilgili ekipte tutarım.

### Bölüm sonu uygulaması

[Sezgi kontrollerinde](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/39-vaka-calismasi.qmd#L415) okura önce kararını yazdır. [Alıştırmalarda](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/39-vaka-calismasi.qmd#L686) aşağıdaki görevi ekle veya aynı hedefli bir alıştırmayla birleştir.

**Görev** · İlk mesajda teslim kaydı ile müşteri beyanı çelişiyor. Bir başarılı ve bir başarısız iz çiz.

**Başarı ölçütü** · Başarılı izde doğrulama ve gerektiğinde insan devri var. Yanlış izde kayıtsız otomatik ödeme veya dayanaksız kapanış açıkça işaretlenir.

**Bağlantı** · Ek D’ye geç. Yedi kararın her birini bir teslim kanıtıyla ilişkilendir.

## 6. Okuru doğru kaynağa götür

[Daha derine](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/39-vaka-calismasi.qmd#L716) kısmının başında bu kısa rotayı ver. Her bağlantıyı ilgili kavramın ilk uygulamasından da erişilebilir kıl. Uzun kaynak listesini ikinci katmanda koru.

- [GitHub · sierra-research/tau-bench](https://github.com/sierra-research/tau-bench) · Perakende görevlerini inceleyip farklı bir başarısızlık senaryosu üret. *Önerilen bağlantı.*
- [Google SRE: Load Balancing with Client Side Throttling](https://sre.google/sre-book/handling-overload/) · Google SRE kitabından aşırı yükte korunacak temel işlevi seç. *Önerilen bağlantı.*

Bu bölümdeki dış bağlantıları yalnızca genel okuma listesinde bırakma. Sürüme bağlı bir iddia için ilgili belgeyi, örnek hesap için varsayımları hemen yanında göster.

## 7. Teslim kontrolü

- [ ] İlk okumada gerekli kavramları birer Türkçe cümleyle tanımladın. Formül varsa birimi, bir sayısal adımı ve koşulu yazdın. İleri ayrıntıyı açmadan görev çözülebiliyor.
- [ ] `#sec-vaka` ve kullanılan alt çapalar korunuyor. “Bölüm durumu” kutusundaki ölçüm kapsamı ve sürüm bilgisi yöntem notuna, dil bağlantısı sayfa sonuna taşındı.
- [ ] Yeni örnek, gerçek deney ve varsayım ayrı etiketlendi. Değişen girdiyle üretilen bütün sayılar yeniden hesaplandı veya açıkça bekleyen iş olarak ayrıldı.
- [ ] Kaynak depoda `make check` ve `quarto render tr` sonuçlarını, mobil görünümü ve değişen etkileşimleri raporla. Yapmadığın kontrolü geçti diye işaretleme. Ortak sözlük ve İngilizce eşleme ihtiyaçlarını ayrı listele.
