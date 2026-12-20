# Editoryal Kararlar — Türkçe Baskı Revizyonu

Bu dosya, Türkçe baskının tamamında geçerli ortak kararları tutar. Her bölüm
revizyonundan önce okunur. Bir karar değişirse burada güncellenir ve
etkilenen bölümler `REVISION_PROGRESS.md` içinde işaretlenir.

Başlangıç: 20 Aralık 2026 · Dal: `tr-revizyon` · Temel sürüm: `546e000`

---

## 1. Hedef kitle ve kitabın sözü

**Karar.** Kitabın birincil okuru artık "bilgisayar mühendisi olmayan
mühendisler ve istatistikçiler" değil. Yeni sıralama:

1. Bilgisayar mühendisliği öğrencileri
2. Yazılım mühendisleri
3. Veri bilimciler ve ML mühendisleri
4. Diğer mühendislik, istatistik ve matematik öğrencileri
5. Yapay zekâya ilgi duyan teknik veya yarı teknik okurlar, NLP ve
   üretken yapay zekâya kariyer geçişi yapmak isteyenler

**Ön koşul cümlesi (üç katman).**

- *Kavramları okumak için:* makine öğrenmesi, regresyon veya ileri matematik
  bilgisi gerekmez. Gerekli matematik yerinde ve Ek B'de tanıtılır.
- *Kısa kodları değiştirmek için:* temel Python yeterlidir.
- *Bölümlerdeki deneyleri yeniden çalıştırmak için:* Python ortamı (Ek A) ve
  bazı bölümlerde GPU veya yerel model gerekir; bölüm bunu yöntem notunda söyler.

**Dersin kökeni korunur.** Kitap ODTÜ'de bilgisayar mühendisliği dışından
gelen mühendislere ve istatistik öğrencilerine verilen Uygulamalı NLP dersinden
doğdu. Bu bilgi önsözde ayrı bir paragrafta ve Ek D/E'de dersin kendi hedef
kitlesi olarak kalır; kitabın hedef kitlesiyle karıştırılmaz.

**İstatistik benzetmeleri.** "Önce istatistik" artık bir ön koşul değil.
Mevcut güçlü benzetmeler (attention = ağırlıklı ortalama, fine-tuning =
yeniden kestirim) silinmez; birincil açıklama olmaktan çıkarılıp "İstatistik
geçmişiniz varsa" türünden kısa bir ek benzetme olarak verilir. Ana açıklama
sezgi + küçük sayısal örnek + görsel üzerinden kurulur.

**Alt başlık.** `Token'lardan Ajanlara — örneklerle doğal dil işleme`
(eski: "mühendisler ve istatistikçiler için uygulamalı bir kurs").

---

## 2. Ortak örnekler (koşan vaka)

Kitap boyunca kurgusal, **markasız** bir e-ticaret sitesi ve onun müşteri
hizmetleri kullanılır. Gerçek şirket, kişi, marka veya müşteri verisi
kullanılmaz. Kurgusal kişi adı gerekmiyorsa "müşteri", "temsilci" denir.

| Bölümler | Vaka | Sabit kalması gereken |
|---|---|---|
| 1–6 | Paket teslimi ve ürün yorumları. Kanonik mesaj: **“Siparişim teslim edilmiş görünüyor ama paket bende yok.”** Kanonik sipariş/paket kodu: **`TR-42`**. | Sipariş kaydı (sistemin bildiği) ile müşteri beyanı (müşterinin söylediği) farklı şeylerdir. Türkçe yorum derlemindeki gerçek sonuçlar küçük oyuncak örneğe aktarılmaz. |
| 7–10 | Kısa cümleden talimat izlemeye | Önce tek satır, sonra matris. Eğitim maliyeti ile kullanım anındaki (çıkarım) maliyet ayrı tutulur. |
| 11–18 | Ürün yorumları, haberler, dil karşılaştırması | Örneklem kimliği, dil yönü, sınıf dengesi ve değerlendirme ölçüsü her tabloda belli. |
| 19–22 | Arama, üniversite kütüphanesinin çalışma saatleri ve istisnalar (ör. “Kütüphane cumartesi kaçta kapanıyor?”, bayram istisnası) | Belge kimliği, desteklenen iddia, yanlış veya eksik bilgi ayrı gösterilir. |
| 23–30 | Kampüs/şube, etkinlik, boş toplantı odası ve onay (ör. “Cuma 14:00 için boş oda ayır”) | Okuma, karar ve yazma ayrı olaylardır. Takvim kaydı oluşmadan “ayrıldı” denmez. |
| 31–38 | Aynı kullanıcı işleminin (ör. iade/kargo talebinin) üretimde işletilmesi | Süre, kullanım (token), kullanıcı etkisi, izin ve nihai durum farklı birimlerdir; karıştırılmaz. |
| 39 | İlk mesajı yeniden açan e-ticaret vakası | Sipariş sorgusu ve iade talebi açmak ile para iadesi yetkisi ayrıdır. |

