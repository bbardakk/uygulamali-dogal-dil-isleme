# Ek C · Sözlük · Glossary (TR ↔ EN)

- **Durum:** VALIDATED (kendi dosyası için; `glossary.csv` önerileri onay bekliyor)
- **Dosya:** tr/appendices/c-sozluk.qmd · 391 → 695 satır (git diff: +311 / −7)
- **Üretilen bölge:** `<!-- BEGIN GENERATED … -->` ile `<!-- END GENERATED -->` arası (239 terim, 20 grup) **elle değiştirilmedi**. Bütün yeni içerik bu bölgenin önünde ve arkasında.

## Yapılan değişiklikler

- **Açılış yeniden yazıldı.** Okurun gerçek sorunuyla açılıyor: iş ilanında *inference*, Bölüm 31'de “çıkarım”, Bölüm 14'te “çıkarımsal özetleme”. Üçünün aynı kavram olup olmadığı soruluyor ve cevaplanıyor. Ardından dört kısa paragraf: gruplama ve sıralama, **◆ işareti**, **metinde kullanım kuralı** (ilk geçişte parantez içinde Türkçe karşılık; kenar notu yalnız sözlükte olan terim için), **tek kaynak** (`glossary.csv` iki baskıyı birlikte besler).
- **Yeni alt bölüm `#sec-sozluk-arama` “Sözlükte arama”.**
  - Kutudan önce bir tahmin sorusu var: `DİKKAT` sıradan `toLowerCase()` ile bulunur mu? Cevabı (U+0307 ve `I→i` hatası) ve @sec-turkce-nlp-normalizasyon bağlantısı veriliyor.
  - OJS arama kutusu (8 hücre, hepsi `echo: false`). Sayfadaki üretilmiş tabloları istemci tarafında süzüyor. Tabloları başlık imzasından (`İngilizce|Türkçe|Notlar`) tanıyor; böylece `make glossary` sonrası da çalışıyor.
    - Türkçe sütun `toLocaleLowerCase("tr")`, İngilizce sütun `toLowerCase()` ile katlanıyor. Ardından birleşen nokta (`i̇→i`), NFC, kıvrık tırnak ve ◆ temizleniyor.
    - “Türkçe harfleri yok say” anahtarı (ç/ğ/ı/ö/ş/ü → ascii). Katı modda eşleşme yokken gevşek modda varsa ipucu gösteriyor.
    - “yalnız terimler / notlar dâhil” seçimi. Çok sözcüklü sorguda VE mantığı. Sıralama: tam eşleşme, başta eşleşme, içerme, yalnız notta. Eşitlikte Türkçe alfabe (`Intl.Collator("tr")`).
    - Eşleşmeyen satırlar ve boş kalan gruplar gizleniyor. İlk 25 eşleşme “türkçe ◆ → english · grup” listesi olarak gösteriliyor ve satıra bağlantı veriyor (`terim-<slug>` kimlikleri, `:target` vurgusu).
    - **Türkçeden İngilizceye dizin** (`<details>`, Türkçe alfabe sırası, harf başlıkları, çok sütun). Aynı tablolardan üretiliyor, ayrı bakım gerektirmiyor. Süzgeç açıkken dizindeki bir bağlantıya tıklanırsa önce süzgeç temizleniyor.
  - “Arama kutusu için altı sınama” tablosu: `DİKKAT`, `di̇kkat` (U+0307), `IŞIN`, `İSTEM`, `INFERENCE`, `cikarim`.
- **Yeni alt bölüm `#sec-sozluk-karisanlar` “Aynı sözcük, farklı kavramlar”.** Altı satır: çıkarım / inference, çıkarımsal / extractive, bilgi çıkarma / information extraction, kod çözme / decoding, morfolojik çözümleme / morphological analysis, erişim / retrieval–access. Her satır bölüm bağlantısıyla veriliyor. Altında iki grup başlığının (“Çözümleme ve yapılandırılmış çıktı”, “Dizi etiketleme ve çıkarım”) bu ayrımı henüz yansıtmadığını söyleyen bir cümle var. **Bu cümle, aşağıdaki B önerisi uygulanınca silinmeli.**
- **Yeni kapanış `#sec-sozluk-oneri`.** Düzeltme önerisinin yolunu anlatıyor: `glossary.csv`, beş sütun, iki not alanının birlikte dolu ya da boş olması kuralı, betiğin tek notlu satırı reddetmesi, grup içi alfabetik sıra, iki baskıya etkisi.
- İngilizce sürüm bağlantısı sayfanın sonunda.
- `#sec-sozluk` korundu. Başka sayfalardan çağrılan bir alt çapa yoktu; yeni çapalar eklendi.

