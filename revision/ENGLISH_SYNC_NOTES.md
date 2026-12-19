# İngilizce Baskı için Senkron Notları

Bu dosya, Türkçe revizyonda yapılan ve ileride İngilizce baskıya (`en/`)
aktarılması gereken değişiklikleri tutar. Bu turda İngilizce dosyalar
değiştirilmedi. Amaç kelime karşılığını değil, aynı öğrenme hedefini
korumaktır.

Sütunlar (rehber §6): Bölüm ve çapa · Yeni öğrenme hedefi · TR örneği · EN için
korunacak ilişki · Yeniden ölçülecek sayı · Görsel ve test

## Ortak dosyalar

| Dosya | Türkçe tarafta yapılan | İngilizceye etkisi / öneri |
|---|---|---|
| `tr/_quarto.yml` | Kaynakçaya `tr/references.bib` eklendi; alt başlık "Token'lardan Ajanlara — örneklerle doğal dil işleme" | İngilizce `_quarto.yml` değişmedi. EN alt başlığı da hedef kitle kararına göre gözden geçirilmeli ("for engineers and statisticians" → yeni kitle). |
| `tr/references.bib` (yeni) | Yalnız TR'de atıf yapılan girdiler | İngilizce baskı bu girdileri kullanacaksa `en/references.bib`'e taşınmalı. |
| `en/appendices/glossary.csv` | Değiştirilmedi | Bölüm raporlarındaki terim önerileri aşağıda toplanıyor. |

## Bölümler

(Bölüm revizyonları tamamlandıkça koordinatör tarafından doldurulur.)

<!-- AUTO:BEGIN bolumler -->
### 01 · NLP: Neden ve Neden Şimdi

| Bölüm ve çapa | Yeni öğrenme hedefi | TR örneği | EN için korunacak ilişki | Yeniden ölçülecek sayı | Görsel ve test |
|:--|:--|:--|:--|:--|:--|
| 01 · #sec-neden-nlp (açılış, "Bir müşteri mesajından…") | Tek mesajda yönlendirme/çıkarma/yanıtı ayırmak; kayıt ≠ beyan | “Siparişim teslim edilmiş görünüyor ama paket bende yok.” + TR-42 kaydı | Kayıt bir bildirimdir, beyan bir iddiadır; metinde olmayan alan boş kalır | Yok (temsilî) | SVG "Hangi bilginin kaynağı var?" + OJS kanıt alıştırması |
| 01 · "Aynı problemi çözmenin üç yolu" | Kuralın kırıldığı yeri görmek; baseline | `kargo_ekibine_mi` (teslim / gelmedi / ulaşmadı) | Yanlış alarm + kaçırma + yeni ipucunun yeni hata getirmesi | EN mesajlarla yeniden çalıştırılmalı | Kod çıktısı yeniden üretilmeli |
| 01 · "Gerçekten önemli olan üç kırılma" | Aynı görev üzerinden üç dönem | destek mesajı yönlendirme | Eğitim etiketi 10⁴→10⁰, değerlendirme etiketi sabit | Yok (temsilî mertebe) | SVG 2 + zaman çizelgesi "Üç durak" varsayılanı |
| 01 · #sec-neden-nlp-mulakat | 11 soru §9 biçimi | TR-42 senaryoları | Son soru: karşılaştırma düzeneği gerekçesi | Bölüm 12'den 8,79 / 0,08 / 142× (süre) | — |

**Sözlük önerileri.** - Yok. Kullanılan 8 gloss terimi glossary.csv'de mevcut: baseline, fine-tuning, large language model, prompt, language model, pretraining, hallucination, prompt injection.

### 04 · Metin Temsillerini Karşılaştırmak: Sayımlar ve Embedding'ler