**Her bölümü aynı vakaya zorlama.** Vaka, bölümün öğretim hedefine hizmet
ettiği yerde kullanılır. Bölümün kendi gerçek deney verisi (ör. Türkçe ürün
yorumları derlemi, 20 Newsgroups, WMT) olduğu gibi kalır.

**Örnek alanı dönüşümü.** Sektör deneyimi gerektiren öğretici örnekler
(Şişecam, cam/fırın, fabrika, pompa, vana, salmastra, bakım kaydı, arıza
raporu, vardiya devri, kimya tesisi, ihale, tedarikçi teklifi vb.) gündelik
alanlara taşınır: e-ticaret, ürün yorumu, kargo, müşteri hizmetleri, film/dizi
ve müzik önerisi, arama, sosyal medya, haber, e-posta, okul/üniversite,
seyahat/rezervasyon, Türkçeye özgü dil sorunları.

**Değiştirilmeyecek eşleşmeler.** Kelime aynı olsa bile anlamı farklı olan
yerler değiştirilmez: öğrenme oranındaki tavlama (annealing), sistem arızası
(SRE bağlamında hata/kesinti), hizmet sağlayıcıyla sözleşme (SLA) vb.

**Gerçek deney sonuçları.** Bir deney gerçekten eski girdiyle çalıştırıldıysa,
sonucu yalnızca kendi girdisiyle birlikte (gerekirse yöntem notunda) kalır.
Yeni kurgusal örneğe ölçülmüş sayı aktarılmaz. Yeni örnek için sayı
gerekiyorsa kod gerçekten çalıştırılır; çalıştırılamıyorsa sayı verilmez.

---

## 3. Terminoloji

**Tek doğruluk kaynağı:** `en/appendices/glossary.csv` (Türkçe sözlük sayfası
bundan üretilir). Bir terimin onaylı Türkçesi buradan alınır.

**Kullanım kuralı (önsözdeki kuralın devamı).** Alanda yerleşik İngilizce
terimler metinde İngilizce kalabilir; her bölümde ilk geçtiği yerde Türkçe
karşılığı bir kez parantezle verilir. Örnekler:

| Metinde | İlk kullanımda | Not |
|---|---|---|
| token, token'lar | token (metin parçası) | ◆ İngilizce kalır |
| tokenleştirme | tokenleştirme (tokenization) | Türkçe kullanılır |
| embedding | embedding (yoğun vektör temsili) | ◆ |
| attention | attention (dikkat mekanizması) | Metinde ikisi de olur; bir paragrafta karıştırma |
| Transformer | Transformer | Mimari adı, büyük harf |
| prompt | prompt (istem) | ◆ |
| fine-tuning | fine-tuning (ince ayar) | |
| baseline | baseline (karşılaştırma modeli / taban düzey) | Bağlama göre |
| RAG | erişimle zenginleştirilmiş üretim (RAG) | |
| agent | ajan | |
| tool | araç | |
| inference | çıkarım (inference) | |
| guardrail | korkuluk (guardrail) | |
| gateway | geçit (gateway) | |
| precision / recall | kesinlik / duyarlılık (precision / recall) | ◆ |
| hallucination | halüsinasyon (uydurma) | |
| pipeline | işlem hattı (pipeline) | "boru hattı" kullanılmaz (kitapta baskın kullanım "işlem hattı") |

