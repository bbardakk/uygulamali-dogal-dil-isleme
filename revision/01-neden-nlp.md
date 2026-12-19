# 01 · NLP: Neden ve Neden Şimdi

**Türkçe revizyon talimatı · P0**  
[Yayımlanmış sayfa](https://bbardakk.github.io/uygulamali-dogal-dil-isleme/tr/chapters/01-neden-nlp.html) · [Quarto kaynağı](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/01-neden-nlp.qmd#L1) · İncelenen dosya sürümü `ebd5b091b5`

Yalnız `tr/chapters/01-neden-nlp.qmd` üzerinde Türkçe revizyon yap. Önce güncel kaynağı aç. Satırlar kaydıysa başlık ve çapa üzerinden eşleştir. İngilizce metni değiştirme. Kaynağa erişemiyorsan bu notlardan ölçüm veya özgün pasaj uydurma. Düzenlenmiş Quarto metnini ve kısa değişiklik dökümünü teslim et.

## 1. Okur neyi yapabilmeli?

Görevi girdisi, beklenen çıktısı ve hata bedeliyle tarif eder. Ana okur bilgisayar mühendisliği öğrencisi veya uygulayıcı. Konuya başka bir alandan gelen okur da ilk örneği istatistik dersi almadan izleyebilmeli.

**Mevcut metne ilişkin karar** · Açılıştaki float ve parti numarası, okuru önce veri tabanı tasarımına götürüyor. Önce tek mesajdan üç çıktı üret. Konu, sipariş numarası ve yanıt taslağını yan yana koy. Numarayı metinde bulamadığın için boş bırak. Pompa ve salmastra geçen görevleri aynı mesaj ailesine taşı. Disiplin aracında bilgisayar mühendisliğine arama ve destek örneği ekle.

**Örnek değişikliğinin izleri** · [L21](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/01-neden-nlp.qmd#L21), [L24](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/01-neden-nlp.qmd#L24), [L44](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/01-neden-nlp.qmd#L44), [L71](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/01-neden-nlp.qmd#L71), [L402](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/01-neden-nlp.qmd#L402), [L404](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/01-neden-nlp.qmd#L404), [L608](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/01-neden-nlp.qmd#L608), [L609](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/01-neden-nlp.qmd#L609), [L722](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/01-neden-nlp.qmd#L722). Bunlar başlangıç noktaları. İlgili OJS, tablo, resim alt yazısı, kod ve çözümde eski örneğin kalan parçalarını ayrıca ara.

**Etkileşimdeki hedef kitle** · 107. satırda bilgisayar mühendisi olmak istemeyen okura dönük ifadeyi değiştir. 588–600’de alan seçicisi kimya ve proses mühendisliğiyle açılıyor. “Günlük yaşam ve yazılım” seçeneğini varsayılan yap. Hem seçim listesini hem örnek verisini güncelle. Destek mesajını 12, sipariş bilgisini 13, yardım sayfasında aramayı 19 ile ilişkilendir. 816–847’de başlangıç, uygulama ve ders rotalarını ayır.

### Önerilen açılış

> “Siparişim teslim edilmiş görünüyor ama paket bende yok.” Ekranda teslim bilgisi var. Aynı ekranda müşterinin ne istediğini gösteren bir sütun yok. Bu mesajı kime iletirdiniz? Peki müşteriye ne söylemek için hangi bilgi hâlâ eksik?

**Başlık düzeltmesi** · [L17](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/01-neden-nlp.qmd#L17) “Dil bir arayüz hâline geldi” → **Bir müşteri mesajından neler öğrenebiliriz?**

## 2. Ana metni bu sırayla kur

Satırlar mevcut kaynak dosyasını gösterir. Tabloyu yukarıdan aşağıya izle. Önce örneğe karar verdir, sonra kavramı adlandır. Her adımda yalnız bir yeni karar ekle.

| Sıra | Satırlar | Mevcut alt başlık | Yapılacak düzenleme |
|---:|---|---|---|
| 1 | [17–122](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/01-neden-nlp.qmd#L17-L122) | Dil bir arayüz hâline geldi | Mesajı okura etiketlet |
| 2 | [734–815](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/01-neden-nlp.qmd#L734-L815) | Aynı problemi çözmenin üç yolu | Önce anahtar kelime kuralını kır, sonra etiketli model ve talimat seçeneklerini aç |
| 3 | [311–569](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/01-neden-nlp.qmd#L311-L569) | Gerçekten önemli olan üç kırılma | Her kırılmayı aynı işin gerektirdiği veriyle eşleştir |
| 4 | [655–733](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/01-neden-nlp.qmd#L655-L733) | Değişmeyenler | Eksik kanıtla verilmemesi gereken yanıtı göster |
| 5 | [570–654](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/01-neden-nlp.qmd#L570-L654) | Sizin alanınız zaten bir NLP problemi | Okurun kendi görevine aktar |
| 6 | [831–858](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/01-neden-nlp.qmd#L831-L858) | Bu kitap nasıl okunur | Üç okuma rotasını burada bitir |

### Ayrıntıları yerleştir

| Satırlar | Mevcut alt başlık | Koru, kısalt veya taşı |
|---|---|---|
| [123–310](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/01-neden-nlp.qmd#L123-L310) | Yetmiş yıl tek bir grafikte | Zaman çizelgesinde ilk bakışta üç durak göster, tarihlerin tamamını açılır bırak |
| [816–830](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/01-neden-nlp.qmd#L816-L830) | Önceden bilmeniz gerekenler | Regresyon önkoşulunu kaldır, ek B’ye ihtiyaca göre yönlendir |

## 3. Görseli bir soruyu yanıtlayacak biçimde tasarla

İlk figürde solda sipariş tablosu ve mesaj, sağda “teslim kaydı / itiraz / bilinmeyen konum” yer alsın. Her değer kaynağına çizgiyle bağlansın. Boş alanı kesikli çerçeveyle göster. Okur hangi iddianın kanıtsız olduğunu seçsin.

**Mevcut şekillerle ilişki** · [L43](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/01-neden-nlp.qmd#L43) Özen nereye gitti, bilgi nerede kaldı · [L322](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/01-neden-nlp.qmd#L322) Üç kırılma ve her birinin sizden istediği şey. Aynı soruyu yanıtlayan şekli yerinde iyileştir. Yeni şekil gerekiyorsa mevcut figür numaralarını ve bağlantılarını koru.

**Etkileşim denetimi** · [`eraChoice`](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/01-neden-nlp.qmd#L154), [`fieldChoice`](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/01-neden-nlp.qmd#L587). Her girişte varsayılanı ve bir uç durumu dene. Metinde ilk tıklamadan önce bir tahmin, sonrasında gözlenen farkın açıklaması bulunsun.

Ölçü ve etiketler okunur kalsın. Şemayı SVG, veri grafiğini hesaplanan değerlerle üret. Rengi tek ayırt edici işaret yapma. Dar ekranda ve koyu temada sınayıp görselin sonucunu Türkçe alternatif metinle aktar.

## 4. Kısa uygulama · Bir kuralın sınırını görün

Bu örneği ana metnin akışına göre bir “Kendin dene” kutusunda veya çözümde kullan. Ana fikri anlamak için Python çalıştırmak gerekmesin.

**Eşlik eden uygulama** · [Türkçe Jupyter defteri](https://github.com/bbardakk/uygulamali-dogal-dil-isleme-notebooks/blob/main/tr/chapters/01-neden-nlp/01-neden-nlp.ipynb) · 36 hücre. Kitapta bağlantısını göster. Deneyi değiştirirsen defterdeki giriş ve beklenen sonuçları da karşılaştır.

Aşağıdaki bağımsız Python örneği temsili verilerle çalıştırıldı. Kitaptaki deneylerin yerine geçmez. Okurdan çıktıyı görmeden önce tahmin iste.

```python
mesajlar = ["teslim edildi", "teslim edilmedi", "geldi ama kırık"]
print([("teslim" in m) for m in mesajlar])
```

Beklenen çıktı

```text
[True, True, False]
```

İlk iki kaydın aynı sonucu vermesi neyi gösterir? Kural yalnızca sözcüğü yakalıyor. Üçüncü mesajı hasar ekibine aktarmak ayrı bir görev.

## 5. Mülakat ve saha kararı

Mevcut [mülakat kısmını](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/01-neden-nlp.qmd#L991) koru. 991. satırdaki genelleme yerine bunların hazırlık soruları olduğunu yaz. Son soruda adaydan seçtiği karşılaştırma yöntemini gerekçelendirmesini iste. [L1006](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/01-neden-nlp.qmd#L1006) ve [L1046](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/01-neden-nlp.qmd#L1046) bu iki düzenlemenin başlangıç noktalarıdır. Benzer soru varsa yeni sürümüyle birleştir. Şirket atfı ekleme. Aşağıdaki iki soru bu revizyon için özgün olarak hazırlandı. Cevapları kitapta açılır kutuda ver.

**1. Günde 20 itiraz için hemen bir model eğitir misin?**

İyi yanıtta aranacaklar → Önce elle yönlendirme süresini ve sık hataları ölçerim. Bir kuralla karşılaştırır, kaçırılan itirazı ayrıca sayarım.

**2. Teslim kaydı varken neden “sorun çözüldü” diyemeyiz?**

İyi yanıtta aranacaklar → Kayıt ve beyan çatışıyor. İkisini ayırır, doğrulama isteği açarım. Bir yanıtın akıcılığı doğrulama sağlamaz.

### Bölüm sonu uygulaması

[Sezgi kontrollerinde](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/01-neden-nlp.qmd#L890) okura önce kararını yazdır. [Alıştırmalarda](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/01-neden-nlp.qmd#L1056) aşağıdaki görevi ekle veya aynı hedefli bir alıştırmayla birleştir.

**Görev** · “Paketim sonunda geldi ama ürün yanlış” mesajına üç ayrı yaklaşım öner.

**Başarı ölçütü** · Konuyu bulmak, siparişi doğrulamak ve yanıt yazmak ayrılır. Kimlik yokken sipariş sonucu uydurulmaz.

**Bağlantı** · 2’de mesajın hangi parçalarının korunacağını sor.

## 6. Okuru doğru kaynağa götür

[Daha derine](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/01-neden-nlp.qmd#L859) kısmının başında bu kısa rotayı ver. Her bağlantıyı ilgili kavramın ilk uygulamasından da erişilebilir kıl. Uzun kaynak listesini ikinci katmanda koru.

- [Video · Intro to Large Language Models](https://www.youtube.com/watch?v=zjkBMFhNj_g) · Karpathy videosundan sonra ön eğitim ile asistan davranışını ayrı cümlelerle açıkla.
- [Speech and Language Processing](https://web.stanford.edu/~jurafsky/slp3/) · Jurafsky ve Martin’in girişinden aynı mesaj için iki farklı NLP görevi seç.

Metin içindeki dayanaklardan `@bengio2003neural`, `@marcus1993penn`, `@brown1993mathematics` için kanıtladıkları iddiayı koru. Yeni atıf gerekiyorsa önce ortak `en/references.bib` içinde mevcut anahtarı ara. İngilizce sürüme dokunmadan gerekli eklemeleri teslim notunda öner.

## 7. Teslim kontrolü

- [ ] İlk okumada gerekli kavramları birer Türkçe cümleyle tanımladın. Formül varsa birimi, bir sayısal adımı ve koşulu yazdın. İleri ayrıntıyı açmadan görev çözülebiliyor.
- [ ] `#sec-neden-nlp` ve kullanılan alt çapalar korunuyor. “Bölüm durumu” kutusundaki ölçüm kapsamı ve sürüm bilgisi yöntem notuna, dil bağlantısı sayfa sonuna taşındı.
- [ ] Yeni örnek, gerçek deney ve varsayım ayrı etiketlendi. Değişen girdiyle üretilen bütün sayılar yeniden hesaplandı veya açıkça bekleyen iş olarak ayrıldı.
- [ ] Kaynak depoda `make check` ve `quarto render tr` sonuçlarını, mobil görünümü ve değişen etkileşimleri raporla. Yapmadığın kontrolü geçti diye işaretleme. Ortak sözlük ve İngilizce eşleme ihtiyaçlarını ayrı listele.