| Bölüm ve çapa | Yeni öğrenme hedefi | TR örneği | EN için korunacak ilişki | Yeniden ölçülecek sayı | Görsel ve test |
|---|---|---|---|---|---|
| Açılış + `#hesaplayacağınız-ilk-sayının-içindeki-tuzak` | Karışıklık matrisinden doğruluk / recall / macro-F1; `average` seçenekleri | Her yoruma “memnun” diyen kural: %93,68, 632 şikâyetin hiçbiri | Doğruluk = çoğunluk oranı; binary F1 çoğunluk sınıfını ölçer; macro ≈ yarı | EN test kümesinin sınıf sayıları ve dört `average` değeri | OJS `cm*` etkileşimi (ön ayarlar EN tablosundan türetilmeli), `majority.py` |
| `#iki-bölüm-karara-bağlanması-gereken-tek-bir-tartışma` | Sabit ve değişen bileşenleri yazmak | Alt panelli tasarım SVG'si | Skor farkı = bileşik etki | — | SVG (2 panel) |
| `#türkçeyi-tokenlara-ayırmak-ve-oradaki-tuzak` | Küçük harf politikasını birim testle sabitlemek | `IYI`/`İYİ`, U+0307 ile `iyi` → `i`+`yi` | Dile bağlı küçük harf bir sözleşmedir | — | `trlower.py` assert'leri |
| `#kesişim-noktası-embeddingler-ne-zaman-kazanır` | Sıra değişimini tekrarlı örneklemle okumak | 1.250–1.750 etiket; on örneklemde 0/2/4/10 | Eşik taşınmaz, eğrinin biçimi taşınır | EN on örneklem tablosu ve değişim aralığı | Ortalama + min–max şeritli SVG |
| `#bunun-bedeli-ne` | Boyut ≠ bellek; CSR hesabı | 100 boyut 16,0 MB, 30.195 sütun 9,7 MB | nnz × 12 + satır × 4; başabaş ≈ 33 nnz | EN matris boyutları | `memory.py` |
| `#paylaştıkları-başarısızlık` | Uzun bağımlılığı parser ile doğrulamak | “Paket mağazadan geçen hafta yola çıkmasına rağmen gecikti.” 8 token, 6 arada | Özne–yüklem uzaklığı > bigram penceresi; iddia parser çıktısıyla | EN için ayrı bir cümle ve EN UD modeliyle çözümleme | `longdep.py` + UDPipe çıktısı |
| `#sec-karsilastirma-mulakat` | §9 biçiminde 10 soru | “F1 = 96,7 ama şikâyet yok”; 1.500 etiket senaryosu | Sorular ölçümlere bağlı | EN sayıları | — |
| Alıştırmalar | Teslim + başarı ölçütü; yeni “yarım ölçülmüş tablo” | 500 ve 10.000 test satırı | Ortak satırlarda ölçüm | — | — |

**Sözlük önerileri.** Bu bölümün 10 glossunun hepsi glossary.csv'de var (`confusion matrix` ve `out-of-vocabulary (OOV)` dâhil). Merkezi sözlükte bulunmayan ve bu bölümde geçen terimler önerilir:

- paired bootstrap → eşleştirilmiş bootstrap
- McNemar's test → McNemar testi
- learning curve → öğrenme eğrisi
- dependency parsing → bağımlılık çözümlemesi
- class weighting (`class_weight`) → sınıf ağırlıklandırması
- micro / weighted averaging → mikro / ağırlıklı ortalama
- casefolding → büyük-küçük harften bağımsız eşleştirme (casefolding)

### 05 · Veri, Etiketleme ve Referans Etiketler