**Kaçınılacaklar.** Aynı kavram için bölüm içinde iki farklı Türkçe karşılık;
gereksiz İngilizce fiil kullanımı ("deploy etmek" yerine "yayına almak/dağıtmak",
"implement etmek" yerine "gerçekleştirmek/yazmak"); "raunt", "alet çantası",
"trajectory'yi yargılamak", "wall-clock süresi" gibi çeviri kokan kalıplar
(rehberdeki tablo).

**Sözlük değişiklikleri.** `glossary.csv` iki baskıyı birden besler. Bu turda
alt ajanlar sözlüğe yeni terim eklemez; ihtiyaç bölüm raporuna yazılır ve
`ENGLISH_SYNC_NOTES.md` içinde toplanır.

---

## 4. Anlatım üslubu

- Ses: üniversite öğrencileriyle konuşan deneyimli bir akademisyen. Doğrudan,
  kanıta dayalı, sınırları açıkça söyleyen. Çocuk kitabı seviyesine inmeden.
- İlk paragraf somut bir soru veya durumla açılır; ardından makul ama yanlış
  ilk tahmin; sonra çözümün sezgisi. Teknik ad, okur ihtiyacı gördüğünde konur.
- Cümleler kısa tutulur; 35 kelimeyi aşan cümleler bölünür.
- **Kaldırılacak yapay kalıplar:** art arda "X değil, Y" karşıtlıkları;
  paragraf başına birden fazla uzun tire (—) ile eklenen yan cümle; "Şunu
  baştan not edin", "işte tam da bu", "asıl mesele de bu", "kitap değil
  broşürdür" gibi gösterişli kapanışlar; "muazzam", "devrim niteliğinde",
  "inanılmaz" gibi abartılar; satış sunumu tonu; her bölümü aynı cümle
  kalıbıyla açıp kapatmak.
- Retorik soru ölçülü kullanılır: bölüm açılışında ve geçişlerde evet, her
  paragrafta hayır.
- Türkçe yazım: TDK. Ondalık ayırıcı virgül (0,95), binlik ayırıcı nokta
  (40.000), yüzde işareti önde (%94). LaTeX içinde `0{,}95`. Kod çıktıları
  kodun bastığı gibi kalır.
- `@sec-` göndermelerinde Türkçe ek, basılan numaraya göre seçilir
  (`make check-suffixes`).

---

## 5. Bölüm yapısı

Her bölüm aynı şablona zorlanmaz; şu bileşenler konuya uygun biçimde bulunur:

1. Bölüm başlığı ve `{#sec-...}` çapası (değişmez).
2. **Açılış:** somut bir soru/durum (revizyon dosyasındaki "Önerilen açılış"
   başlangıç noktasıdır).
3. **Öğrenme hedefleri:** 4–6 madde, gözlenebilir fiillerle.
4. **Kısa okuma yolu** (ağır bölümler: 3, 7, 8, 11, 12 ve gerekirse diğerleri):
   ilk okumada zorunlu kısımlar ve atlanabilecek derinlik kutuları.
5. Ana anlatım: motivasyon → basit yaklaşım → sınırı → sezgi → görsel →
   teknik açıklama → çalışılmış örnek → kod → gerçek kullanım → ödünleşimler.
   Mekanik değil, doğal akışla.
6. **Bu kısmın sınırları** kutuları (mevcut kural: bölüm başına makul sayıda,
   ilgili kısmın sonunda, kapalı).
7. **Sezgi kontrolleri** (`{#sec-...-sezgi}` korunur): kısa tahmin soruları.
8. **Mülakat soruları** (`{#sec-...-mulakat}` korunur; yoksa eklenir).
9. **Alıştırmalar:** somut teslim üreten görevler, başarı ölçütüyle.
10. **Daha derine:** üç katmanlı kaynak listesi.
11. **Akılda kalması gerekenler** ve sonraki bölüme bir geçiş paragrafı.
12. Sayfa sonunda tek satır: İngilizce sürüm bağlantısı.

