# Ek F · Türkçe NLP Veri Kümeleri ve Araçları

[Yayımlanmış sayfa](https://bbardakk.github.io/uygulamali-dogal-dil-isleme/tr/appendices/f-turkce-kaynaklar.html) · [Quarto kaynağı](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/appendices/f-turkce-kaynaklar.qmd#L1) · İncelenen dosya sürümü `4d16260392`

## Yapay zekâya görev

`tr/appendices/f-turkce-kaynaklar.qmd` dosyasının güncel hâlini ve aşağıdaki bağımlılıkları kontrol et. Yalnız Türkçe sürüm için düzenleme yap. Üretilen dosyaları elle değiştirme. Kaynağa erişemediğin durumda öneri ile doğrulanmış bilgiyi ayır. Teslimde değiştirdiğin satırları ve çalıştırdığın kontrolleri yaz.

## Katalogdan ilk deneye geçiş

Üst notta bağlantıların Eylül 2026’da kontrol edildiği yazıyor. Her satıra ayrı son kontrol bilgisi ekle. Kaynak sayfası, veri indirme, kurulum ve lisans doğrulamasını farklı işlemler olarak kaydet. Birine erişmek diğerlerini kanıtlamaz.

| Okur ne yapmak istiyor? | Başlangıç kaynağı | İlk kontrol |
|---|---|---|
| Türkçe yorum sınıflandırma | [Ürün yorumları](https://huggingface.co/datasets/fthbrmnby/turkish_product_reviews) · 4, 5, 12 | Etiket dağılımı, tekrarlar ve kullanım koşulları |
| Özetleme | [XL-Sum](https://github.com/csebuetnlp/xl-sum) · 14, 20 | Belge ve özet eşleşmesi, örneklem sınırı |
| Biçimbilim | [Zemberek](https://github.com/ahmetaa/zemberek-nlp) · 16 | “Yazar” için iki bağlam, çözümleme ve seçim |
| Çeviri değerlendirmesi | [SacreBLEU](https://github.com/mjpost/sacrebleu) · 15 | Dil yönü, yıl, sürüm ve puanlama imzası |
| Türkçe kodlayıcı | [BERTurk](https://huggingface.co/dbmdz/bert-base-turkish-cased) · 12, 16 | Büyük harf ve tokenizer davranışı |

### Mevcut satırlara uygulanacak kararlar

19’daki WikiANN ve ürün yorumlarında kullanım koşulu belirsizliklerini koru. Kartla başka bir kaynağın çeliştiği durumda metni kesinleştirme. WikiANN’e ait %13,06 tekrar gözlemini ilgili bölme ve eşleştirme tanımıyla 13’e bağla. 59’da Python sarmalayıcısını ana projenin bakım durumuyla eş tutma. 91’de model kartına sürüm ve sınanan görev ekle. 118’de kıyaslama puanından önce puanlayıcının elle doğrulandığı örneği göster. 167’de katkı şablonuna kalıcı adres, sorumlu kurum, son kontrol, kullanım sınırı ve ilk test ekle.

### Görsel ve başarı ölçütü

Görev → veri → ilk denetim → ilgili bölüm şeklinde filtrelenebilir bir tablo kur. Telefonda yalnız görev ve ilk eylem görünsün, ayrıntılar açılsın. “Türkçe metinde kişi adlarını bulacağım” diyen okur WikiANN satırından 13’e gidebilmeli, veri sızıntısı riskini ve sınaması gereken ilk örneği açıklayabilmeli.

## Kaynakta düzenlenecek yerler

- [L19](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/appendices/f-turkce-kaynaklar.qmd#L19) Derlemler
- [L59](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/appendices/f-turkce-kaynaklar.qmd#L59) Tokenlaştırıcılar ve biçimbilimsel çözümleyiciler
- [L91](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/appendices/f-turkce-kaynaklar.qmd#L91) Ön eğitimli modeller
- [L118](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/appendices/f-turkce-kaynaklar.qmd#L118) Benchmark'lar
- [L167](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/appendices/f-turkce-kaynaklar.qmd#L167) Katkı

Mevcut `#sec-turkce-kaynaklar` ve kullanılan alt bağlantıları koru. Kaynak depoda `make check` ve `quarto render tr` ile denetle. Test etmediğin ortamları açıkça belirt.
