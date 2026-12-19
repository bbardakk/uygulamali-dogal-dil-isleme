# 13 · Dizi Etiketleme ve Bilgi Çıkarma

**Türkçe revizyon talimatı · P1**  
[Yayımlanmış sayfa](https://bbardakk.github.io/uygulamali-dogal-dil-isleme/tr/chapters/13-dizi-etiketleme.html) · [Quarto kaynağı](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/13-dizi-etiketleme.qmd#L1) · İncelenen dosya sürümü `2dff9a70e9`

Yalnız `tr/chapters/13-dizi-etiketleme.qmd` üzerinde Türkçe revizyon yap. Önce güncel kaynağı aç. Satırlar kaydıysa başlık ve çapa üzerinden eşleştir. İngilizce metni değiştirme. Kaynağa erişemiyorsan bu notlardan ölçüm veya özgün pasaj uydurma. Düzenlenmiş Quarto metnini ve kısa değişiklik dökümünü teslim et.

## 1. Okur neyi yapabilmeli?

Karakter aralığı, kelime ve token indekslerinin farkını açıklar. Ana okur bilgisayar mühendisliği öğrencisi veya uygulayıcı. Konuya başka bir alandan gelen okur da ilk örneği istatistik dersi almadan izleyebilmeli.

**Mevcut metne ilişkin karar** · WikiANN’deki hazır bölmenin sızıntı denetimini koru. İlk örneği temsili olarak etiketle ve kesme işaretiyle ekin hangi aralığa girdiğini yaz. Varlığı bulmak, kimliğini belirlemek ve aralarındaki ilişkiyi çıkarmak için üç ayrı çıktı göster.

### Önerilen açılış

> “Deniz, Ankara Üniversitesi’ne başvurdu.” Bir kişi ve bir kurum buldunuz. Peki “Ankara” sözcüğünü ayrıca şehir diye işaretlemek gerekir mi? Yanıtı veri kılavuzunuz belirler.

**Başlık düzeltmesi** · [L648](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/13-dizi-etiketleme.qmd#L648) “Alt kelime hizalama tuzağı” → **Bir sözcük parçalandığında etiketi nereye gider?**

## 2. Ana metni bu sırayla kur

Satırlar mevcut kaynak dosyasını gösterir. Tabloyu yukarıdan aşağıya izle. Önce örneğe karar verdir, sonra kavramı adlandır. Her adımda yalnız bir yeni karar ekle.

| Sıra | Satırlar | Mevcut alt başlık | Yapılacak düzenleme |
|---:|---|---|---|
| 1 | [51–168](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/13-dizi-etiketleme.qmd#L51-L168) | Tek mimari, üç görev | Bir cümlede üç görev |
| 2 | [349–647](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/13-dizi-etiketleme.qmd#L349-L647) | Etiketleme şemaları: etiketlerden span'lere kod çözme | Elle BIO etiketle |
| 3 | [648–885](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/13-dizi-etiketleme.qmd#L648-L885) | Alt kelime hizalama tuzağı | Alt kelimeye böl ve geri topla |
| 4 | [1249–1397](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/13-dizi-etiketleme.qmd#L1249-L1397) | NER'de token doğruluğu tek başına yeterli değildir | Sınır kaymasını puanla |
| 5 | [169–348](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/13-dizi-etiketleme.qmd#L169-L348) | Derlemde gerçekte ne var | WikiANN verisini denetle |
| 6 | [886–1055](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/13-dizi-etiketleme.qmd#L886-L1055) | Transformer'lardan önce baseline'lar | Basit karşılaştırma |
| 7 | [1398–1751](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/13-dizi-etiketleme.qmd#L1398-L1751) | LLM ile şema güdümlü bilgi çıkarma | Aynı bilgiyi şemaya dök |

### Ayrıntıları yerleştir

| Satırlar | Mevcut alt başlık | Koru, kısalt veya taşı |
|---|---|---|
| [1056–1248](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/13-dizi-etiketleme.qmd#L1056-L1248) | Bir encoder'ı fine-tune etmek | Eğitim ayarlarını laboratuvara taşı |
| [1752–1796](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/13-dizi-etiketleme.qmd#L1752-L1796) | BIO'nun çalışmayı bıraktığı yer | İç içe örneği girişe bağla |
| [1797–1844](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/13-dizi-etiketleme.qmd#L1797-L1844) | İlişkiler ve olaylar | Tek ilişki bırak |
| [1845–1936](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/13-dizi-etiketleme.qmd#L1845-L1936) | Bağlama ve normalleştirme | Aynı adlı iki kişiyi ayır |
| [2168–2214](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/13-dizi-etiketleme.qmd#L2168-L2214) | 2026 alet çantası | Paket listesini daralt |
| [2215–2303](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/13-dizi-etiketleme.qmd#L2215-L2303) | Lab: elinizdeki gerçek bütçeyle bilgi çıkarma | Bütçeyi doğru varlık başına ver |

## 3. Görseli bir soruyu yanıtlayacak biçimde tasarla

BIO görselinin satırlarını karakter, kelime, alt kelime ve etiket olarak hizala. Kurumun ikinci kelimesini dışarıda bırakınca tam eşleşmenin kaybolduğunu göster. Özel token’ların kayıp maskesini taralı yap.

**Mevcut şekillerle ilişki** · [L368](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/13-dizi-etiketleme.qmd#L368) BIO, span'leri token başına etiketlere çevirir — ve bir gramer yaratır · [L744](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/13-dizi-etiketleme.qmd#L744) Kelime başına bir etiket, kelime başına çok alt kelime — ve eğitimi durdurmayan bir kelimelik kayma. Aynı soruyu yanıtlayan şekli yerinde iyileştir. Yeni şekil gerekiyorsa mevcut figür numaralarını ve bağlantılarını koru.

**Etkileşim denetimi** · [`budgetMetric`](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/13-dizi-etiketleme.qmd#L1199). Her girişte varsayılanı ve bir uç durumu dene. Metinde ilk tıklamadan önce bir tahmin, sonrasında gözlenen farkın açıklaması bulunsun.

Ölçü ve etiketler okunur kalsın. Şemayı SVG, veri grafiğini hesaplanan değerlerle üret. Rengi tek ayırt edici işaret yapma. Dar ekranda ve koyu temada sınayıp görselin sonucunu Türkçe alternatif metinle aktar.

## 4. Kısa uygulama · Sınırı denetleyin

Mevcut Python blokları → [104–108](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/13-dizi-etiketleme.qmd#L104-L108), [588–616](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/13-dizi-etiketleme.qmd#L588-L616), [837–853](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/13-dizi-etiketleme.qmd#L837-L853), [982–1005](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/13-dizi-etiketleme.qmd#L982-L1005), [1411–1429](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/13-dizi-etiketleme.qmd#L1411-L1429), [1502–1511](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/13-dizi-etiketleme.qmd#L1502-L1511). Girdi hazırlığını bir kez göster. Aynı işlemi tekrarlayan blokları ana metinden uygulamaya taşı.

Aşağıdaki bağımsız Python örneği temsili verilerle çalıştırıldı. Kitaptaki deneylerin yerine geçmez. Okurdan çıktıyı görmeden önce tahmin iste.

```python
s = "Deniz, Ankara Üniversitesi’ne başvurdu."
a = s.index("Ankara")
b = s.index("’")
print(a, b, s[a:b], s[a:b] == "Ankara")
```

Beklenen çıktı

```text
7 26 Ankara Üniversitesi False
```

Python karakter indisleri ve sağdan açık aralık kullanılıyor. Ek hariç tutuldu. Byte indislerine geçilirse aynı sayıları kullanma.

## 5. Mülakat ve saha kararı

Mevcut [mülakat kısmını](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/13-dizi-etiketleme.qmd#L2070) koru. İlk soruyu gündelik örnekle cevaplat. Son soruda adayın kararını değiştirecek bir karşı örnek iste. [L2089](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/13-dizi-etiketleme.qmd#L2089) ve [L2158](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/13-dizi-etiketleme.qmd#L2158) bu iki düzenlemenin başlangıç noktalarıdır. Benzer soru varsa yeni sürümüyle birleştir. Şirket atfı ekleme. Aşağıdaki iki soru bu revizyon için özgün olarak hazırlandı. Cevapları kitapta açılır kutuda ver.

**1. Token doğruluğu %99 olsa bile kurumlar neden kaybolur?**

İyi yanıtta aranacaklar → O etiketi baskın olabilir. Tür ve iki sınır aynıysa eşleşen varlık F1’ini hesaplarım.

**2. I-ORG ile başlayan çıktı geldi. Ne yaparsın?**

İyi yanıtta aranacaklar → Geçersiz geçişi sayar, düzeltme kuralını açıklar ve değerlendirme kipini sabitlerim.

### Bölüm sonu uygulaması

[Sezgi kontrollerinde](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/13-dizi-etiketleme.qmd#L1937) okura önce kararını yazdır. [Alıştırmalarda](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/13-dizi-etiketleme.qmd#L2304) aşağıdaki görevi ekle veya aynı hedefli bir alıştırmayla birleştir.

**Görev** · “Ankara Üniversitesi” yerine yalnız “Ankara” doğru türle bulunursa tam eşleşme sayılır mı?

**Başarı ölçütü** · Hayır. Bir yanlış pozitif ve bir kaçırma oluşur. Kısmi isabet ayrı ölçülebilir.

**Bağlantı** · 14’te özette korunan varlıkları denetle.

## 6. Okuru doğru kaynağa götür

[Daha derine](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/13-dizi-etiketleme.qmd#L2352) kısmının başında bu kısa rotayı ver. Her bağlantıyı ilgili kavramın ilk uygulamasından da erişilebilir kıl. Uzun kaynak listesini ikinci katmanda koru.

- [Hugging Face · Token classification](https://huggingface.co/learn/llm-course/chapter7/2) · Hugging Face dersinde word_ids ile hizalamayı incele.
- [GitHub · chakki-works/seqeval](https://github.com/chakki-works/seqeval) · seqeval deposundaki katı değerlendirme ile varsayılan modu karşılaştır.

Metin içindeki dayanaklardan `@pan2017cross`, `@rahimi2019massively`, `@lignos2022meaningful` için kanıtladıkları iddiayı koru. Yeni atıf gerekiyorsa önce ortak `en/references.bib` içinde mevcut anahtarı ara. İngilizce sürüme dokunmadan gerekli eklemeleri teslim notunda öner.

## 7. Teslim kontrolü

- [ ] İlk okumada gerekli kavramları birer Türkçe cümleyle tanımladın. Formül varsa birimi, bir sayısal adımı ve koşulu yazdın. İleri ayrıntıyı açmadan görev çözülebiliyor.
- [ ] `#sec-dizi-etiketleme` ve kullanılan alt çapalar korunuyor. “Bölüm durumu” kutusundaki ölçüm kapsamı ve sürüm bilgisi yöntem notuna, dil bağlantısı sayfa sonuna taşındı.
- [ ] Yeni örnek, gerçek deney ve varsayım ayrı etiketlendi. Değişen girdiyle üretilen bütün sayılar yeniden hesaplandı veya açıkça bekleyen iş olarak ayrıldı.
- [ ] Kaynak depoda `make check` ve `quarto render tr` sonuçlarını, mobil görünümü ve değişen etkileşimleri raporla. Yapmadığın kontrolü geçti diye işaretleme. Ortak sözlük ve İngilizce eşleme ihtiyaçlarını ayrı listele.