**"Bölüm durumu: çevrildi" kutusu kaldırılır.** İçindeki yöntem, veri ve
sürüm bilgisi silinmez; kapalı bir **"Yöntem ve ortam notu"** kutusuna
taşınır (ilk ölçümün yanına veya öğrenme hedeflerinin hemen altına). İngilizce
kaynak bağlantısı sayfa sonuna taşınır. Eşlik eden Türkçe Jupyter defteri
varsa (01–05, 08) bağlantısı öğrenme hedeflerinin altında görünür kalır.

**Derinlik.** Ana fikri öğrenmek için zorunlu olmayan türetmeler kapalı
callout'lara (`## İleri ayrıntı: ...`) taşınır. Okur bu kutuları atladığında
bölümün öğrenme hedeflerine ulaşabilmelidir.

**Uzunluk.** Başarı ölçütü uzunluk değil öğrenmedir. Bölümler şişirilmez; ana
metin kısalabilir, ayrıntılar kapalı kutulara geçebilir.

---

## 6. Matematiksel derinlik

- Kavram tanıtılmadan formül verilmez. Her sembol formülün hemen altında
  açıklanır. Formülün hangi problemi çözdüğü söylenir.
- Her ana formülün yanında küçük bir sayısal örnek ve bir sınır durumu olur.
- Matris/vektör boyutları gerektiğinde açıkça yazılır: $X \in \mathbb{R}^{n \times d}$.
- Mevcut gösterim korunur; bölümler arası çakışma `VALIDATION_REPORT.md`'ye
  yazılır.

---

## 7. Görsel tasarım standartları

- Her şeklin **tek bir sorusu** vardır; fig-title bu soruyu veya cevabı söyler.
- Elle yazılmış SVG'ler tema sınıflarını kullanır (renk sabit kodlanmaz):
  kutular `box`, `box-accent`, `box-warm`, `box-rose`, `box-navy`; çizgiler
  `ln`, `ln-thin`, `ln-accent`, `ln-rose`, `ln-dash`; ok uçları `head`,
  `head-accent`, `head-rose`; metin `t-sm`, `t-xs`, `t-mono`, `t-muted`,
  `t-accent`, `t-warm`, `t-rose`, `t-navy`, `t-b`, `t-mid`, `t-end`.
  Bu sınıflar açık/koyu temayı otomatik izler.
- Kalıp: `:::: {.anlp-fig}` + ```` ```{=html} ```` içinde `<div class="fig-title">`
  + `<svg viewBox=... role="img" aria-label="Türkçe açıklama">` + `::: {.fig-cap}`.
- `marker` id'leri sayfa genelinde benzersiz olmalı (ör. `ch02-ok-a`).
- Renk tek ayırt edici işaret olmaz: etiket, desen veya konumla desteklenir.
- Dar ekran: viewBox genişliği ≤ 760; uzun etiketler iki satıra bölünür.
- Şematik çizim, temsilî örnek ve ölçülmüş veri grafiği başlıkta/alt yazıda
  ayırt edilir; veri grafiğinde birim ve veri kaynağı yazılır.
- **Etkileşimli (OJS):** `::: {.anlp-widget}` bloğu, `<div class="widget-title">`,
  `Inputs.*` girdileri, `figVars` deseniyle tema renkleri, genişliğe duyarlı
  `width`. Hücre adları sayfada benzersiz (`make check-ojs`). Varsayılan
  durum, etkileşim olmadan da okunabilir bir sonuç gösterir. Metin, ilk
  tıklamadan önce bir tahmin ister ve sonra gözlenen farkı açıklar.
- Dekoratif görsel eklenmez. Görsel sayısı yapay olarak artırılmaz.
- Raster görsel (PNG/JPG) eklenmez; matplotlib yalnız doğrulama için kullanılır.

---

## 8. Kod standartları

- Dil: Python 3.11+. Kitaptaki bloklar ```` ```python ```` (Quarto çalıştırmaz).
- Önce kavramı gösteren saf Python/NumPy, gerekirse ardından kütüphane.
- Önemli satırlarda Türkçe yorum. Girdi ve beklenen çıktı gösterilir; çıktının
  anlamı bir iki cümleyle yorumlanır.