| Bölüm ve çapa | Yeni öğrenme hedefi | TR örneği | EN için korunacak ilişki | Yeniden ölçülecek sayı | Görsel ve test |
|:---|:---|:---|:---|:---|:---|
| Açılış + `Önce hedefi yazın` | Etiket hatasını belirsiz hedeften ayırmak | “Ürün harika ama bir daha bu satıcıdan almam.” | Aynı metin, üç hedef, üç savunulabilir etiket | yok (kurgusal) | "Aynı yorum, üç soru" SVG |
| Kılavuz v2 tablosu | Aynı yorumları iki kılavuzla yeniden kodlamak | 5 yorum, `TR-42` ve 4745. satır dâhil | v1 = ürün, v2 = genel deneyim + K | yok (temsilî) | tablo |
| `#uyum-ve-93lük-…` | Şans uyumunu sezgi → örnek → formülle vermek | 93/7'de okumadan %87 uyum | aynı $p_o$ = 0,90, κ 0,23 / 0,80 | yok | "Aynı %90 uyum" SVG + `kappa()` kodu |
| Gürültü bölümü | Yanlış payı formülü | %59,7 / %0,67 / %12,9 | sınıf sayılarından türetim | yok (mevcut sayımlar) | — |
| `#test-kümeniz-…` | Beklenen gürültülü doğruluk türetimi | 0,9087 hesap / 90,85 ölçüm | $\eta + (1-2\eta)a$ | yok | — |
| `#sec-rastgele-denetim` | Üç kuralı türetimi | $(1-p)^n = 0{,}05$; n = 10 → %26 | sınır durumu | yok | — |
| Kappa aracı | — | kaydırıcı adımı 0,001 | varsayılan 0,063/0,934 → κ 0,271 | yok | OJS; EN'de de adım hatası var mı kontrol edilmeli |
| Bütçe aracı | — | beraberlik uyarısı (<1 puan) | 1.000 temiz ≈ 40.000@%10 | yok | OJS |
| Mülakat S6, S8, S10 | Otomatik düzeltme; uyuşmazlıkta kişi yerine süreç; gruplu bölme karşı örneği | müşteri mesajı yönlendirme | — | yok | — |
| Alıştırma 10 | Karışık yorumlar için kılavuz | 5 yorum | başarı ölçütü maddeleri | yok | — |

**Sözlük önerileri.** - Yeni terim önerisi yok. Kullanılan iki ek terim (`label noise`, `out-of-fold prediction`) glossary.csv'de zaten var.
- İsteğe bağlı ileride değerlendirilebilecekler: "aspect-level annotation (yön düzeyinde etiketleme)" ve "rule of three (üç kuralı)". Metinde yalnızca satır içinde açıklandılar, gloss kutusu kullanılmadı.

### Ek C · Sözlük · Glossary (TR ↔ EN)

| Bölüm ve çapa | Yeni öğrenme hedefi | TR örneği | EN için korunacak ilişki | Yeniden ölçülecek sayı | Görsel ve test |
|:--|:--|:--|:--|:--|:--|
| `#sec-sozluk-arama` | Sözlükte büyük/küçük harften bağımsız arama; yerel ayara duyarlı katlama | `DİKKAT`, `IŞIN`, U+0307 | EN'de Türkçe katlama gerekmez; aynı kutu yalnız İngilizce sütunla ve aksan yok sayma seçeneğiyle kullanılabilir | — | OJS aracı ve 6 sınama |
| `#sec-sozluk-karisanlar` | Aynı Türkçe sözcüğün farklı kavramlara ad olması | çıkarım / çıkarımsal | EN'de karşılığı yok; gerekirse “false friends in the TR edition” notu | — | tablo |
| `#sec-sozluk-oneri` | Sözlüğe katkı yolu | beş sütun, iki not kuralı | EN sayfasına da aynı katkı paragrafı | — | — |

**Sözlük önerileri.** **Kural:** `notes` ve `notes_tr` **birlikte dolu ya da birlikte boş** olmalı. `build-glossary.py` İngilizce notu olup Türkçe notu boş olan satırı reddediyor. Aşağıdaki her not önerisi bu yüzden iki dilde veriliyor. Şu an 30 satırda iki not da boş.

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
<!-- AUTO:END bolumler -->