## Uygulanmayan/değiştirilerek uygulanan öneriler

- **“En üste küçük dizin”** → dizin arama kutusunun içinde, katlanmış `<details>` olarak verildi, elle yazılmış bir liste olarak değil. Gerekçe: aynı veriden üretilmeli (revizyon dosyası). Sayfanın en üstünü 239 satırlık bir listeyle doldurmamak için katlanmış.
- **Altı ilk karşılaşma açıklaması** → sayfaya yazılmadı. Tablolar üretiliyor ve `glossary.csv`'ye dokunmak yasak. Aşağıda A önerisi olarak verildi.
- **Grup adlarının düzeltilmesi** (“Çözümleme…” → “Kod çözme…”) → başlıklar `scripts/build-glossary.py` içindeki `TR_GROUPS`'tan geliyor, betik yasak. B önerisi olarak verildi; o zamana kadar sayfada bir uyarı cümlesi duruyor.
- **“biçimbilimsel çözümleme”** (revizyon dosyası) → “morfolojik çözümleme” kullanıldı, çünkü Bölüm 16 bu biçimi kullanıyor. Sözlükte bu terimin satırı yok (E önerisi).

## Görseller

- Yeni OJS aracı: Türkçe harf katlamalı sözlük araması ve TR→EN dizini. Öğrettiği kavram, Bölüm 16'daki İ/ı ve U+0307 hatasının küçük ve elle denenebilir bir örneği. Kutudan önce bir tahmin sorusu, ardından altı sınamalık bir tablo var.
- SVG eklenmedi.

## Kod

- `szlKatla` ve `szlSonuc` hücreleri qmd'den çıkarılıp Node 24'te sınandı. Betik `scratchpad/tests/szl-test.mjs`, üretilmiş markdown tablolarını okuyor. **7/7 geçti:**
  - `DİKKAT` → attention, multi-head attention, self-attention;
  - U+0307'li yazım aynı sonucu veriyor;
  - `IŞIN` → beam search;
  - `İSTEM` → prompt, prompt template;
  - `INFERENCE` → inference;
  - `cikarim`: katı 0, gevşek 2 (inference, extractive summarization);
  - `ISIN` katı modda ışın'ı bulmuyor.
- Karşı sınama: sıradan `toLowerCase()` aynı tablolarda `DİKKAT` ve `IŞIN` için 0 eşleşme veriyor.
- Tarayıcı (sandbox, `http.server`): sorgu, süzme, grup gizleme, ipucu, dizin ve süzgeç temizleme davranışı doğrulandı.
  - Programatik kaydırma doğrulanamadı, çünkü tarayıcı paneli gizliydi ve `scrollTo` etkisizdi. Bağlantı mantığı (hash atanıyor, satır görünür) doğrulandı.

## Kaynaklar

- Yeni dış kaynak yok. `tr/references.bib`'e ekleme yapılmadı.

## Mülakat ve alıştırmalar

- Ekte yok. Kutudan önce bir tahmin sorusu ve altı satırlık bir sınama tablosu eklendi.

## Doğrulama