- **Kitaba basılan her yeni çıktı, kod gerçekten çalıştırılarak üretilir**
  (`NLP_TR_Revizyon/.venv`). Rastgelelik varsa `seed` sabitlenir.
- Kütüphane sürümü sonucu etkiliyorsa belirtilir.
- GPU, büyük model veya büyük veri isteyen mevcut ölçümler yeniden
  çalıştırılmaz ve değiştirilmez; yöntem notunda koşul olarak kalır.
- Sentetik/temsilî değerler ile gerçek ölçümler açıkça ayrılır.
- Kod çıktıları kodun bastığı metindir; `print` içi Türkçeleştirildiyse çıktı
  da aynı biçimde yazılır (önsözdeki kural).

---

## 9. Mülakat soru formatı

Her bölüm 8–12 soru hedefler; seviye ve tür dağılımı karışık olur
(başlangıç/orta/ileri; kavramsal, uygulama, gerçek senaryo, hata ayıklama,
sistem tasarımı, ödünleşim). Mevcut iyi sorular korunur, yeniden yazılır ve
aynı hedefli yeni sorularla birleştirilir.

```markdown
## Mülakat soruları {#sec-xxx-mulakat}

Kutuyu açmadan önce cevabınızı iki üç cümleyle yazın. Sorular bu bölüm için
hazırlanmış özgün çalışma sorularıdır; açık bir kaynaktan uyarlananlar
kutunun içinde belirtilir.

::: {.callout-note collapse="true"}
## 1. Soru metni? · *Başlangıç · kavramsal*

**Ölçülen yetkinlik.** …

**İdeal cevap.** …

**Sık yapılan hata.** …

**Takip sorusu.** … (kısa cevabıyla)

**Gerçek hayatta.** …
:::
```

- Seviye: *Başlangıç*, *Orta*, *İleri*. Tür: *kavramsal*, *uygulama*,
  *senaryo*, *hata ayıklama*, *sistem tasarımı*, *ödünleşim*.
- Belirli bir şirkette sorulduğu doğrulanamayan soru o şirkete atfedilmez.
- Açık kaynaktan uyarlanan soruda `**Kaynak.** Uyarlandı: [ad](url)` yazılır.

---

## 10. Kaynak gösterim formatı

**Metin içi atıf:** Pandoc `[@anahtar]`. Anahtar önce `en/references.bib`
içinde aranır; yoksa yalnız Türkçe baskıya ait `tr/references.bib` dosyasına
eklenir (İngilizce baskı etkilenmez). Var olmayan makale, DOI, URL uydurulmaz.

**"Daha derine" bölümü:** 5–10 seçilmiş kaynak, üç grupta:

```markdown
## Daha derine

**İlk önce bunlar**

- **[Başlık](https://...)** · Yazar veya kurum · tür (video, 58 dk) · başlangıç.
  Okurun bu kaynaktan ne öğreneceği ve hangi kısmına bakacağı.

**Uygulama yapmak isteyenler için**

- ...

**Akademik olarak derinleşmek isteyenler için**

- ...
```

- Tür: makale, ders, video, blog, dokümantasyon, kod deposu, etkileşimli araç,
  veri kümesi/benchmark, kitap.
- Seviye: başlangıç, orta, ileri.
- Her bağlantı revizyon sırasında açılarak doğrulanır; doğrulanamayan bağlantı
  eklenmez. Mevcut kaliteli kaynaklar korunur.

---

## 11. Etiketleme: ölçüm mü, kurgu mu?

Kitapta üç tür sayı vardır ve okur hangisini okuduğunu bilmelidir:

