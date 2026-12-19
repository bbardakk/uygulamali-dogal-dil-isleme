# Ek B · Matematik Hatırlatıcısı

[Yayımlanmış sayfa](https://bbardakk.github.io/uygulamali-dogal-dil-isleme/tr/appendices/b-matematik.html) · [Quarto kaynağı](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/appendices/b-matematik.qmd#L1) · İncelenen dosya sürümü `c20b9a1d47`

## Yapay zekâya görev

`tr/appendices/b-matematik.qmd` dosyasının güncel hâlini ve aşağıdaki bağımlılıkları kontrol et. Yalnız Türkçe sürüm için düzenleme yap. Üretilen dosyaları elle değiştirme. Kaynağa erişemediğin durumda öneri ile doğrulanmış bilgiyi ayır. Teslimde değiştirdiğin satırları ve çalıştırdığın kontrolleri yaz.

## Formülden önce okurun sorusu

Mevcut beş başlığı koru. En üste “Nerede takıldım?” yönlendirmesi ekle. Eki baştan sona okuma zorunluluğu yaratma. Her kavram için önce gündelik soru, sonra iki sayılık örnek, sembol, sınır durumu ve asıl bölüme dönüş bağlantısı kullan.

| Okurun sorusu | Çalışılmış örnek | Geri dönüş |
|---|---|---|
| İki mesaj nasıl aynı yöne bakar? | (1,2) ve (2,4) için kosinüs 1. Sıfır vektörde payda yok. | 2, 3, 11 |
| İki kelimenin ağırlıkları nasıl birleşir? | Değerler 2 ve 8, ağırlıklar 0,25 ve 0,75 ise toplam 6,5. | 7 |
| Bir önceki kelime neden önemli? | “paket” sonrasında üç devamın ikisi “geldi”. Gözlenen oran 2/3. | 6 |
| Eşit puanlar neye dönüşür? | İki eşit sonlu logit için softmax 0,5 ve 0,5. | 7, 18 |
| İki modelin hataları neden eşleştirilir? | Onar hatanın tamamı ortaksa 0, hiçbiri ortak değilse 20 ayrışma. | 22, 35 |

### Düzenleme

15’te matris boyutlarını örnek satır ve sütun sayısıyla göster. 56’da koşullu olasılıkta paydayı okuyucuya seçtir. 90’daki 30/30 örneğinde aralık yöntemini ve güven düzeyini görünür tut. Türevi önkoşul yapmadan 154’te eğimi, küçük adımı ve hatanın yeniden ölçülmesini sırala. 188’de aynı sembolün farklı bağlamlardaki anlamlarını ayrı satırlara al.

### Görsel ve kontrol

Kâğıt üzerinde iki vektörü uzatıp yönü sabit tutan çizim ile ağırlıklı ortalamada iki uç arasındaki noktanın hareketini ayrı çiz. Aynı görselde iki farklı geometriyi karıştırma. Dönüş bağlantılarını bölümün tam ilgili alt başlığına ver.

Okur 2 ve 8 değerlerine eşit ağırlık verdiğinde 5 sonucunu bulabilmeli. Ağırlıklar negatif değilse ve toplamları birse ortalamanın neden uçların dışında kalamayacağını anlatabilmeli.

## Kaynakta düzenlenecek yerler

- [L15](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/appendices/b-matematik.qmd#L15) Doğrusal cebir
- [L56](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/appendices/b-matematik.qmd#L56) Olasılık
- [L90](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/appendices/b-matematik.qmd#L90) Ölçümler üzerinde çıkarım
- [L154](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/appendices/b-matematik.qmd#L154) Eniyileme
- [L188](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/appendices/b-matematik.qmd#L188) Gösterim

Mevcut `#sec-matematik` ve kullanılan alt bağlantıları koru. Kaynak depoda `make check` ve `quarto render tr` ile denetle. Test etmediğin ortamları açıkça belirt.
