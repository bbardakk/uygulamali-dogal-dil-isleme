# Ek A · Ortam Kurulumu

[Yayımlanmış sayfa](https://bbardakk.github.io/uygulamali-dogal-dil-isleme/tr/appendices/a-kurulum.html) · [Quarto kaynağı](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/appendices/a-kurulum.qmd#L1) · İncelenen dosya sürümü `1b0c586b41`

## Yapay zekâya görev

`tr/appendices/a-kurulum.qmd` dosyasının güncel hâlini ve aşağıdaki bağımlılıkları kontrol et. Yalnız Türkçe sürüm için düzenleme yap. Üretilen dosyaları elle değiştirme. Kaynağa erişemediğin durumda öneri ile doğrulanmış bilgiyi ayır. Teslimde değiştirdiğin satırları ve çalıştırdığın kontrolleri yaz.

## İlk beş dakikada bir sonuç

“Kitabı okumak için hangi kurulum gerekiyor?” sorusunu ilk paragrafta yanıtla. Tarayıcıda bir aracı oynat, sonra istersen küçük Python örneğini çalıştır, ölçümü tekrarlamak istersen sürümlü ortama geç. Okurun yerel model indirmesine gerek olup olmadığını daha indirme komutu görmeden anlamasını sağla.

### Kaynakta yapılacaklar

- 29. satırdaki kurulumdan önce dört yol göster. Tarayıcı, standart Python, veri bilimi paketleri, yerel model. Her yol için ilk çalışan bölüm, gerekli depolama ve başarı işareti ver. Bilinmeyen boyuta tahmin yazma.
- 87 ve 111’de donanım ve yerel sunucu ayrıntılarını seçimden sonraya taşı. İşletim sistemine göre komutları ayrı ver. Model adını, çalışma zamanını ve gerçekten sınanan sürümü birlikte göster. Ücretli hizmeti zorunlu tutma.
- 172’de indirilen dosya boyutu, çalışma belleği ve bağlam belleğini ayır. 31’deki hesap örneğine dön.
- 191’de defter ve Colab erişimini ayır. [Eşlik eden depo](https://github.com/bbardakk/uygulamali-dogal-dil-isleme-notebooks) 01–05 ile 08’in alt kelime kısmı için Türkçe defter listeliyor. GitHub’da bir dosyanın bulunması Colab’da sorunsuz çalıştığını göstermiyor. Denenmemiş rozet ekleme. Ana sayfadaki 149–152. satırlarla uyum sağla.
- 200’de Windows komutları için ayrı kopyalama kutuları kullan. Yardım bölümünde beklenen hata, olası neden, ilk kontrol ve paylaşılmaması gereken bilgi sütunları olsun.

### İlk kontrol

```python
from collections import Counter
print(Counter("paket geldi paket gecikti".split())["paket"])
```

Beklenen sonuç **2**. Bu kontrol yalnızca standart Python yolunu sınar. Defter bağımlılıklarının veya bir GPU’nun hazır olduğu anlamına gelmez.

### Kabul testi

Yeni bir kullanıcı yalnız tarayıcıyla 2. bölümdeki bir aracı açabilmeli. Python kullanan okur küçük örneği çalıştırabilmeli. Tam deneyi seçen okur sürümleri nereden alacağını, hangi adımların atlandığını ve bunların sonuçları nasıl etkileyeceğini söyleyebilmeli.

## Kaynakta düzenlenecek yerler

- [L29](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/appendices/a-kurulum.qmd#L29) Yerel kurulum
- [L87](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/appendices/a-kurulum.qmd#L87) Hızlandırıcılar
- [L111](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/appendices/a-kurulum.qmd#L111) Yerel bir model
- [L172](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/appendices/a-kurulum.qmd#L172) Diskte ve bellekte maliyeti
- [L191](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/appendices/a-kurulum.qmd#L191) Colab
- [L200](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/appendices/a-kurulum.qmd#L200) Windows
- [L213](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/appendices/a-kurulum.qmd#L213) Yardım almak

Mevcut `#sec-kurulum` ve kullanılan alt bağlantıları koru. Kaynak depoda `make check` ve `quarto render tr` ile denetle. Test etmediğin ortamları açıkça belirt.