1. **Ölçüm:** bu kitap için kod çalıştırılarak üretilmiş sonuç (ortam notu ile).
2. **Alıntılanan bulgu:** bir yayından aktarılan sonuç (atıfla).
3. **Temsilî/kurgusal örnek:** anlatım için seçilmiş değerler ("temsilî",
   "kurgusal", "şematik" kelimeleriyle belirtilir).

---

## 12. Paylaşılan dosyalar ve İngilizce baskı

- İngilizce içerik (`en/`) bu turda değiştirilmez.
- `tr/theme/*.scss` İngilizceyle bayt düzeyinde aynı kalmalıdır
  (`make check-themes`); yeni stil gerekiyorsa not edilir.
- `en/appendices/glossary.csv` ve `en/references.bib` değiştirilmez.
- `tr/_quarto.yml` içindeki kaynakça listesine yalnız Türkçe baskıya ait
  `tr/references.bib` eklendi.
- İngilizceye aktarılması gereken her değişiklik `ENGLISH_SYNC_NOTES.md`'ye
  yazılır.

---

## 13. Revizyon dosyalarındaki önerilerin değerlendirilmesi

Revizyon dosyaları başlangıç noktasıdır. Teknik olarak hatalı, eskimiş veya
pedagojik olarak daha iyi bir alternatifi olan öneri uygulanmaz; gerekçe bölüm
raporuna (`revision/progress/NN.md`) ve buradaki karar günlüğüne yazılır.

### Karar günlüğü