- `make glossary-check`: “c-sozluk.qmd is up to date (239 terms)”. Üretilen bölge değişmedi.
- **`make glossary` sağlamlık testi** (`sb-gloss` sandbox'ında, sahte bir CSV satırıyla): betik 240 terimi yeniden yazdı, baş ve son içerik korundu, `glossary-check` geçti. Araç 240 terimi ve yeni satırın `terim-agent-registry` kimliğini gösterdi.
- `make check` (ana depo): `check-links` Bölüm 08'deki `@penedo2025fineweb2` yüzünden durdu (başka editör). Kalan hedefler tek tek koşuldu:
  - `check-glossary-use` OK, `check-themes` OK, `check-tables` OK;
  - `check-ojs` OK (540 hücre);
  - `check-markdown`: tek sorun Bölüm 03'te (başka editör);
  - `check-suffixes`: kalan 16 bulgu `a-kurulum.qmd` ve `b-matematik.qmd`'de, elle kontrol edilecek 1 bulgu Bölüm 35'te. Kendi dosyalarımda 0.
- `check-ojs` kopyası ekleri de tarayacak biçimde koşuldu: 8 hücre ayrıştı, 7'si adlı, yineleme yok. Asıl betik yalnız `chapters/` tarıyor.
- Sandbox render: önce tam `quarto render` (TR) alındı, sonra üç ek tek tek yeniden render edildi. Kendi sayfalarımda uyarı yok, çözülmemiş çapraz gönderme 0.
- **İçerik örneklemesi (anahtar, tanım, kitap içi geri dönüş; 6 terim):**

| terim | `glossary.csv` | bölüm kenar notu | geri bağlantı | sonuç |
|:--|:--|:--|:--|:--|
| token | token ◆ | 02 `gloss-token` | çift yönlü | tutarlı |
| embedding | embedding ◆ | 03 `gloss-embedding` “(vektör temsili)” | çift yönlü | **sapma:** karar dosyası “yoğun vektör temsili” diyor, CSV'de karşılık yok, Bölüm 03 “vektör temsili” diyor |
| baseline | karşılaştırma modeli; not “…yenmesi gereken basit model” | 01 ve 04 `gloss-baseline` | çift yönlü | **sapma:** Bölüm 04 baseline'ı basit modelle sınırlamıyor, CSV notu sınırlıyor (A önerisi) |
| KV cache | KV önbelleği ◆ | 07 `gloss-kv-cache` | çift yönlü | tutarlı |
| precision | kesinlik ◆ | 04 `gloss-precision` | çift yönlü | tutarlı (bölüm olumsuz sınıf bağlamında anlatıyor) |
| trajectory | trajectory ◆ | 30 `gloss-trajectory` | çift yönlü | tutarlı, not birebir aynı |

## Bekleyen işler / doğrulanamayanlar

- `glossary.csv` ve `TR_GROUPS` önerileri (aşağıda) koordinatör onayı bekliyor. Onaydan sonra sırayla `make glossary`, `make glossary-check` ve `make check-glossary-use` koşulmalı. İngilizce `c-glossary.qmd` de yeniden üretilecek: A ve E önerileri EN notlarını da değiştirir.
- B uygulanınca `#sec-sozluk-karisanlar` altındaki “iki grup başlığı … henüz yansıtmıyor” cümlesi silinmeli.
- Dizin bağlantısından satıra kaydırma görünür bir tarayıcıda gözle kontrol edilmedi.

## Bağımlılıklar ve diğer bölümler için notlar

- Kitap genelinde `echo: false` OJS hücrelerinde de kod kopyalama düğmesi görünüyor (Bölüm 01'de de var). Tema ya da `_quarto.yml` düzeyinde bir iş.
- Bölüm 03 editörü için: embedding karşılığı karar dosyasıyla hizalanmalı (“yoğun vektör temsili”).
- Bölüm 35'te bir ek elle kontrol edilmeli. `a-kurulum.qmd` ve `b-matematik.qmd`'de 16 ek bulgusu var.

## İngilizce baskıya aktarılacaklar (ENGLISH_SYNC)

| Bölüm ve çapa | Yeni öğrenme hedefi | TR örneği | EN için korunacak ilişki | Yeniden ölçülecek sayı | Görsel ve test |
|:--|:--|:--|:--|:--|:--|
| `#sec-sozluk-arama` | Sözlükte büyük/küçük harften bağımsız arama; yerel ayara duyarlı katlama | `DİKKAT`, `IŞIN`, U+0307 | EN'de Türkçe katlama gerekmez; aynı kutu yalnız İngilizce sütunla ve aksan yok sayma seçeneğiyle kullanılabilir | — | OJS aracı ve 6 sınama |
| `#sec-sozluk-karisanlar` | Aynı Türkçe sözcüğün farklı kavramlara ad olması | çıkarım / çıkarımsal | EN'de karşılığı yok; gerekirse “false friends in the TR edition” notu | — | tablo |
| `#sec-sozluk-oneri` | Sözlüğe katkı yolu | beş sütun, iki not kuralı | EN sayfasına da aynı katkı paragrafı | — | — |

## Sözlük ihtiyaçları (glossary.csv önerisi)

**Kural:** `notes` ve `notes_tr` **birlikte dolu ya da birlikte boş** olmalı. `build-glossary.py` İngilizce notu olup Türkçe notu boş olan satırı reddediyor. Aşağıdaki her not önerisi bu yüzden iki dilde veriliyor. Şu an 30 satırda iki not da boş.

**A. İlk karşılaşma açıklamaları (altı terim)**

| english | turkish (öneri) | notes_tr (öneri) | notes (EN, öneri) |
|:--|:--|:--|:--|
| inference | çıkarım | Eğitilmiş modelin yeni bir girdi için çıktı hesaplaması; maliyeti eğitimden ayrı ölçülür. Özetlemedeki “çıkarımsal” (extractive) ile karıştırmayın. | Running a trained model on new input to get an output; its cost is measured separately from training. In the TR edition, not to be confused with “çıkarımsal” (extractive) summarization. |
| baseline | karşılaştırma modeli / taban düzey | Yeni bir yaklaşımın sağladığı farkı ölçmek için aynı veri ve metrikle çalıştırılan başlangıç yöntemi; çoğunluk sınıfı kuralı gibi öğrenme içermeyebilir, güçlü bir model de olabilir. | The reference method run on the same data and metric to measure what a new approach adds; may involve no learning (majority class) or be a strong model. |
| attention | attention ◆ (dikkat mekanizması) | Her konumun diğer konumlardan hangi ağırlıklarla bilgi alacağını hesaplayan mekanizma; ağırlıklar bir kararın kesin açıklaması değildir. | The mechanism that computes how much each position draws from every other; the weights are not a faithful explanation of a decision. |
| self-attention | öz-dikkat | Sorgu, anahtar ve değerlerin aynı diziden türetildiği attention; bir kelimenin yalnız kendine bakması demek değildir. | Attention whose queries, keys and values all come from the same sequence; it does not mean a token attends only to itself. |
| embedding | embedding ◆ (yoğun vektör temsili) | Bir öğeyi yoğun bir sayı vektörüyle temsil etme; iki boyutlu çizim yalnızca bir izdüşümdür. *word embedding* → kelime embedding'i. | Representing an item as a dense vector of numbers; a 2-D plot is only a projection. |
| token | token ◆ | Modelin okuduğu ya da ürettiği metin parçası; tam sözcük olmak zorunda değildir (sözcük parçası, noktalama, bayt olabilir). | The unit of text a model reads or writes; not necessarily a whole word (a subword, punctuation or byte). |

(embedding ve token'ın mevcut notları korunup yalnız eksik kısımları eklenebilir.)

**B. Grup başlıkları (`scripts/build-glossary.py` → `TR_GROUPS`)**
- “Decoding and structured output” → **“Kod çözme ve yapılandırılmış çıktı”** (şimdi: “Çözümleme ve…”).
- “Sequence labeling and extraction” → **“Dizi etiketleme ve bilgi çıkarma”** (şimdi: “…ve çıkarım”).
- Örtüşen grupların birleştirilmesi düşünülmeli: “Evaluation” ile “Evaluation and serving”; “Retrieval”, “RAG” ve “Retrieval, agents, and tools”.

**C. Karar dosyasıyla (§3) tutarlılık**
- transformer: “dönüştürücü ◆” → **“Transformer ◆”**.
- agent: “ajan / etmen” → **“ajan”**.
- throughput: “işlem hacmi / verimlilik” → **“işlem hacmi”**.
- baseline → **“karşılaştırma modeli / taban düzey”**.
- attention ve fine-tuning'e ◆ eklensin.
- LLM satırında ◆ `notes_tr`'de duruyor, `turkish` sütununa taşınmalı. Bölümlerde kullanılmayan “(BDM)” çıkarılmalı.

**D. Çeviri kokan notlar (yalnız `notes_tr`)**
adapter (“kazanan biçim LoRA”), average precision (“kımıldıyor”), progressive disclosure (“vergilendirmiyor”), parallel tool calling (“kollardan biri”), step cap (“itirafı”), tool schema (“tek atış alıyor”), annealing (“bir koşunun sonunda”), continuous batching (“iş hacmi kolu”), calibration (“zamanın %80'inde haklı”), cross-validation, hard negative, compaction (“kayıplı ve kayıp”), effective context length (“rutin olarak”), label leakage (“dağıtıma kadar”). Ayrıca beam search notunda yazım hatası: “uçu açık” → “açık uçlu”.

**E. Eksik terimler (kitapta ve eklerde kullanılıyor)**
gateway (geçit), minimum detectable effect (saptanabilir en küçük fark), golden set (altın küme), mock ◆, fixture ◆, rubric (değerlendirme ölçütleri), architecture decision record (mimari karar kaydı), test-time compute (test anında hesaplama), MCP ◆, human-in-the-loop (döngüde insan), reversibility (geri alınabilirlik), pseudonymization (takma adlandırma), checkpoint ◆ (kontrol noktası), encoder / decoder (kodlayıcı / kod çözücü), morphological analysis (morfolojik çözümleme). Hepsi iki dilde notla girilmeli.
