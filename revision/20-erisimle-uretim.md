# 20 · Erişimle Zenginleştirilmiş Üretim (RAG)

**Türkçe revizyon talimatı · P1**  
[Yayımlanmış sayfa](https://bbardakk.github.io/uygulamali-dogal-dil-isleme/tr/chapters/20-erisimle-uretim.html) · [Quarto kaynağı](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/20-erisimle-uretim.qmd#L1) · İncelenen dosya sürümü `efbbe832bd`

Yalnız `tr/chapters/20-erisimle-uretim.qmd` üzerinde Türkçe revizyon yap. Önce güncel kaynağı aç. Satırlar kaydıysa başlık ve çapa üzerinden eşleştir. İngilizce metni değiştirme. Kaynağa erişemiyorsan bu notlardan ölçüm veya özgün pasaj uydurma. Düzenlenmiş Quarto metnini ve kısa değişiklik dökümünü teslim et.

## 1. Okur neyi yapabilmeli?

Bir RAG yanıtında ilk kaybolan kanıtı saptar. Ana okur bilgisayar mühendisliği öğrencisi veya uygulayıcı. Konuya başka bir alandan gelen okur da ilk örneği istatistik dersi almadan izleyebilmeli.

**Mevcut metne ilişkin karar** · 14’teki istisnayı geri getir. Yedi aşamalı hattı aynı soru üzerinden okut. XL-Sum test belgeleri, yapay iğne deneyi ve yeni kütüphane örneğini ayrı etiketle. On bir parçalama stratejisinin tek kazananı olduğu izlenimini önle.

### Önerilen açılış

> “Pazar günü çocuk bölümü açık mı?” Arama kütüphanenin hafta sonu açık olduğunu buluyor. Çocuk bölümü için istisna bir sonraki paragrafta kalmış. Güvenilir bir yanıt için nerede hata ararsınız?

**Başlık düzeltmesi** · [L919](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/20-erisimle-uretim.qmd#L919) “Kusur biçimleri ve onları atfetmek” → **Yanlış cevabın nedeni arama mı, üretim mi?**

## 2. Ana metni bu sırayla kur

Satırlar mevcut kaynak dosyasını gösterir. Tabloyu yukarıdan aşağıya izle. Önce örneğe karar verdir, sonra kavramı adlandır. Her adımda yalnız bir yeni karar ekle.

| Sıra | Satırlar | Mevcut alt başlık | Yapılacak düzenleme |
|---:|---|---|---|
| 1 | [279–512](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/20-erisimle-uretim.qmd#L279-L512) | Kanonik hat | Sorudan kaynaklı yanıta ilerle |
| 2 | [513–918](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/20-erisimle-uretim.qmd#L513-L918) | Parçalama bir modelleme kararıdır | Genel kuralı istisnadan ayırıp hatayı üret |
| 3 | [919–1055](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/20-erisimle-uretim.qmd#L919-L1055) | Kusur biçimleri ve onları atfetmek | Kanıtı elle vererek hatalı aşamayı ayır |
| 4 | [32–278](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/20-erisimle-uretim.qmd#L32-L278) | Neden her şeyi prompt'a yapıştırmıyoruz? | Uzun bağlam seçeneğini şimdi tartış |

### Ayrıntıları yerleştir

| Satırlar | Mevcut alt başlık | Koru, kısalt veya taşı |
|---|---|---|
| [32–278](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/20-erisimle-uretim.qmd#L32-L278) | Neden her şeyi prompt'a yapıştırmıyoruz? | Konum ve uzunluk deneyini ayrı kutula |
| [1251–1276](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/20-erisimle-uretim.qmd#L1251-L1276) | 2026 alet çantası | Araç adına göre anlatımı azalt |
| [1277–1341](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/20-erisimle-uretim.qmd#L1277-L1341) | Lab: hangi aşamanın bozulduğunu söyleyen bir RAG sistemi | Getirme, destek ve yanıtsız bırakma ölçütlerini ayrı iste |

## 3. Görseli bir soruyu yanıtlayacak biçimde tasarla

Yedi aşama şeklinin altına üç satır ekle. Kanıt ilk k sonuçta yok, kanıt var ama bağlamda yok, kanıt bağlamda ama cevap yanlış. İlk bozulan aşamayı çerçevele. Her satırda yalnız bir değişkeni düzelt.

**Mevcut şekillerle ilişki** · [L288](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/20-erisimle-uretim.qmd#L288) Yedi aşama ve hangilerinin kendi başına bozulabildiği · [L656](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/20-erisimle-uretim.qmd#L656) Aynı on bir parçalama, iki kez sıralanmış — her soru türü için bir kez. Aynı soruyu yanıtlayan şekli yerinde iyileştir. Yeni şekil gerekiyorsa mevcut figür numaralarını ve bağlantılarını koru.

Ölçü ve etiketler okunur kalsın. Şemayı SVG, veri grafiğini hesaplanan değerlerle üret. Rengi tek ayırt edici işaret yapma. Dar ekranda ve koyu temada sınayıp görselin sonucunu Türkçe alternatif metinle aktar.

## 4. Kısa uygulama · Hatanın yerini bulun

Mevcut Python blokları → [937–949](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/20-erisimle-uretim.qmd#L937-L949). Girdi hazırlığını bir kez göster. Aynı işlemi tekrarlayan blokları ana metinden uygulamaya taşı.

Aşağıdaki bağımsız Python örneği temsili verilerle çalıştırıldı. Kitaptaki deneylerin yerine geçmez. Okurdan çıktıyı görmeden önce tahmin iste.

```python
for aday, baglam, dogru in [(0, 0, 0), (1, 0, 0), (1, 1, 0), (1, 1, 1)]:
    print(
        "erişim"
        if not aday
        else "seçim"
        if not baglam
        else "yanıt"
        if not dogru
        else "geçti"
    )
```

Beklenen çıktı

```text
erişim
seçim
yanıt
geçti
```

Tek gerekli kanıt varsayılıyor. Birden çok belge gereken sorularda her kanıtın kapsanmasını 29’daki gibi ayrı izle.

## 5. Mülakat ve saha kararı

Mevcut [mülakat kısmını](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/20-erisimle-uretim.qmd#L1153) koru. İlk soruyu gündelik örnekle cevaplat. Son soruda adayın kararını değiştirecek bir karşı örnek iste. [L1164](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/20-erisimle-uretim.qmd#L1164) ve [L1236](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/20-erisimle-uretim.qmd#L1236) bu iki düzenlemenin başlangıç noktalarıdır. Benzer soru varsa yeni sürümüyle birleştir. Şirket atfı ekleme. Aşağıdaki iki soru bu revizyon için özgün olarak hazırlandı. Cevapları kitapta açılır kutuda ver.

**1. Cevapta bağlantı var, güvenebilir miyiz?**

İyi yanıtta aranacaklar → Her iddiayı atıf yapılan pasajla karşılaştırır, eksik desteği ayrıca sayarım.

**2. Parça boyunu neden büyütmeyelim?**

İyi yanıtta aranacaklar → Bağlam korunabilir ama ilgisiz metin artar. Soru tipine göre kanıt kapsamı ve maliyeti birlikte ölçerim.

### Bölüm sonu uygulaması

[Sezgi kontrollerinde](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/20-erisimle-uretim.qmd#L1056) okura önce kararını yazdır. [Alıştırmalarda](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/20-erisimle-uretim.qmd#L1342) aşağıdaki görevi ekle veya aynı hedefli bir alıştırmayla birleştir.

**Görev** · Doğru pasajı elle ekleyince yanıt düzeliyor. Bir sonraki deneyin ne?

**Başarı ölçütü** · İlk aday listesi ile son bağlam karşılaştırılır. Erişim ve seçim ayrı kontrol edilir. Tek tekrar kesin neden kanıtlamaz.

**Bağlantı** · 29’a cevabın iki belge gerektirdiği bir vaka bırak.

## 6. Okuru doğru kaynağa götür

[Daha derine](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/20-erisimle-uretim.qmd#L1373) kısmının başında bu kısa rotayı ver. Her bağlantıyı ilgili kavramın ilk uygulamasından da erişilebilir kıl. Uzun kaynak listesini ikinci katmanda koru.

- [Makale · Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks](https://arxiv.org/abs/2005.11401) · RAG makalesinde erişim ve üretimin rolünü ayır. *Önerilen bağlantı.*
- [GitHub · vibrantlabsai/ragas](https://github.com/vibrantlabsai/ragas) · Ragas deposunda bağlam ve yanıt ölçümlerini karşılaştır. *Önerilen bağlantı.*

Metin içindeki dayanaklardan `@lewis2020rag`, `@liu2024lost`, `@modarressi2025nolima` için kanıtladıkları iddiayı koru. Yeni atıf gerekiyorsa önce ortak `en/references.bib` içinde mevcut anahtarı ara. İngilizce sürüme dokunmadan gerekli eklemeleri teslim notunda öner.

## 7. Teslim kontrolü

- [ ] İlk okumada gerekli kavramları birer Türkçe cümleyle tanımladın. Formül varsa birimi, bir sayısal adımı ve koşulu yazdın. İleri ayrıntıyı açmadan görev çözülebiliyor.
- [ ] `#sec-rag` ve kullanılan alt çapalar korunuyor. “Bölüm durumu” kutusundaki ölçüm kapsamı ve sürüm bilgisi yöntem notuna, dil bağlantısı sayfa sonuna taşındı.
- [ ] Yeni örnek, gerçek deney ve varsayım ayrı etiketlendi. Değişen girdiyle üretilen bütün sayılar yeniden hesaplandı veya açıkça bekleyen iş olarak ayrıldı.
- [ ] Kaynak depoda `make check` ve `quarto render tr` sonuçlarını, mobil görünümü ve değişen etkileşimleri raporla. Yapmadığın kontrolü geçti diye işaretleme. Ortak sözlük ve İngilizce eşleme ihtiyaçlarını ayrı listele.
