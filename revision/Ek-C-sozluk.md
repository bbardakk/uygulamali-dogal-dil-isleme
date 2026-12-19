# Ek C · Sözlük · Glossary (TR ↔ EN)

[Yayımlanmış sayfa](https://bbardakk.github.io/uygulamali-dogal-dil-isleme/tr/appendices/c-sozluk.html) · [Quarto kaynağı](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/appendices/c-sozluk.qmd#L1) · İncelenen dosya sürümü `01184f628f`

## Yapay zekâya görev

`tr/appendices/c-sozluk.qmd` dosyasının güncel hâlini ve aşağıdaki bağımlılıkları kontrol et. Yalnız Türkçe sürüm için düzenleme yap. Üretilen dosyaları elle değiştirme. Kaynağa erişemediğin durumda öneri ile doğrulanmış bilgiyi ayır. Teslimde değiştirdiğin satırları ve çalıştırdığın kontrolleri yaz.

## Terim politikasını üretim düzeniyle uyumlu tut

Bu dosyadaki tablo ortak [glossary.csv](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/en/appendices/glossary.csv) üzerinden üretiliyor. Sütunlar `group`, `english`, `turkish`, `notes`, `notes_tr`. Türkçe aşamada otomatik üretilen tabloya yazma. İngilizce çalışma ertelendiyse aşağıdaki değişiklikleri bir öneri tablosunda teslim et. Kaynak dosyada sonradan uygularken iki not alanının birlikte dolu veya boş olması kuralını koru.

| Kaynak satırı | Terim | İlk karşılaşma için Türkçe açıklama | Karıştırılmaması gereken |
|---|---|---|---|
| 99 | inference | Eğitilmiş modelin yeni girdide çıktı hesaplaması | 14’te metinden cümle seçimi |
| 156 | baseline | Yeni yaklaşımın sağladığı farkı ölçmeye yarayan başlangıç yöntemi | Her zaman öğrenilmiş model gerektirmez |
| 195 | attention | Her konumun başka konumlardan hangi ağırlıklarla bilgi alacağını hesaplayan mekanizma | Bir kararın kesin açıklaması |
| 209 | self-attention | Sorgu, anahtar ve değerlerin aynı giriş dizisinden türetildiği dikkat | Yalnız bir kelimenin kendisine bakması |
| 279 | embedding | Bir öğeyi sayılardan oluşan bir vektörle temsil etme | İki boyutlu görselleştirme |
| 374 | token | Modelin okuduğu veya ürettiği metin parçası | Daima tam sözcük olması |

### Anlatım standardı

Ana metinde ilk kullanımda teknik adı ve kısa Türkçe karşılığını birlikte kullan. Sonraki paragraflarda aynı karşılığı sürdür. ◆ işaretini koru. “Kod çözme”, “biçimbilimsel çözümleme” ve “çıkarım” sözcüklerini işletim, dilbilim ve özetleme bağlamlarında özellikle denetle. Terimi tanıtmadan Türkçe ve İngilizce iki eş anlamlıyı art arda yığma.

### Bulunabilirlik ve test

Konu gruplarını koruyup en üste Türkçe sözcükten İngilizce terime giden küçük bir dizin öner. Dizini de aynı veriden üret. Türkçe İ/ı ve birleşen nokta için arama testi ekle. Anahtar, tanım ve kitap içi geri dönüşün aynı kavrama gittiğini altı örnekte kontrol et. Ortak değişiklikler onaylanıp uygulandığında `make glossary`, `make glossary-check` ve `make check-glossary-use` çalıştır. İngilizce çıktıda oluşacak farkı önceden bildir.

## Kaynakta düzenlenecek yerler

- [L12](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/appendices/c-sozluk.qmd#L12) Ajanlar
- [L35](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/appendices/c-sozluk.qmd#L35) Etiketleme ve veri kalitesi
- [L55](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/appendices/c-sozluk.qmd#L55) Çözümleme ve yapılandırılmış çıktı
- [L68](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/appendices/c-sozluk.qmd#L68) Değerlendirme
- [L78](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/appendices/c-sozluk.qmd#L78) Değerlendirme ve servis
- [L119](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/appendices/c-sozluk.qmd#L119) Dil modelleme
- [L134](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/appendices/c-sozluk.qmd#L134) Makine çevirisi
- [L148](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/appendices/c-sozluk.qmd#L148) Modelleme, eğitim ve istatistik
- [L191](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/appendices/c-sozluk.qmd#L191) Modeller ve mimari
- [L214](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/appendices/c-sozluk.qmd#L214) Çok modlu
- [L225](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/appendices/c-sozluk.qmd#L225) Promptlama ve üretim
- [L243](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/appendices/c-sozluk.qmd#L243) Promptlama pratiği
- [L254](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/appendices/c-sozluk.qmd#L254) RAG
- [L264](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/appendices/c-sozluk.qmd#L264) Metni vektör olarak temsil etmek
- [L300](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/appendices/c-sozluk.qmd#L300) Erişim
- [L313](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/appendices/c-sozluk.qmd#L313) Erişim, ajanlar ve araçlar
- [L327](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/appendices/c-sozluk.qmd#L327) Dizi etiketleme ve çıkarım
- [L344](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/appendices/c-sozluk.qmd#L344) Özetleme ve üretim
- [L358](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/appendices/c-sozluk.qmd#L358) Metin, token'lar ve biçimbilim
- [L381](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/appendices/c-sozluk.qmd#L381) Türkçe ve biçimbilim

Mevcut `#sec-sozluk` ve kullanılan alt bağlantıları koru. Kaynak depoda `make check` ve `quarto render tr` ile denetle. Test etmediğin ortamları açıkça belirt.