| Tarih | Bölüm | Karar | Gerekçe |
|---|---|---|---|
| 2026-12-20 | Genel | Türkçe ek kaynakça `tr/references.bib` | İngilizce baskıyı etkilemeden yeni atıf eklemek |
| 2026-12-20 | Genel | "Bölüm durumu" kutusu → "Yöntem ve ortam notu" | Okur için anlamsız durum etiketini kaldırıp yöntem bilgisini korumak |
| 2026-12-20 | Genel | Sözlüğe terim ekleme ertelendi | `glossary.csv` iki baskıyı birden besliyor |
| 2026-12-20 | Genel | pipeline → "işlem hattı" | Bölüm 5 raporu; 2, 5, 7, 8, 12, 16, 22'de "işlem hattı", yalnız 35'te "boru hattı" |
| 2026-12-20 | 01 | Sezgi 3'teki tıbbi tarama benzetmesi ürün yorumu etiketleyicilerine çevrildi | Bölüm 5 raporu: sektörel/tıbbi örnekler e-ticarete taşındı; aritmetik (%90,5) aynı |
| 2026-12-20 | 19–22 | Ortak kütüphane derlemi K1–K7 koordinatör tarafından tanımlandı (CROSS_CHAPTER_NOTES) | Paralel çalışan bölümler aynı belge kimliklerini kullansın |
| 2026-12-20 | 23–30 | Ortak oda ayırma vakası (şubeler MK/MF, dört araç, hata türleri, onay kuralı) koordinatör tarafından tanımlandı | Aynı gerekçe; revizyon notlarındaki `oda_ara`/`oda_ayir` adlarıyla uyumlu |
| 2026-12-20 | Genel | İsim "söz dizimi" (TDK yazımı); sıfat "sözdizimsel" yerleşik kullanımla kalır | 03, 07, 08, 18'de "sözdizimi" → "söz dizimi"; 18'deki kod çıktısı yeniden çalıştırılıp eşleştirildi |
| 2026-12-20 | 17/18 | Yapılandırılmış çıktının üç katmanı: 18 "söz dizimi / alan tipi / alan doğruluğu", 17 "söz dizimi / şema / içerik" ve 18'e eşleme notu | 17 prompt sözleşmesini, 18 kod çözme düzeyini anlatıyor; 17'ye köprü cümlesi eklendi |
| 2026-12-20 | Genel | Kutu içindeki kod blokları için `tr-styles.html`'e taşma kuralı | Bölüm 13 raporu; tema dosyaları EN ile aynı kalmalı |
| 2026-12-20 | Genel | Dar ekranda şekiller (`.anlp-fig` SVG) viewBox genişliğinin %80'inden fazla küçülmez, kendi kutusunda yana kaydırılır; başlık ve alt yazı sabit kalır | 96 şeklin çoğu 760 birim; 375 px'te yazılar 5–6 px'e iniyordu. Ölçüm (Bölüm 5, 19): şekil 608 px, sayfa taşması 0, OJS/konsol hatası 0. Tema dosyaları değişmedi |
| 2026-12-20 | Genel | Dar ekranda satır içi kod `pre-wrap` ve `overflow-wrap: anywhere` ile bölünür; paragraf ve liste bağlantıları ile kaynakça girdileri de uzun URL'de bölünür. Kod blokları ve tablolar yine kendi içinde kayar | Koyu tema ve 375 px taramasında 07, 11, 18, Kaynakça ve Ek F'nin sayfayı 383–902 px'e genişlettiği görüldü; ilk ara taramada bu sayfalar gözden kaçmıştı. Kural canlı sayfaya enjekte edilerek beş sayfada da genişliği 375 px'e indirdiği doğrulandı |
| 2026-12-20 | 31–39 | Terim: *aktarma* sözlükteki *escalation* karşılığıdır ve metinde ucuz yoldan daha güçlü modele aktarmayı (cascade, *aktarma oranı*) anlatır. İnsana devretme düzyazıda *insana devretmek / devir* (ör. 38'de *insana devir oranı*) diye yazılır. Araç adı `insana_aktar` ortak akışın adı olduğu için değişmez | 38 editörü merkezi karar istedi. 23–39 tarandı: 38'de *aktarma oranı* (12) yalnız model aktarmasında, *devir* (17+15) yalnız insana devirde geçiyor; 33, 35, 36 ve 37'de de insana devir *devretmek* fiiliyle yazılmış. Anlam karışması yok; metin değiştirilmedi |
| 2026-12-20 | Ana sayfa | ⚡ işareti bölümde en az bir `{ojs}` hücresi olduğunu gösterir; işaretler bölüm dosyalarından otomatik olarak yeniden hesaplandı. Revizyonda araç eklenen 20, 25–30 ve 32–38 işaretlendi; Bölüm 39'a araç eklenince o da işaretlendi ve 39 bölümün tamamı ⚡ taşıyor. Ana sayfadaki açıklama cümlesi buna göre yazıldı | Ana sayfa ⚡'yi 'tarayıcıda çalışan etkileşimli araçlarla geliyor' diye tanımlıyor. Eski işaretler revizyondan önceki duruma aitti. EN dizini kendi bölümleriyle tutarlı (EN'de ⚡ ile OJS arasında uyumsuzluk yok); EN'ye dokunulmadı |
| 2026-12-20 | Ana sayfa, “Güncellemeler” | TR revizyonu için 2026-12 satırlı bir tablo eklendi; İngilizce güncelleme günlüğüne bağlantı “önceki değişiklikler” olarak korundu | Bölüm sayfaları ve önceki kayıt yalnız EN günlüğündeydi; TR okurunun bu revizyonda neyin değiştiğini Türkçe görmesi gerekiyor. Satırdaki sayılar (`qa_chapter.py` ile 10–12 mülakat sorusu, 3 grup, her bölümde SVG ve ⚡) depodan sayılarak yazıldı. EN dizini değişmedi |
| 2026-12-20 | Ana sayfa görünürlüğü (`tr-styles.html`) | Gizli başlığın sınıfını alan `section.level1` CSS ile görünür kılındı; başlık ekran okuyucu için gizli kaldı. Dar ekranda çapraz bağlantılar satır kırabiliyor. Güncellemeler tablosunun sütun oranı 12/88 | Son taramada ana sayfanın içeriğinin hiç görünmediği anlaşıldı (yayındaki sitede de). `index.qmd`'deki başlık ve çapa yapısını korumak için düzeltme kaynakta değil TR'ye özgü CSS'te yapıldı. Önceki taramalar yalnız taşmayı ölçtüğü için bunu yakalayamamıştı |
