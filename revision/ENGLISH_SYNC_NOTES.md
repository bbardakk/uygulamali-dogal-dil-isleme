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
| `en/appendices/glossary.csv` | Değiştirilmedi | Bölüm raporlarındaki terim önerileri dosyanın sonundaki “Sözlük önerileri (birleşik liste)” kısmında toplanıyor. |
| `tr/_includes/tr-styles.html` (yeni) | Dar ekranda tablo ve blok formül taşmasını önleyen küçük CSS; tema SCSS'leri değişmedi | EN'de de aynı taşma varsa aynı kurallar `en/_includes/` altına eklenebilir. |
| `tr/_includes/tr-styles.html` (kopyalama düğmesi) | `echo: false` hücrelerinde gizli kodun yanında kalan "Panoya Kopyala" düğmesi `:has()` seçicisiyle gizlendi; kutu içi `pre` taşması için `min-width: 0` | Aynı Quarto ayarı (`code-copy: true`) EN'de de var; aynı kurallar EN'e eklenebilir. |
| `tr/_includes/tr-styles.html` (şekil ölçeği) | Dar ekranda `.anlp-fig` SVG'leri küçük bir betikle kaydırma kutusuna alınıyor; en küçük genişlik viewBox'ın %80'i, "Şekli yana kaydırabilirsiniz →" ipucu | EN şekilleri de 760 birim ve aynı temayı kullanıyor; 375 px'te aynı okunmazlık EN'de de var. Kurallar ve betik `en/_includes/` altına ipucu metni İngilizceye çevrilerek eklenebilir. |
| `tr/_includes/tr-styles.html` (uzun satır içi kod) | Tema satır içi `code`'a `white-space: pre` veriyor; uzun URL, JSON ya da `torch.nn.functional...` gibi adlar 375 px'te sayfayı 383–902 px'e genişletiyordu (07, 11, 18, Kaynakça, Ek F). Dar ekranda satır içi koda `pre-wrap` ve `overflow-wrap: anywhere`, paragraf/liste bağlantılarına ve `.csl-entry`'ye `overflow-wrap: anywhere` verildi; `pre` ve tablolar hariç. | Aynı tema EN'de de var; kaynakça URL'leri ve satır içi kod EN'de de aynı taşmayı üretir. Kural `en/_includes/` altına aynen eklenebilir. |
| `tr/_includes/tr-styles.html` (ana sayfa görünürlüğü) | `# Hoş geldiniz {.unnumbered .visually-hidden}` başlığının sınıfı Pandoc'un bölüm sarmalayıcısına da geçiyor; ana sayfanın bütün içeriği 1×1 px'lik gizli bir kutuda kalıyordu. Yayındaki sitede (Quarto 1.10.18) de böyle: ziyaretçi yalnız başlık bloğunu ve altbilgiyi görüyor. `main section.level1.visually-hidden` görünür kılındı, `h1` gizli kaldı; `index.qmd`'nin başlık yapısı değişmedi. Aynı dosyaya dar ekranda `a.quarto-xref` için `white-space: normal` eklendi (uzun ek adı sayfayı 534 px'e genişletiyordu) | **EN ana sayfa da aynı hatayı taşıyordu** (canlı sitede `#welcome` bölümü 1×1 px, 20 Aralık 2026'da gözlendi). **Kullanıcının isteğiyle EN'de de düzeltildi (20 Aralık 2026):** aynı kural yeni `en/_includes/home-visible.html` dosyasında; dosya yalnız `en/index.qmd`'nin ön bilgisindeki `include-in-header` listesine eklendi. EN bölüm içerikleri ve tema dosyaları değişmedi. Dar ekrandaki `a.quarto-xref` kuralı EN'e taşınmadı |
| `requirements-chapters.txt` (kök, değiştirilmedi) | Ek A, dosyanın olduğu gibi kurulamadığını belgeledi: 31. satırdaki `ollama==0.24.0` PyPI paketi değil, ollama sunucusunun sürümü (PyPI'da en yeni `ollama` 0.6.5). Ek A'ya bu satırı ayıklayan `grep -v '^ollama=='` adımı kondu. | İki baskıyı birden etkilediği için dokunulmadı. Öneri: satırı yorum yapmak (`# ollama sunucusu 0.24.0; PyPI paketi değil`). Düzeltildikten sonra Ek A'daki uyarı kutusu sadeleştirilebilir; EN Appendix A aynı dosyayı kurduğu için aynı uyarı orada da gerekli. |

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

### 02 · Veri Olarak Metin: Token'lar, Normalleştirme, Zipf

| Bölüm ve çapa | Yeni öğrenme hedefi | TR örneği | EN için korunacak ilişki | Yeniden ölçülecek sayı | Görsel ve test |
|:--|:--|:--|:--|:--|:--|
| 02 · açılış + #sec-metin-veri-vektorler | Üç kısa mesajı elle vektöre çevirip kosinüsle karşılaştırmak | d1 `paket yine gecikti`, d2 `paket bugün geldi`, d3 `otobüs yine gecikti` | d1 sözcük düzeyinde d3'e d2'den daha yakın (yanlış alarm); d2–d3 kosinüsü 0 | EN üç mesajla IDF, norm, kosinüs (sk / yalın / ham) yeniden hesaplanmalı | Altı adım SVG + matris OJS (mod, L2, odak, merhaba) |
| 02 · #sec-metin-veri-vektorler (IDF) | Yalın IDF ile sklearn IDF'i ayırmak; `smooth_idf=False` tuzağı | df=1: 1,0986 / 1,6931; df=2: 0,4055 / 1,2877 (n=3) | Aynı n ve df ile sayılar dilden bağımsız | Yok (n=3 aynı kalırsa) | IDF eğrisi OJS iki çizgiyle |
| 02 · #sec-metin-veri-tokenlar | Kimlik kodunu bozan kuralı bulmak | `TR-42`, İSTANBUL `lower()` | Varsayılan `token_pattern` kodu ikiye böler; kodu koruyan kalıp | EN'de İ/ı sorunu yok; yalnız kod bölünmesi aktarılır | Tokenizasyon OJS (kalıp × küçük harf) |
| 02 · #sec-metin-veri-sinirlar | Kelime torbasının üç kör noktası kodla | kalite/fiyat, teslimat kaydı olumsuzlaması, kargom/paketim | Tekli kosinüs 1,0 → ikili 0,25; eş anlamlı çift 0 | EN cümlelerle yeniden çalıştırılmalı | Kod çıktıları |
| 02 · #sec-metin-veri-heaps | Heaps parametrelerini okumak | ~50.000 tür, 2^0,58 ≈ 1,5 | IIR değerleri (K 30–100, β ≈ 0,5; RCV1 44/0,49) | Yok | `polyfit` kodu kapalı kutuda |
| 02 · #sec-metin-veri-mulakat | 12 soru, §9 biçimi | TR-42 arama, e-ticaret yardım merkezi | Yeni sorular 1, 9, 11 | Yok | — |

**Sözlük önerileri.** - Zorunlu yok; kullanılan 8 terim sözlükte mevcut.
- İsteğe bağlı adaylar: “belge-terim matrisi” (document-term matrix), “L2 normalleştirme” (L2 normalization). Şimdilik metinde parantezle tanımlı.

### 03 · Embedding'ler (Kelime Temsilleri): Koordinat Olarak Kelimeler

| Bölüm ve çapa | Yeni öğrenme hedefi | TR örneği | EN için korunacak ilişki | Yeniden ölçülecek sayı | Görsel ve test |
|---|---|---|---|---|---|
| Açılış + kısa yol | Ortak kelimesi olmayan iki kelimeyi bağlamla karşılaştırmak | “Tren perona yanaştı.” / vapur–lokomotif | Bağlam, tanımdan önce bilgi verir | — | — |
| `Bağlamları saymak: iki sütunluk bir tablo` | Yönü uzunluktan ayırmak; kosinüs | tren (4,0), otobüs (2,0), vapur (2,1), kahve (0,3) | Aynı yön → 1,000; ortak bağlam yok → 0; tek ek gözlem → 0,894 | Temsilî; EN'de passenger/cup ile aynı sayılar kullanılabilir | Yeni OJS `cnt*` aracı + `kosinus` parçası |
| word2vec mimarileri + skip-gram aracı | Aynı cümleyle çift üretimi | “yolcu dolu bir tren perona yavaşça yanaştı” | Merkez = tren (4 çift); varsayılan pencerede toplam 22, pencere 4'te 36 çift | EN cümlesinde çift sayıları | SVG + `sg*` aracı |
| Elle güncelleme | Bir SGNS adımında iki tablonun değişimi | tren / perona / kahve | −log σ(0,6) = 0,4375 | — | — |
| GloVe ana metin | Türkçe temsilî ilişkinin İngilizce ölçümü | `train`–`trains` 0,866, `train`–`bus` 0,847, `train`–`coffee` 0,195 | Zaten EN ölçümü | — | Kod bloğu |
| fastText | Görülmemiş ekli biçim | tren / trenle (18 parça); kitaplarımızdaki 15 dört-gram, 6 ortak | Alt kelime paylaşımı ≠ anlam paylaşımı | EN örnek kelimede n-gram sayıları | SVG + `ft*` aracı |
| Geometri / nadir kelime | Nadir kelime komşularının sıklık etkisi | water…cortado listesi | EN ölçüm | — | Kod bloğu |
| `#sec-gommeler-mulakat` | 12 soru, §9 biçimi | Soru 1 tren; Soru 10 `TR-42` | — | — | — |
| Alıştırma 1 | Ayırt edici bağlamın etkisini ölçmek | gar/otogar: 1,000 → 0,868 / 0,444 / 0,963 | Ayırt edici sütun kosinüsü düşürür | Temsilî | — |

**Sözlük önerileri.** Bölümdeki 7 glossun hepsi glossary.csv'de var (check-glossary-use geçti); yeni gloss eklenmedi. İsteğe bağlı öneriler:

- anisotropy → anizotropi
- subword (character n-gram) → alt kelime (karakter n-gramı)
- shifted PMI → kaydırılmış PMI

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

### 06 · Dil Modelleri: Saymaktan Sinir Ağlarına

| Bölüm ve çapa | Yeni öğrenme hedefi | TR örneği | EN için korunacak ilişki | Yeniden ölçülecek sayı | Görsel ve test |
|---|---|---|---|---|---|
| Açılış, `#sec-language-models` | Tek görülmemiş geçişin cümle puanını sıfırlaması | Üç mesaj: `kargo bugün geldi` ×2, `kayboldu` ×1, `gecikti` 0 | Sayımlar 2/1/0, toplam 3; MLE 2/3, 1/3, 0 | Yok (kurgusal, kodla doğrulandı) | — |
| *Üç mesajdan sonraki kelime* / *Olasılığı paylaştırmak* | Tabloyu elle doldurmak; add-one'ın kütleyi nereden aldığı | 4/6→3/6, 2/6→2/6, 0→1/6 | Kazanılan 1/6'nın tamamı en sık devamdan geliyor | Yok | Yeni iki panelli ağaç SVG'si |
| *Perplexity* | Eş olasılıklı seçeneklerle tanım, geometrik ortalama | 0,5/0,25/0,125 → 4; $10^{-6}$ → 200; 0 → ∞ | Ortalama tek olayın etkisini $N$'e böler, sıfırınkini bölmez | Araç değerleri: 89,4427 / 4,1262 / 4,0002 (hesap) | Yeni OJS aracı (12 kombinasyon denendi) |
| *Gerçek derlemde düzleştirme* | İnterpolasyon ve Kneser-Ney için sayısal örnek | λ=(0,1;0,5;0,4) → 0,104; KN d=0,75 → 0,417/0,083, λ=0,5 | KN'de λ = d·N1+(h•)/c(h) | Yok | — |
| *Softmax: skorlardan olasılığa* (yeni) | Softmax'ı elle hesaplamak; tam sıfır vermediğini görmek | z=(2,1,−1) → 0,705/0,259/0,035; −20 → 2e-10 | Kaydırmaya duyarsızlık; maliyet $V$ ile büyür | Yok | Kod bloğu doğrulandı |
| *Aralarında seçim yapmak* | Eğitim maliyeti ile kullanım anı maliyetini ayırmak | 64×128 + 128×29.774 = 3.819.264 çarpma-toplama | Hesap mı ölçüm mü etiketi | Gecikme ölçülmedi | Tablo, yeni 3 satır |
| Sezgi, mülakat, alıştırma, Daha derine | §9 biçimi, Teslim ve Başarı ölçütü, üç grup | 10 soru, 6+2 sezgi, 10 alıştırma | Huyen uyarlamalarının kaynağı | — | — |
| Yapı | Oyuncak kavramlar gerçek derlemden önce; surprisal aracı KN'den sonra | — | Bölüm sırası | — | Geniş formüller `aligned` ile bölündü |

**Sözlük önerileri.** - softmax · softmax
- surprisal · beklenmediklik (surprisal)
- Kneser-Ney smoothing · Kneser-Ney düzleştirmesi
- add-one / Laplace smoothing · bir ekleme (Laplace) düzleştirmesi
- cross-entropy · çapraz entropi
- teacher forcing · öğretmen zorlaması
- logit · logit (skor)
- bits per byte · bayt başına bit
- continuation count · devam sayımı
- dropout · dropout
- n-gram · n-gram
- hapax (legomenon) · tek geçen kelime (hapax)
- ensemble · topluluk (ensemble)
- recurrent neural network (RNN) · tekrarlayan sinir ağı
- vanishing / exploding gradient · kaybolan / patlayan gradyan
- out-of-vocabulary / `<unk>` · sözlük dışı kelime

### 07 · Transformer'lar ve Attention

| Bölüm ve çapa | Yeni öğrenme hedefi | TR örneği | EN için korunacak ilişki | Yeniden ölçülecek sayı | Görsel ve test |
|---|---|---|---|---|---|
| sec-transformers açılışı + yeni alt başlık | tek satırı hesapla, sonra matrise geç | “Kedi sütü içti” (aynı 3 token, aynı E ve W matrisleri) | fiil→özne/nesne ağırlığı 0,42/0,50/0,08 | yok (elle kurulmuş, aynı sayılar) | tek satır aracı (qkvRow), önce tahmin et kutuları |
| sec-attention-ornek | maske softmax'tan önce; satır yine 1 | maskeli `sütü` satırı | 0,2046/0,7954/0 ve 0,8554 karşı-olgusu | yok | NumPy bloğu ve çıktısı |
| sec-blok (yorumlama deneyi) | ağırlık ≠ açıklama | robot/kahve, elle kurulmuş | 46/34 bölünmesi | yok | jain2019/wiegreffe2019 en/references.bib'e taşınabilir |
| sec-attention-maliyeti | Qwen3.6 güncellemesi | 30 DeltaNet + 10 tam attention, 2 KV head, ~20 KB/token | config.json tarihi | config'i yeniden kontrol | yok |
| sec-attention-lab | şekil/satır toplamı testi ilk görev | assert'ler (a–d) | sol dolgu + nedensel maske → `nan` | yok | yok |
| bölüm sonu | mülakat §9, Akılda kalması gerekenler, Daha derine 3 grup | — | — | — | figVars tema-duyarlı Plot renkleri; `dx`/`textAnchor` fonksiyon hatası EN'de de varsa düzeltilmeli |

**Sözlük önerileri.** - **Yeni terim önerisi yok.** Kullanılan bütün kenar notu terimleri `en/appendices/glossary.csv`'de var.
- **Yeni eklenen kenar notları:** self-attention, multi-head attention, feed-forward network (FFN), prefill / decode.
- **Bölümde toplam 10 kenar notu var (bütçenin üst sınırı).** Liste: self-attention, multi-head attention, residual connection, layer normalization, feed-forward network, positional encoding, causal mask, KV cache, prefill, mixture of experts.
- Önerilen tek not: glossary.csv'de “puan” (attention score) için TR karşılığı açıkça “puan” olarak yazılırsa, bölümler arası “skor/puan” tutarlılığı sağlanır.

### 08 · Ön Eğitim ve Model Manzarası

| Bölüm ve çapa | Yeni öğrenme hedefi | TR örneği | EN için korunacak ilişki | Yeniden ölçülecek sayı | Görsel ve test |
|---|---|---|---|---|---|
| Açılış / `#sec-on-egitim` | Aynı metnin iki tokenizer'da farklı yer kaplamasını sayıyla açıklamak | “Siparişim teslim edilmiş görünüyor ama paket bende yok.” 55/60/8, 22 vs 14 | Yeni sözlük TR'de büyük, EN'de küçük kazanç | EN cümlesi 13/12 (`tiktoken` 0.13.0) | Şerit SVG |
| `#sec-metin-veri-bpe` | BPE'nin parçaları sıklıkla seçtiğini görmek | evler/eller/gölde/evde, 10 birleştirme | Ekler kökten önce birleşir; seyrek kök öğrenilmez | Gerekmez (deterministik) | BPE SVG + iki derlemli widget |
| `#sec-tokenizer-butcesi` | Kelime başına token ile aynı içerik oranını ayırmak | 8.000 token → ≈6.500 TR içerik | %23 fazla token = %18,7 az içerik | Yok | Şerit SVG |
| `#sec-on-egitim-veri` | Bir sayfanın filtre hunisindeki yolculuğu | Çaydanlık ürün sayfası, fastText'te elenir | İngilizce dil filtresi dışı diller için FineWeb2 | Yok | Yok |
| `#sec-model-manzarasi` | Güncel manzarayı tarihli okumak | 8 satırlı tablo, Aralık 2026 | Bağlam sütunları karşılaştırılamaz (yerel / YaRN) | Kart değerleri yayım anında | Yok |
| `#sec-on-egitim-sezgi` 1. soru | Kazancın dile göre değiştiğini görmek | TR %36, EN %8; Bildirge TR 60→46, EN 33→33 | Kazanç oranı dile bağlı | EN değerleri aynı | Yok |
| `#sec-on-egitim-mulakat` | §9 biçiminde 11 soru | 22/14; 6.500 / 4.040; 59.000–94.000 H100-saat | Ağırlık 16 GB (8B × 2 bayt) | KV 52,4 / 13,1 GB | Yok |

**Sözlük önerileri.** - **byte fallback** (bayt geri dönüşü): sözlükte olmayan karakteri UTF-8 baytlarıyla yazmak. Mülakat 2. soru, gövde.
- **snapshot (Common Crawl)** (anlık görüntü): bölümde sık geçiyor, sözlükte yok.
- **same-content token ratio / tokenizer parity** (aynı içerik oranı): dil karşılaştırmasının ana ölçüsü.
- **YaRN** (konum ölçekleme yöntemi): manzara tablosu ve mülakat 8. soru.
- **grouped-query attention (GQA)** (gruplanmış sorgu attention'ı): sözlükte yok; 7. bölümle ortak.

### 09 · Eğitim Sonrası: Uyarlama ve Hizalama

| Bölüm ve çapa | Yeni öğrenme hedefi | TR örneği | EN için korunacak ilişki | Yeniden ölçülecek sayı | Görsel ve test |
|:--|:--|:--|:--|:--|:--|
| `#sec-egitim-sonrasi` açılış | davranış ile bilgi güncelliği hatasını ayırmak | iade asistanı, 14 → 30 gün, reklamlı cevap | eğitim anı bedeli ile kullanım anı bedelinin ayrımı | yok (kurgusal) | — |
| `#sec-karar-agaci` | eğitimden önce talimat ve erişimi sınamak; bölümde öne alındı | aynı iade sorusu, üç panel | panel 3 (erişim) gün sayısını güncel tutar | yok | yeni üç panelli SVG + radyo alıştırması |
| `#sec-lora` | LoRA tasarrufunu $d \times r$, $r \times k$ ile hesaplamak | 512 × 768 katman, $r=4/16$, başa baş 307 | katman oranı ≠ toplam bellek | yok (aritmetik; kod çıktısı) | “Kendin dene” kodu |
| `#sec-lora` hesaplayıcı | — | — | **hata düzeltmesi**: GiB/GB karışıklığı EN `loraCalc` hücresinde de var (satır ~804: `gib * 1.35 < g`; 7B tam FT'yi 141 GB karta sığdırıyor) | 15,5 / 119,7 / 4,3 GiB | OJS `loraCalc` |
| `#sec-tercih-optimizasyonu` | DPO kaybını sayılarla okumak; GRPO avantajını hesaplamak | β = 0,1 örneği; $G=4$ | “ikisi de düşerken kayıp iyileşebilir” | yok (kod çıktısı) | iki kod bloğu; Aralık 2026 kutusu |
| `#sec-lora-lab` | — | yeniden üretilebilirlik tablosu | EN satır ~1919'daki `Claude outputs/` cümlesi de depoda olmayan bir klasöre atıf yapıyor | yok | — |

**Sözlük önerileri.** - post-training · eğitim sonrası (bölüm başlığı; sözlükte yok)
- reward hacking · ödül istismarı (35. bölüm de kullanıyor)
- KL divergence · KL ıraksaması
- policy (RL) · politika / policy
- advantage (RL) · avantaj
- Bölümün terim bütçesi 10/10 dolu olduğu için bunlar bölümde sözlük kutusu almadı; ilk geçtikleri yerde metin içinde tanımlandılar.

### 10 · Akıl Yürüten Modeller ve Test Anında Hesaplama

| Bölüm ve çapa | Yeni öğrenme hedefi | TR örneği | EN için korunacak ilişki | Yeniden ölçülecek sayı | Görsel ve test |
|---|---|---|---|---|---|
| Açılış, sec-akil-yuruten | Ek süreyi hangi soruya vereceğine karar vermek | Otobüs çizelgesi: tek satır okuma ve iki aktarmalı rota | Tek adımlı soru ile çok adımlı, denetlenebilir soru karşıtlığı | Yok (kurgu), rota.py çıktısı | Yok |
| sec-butceler | Dirseği son artışın bedeliyle bulmak; fiyat ile hızı ayırmak | dirsek.py temsilî eğrisi | Ek doğru başına token; eşik bir iş kararıdır | 17.760 token/ek doğru (ölçümden türetildi) | İki panelli ölçüm eğrisi (SVG), fiyat aracı |
| sec-paralel-hesap | Oylamanın ne zaman yardım edip ne zaman zarar verdiği | oylama.py, rota.py | Doğru cevap en kalabalık tek yanlışı geçmeli; üretmek ve seçmek ayrı | Simülasyon (seed 10) | Oylama aracı (OJS) |
| sec-cot-iki-yol | Benchmark sonucunu örneklem ve bulaşmayla okumak | AIME 30 soru, Wilson yaklaşık 60–89 | Tek sorunun ağırlığı; pass@1 ile cons@k | Yok | Eğitim ve çıkarım maliyeti tablosu |
| sec-akil-yuruten-lab | Gürültü tabanını tekrarlı ölçümle bulmak | Aynı soru kimlikleriyle iki seed | Eşleştirilmiş test ve kimlik bootstrap'i | Okurun kendi koşusu | Yok |

**Sözlük önerileri.** - test-time compute → test anında hesaplama
- reasoning model → akıl yürüten model
- self-consistency → öz tutarlılık (self-consistency)
- majority voting → çoğunluk oylaması
- best-of-N → N içinden en iyi (best-of-N)
- outcome reward model / process reward model → sonuç ödül modeli / süreç ödül modeli
- pass@k → pass@k (k denemede en az bir doğru)
- McNemar test → McNemar testi
- Wilson interval → Wilson aralığı
- knee point → dirsek noktası
- bootstrap (resampling) → bootstrap (yeniden örnekleme). Glossary'de karşılığı bulunamadı.

### 11 · Benzerlik, Kümeleme ve Konu Keşfi

| Bölüm ve çapa | Yeni öğrenme hedefi | TR örneği | EN için korunacak ilişki | Yeniden ölçülecek sayı | Görsel ve test |
|---|---|---|---|---|---|
| 11 açılış `sec-clustering` | Kümelemeyi verilecek işe göre sınamak | "Kutu ezik / ürün ezik" | Aynı yorumlar, farklı ekip, farklı gruplama | yok | yok |
| `sec-kmeans` | Yerel minimumu görmek | 7 temsilî yorum, 3 başlangıç | 1,33'e karşı 4,64 atalet | yok (oyuncak) | OJS adım aracı |
| `sec-noktali-i` sırası | Hata vakası ilk küme sonuçlarının hemen arkasında | 7 numaralı küme | c-TF-IDF ileri atfı | yok | yok |
| getiri başlığı | "Do clusters speed up review?" | 20 / 5.000 yorum kesiti | oracle ile uygulanabilir sıra ayrımı | 20 yorumda gerçek sayım (isteğe bağlı) | OJS kesit + çubuk |
| `sec-kume-adlandirma` | Adın uymadığı üyeyi bulmak | "Ürün kusurları" + kutu ezik | sınır üyesi = düşük silhouette | yok | yok |
| lab | Rastgele okuma kontrol grubu | 1.000 karıştırma | bant dışı = fark | yok | kod |
| alıştırma 9 | İki gruplama | 20 temsilî yorum | 12'ye bağlantı | yok | yok |
| mülakat | 10 soru, §9 biçimi | S8, S9, S10 | karşı örnek sorusu | yok | yok |

**Sözlük önerileri.** - near-duplicate (yakın kopya)
- Jaccard similarity (Jaccard benzerliği)
- locality-sensitive hashing / LSH (yere duyarlı karma)
- union-find (birleşim-bul)
- inertia (atalet)
- adjusted Rand index / ARI (düzeltilmiş Rand indeksi)
- c-TF-IDF
- topic coherence / NPMI (konu tutarlılığı)
- topic model (konu modeli; LDA, NMF)
- triage (triyaj)
- lift (yoğunlaşma oranı, lift)
- UMAP

### 12 · Metin Sınıflandırma

| Bölüm ve çapa | Yeni öğrenme hedefi | TR örneği | EN için korunacak ilişki | Yeniden ölçülecek sayı | Görsel ve test |
|---|---|---|---|---|---|
| `#sec-classification` açılış | Çoğunluk kuralının doğruluğunu ve beklenen kayıpla karar vermeyi baştan tahmin etmek | 1. bölümün kargo mesajı; %30 olasılık, 5'e 1 maliyet → 1,5'e karşı 0,7 | Destek hattı kurgusal, ölçümler ürün yorumları | yok (aritmetik) | — |
| kurulum (12.1) | Karışıklık matrisinden ölçü hesaplamak | Kod 1 (hep memnun ve tf-idf+LR) | 93,68 / 48,37 ve 92,57 / 76,21 | yok | Kod 1 standart kütüphaneyle çalışır |
| metrikler (12.2) | Eşik değişince matris hücrelerini izlemek | Eşik aracında TP/FP/FN/TN | 19 eşik satırının TP/FP/FN değerleri | yok (tablodan türetildi) | OJS eşik aracı, mobilde sınandı |
| maliyetler (12.5) | Eşiği maliyet oranından türetmek ve kalibrasyon şartını görmek | Kod 2 (q* = 1/6); maliyet eğrisi FP + r·FN | Izgara minimumları (r = 1 → 0,25; r = 2 → 0,15 …) | yok | OJS maliyet eğrisi |
| yeni 12.11 (TR `#sec-siniflandirma-cok-sinif`; EN'de karşılığı yok) | İkili düzenin çok sınıfa taşınması | kargo/hasar/iade/fatura yönlendirmesi | Eşik → sınıf başına karar ve "insana gönder" kuralı | yok | — |
| araçlar (12.12) | Yeni proje için araç seçimi | 9 araçlık tablo, sürümler 20.12.2026 | Sürüm tarihi | PyPI sürümleri | — |
| mülakat | §9 biçimi, 10 soru | 6, 7 ve 10. sorular yeni | Huyen 7.2/7.3 soru numaraları | yok | — |
| özet | Sonuç tablosunda ölçüm kümesi sütunu | test / 2.000 altörneklem / zamanlama | 10.000 test ile 2.000 altörneklem tek sıralamada birleştirilmez | yok | — |

**Sözlük önerileri.** - **reliability diagram** · güvenilirlik diyagramı. Bölümde 7 kez geçiyor, glossary.csv'de yok.
- **Platt scaling** · Platt ölçeklemesi. CSV'de yalnız notlarda geçiyor.
- **paired bootstrap** · eşleştirilmiş bootstrap. LLM ve kesişim kısımlarının ana istatistik aracı.
- **SMOTE** · sentetik azınlık aşırı örneklemesi.
- **learning curve** · öğrenme eğrisi.
- **conformal prediction** · konformal tahmin (araç tablosunda `mapie`).
- **oracle (test-tuned upper bound)** · oracle; test üzerinde ayarlanmış, yalnız pişmanlık ölçmeye yarayan üst sınır.

### 13 · Dizi Etiketleme ve Bilgi Çıkarma

| Bölüm ve çapa | Yeni öğrenme hedefi | TR örneği | EN için korunacak ilişki | Yeniden ölçülecek sayı | Görsel ve test |
|---|---|---|---|---|---|
| 13.1 `kurulum` | Karakter, kelime, alt kelime ve bayt aralığını ayırmak | *Deniz, Ankara Üniversitesi'ne başvurdu.* `[7,26)` + ek `[26,29)`, kelime `[2,4)`, bayt `(7,27)` | Ek kurum adının dışında ama derlem sözcüğünün içinde; bayt aralığı ilk ASCII dışı harfte ayrışır | Yok (temsilî; EN cümlesinde aralıkları yeniden hesapla) | Kod A |
| 13.2 `bio` | Kod çözücü seçimini açıkça yapmak | `O I-ORG I-ORG`; *Merkez Bankası* greedy/Viterbi | Tablonun üçüncü satırı kısıtlı Viterbi (I→B onarımı hoşgörülüyle aynı) | Yok | Kod B, seqeval eşdeğerlik testi |
| 13.3 `hizalama` | Parçalanan sözcüğün etiketini ilk alt kelimeye yazmak | Yeni dört adresli SVG | Taralı `-100`, `word_ids()` satırı | Yok (alt kelime satırı temsilî) | Yeni SVG |
| 13.4 `metrikler` | Sınır kaymasını üç ölçüyle puanlamak | 0,83 / 0,80 / 0,50 | Elle tablo → kod → araç sırası | Yok | Yeni OJS sınır aracı |
| 13.6 `encoder` | Bütçe eğrisini ölçüye göre okumak | 5.000 (span F1) ve 2.000 (doğruluk) kesişimleri | Doğruluk kararı erken verir | Yok (aynı veriler) | `budgetCross`, dar ekran etiketi |
| 13.7 `denetim` | Sızıntı kuralını uygulamak | Temsilî iki bölme, 1/2 | Gerçek %13,06 tablosu aynen | Yok | Kod F; %13,06 kutusundan `pre` çıkarıldı |
| 13.8 `llm` | Boş kalması gereken alanı ölçmek | Sipariş mesajı; `TR-42` uydurulmuş | Nullable zorunlu alanlar; uydurulan alan oranı ve dayanaksız değer oranı tanımları | Yok (temsilî çıktı) | JSON Schema + kod D |
| Sıra | — | — | bio, hizalama ve metrikler öne; denetim baseline ve encoder'dan sonra | — | EN'de çapa ekleri yoksa yalnız sıra |
| 13.5 `baseline` | — | `istitle()` ekli adlarda False | Kesme işaretli dillerde özniteliğin boşluğu | EN'de etkisi farklı (kesme işaretli ek yok) | Kod E |

**Sözlük önerileri.** - Bölümde 10 terim kutusu var (sınır dolu): NER, token classification, BIO, CRF, Viterbi, span-level F1, gazetteer, nested entity, relation extraction, entity linking.
- Kutu açılamayan ama sözlüğe önerilen terimler:
  - **constrained decoding** (kısıtlı kod çözme);
  - **subword alignment** (alt kelime hizalaması);
  - **hallucinated field rate** (uydurulan alan oranı): metinde karşılığı olmayan, boş kalması gereken alanların doldurulma oranı.

  Bu üçü düzyazıda Türkçe karşılığı ve parantezle tanımlanıyor.

### 14 · Özetleme

| Bölüm ve çapa | Yeni öğrenme hedefi | TR örneği | EN için korunacak ilişki | Yeniden ölçülecek sayı | Görsel ve test |
|---|---|---|---|---|---|
| sec-summarization açılışı | tek cümle seçmek bağlamı keser; yeniden yazmak olumsuzluk düşürüp ekleme yapabilir | TR-42 destek konuşması c1–c5, Özet B / Özet C | c2 tek başına talebi kapattırır; B: 1 destekli, 1 çelişen, 1 kaynaksız iddia | yok (kurgusal) | öğrenme hedefleri, kısa yol, yöntem notu |
| sec-…-rouge girişi | ROUGE'u adlandırmadan önce kelime kesişimiyle sezgi; elle P/R/F1 | bakan/banka A ve B, küme kesişimi bloğu | A 3 ortak kelime / B 0; A: R-1 0,75, R-2 0,67, R-L 0,75 | EN cümleleriyle yeniden hesapla | Python bloğu + çıktı |
| sec-…-rouge (İkinci şikâyet) | ön ek normalleştirmesi olumsuzluğu silebilir | satılmayacağını / satılacağını | yüzey 0,75 → ön ek 1,00 | EN'de olumsuzluk ayrı kelime; ilişki zayıflar, örneği uyarla | `OnEkTokenizer` bloğu |
| sec-…-rouge (Üçüncü şikâyet) | puan ile doğruluk ayrımını kendi metniyle denemek | 5 hazır örnek, D/E TR-42 devir notu | C ön ekte tam puan; D 0,78 yanlış / E 0,11 doğru | EN örnekleriyle yeniden hesapla | ROUGE aracı (`rougeCases`, `rougeLib`), önce tahmin |
| sec-…-rouge (Birinci şikâyet) | tokenizer aracında hazır örnek + uç durum | haber, müşteri mesajı, ASCII, büyük harf | ASCII metinde sorun yok; `YANDI`→`yandi` | EN'de bu araç yalnız örnek olarak anlamlı | tokenizer aracı |
| sec-…-long-documents | kural ve istisna farklı parçada kalınca hangi hat kaybeder | iade koşulları §1 / §5 | kırpma görmüyor, map-reduce bağlamayabiliyor, refine bağlıyor | yok | SVG etiketleri + "en kısa özeti yaz" kutusu |
| sec-…-faithfulness | her iddiayı kaynak cümleye bağla; içsel/dışsal | Özet B i1–i3 ↔ c1–c5 | i1 destek, i2 çelişki (içsel), i3 kaynaksız (dışsal) | yok | yeni SVG; halüsinasyon terim kutusu |
| sec-…-production | şema + kimlik/sayı denetimi biçimi sınar, anlamı sınamaz | kanıt kimlikli 5 iddia | 3. iddia geçer ama yanlış; 4 kimliksiz; 5 "50" kaynaksız | yok | Python bloğu + çıktı |
| bölüm sonu | mülakat §9 (10 soru), sezgi 7, alıştırma 8 (duyuru), Daha derine 3 grup | kargo duyurusu d1–d4 | genel kural istisnayı kapsamamalı | — | 6 yeni bib anahtarı en/references.bib'e taşınabilir |

**Sözlük önerileri.** - Yok. Kullanılan 8 terim kutusunun hepsi glossary.csv'de mevcut (ROUGE, faithfulness (to source), extractive summarization, abstractive summarization, coverage / density, lead-3, hallucination, LLM-as-judge).

### 15 · Makine Çevirisi

| Bölüm ve çapa | Yeni öğrenme hedefi | TR örneği | EN için korunacak ilişki | Yeniden ölçülecek sayı | Görsel ve test |
|---|---|---|---|---|---|
| sec-machine-translation açılışı + değerlendirme | yüzey eşleşmesi ≠ anlam korunması | *The train will not stop in Ankara* → *duracak* / *durmadan geçecek* | kritik hatalı A, doğru B'den yüksek puan alıyor (BLEU 35,36 > 23,64; chrF 75,72 > 72,07) | EN'de hedef dil farklıysa (ör. EN→DE) yeniden hesapla | olumsuzluk SVG'si; difflib "Kendin dene" |
| değerlendirme, ileri kutu | derlem BLEU'su tek cümleden tahmin edilemez | aynı hata 1/5/5 cümlelik derlemlerde | −64,64 / −6,40 / −7,64 | dil değişirse yeniden | kod + çıktı |
| BLEU aracı (bleu* hücreleri) | hazır örnekler, exp yumuşatma, ✓/✗ işaretleri | 4 hazır örnek | sacrebleu ile birebir eşleşme | yok | JS çekirdeği EN'e aynen taşınabilir |
| sec-...-attention | kelime hizalaması → darboğaz → attention | *not* → *-ma-* hizalama tablosu | önce somut hizalama, sonra mimari | yok | tablo |
| sec-...-decoding | greedy ile ışın araması; arama model olasılığını hedefler | temsilî ağaç | 0,1485 / 0,324 | yok (temsilî) | stdlib kodu |
| sec-...-turkish (başlık) | genellemeyi deneyle sınırla | bozma deneyi | BLEU/chrF oranı ≈4,9 ve ≈2,4 | yok | iyileştirilen SVG |
| sec-...-llm | kod/sayı/olumsuzluk koruması | TR-42 destek mesajı | A/B/C denetim sonucu | yok | `re` kodu |
| bölüm sonu | mülakat §9 (11 soru), 10 alıştırma, 8 sezgi kutusu, Daha derine 3 grup | — | — | — | — |

**Sözlük önerileri.** - **Yeni terim önerileri:**
  - word alignment = kelime hizalaması. Sözlükteki "alignment" (model hizalaması) ile karıştırılmamalı; bu yüzden bölümde kenar notu açılmadı.
  - encoder–decoder = kodlayıcı–kod çözücü
  - greedy decoding = greedy (açgözlü) kod çözme
  - length penalty = uzunluk cezası
  - quality estimation = kalite kestirimi
  - MQM (Multidimensional Quality Metrics)
  - critical error = kritik (anlam) hatası
  - sentence-level vs corpus-level BLEU = cümle düzeyi / derlem düzeyi BLEU
- **Bölümdeki 8 kenar notu** (bütçe 10): BLEU, chrF, COMET, beam search, benchmark contamination, back-translation, translate-train, translate-test. Hepsi glossary.csv'de var; `check-glossary-use` temiz.

### 16 · Türkçe ve Morfolojik Olarak Zengin Diller

| Bölüm ve çapa | Yeni öğrenme hedefi | TR örneği | EN için korunacak ilişki | Yeniden ölçülecek sayı | Görsel ve test |
|:--|:--|:--|:--|:--|:--|
| 16 açılış, `#sec-turkish-nlp` | harf eşlemesini ek ve tokenizer sorunundan ayırmak | ISPARTA/İZMİR `lower()` | kelimede ek yokken bile arama kayboluyor | yok (deterministik çıktı) | üç katmanlı SVG; `ascii()` çıktısı |
| normalizasyon | aramada tek kuralın herkesi bulmaması | şube araması, `katla`, *dış*/*diş* | birincil Türkçe kural + ikincil ı/i kanalı | yok (temsilî) | çalıştırılmış kod |
| normalizasyon aracı | NFD girdisini görmek | `trCaseNfd` anahtarı | NFD'de `İ` = `I` + U+0307 | yok | OJS |
| erisim | gövdeleme harf sorununu çözmez | `İstanbul'daki`/`Isparta'ya` çiftleri | küçültme gövdelemeden önce | yok (temsilî) | çalıştırılmış kod |
| lab | olumsuzluğu metrik görmüyor | *edildi*/*edilmedi* ROUGE-1 0,67; *bugün* bölünmesi 0,75 | kusursuz tahmin testi yetmez | rouge-score sürümüyle | çalıştırılmış kod |
| mülakat | §9 biçimi, 11 soru | kargo şubesi, e-ticaret indeks alanları | soru ve alanlar | yok | yok |

**Sözlük önerileri.** - **locale** / yerel ayar: dil ve bölgeye bağlı biçim ve harf eşleme kuralları; `str.lower()` yerelden bağımsız.
- **combining character** / birleşen işaret: kendi başına yer kaplamayan, önceki harfe eklenen işaret (U+0307).
- **case folding** / büyük-küçük harf katlama: karşılaştırma için harf ayrımını kaldırma; `casefold()` yerele duyarlı değil.
- **morphological disambiguation** / morfolojik belirsizlik giderme: olası çözümlemelerden bağlama uygun olanı seçmek.
- **morphological analysis** / morfolojik çözümleme: glossary'de yok, eklenmesi önerilir.

### 17 · Prompting ve Bağlam İçi Öğrenme

| Bölüm ve çapa | Yeni öğrenme hedefi | TR örneği | EN için korunacak ilişki | Yeniden ölçülecek sayı | Görsel ve test |
|---|---|---|---|---|---|
| Açılış / `#sec-prompting` | Bir isteğin modele hangi kararları bıraktığını görmek | “Bu yorumu değerlendir.” v1/v2, “Kargo hızlı geldi ama ürün iki gün sonra bozuldu.” | Odak soru: puanı model mi prompt'un yazılışı mı değiştirdi | Yok (temsilî) | SVG 1 (sol/sağ kararlar) |
| Şartname bölümü | Biçim, şema ve içerik denetimini ayırmak; “geçti ≠ doğru” | `TR-42` şartnamesi + 3 katmanlı denetleyici | Kayıt ile müşteri beyanı ayrımı özet kuralında | Yok (temsilî, deterministik) | Kod bloğu |
| ICL bölümü | Bağlam ile ağırlık ayrımı; geçmiş yeniden eklenirse etki geri gelir | Tek örnekli v2 | ICL gloss'unda “kalıcı eğitim” izlenimi verilmemeli | Yok | SVG 2 |
| Ölçüm bölümü | Prompt etkisini örneklem değişiminden ayırmak | “Hangi değişken sabit?” tablosu | Bölüm 12 sayılarını 17'de tekrarlamama kararı | Yok | Tablo |
| Ölçüm bölümü | 2×2 eşleştirme; eşit doğrulukta düzelen/bozulan kayıtlar | 103/32/10/5 (103 ve 5 türetilmiş) + 6 yorumlu temsilî veri | McNemar yalnız 42 ayrışmaya bakar | 104 oybirliği doğruluğu, permütasyon testi, Cochran Q | SVG 3 (dört hücre) + OJS 2×2 aracı |
| Ölçüm bölümü | Wilson aralığı için atıf | `@wilson1927probable`, `@mcnemar1947note`, `@barmanbay2020turkishreviews` | EN'de atıfsız geçen yöntemler | Yok | Yok |
| Değerlendirme bölümü | Sürüm + şablon özeti + hata günlüğü | `duygu/v4`, özet `81ec1418e971` | Ayrıştırılamayan cevap sessizce sınıflanmaz | Yok (deterministik) | Kod bloğu |
| Daha derine | Multi-prompt değerlendirme, ayrılmış küme | `@mizrahi2024state`, `@perez2021true`, `@khattab2023dspy` (tr/references.bib) | EN bib'e taşınabilir | Yok | Yok |
| Mülakat | §9 biçiminde 11 soru | Mülakat 11: karşı örnek isteyen karar sorusu | Şirket atfı yok | Yok | Yok |

**Sözlük önerileri.** - Gerekmedi: kullanılan 8 terim glossary.csv'de var. Öneri (isteğe bağlı): `paired comparison / eşleştirilmiş karşılaştırma` ve `label bias / etiket yanlılığı` terimleri birden çok bölümde (12, 17, 18, 22) geçiyor; sözlüğe eklenirse 17'de kutu açılabilir.

Not: Hiçbir dosya, PDF, veri kümesi veya model indirilmedi; hiçbir model ya da ücretli API çağrılmadı. Bağlantılar yalnız HEAD isteğiyle doğrulandı.

### 18 · Kod Çözme ve Yapılandırılmış Çıktı

| Bölüm ve çapa | Yeni öğrenme hedefi | TR örneği | EN için korunacak ilişki | Yeniden ölçülecek sayı | Görsel ve test |
|---|---|---|---|---|---|
| Açılış / `#sec-cozumleme` | Sözdizimi, alan tipi ve alan doğruluğunu üç ayrı test olarak kurmak | “İki bilet istiyorum.” → `{"adet": 20}`; üç kusurlu çıktı + `true` | Ayrıştırıcı ve düşük sıcaklık `20`'yi yakalamaz; bool ⊂ int tuzağı; Türkçe `İ` tuzağı EN'de “locale-aware lowercasing” notuna dönüşebilir | Yok (temsilî, deterministik) | Python bloğu + tablo |
| `#sec-cozumleme-ornekleme` | Logit → softmax'ı üç adayla hesaplamak; sıcaklık ile maskeyi ayırmak | `2` / `20` / `"` logit'leri 2,0 / 1,2 / 0,7 | Top-p τ = 2'de tırnağı geri alır; maske tırnağı sıfırlar, `20`'yi sıfırlamaz (%40,1) | Yok (temsilî) | Python bloğu + “Üç katman, üç ayrı iş” tablosu |
| Örnekleme aracı | Kütlenin nereye gittiğini önce tahmin edip sonra görmek | Bilet senaryosu (12 aday, 4 grup) + açık uçlu cümle | Maske düğmesi yalnız bilet senaryosunda; grup kütle tablosu | Yok (temsilî); Alıştırma 2 cevapları 0,75 / 0,95 | OJS, 375 px ve koyu tema |
| `#sec-cozumleme-kisitli` | Hangi aşamanın `20`'yi eleyebileceğini söylemek | Üç aşamalı şekil; TR-42 uydurma vakası | Uydurulan alan oranının paydası yalnız kodsuz mesajlar (2/3 ≠ 2/5) | İki model tablosu değişmedi | Yeni SVG (400×504) + Python bloğu |
| `#sec-cozumleme-arac-arg` | Yürütmeden önceki beş denetimi sıralamak | `bilet_al` çağrısı; `minimum/maximum` | Aralık 20'yi eler, 3'ü elemez; onay/yetki ajan güvenliği bölümünde | Yok | — |
| `#sec-cozumleme-akis` | Kısmi ayrıştırmayı tamamlanmış sonuçtan ayırmak | “yirmi bilet” akışı, naif onarım 2 okur | Sayı alanı ayraçla kesinleşir | Yok (temsilî) | Python bloğu |
| Mülakat / Sezgi / Alıştırma | 10 soru, 8 sezgi, 6 alıştırma | S2, S5, S7, S9; Sezgi 2 ve 5; Alıştırma 3 ve 4 | §9 biçimi; şirket adı yok | Yok | — |

**Sözlük önerileri.** - **logit** (logit): softmax'tan önceki ham puan. Bölümde sık geçiyor, glossary'de yok.
- **softmax** (softmax), **greedy decoding** (açgözlü kod çözme), **top-p / nucleus sampling** (top-p / çekirdek örnekleme): glossary'de yok. softmax 6. ve 7. bölümde, greedy 6. bölümde de geçiyor; top-p yalnız bu bölümde.
- **grammar-aligned decoding** (gramerle hizalanmış kod çözme).
- **fabricated field rate** (uydurulan alan oranı): 1. ve 18. bölümde kullanılıyor; tanım için paydaya dikkat.
- **incremental parsing** (artımlı ayrıştırma) ve **streaming** (akış).
- **JSON mode** (JSON kipi) / **strict schema adherence** (şemaya sıkı uyum): ayrım 18.4'te.

### 19 · Erişim: Üretimden Önce Arama

| Bölüm ve çapa | Yeni öğrenme hedefi | TR örneği | EN için korunacak ilişki | Yeniden ölçülecek sayı | Görsel ve test |
|---|---|---|---|---|---|
| Açılış / `#sec-erisim` | Sorgu türüne göre sözcüksel ya da yoğun erişimi seçmek | "TR-42 paketim nerede?" / "Kargom gelmedi" | Kod tam eşleşme ister, dert anlam yakınlığı ister | Yok | — |
| `#sec-erisim-aileler` | Küçük derlemde iki sıralamayı karşılaştırmak | Kütüphane derlemi K1–K9; 4 sorgu | K6 sözcüksel tuzak; K7 anlamsal yakın ama ilgisiz; K1/K2 çatışmasını sıralama çözmez; kod sorgusunda yoğun uzay K8/K9'u ayıramaz | EN'de İngilizce derlem ve gövdeleyiciyle (Snowball English) BM25 puanları yeniden hesaplanmalı | Python blok 1–2 + OJS karşılaştırma aracı |
| `#sec-erisim-metrikler` | Elle isabet/recall/RR/nDCG hesaplamak; tek ilgili belge varsayımını görmek | Tek ilgili (K2) ve dereceli (K2 = 2, K3 = K4 = 1) yargı | Tek ilgili belgede recall@k = hedef-isabeti@k | EN derlemiyle yeniden çalıştırılmalı | Python blok 3 |
| `#sec-erisim-sonuclar` | Birleştirmenin güçlü sisteme kaybını en öğretici bulgu olarak okumak | -32,8 / -46,8; kütüphane RRF örneği | Ortak orta sıradaki tuzak doğru belgeyi geçer; RRF ortak hatayı düzeltmez | Deney tabloları değişmedi; kütüphane RRF sayıları EN derleminde yeniden | Yeni SVG (560×384) + Python blok 4 + RRF aracı (tahmin düğmeli) |
| `#sec-erisim-ann` | `nprobe` ile komşu yakalama ve taranan pay ilişkisini görmek | Sentetik 50.000 × 64, 256 hücre | Kalite tam aramaya göre ölçülür | Dilden bağımsız; aynı kod aynı çıktıyı verir | Python blok 5 |
| `#sec-erisim-depolama` | Yürürlük süzgecini depo kararına bağlamak | K1'e geçerlilik üstverisi | Süzgeç aday kümesini değiştirir, puanları değil | pgvector sürüm bilgisi (1.0.0) | — |
| Sezgi / Mülakat / Alıştırma | 8 sezgi, 11 mülakat sorusu, 10 alıştırma | Sezgi 7–8; S1, S7, S8, S10, S11; Alıştırma 1, 9, 10 | §9 biçimi; şirket adı yok | Yok | — |

**Sözlük önerileri.** - Yeni terim yok. Üç yeni sözlük kutusu (BM25, stemming, vector database) `en/appendices/glossary.csv`'deki mevcut girdileri kullanıyor.
- İsteğe bağlı öneri: "hedef-isabeti@k (success@k)" metinde sık geçiyor; ileride sözlüğe eklenebilir (`success@k` → `hedef-isabeti@k`).

### 20 · Erişimle Zenginleştirilmiş Üretim (RAG)

| Bölüm ve çapa | Yeni öğrenme hedefi | TR örneği | EN için korunacak ilişki | Yeniden ölçülecek sayı | Görsel ve test |
|---|---|---|---|---|---|
| Açılış / `#sec-rag` | Yanlış cevapta kanıtın ilk kaybolduğu aşamayı bulmak | “Kütüphane cumartesi kaçta kapanıyor?”, K1–K8 | Aynı yanlış cevap (eski belgeye dayalı, kaynaklı) üç nedenden doğar | Yok (temsilî) | Derlem tablosu |
| `#sec-rag-pipeline` (TR `#sec-rag-hat`) | Kapsamı aday listesinde ve bağlamda ayrı ölçmek; destek ve güncelliği ayrı denetlemek | Destek denetimi kodu (4 cevap) | “Sadakat 1,0 ama yanlış” ilişkisi; sayı eşleşmesi ilişkiyi doğrulamaz | EN derlemiyle kod çıktısı yeniden üretilmeli | SVG 1 (merdivenli), Python 1 |
| `#sec-rag-chunking` (TR `#sec-rag-parcalama`) | Sınırın istisnayı kuraldan koparmasını görmek; $L \le o+1$ | K8 ve OJS aracı | Hata boyutla tek yönlü değişmez; küçük örtüşme kısa istisnayı onarır | İngilizce K8 ve gövdeleyiciyle BM25 sıraları yeniden hesaplanmalı; ilk 5 harf kuralı İngilizcede değişir | OJS, Python 3 |
| `#sec-rag-chunking` (ölçüm) | On bir parçalamadan tek kazanan çıkmadığını okumak | XL-Sum Türkçe tablosu (aynen) | Aralık okuması: A'da 6, B'de 8 yapılandırma en iyinin aralığında | Yok | SVG 2 |
| `#sec-rag-failures` (TR `#sec-rag-kusurlar`) | Kanıtı elle verip aday listesi ile bağlamı karşılaştırmak; çelişen belgeler | `ilk_bozulan`, dört iz | Tek tekrar neden kanıtlamaz; çoklu kanıt ayrı izlenir | Yok (temsilî) | Python 2 |
| `#sec-rag-longcontext` (TR `#sec-rag-uzun-baglam`) | Değişiklik yok, yalnız etiket ve sıra | İğne testi | Ölçüm etiketi; yorum kapalı kutuda | Yok | — |
| Mülakat, alıştırmalar | 11 soru / 8 alıştırma (Teslim + ölçüt) | Kütüphane ve karşı örnek soruları | İlk soru gündelik, son soru karşı örnek | Yok | — |

**Sözlük önerileri.** - Bu bölümde 9 terim kutusu var: chunk, cross-encoder, recall-k, grounding, abstention, prompt-injection, lost-in-the-middle, prompt-caching, faithfulness. Hepsi mevcut sözlük terimleri.
  - `scripts/tr-terms.sh` `faithfulness` slug'ını “NOT IN GLOSSARY” diye işaretliyor, çünkü sözlükteki ad “faithfulness (to source)”. Bölüm 14 ve 22 de aynı `gloss-faithfulness` slug'ını kullanıyor. Kitap genelinde bir slug eşlemesi ya da sözlüğe takma ad eklenmesi önerilir.
- **Önerilen yeni terimler:**

  | İngilizce | Türkçe |
  |---|---|
  | evidence coverage | kanıt kapsamı |
  | knowledge conflict | bilgi çatışması |
  | negative rejection | olumsuz ret |
  | citation recall / citation precision | atıf duyarlılığı / atıf kesinliği |
  | small-to-big (parent-document) retrieval | küçükten büyüğe erişim |
  | contextual retrieval | bağlamlı erişim |

### 21 · Çok Modlu Modeller

| Bölüm ve çapa | Yeni öğrenme hedefi | TR örneği | EN için korunacak ilişki | Yeniden ölçülecek sayı | Görsel ve test |
|---|---|---|---|---|---|
| Açılış / `#sec-multimodal` | Okuma hatasını bağlamdan tamamlamadan ayırmak; üç cevap türü | Otobüs bileti “18:40” → “18:10” (temsilî) | “Alan yok” (belge hakkında) ≠ “okunamıyor” (algı hakkında) | Yok (temsilî) | SVG “Aynı bilet, dört sürüm” |
| `#sec-multimodal-tokens` | Etkin yazı yüksekliğini hesaplamak | `K2` panosu: 28 px → 6,2 px; kırpım 25,1 px | Başlık “How does a document page enter the model?” | Yok (deterministik kod) | Kod bloğu; Şekil 1 tek yama yolu |
| `#sec-multimodal-ocr` | Kontrollü dizgiden gerçek fotoğrafa genelleme sınırı | “Bu sayfalar kontrollü dizgidir” paragrafı | Ölçüm tablosu ve sayılar aynen | Gerçek kamera fotoğraflarıyla merdiven | OJS merdiven: önce tahmin, tolerans, koyu tema düzeltmeleri |
| `#sec-multimodal-hallucination` | Tek değişkenli kontroller; kapsama / doğruluk / uydurma | Dört kontrol tablosu, `puanla`, Model 1–3 aracı, `K2` pano tablosu | 90/90 ve 11 px'te tekrar edilmemiş kontrol | 11 px yokluk tekrarı; E ve C koşuları | Yeni OJS aracı; Şekil 2 “doğru cevap” satırları |
| `#sec-multimodal-choosing` | İşi transkripsiyon / görsel soru / güvenlik olarak ayırmak | `TR-42` etiket + teslim fotoğrafı | Görüntüdeki metin güvenilmeyen girdi | Yok | Yok |
| Lab | Cevabı bilinen sentetik kontrol sürümleri; yazı tipi kapsamı | Pillow bilet kodu; varsayılan fontta 12 Türkçe harf eksik | Yazı tipi kapsamını ölçmeden “dil hatası” raporlamama | Yok (deterministik) | Kod bloğu |
| Atıflar | Yeni kaynaklar | `bai2025qwen25vl`, `chen2024right`, `li2023evaluating`, `liu2024improved`, `liu2024ocrbench`, `radford2023robust` (tr bib) | EN bib'e taşınabilir | Yok | Yok |
| Mülakat / alıştırmalar | §9 biçiminde 11 soru; 8 alıştırma Teslim + Başarı ölçütüyle | Mülakat 5, 10, 11 | Şirket atfı yok | Yok | Yok |

**Sözlük önerileri.** - Gerekmedi: kullanılan 8 terimin hepsi glossary.csv'de var. İsteğe bağlı öneri: `coverage / kapsama` (çekimserlikle birlikte 18, 21, 22'de geçiyor) ve `character error rate (CER) / karakter hata oranı` (15 ve 21) sözlüğe eklenirse bu bölümde kutu açılabilir. `optical character recognition (OCR)` girdisindeki “özel motor görünür biçimde arızalanır” ifadesi, bu bölümün “OCR motorları da makul değiştirmeler yapabilir” vurgusuyla tam örtüşmüyor; sözlük güncellenirken bakılabilir.

Not: Hiçbir dosya, PDF, görüntü, veri kümesi veya model ağırlığı indirilmedi; hiçbir model ya da ücretli API çağrılmadı. Bağlantılar yalnız HEAD isteğiyle doğrulandı. Pillow ile üretilen sentetik biletler yalnız scratchpad'de; kitaba raster görsel eklenmedi. git işlemi yapılmadı.

### 22 · LLM Sistemlerini Değerlendirmek

| Bölüm ve çapa | Yeni öğrenme hedefi | TR örneği | EN için korunacak ilişki | Yeniden ölçülecek sayı | Görsel ve test |
|---|---|---|---|---|---|
| `sec-llm-degerlendirme` (açılış) | aynı doğruluk, farklı hata örtüşmesi | iki özetleyici, 100 haberde 90/90 (temsilî) | toplam doğruluk madde düzeyindeki örtüşmeyi göstermez | yok (temsilî) | SVG 1 (iki 2×2), kod bloğu |
| `sec-llm-degerlendirme-boyut` | hesaptan önce kabul edilebilir hata ve önemli farkı yazmak | %90→%95; Wilson [2,2, 11,2]; 435 / 186–438 | karar → hesap sırası; 60 haberlik denetim pilot | yok (hesap) | boyutlandırma aracında tasarım/ayrışma girdileri; örtüşme aracı |
| `sec-llm-degerlendirme-kurma` | RAG cevabında desteklenen / yanlış / eksik bilgiyi ayrı puanlamak | kütüphane K1–K4, C1–C4 (temsilî) | kaynağa sadakat ≠ doğruluk | yok (temsilî) | rubrik kodu |
| `sec-llm-degerlendirme-hakem` | tutarlılık ile doğruluğu ayırmak | 50 haber: %90 tutarlı, %60 insanla uyum (temsilî) | gerçek denetimin dört ölçümü insan etiketine göre doğruluk değil | hakem–insan uyumu (veri yayımlanırsa) | SVG 2 Wilson bıyıklarıyla |
| `sec-llm-degerlendirme-raporlama` | kümelenmiş bootstrap | 60 haber × 2 hüküm (temsilî) | örnekleme birimi = kümelenme düzeyi | yok | bootstrap kodu |
| `sec-llm-degerlendirme-lab` | ayar dilimi / ölçüm dilimi | 20 + 50 madde | hakem ayarı ile nihai ölçüm ayrı veride | yok | — |

EN baskıdaki çalışmayan `scores` bootstrap bloğu ve görünmeyen `ln-dash` çizgisi aynı hatayı taşıyorsa orada da düzeltilmeli.

**Sözlük önerileri.** - McNemar test · McNemar testi (eşleştirilmiş iki sistemi yalnız ayrışan maddelerden karşılaştıran kesin test)
- discordance rate / discordant pairs · ayrışma oranı / uyumsuz çiftler
- paired design · eşleştirilmiş tasarım
- Wilson interval · Wilson aralığı
- cluster bootstrap · kümelenmiş bootstrap
- rubric · rubrik (maddeye özgü evet/hayır kontrol listesi)
- self-preference bias · kendini kayırma yanlılığı

### 23 · Ajan Anatomisi: Döngü, Durum ve Denetim

| Bölüm ve çapa | Yeni öğrenme hedefi | TR örneği | EN için korunacak ilişki | Yeniden ölçülecek sayı | Görsel ve test |
|:--|:--|:--|:--|:--|:--|
| giriş / `sec-agent-anatomy` | turu öneri, yürütme, gözlem, bitiş olarak ayırmak | “Yarın kütüphanede iki kişilik boş oda bul.” | found ≠ booked; “booked” yalnız kayıt numarası + sorgu ile | yok (temsilî) | — |
| `-dongu` | sahte araçlarla çalışan döngü | `oda_ara` / `oda_ayir` / `rezervasyon_sorgula`, seed 13 | onay kapısı çalışma zamanında; idempotency anahtarıyla tek kayıt | yok; kod çalıştırılır | Şekil 1 (5 sütun × 6 tur), üç kod çıktısı |
| `-dongu` alt kısım | çıkışı koşula çevirmek | sabit “model çıktısı” listesi | doğrulanmamış “ayrıldı” reddi, `ONAY_GEREKLI`, tekrar sınırı | yok | kusurlu model çıktısı |
| `-durum` | neyin saklandığını söylemek | `durum` sözlüğü | konuşma durumu ≠ dış durum (takvim) | yok | — |
| `-bozulma` | ölçümü tahminle okumak | — | tahmin önce, eğri sonra | ölçüm aynen (n = 25) | OJS tahmin akışı; Şekil 2 viewBox ≤ 760 |
| `-karar` | dallanma ölçütü | form vs serbest metin oda isteği | form → hat; serbest metin → kısıtlı döngü + onay | yok | — |
| `-lab` Adım 6 | durma testi | `durma_nedeni` | onaysız yazma sızıntısı için `assert` | yok | test çıktısı |

**Sözlük önerileri.** - Yok. Eklenen iki terim kutusu (`tool call` → araç çağrısı, `idempotency`) glossary.csv'de mevcut.
- İsteğe bağlı aday: “onay kapısı” (approval gate) bölümde terim kutusu olmadan kullanılıyor; 24 ve 37 de kullanıyorsa ortak terim olabilir.

### 24 · API Tasarımı Olarak Araç Tasarımı

| Bölüm ve çapa | Yeni öğrenme hedefi | TR örneği | EN için korunacak ilişki | Yeniden ölçülecek sayı | Görsel ve test |
|---|---|---|---|---|---|
| Açılış / `sec-arac-tasarimi` | açıklama seçimi yönlendirir, yetkiyi kod verir | “Cuma için oda bak”, `oda_ara`/`oda_ayir` v1/v2 | read vs write tool, description vs runtime gate | yok (temsilî) | yeni dal SVG'si (4 dal + yan etki sütunu) |
| `-sema` “Aynı istek, iki ayrı hata” | yanlış araç ile yanlış girdiyi ayırmak | `tarih="cuma"`, `sube="Merkez Kütüphane"` | user vocabulary vs API vocabulary; invented values | yok | tablo: hata / şemada / kodda |
| `-sema` “Enum: şemaya yazmak…” | görünür / zorlanmış / doğrulanmış / yetkilendirilmiş | `jsonschema` ile `oda_ayir` şeması | ölçülen enum zorlanmamıştı; strict kip ≠ doğru değer; null + `EKSIK_ALAN` | yok | çalıştırılabilir kod (çıktı birebir) |
| `-hatalar` hata türü tablosu | hata türüne göre güvenli sonraki adım | `CAKISMA` / `ZAMAN_ASIMI` / `ONAY_GEREKLI` | retry only with same key; never “booked” before record check | yok | `oda_ara` kodu |
| `-sonuclar` “Açıklama yetki vermez” | onay kapısı ve idempotency kodda | `oda_ayir` altı satır | key check before conflict check | yok | çalıştırılabilir kod |
| `-degerlendirme` | dört eksen: seçim, argüman, toparlanma, etki | “yalnızca bak” istekleri | etkiyi son durumdan ölçmek | yok | tablo |
| OJS araçları | önce tahmin, sonra ölçüm | iki widget | ölçülen sayılar aynen | yok | CSS değişkenli HTML çubuklar (Plot yerine) |

**Sözlük önerileri.** - Bu bölümde yeni terim eklenmedi.
- İki yeni terim kutusu sözlükte zaten var olan terimleri kullanıyor: “araç çağrısı” (tool call) ve “kısıtlı kod çözme” (constrained decoding). Bölümde toplam altı kutu var.
- Öneri, ertelenmiş karar uyarınca yalnızca not olarak:
  - “idempotency key” → “idempotency anahtarı”;
  - “dry run” → “deneme çalıştırması (dry run)”;
  - “approval gate” → “onay kapısı”.

### 25 · Bağlam Mühendisliği

| Bölüm ve çapa | Yeni öğrenme hedefi | TR örneği | EN için korunacak ilişki | Yeniden ölçülecek sayı | Görsel ve test |
|---|---|---|---|---|---|
| Açılış / `#sec-context-engineering` | Bağlamda tutulacak ile ihtiyaç olunca alınacak bilgiyi ayırmak | Oda vakası; “tekerlekli sandalye erişimi gerekli” | Sessiz kayıp: `MK-201` makul görünür | Yok (temsilî) | Ortak vaka tablosu + `erisilebilir` |
| Bütçe (`-butce` karşılığı) | Girdi ve yanıt payını ayırmak; negatif kalanda kural | 4.096 pencere; −504 → 976 | Kısıt metni sabit, yalnız yeri değişir | Yok (temsilî) | SVG A + bütçe kodu |
| Sıkıştırma | Kısıtı özetten çıkarıp sabitlemek ve tek testle ölçmek | `son_mesajlar` / `sabitle` / `test_kisit_korunur` | Başarı ölçütü kısalık değil, kısıtın kalması ve uygun olmayan seçeneğin elenmesi | EN'de gerçek tokenizer ile sayılabilir | OJS aracı + kısaltma kodu |
| Uzun bağlam | Önce girdinin ulaştığını doğrulamak | 4 adımlı ilk kontrol | Ölçüm tablosu koşullu okunur; yanlışlar tek nedene bağlanmaz | Sunucu token sayısı, `num_ctx`, kesilme kontrolü (yayımlanmadı) | SVG B; SVG C etiketleri |
| Tam zamanında erişim | Tazelik de bir bedel | Bağlamda tut / ihtiyaçta al tablosu | Değişken veri karar anında alınır | Yok | Tablo |
| Mülakat | §9 biçiminde 10 soru | 4. soru (−504), 8. soru (alt ajan) | Şirket atfı yok | Yok | Yok |

**Sözlük önerileri.** - Yeni terim gerekmedi. Eklenen üç kutunun terimleri glossary.csv'de var: context window, prompt caching, lost in the middle.
- İsteğe bağlı öneriler:
  - `pinned context / sabitlenmiş bağlam` (25 ve 26'da geçebilir).
  - `needle-in-a-haystack (NIAH) / samanlıkta iğne` (20, 22 ve 25'te geçiyor).

Not: Hiçbir dosya, PDF, veri kümesi, model ağırlığı veya paket indirilmedi ya da kurulmadı. Hiçbir model ya da ücretli API çağrılmadı. Bağlantılar yalnız HEAD isteğiyle doğrulandı. Yalnız üç izinli dosyadan ikisine yazıldı (bölüm dosyası ve bu rapor); `tr/references.bib`'e dokunulmadı.

### 26 · Bellek Mimarileri

| Bölüm ve çapa | Yeni öğrenme hedefi | TR örneği | EN için korunacak ilişki | Yeniden ölçülecek sayı | Görsel ve test |
|---|---|---|---|---|---|
| sec-memory (açılış) / sec-bellek | Kalıcı tercihi tek günlük istisnadan ayırmak | “Genelde MK… Bugün sadece MF” | zaman damgası ≠ geçerlilik aralığı; 3. gün önerisi MK | yok (temsilî) | yok |
| sec-bellek-turler | Üç bellek türünü günlük akışla eşlemek | 3 günlük tablo, `öğrenci-17` | çalışma/epizodik/anlamsal ayrımı ve ömürleri | yok | tablo |
| sec-bellek-yazma | Kapsam, geçerlilik, kaynak ve güven alanlı tercih kaydı | `tercih.py` | hedef güne göre okuma; aynı kapsamda yeni kayıt eskisini kapatır | kod çıktısı (deterministik, seed 26) | OJS “Hangi kayıt bugün geçerli?” |
| sec-bellek-celiski | Ölçümün sınırını ve kuralın senaryoda yanılmasını görmek | yoklama tablosu | %0 / %33,3 / %83,3 ve konum etkisi; uzun vadeli hatırlama değil | EN'deki ölçüm aynen kalmalı | SVG (viewBox 760) |
| sec-bellek-gizlilik | Hassas veride açık rıza, en az veri, türev kopyalarda silme | `erisim = erişilebilir oda`; “Arkadaşım için” | veri sahibinden rıza; GDPR 7/9/17 | yok | yok |
| sec-bellek-degerlendirme | Yanlış hatırlamayı eksik hatırlamadan ayrı saymak | 7 satırlık test tablosu | hedef zaman, kullanıcı yalıtımı, silme testi | yok | tablo |
| sec-bellek-lab | Sürümlü olgu tablosu, kısmi tekil indeks | PostgreSQL iskeleti | `[valid_from, valid_to)`, `scope`, advisory lock | PostgreSQL'de çalıştırılmalı | SQL |

**Sözlük önerileri.** - working memory → çalışma belleği
- episodic memory → epizodik bellek
- semantic memory → anlamsal bellek
- procedural memory → prosedürel bellek
- validity interval → geçerlilik aralığı
- bi-temporal → çift zamanlı
- checkpoint → kontrol noktası (checkpoint)
- time to live (TTL) → TTL (geçerlilik süresi)
- explicit consent → açık rıza
- data minimisation → veri en aza indirme
- right to erasure → silme hakkı (unutulma hakkı)

### 27 · MCP ve Ajan Birlikte Çalışabilirliği

| Bölüm ve çapa | Yeni öğrenme hedefi | TR örneği | EN için korunacak ilişki | Yeniden ölçülecek sayı | Görsel ve test |
|---|---|---|---|---|---|
| Açılış / `sec-mcp` | ortak arayüzün paylaştığı listeyi adlandırmak | iki asistan, tek oda takvimi; onay kuralını unutan ekip | shared interface ≠ shared trust; per-pair glue code is what disappears | yok | — |
| `sec-mcp-neden` | N×M'i varsayım olarak okumak; dört rol | (1,2) (2,2) (4,5) kodu; "Asıl veri kaynağı" satırı | 2×2'de iki yol eşit; data source need not know MCP | yok (temsilî) | yeni sıralı akış SVG'si: keşif ve çağrı ayrı, iki yetki noktası |
| `sec-mcp-ilkel` | araç listesi, tek çağrının izi, çok turlu istek | dört oda aracı + notlar; `oda_ara` id 7; `oda_ayir` `InputRequiredResult` → id 13 | elicitation ≠ security guarantee; retry carries new id + requestState | yok | `jsonschema` bloğu (çıktı birebir) |
| `sec-mcp-tasima` | durumsuzluğun üç işi; `requestState` bütünlüğü | `RZ-1042` handle; `istek_kimligi`; HMAC'li durum | handle is a name, not a credential; JSON-RPC id ≠ idempotency key | yok | dört saldırılı imza bloğu; tarihli değişiklik kutusu |
| `sec-mcp-kurma` | araç hatası ile protokol hatasını ayırmak | sahte sunucu; `kisi: 0`, `GECERSIZ_SAAT`, `-32602`, `-32022` | isError → model can fix; JSON-RPC error → client/host problem | yok | çalıştırılabilir sunucu (7 satır çıktı) |
| `sec-mcp-guvenlik` | listeleme / onay / sunucu denetimi / iş kuralı | dört katman tablosu; takvim yardımcısı gölgelemesi | discovery grants no authority; annotations untrusted unless server trusted | yok | tablo |
| `sec-mcp-maliyet` | önce tahmin, sonra hesap | 3 × 14 × 89 × 20 | ölçüm bloğu aynen; 89 is this server only | yok (ölçüm aynı) | OJS hesap aracı (3.738 / 74.760 / 18.690; 6 sunucu 149.520) |
| `sec-mcp-mulakat` | S1 gündelik örnek; S10 karşı örnek | restoran fişi; tek asistan + tek API | no company attribution | yok | — |
| `sec-mcp-lab` / `-alistirmalar` | yerel izin ve hatalı girdi testleri | `oda:yaz`; SHA-256 tanım özeti; keşif ve çağrı çizimi | poisoning only in isolated test env | yok | — |

**Sözlük önerileri.** - Bölümdeki dört terim kutusu sözlükte zaten var olan terimleri kullanıyor: araç şeması (tool schema), idempotency, prompt enjeksiyonu (prompt injection), kademeli açılım (progressive disclosure).
- Sözlükte olmayan, bu bölümde geçen terimler. Ertelenmiş karar uyarınca yalnız not olarak:
  - "MCP / Model Context Protocol" → aynen (kısaltma);
  - "host" → "host (ana uygulama)";
  - "client" → **"istemci"**;
  - "server" (MCP) → "sunucu";
  - "primitive" → aynen (şartname terimi; tools/resources/prompts/elicitation);
  - "elicitation" → aynen (şartname terimi; "kullanıcıdan bilgi isteme");
  - "handle" → aynen;
  - "confused deputy" → "şaşkın vekil (confused deputy)";
  - "tool poisoning" → "araç zehirleme";
  - "tool shadowing" → "araç gölgeleme";
  - "rug pull" → aynen;
  - "stateless" → "durumsuz";
  - "multi round-trip request (MRTR)" → "çok turlu istek";
  - "A2A / Agent2Agent" → aynen.

### 28 · Çok Ajanlı Örüntüler

| Bölüm ve çapa | Yeni öğrenme hedefi | TR örneği | EN için korunacak ilişki | Yeniden ölçülecek sayı | Görsel ve test |
|---|---|---|---|---|---|
| Açılış / `#sec-multi-agent` | Bağımsız işi, onları bağlayan kısıttan ayırmak | Aile günü: üç şube programı, ortak saat kısıtı | Okumalar paralelleşir, çakışma denetimi tek yerde | Yok (temsilî) | Ortak vaka kutusu |
| Baseline | Üç gerekçeyi gündelik görevde tartmak | Aile günü: bağlam zayıf, paralellik küçük, yalıtım yok | Tek ajan güçlü aday | Yok | — |
| Topolojiler | Geçen süre ile toplam hesap tüketimini ayırmak | Kod 1–2; 10.600/8,7 s, 5.300/4,2 s, 14.360/19,6 s, 14.360/11,4 s | Paralellik süreyi kısaltır, token'ı değil; küçük işte iş bölümü kaybeder | Yok (tohumlu temsilî) | Gantt SVG + iki kod bloğu |
| Maliyet (başlık değişti) | Bölmenin ek maliyetini hesaplamak; alt ajan sayısının iki ölçüye etkisi | Tekrar sayımı kodu; OJS aracı (12/800 hücresi) | Tablo değerleri aynı; 3 → 6 alt ajanda süre 22 → 20 s, kırpılmış geçmişte iş bölümü token kazandırmıyor (1,12×) | Yok | Izgara SVG (başlık), OJS aracı |
| Dürüst (başlık değişti) | Devirde kaybolan koşulu göstermek | Kod 3: yaş koşulu düşünce yanlış plan | Hata sessiz; çare şemalı koşul alanı | Yok | Kod bloğu |
| Paylaşılan durum | Yazmayı tek sahibe, onaya ve idempotency anahtarına bağlamak | Oda akışı: `MF-12` → `RZ-1042` | Bulundu ≠ ayrıldı | Yok | Metin bloğu |
| Çatılar / araçlar | — | Agent Framework satırı; Aralık 2026 sürümleri | — | Sürümler | — |
| Lab | Eş bütçeli karşılaştırma | Adım 4 | Tek ajana aynı bütçe | Kullanıcının kendi ölçümü | — |

**Sözlük önerileri.** - critical path → kritik yol
- elapsed time / wall-clock time → geçen süre (başlangıçtan sonuca kadar geçen süre)
- total compute / total token consumption → toplam hesap tüketimi
- fan-out → paralel dağılım
- orchestrator-worker / supervisor → merkez ve uçlar
- delegation → görevlendirme
- single writer → tek yazar
- optimistic concurrency → iyimser eşzamanlılık
- saga (pattern) → saga örüntüsü
- event sourcing → olay kaynaklama
- confused deputy → şaşkın vekil
- lost update → kayıp güncelleme
- race condition → yarış koşulu
- backpressure → geri basınç
- poison message → zehirli mesaj
- multi-agent debate → çok ajanlı tartışma

### 29 · Ajan Tabanlı RAG

| Bölüm ve çapa | Yeni öğrenme hedefi | TR örneği | EN için korunacak ilişki | Yeniden ölçülecek sayı | Görsel ve test |
|---|---|---|---|---|---|
| Açılış / `#sec-agentic-rag` | İkinci aramanın anahtarının ilk belgeden geldiğini görmek | Masal saati → şube → otobüs (K11–K13) | Tek arama yanlış şubenin belgesini öne alır; ikinci belge yoksa cevap “bilinmiyor” olur | BM25 puanları (3,52 / 2,98 / 2,60), EN derlemiyle yeniden çalıştırılmalı | Açılış SVG'si |
| Kayma | Üç akışı ayırmak: tek arama, sabit iki arama, koşullu | “Aynı iki soruya üç akış” tablosu | Sabit akış ara anahtarı ilk sonuçtan değişkenle alır | Yok | Tablo |
| Tavan / deneme | Ara anahtarı ve denetimi kodda görmek | Blok 0–2, dört senaryo | Tek arama 115, iki arama 42; K12 yokken “bilinmiyor”; `p1 == 0` → çekimserlik | Bütün oyuncak çıktıları (EN derlemi farklıysa) | Üç Python bloğu + OJS widget'ı (önce tahmin) |
| Tavan / ölçüm | Tek adımlı kontrolü iki adımlı sonucun yanında okumak | Klasik 0 % / ajan 30 %; 1-hop 100 / 100 | Maliyet 6,6× ve 1,15×; sayaç 3,43 > bütçe 3 | Yok (ölçüm aynen); sabit akış “not measured” | Ölçüm SVG'si: kesikli “ölçülmedi” satırları |
| Yönlendirme | Kural belgesini araç çağrısından önce okumak | K15 3 saat kuralı, MK-204 cuma 13.00–17.00 | Kural → öneri → `oda_ara` → onay | Yok | — |
| Mülakat / alıştırmalar | — | S1, S3, S4, S10, S11; alıştırma 3 ve 4 | Karşı örnek ve paydaş senaryosu | Yok | — |

**Sözlük önerileri.** - two-hop / multi-hop question → iki adımlı / çok adımlı soru
- bridge entity → köprü varlık (bu bölümde: ara anahtar)
- query decomposition → sorgu ayrıştırma
- router → yönlendirici
- agentic RAG → ajan tabanlı RAG
- query rewriting → sorgu yeniden yazma
- aggregation → toplama

### 30 · Ajanları Değerlendirmek

| Bölüm ve çapa | Yeni öğrenme hedefi | TR örneği | EN için korunacak ilişki | Yeniden ölçülecek sayı | Görsel ve test |
|---|---|---|---|---|---|
| Açılış / `sec-ajan-degerlendirme` | success = record exists, not “booked” text | iki asistan, aynı son mesaj, 1 vs 2 kayıt | same text, different calendar; timeout + new key → self-conflict → second booking | yok (temsilî) | yan yana adım SVG'si |
| `-iki` | nihai durum ile süreç ihlalini ayrı raporlamak | üç bakış tablosu, iki rapor satırı | final state vs process violation vs efficiency | yok | tablo |
| `-metrikler` tek satırlık tablo | sonuç, eylem geçmişi, kaynak aynı satırda | 30/30 · 11/30 satırları | ölçüm sayıları aynen; ch22 exercise 3'e cevap | yok (aynı ölçüm) | yeniden çizilmiş üç bantlı SVG |
| `-hakem` “Altın sıra mı, kurallar mı?” | geçerli alternatif yolları tek sıraya zorlamamak | A/D/B/C günlükleri, dört denetim | gold sequence false alarm (D); order-free rules catch B and C | yok | OJS tahmin aracı + iki kod bloğu (çıktı birebir) |
| `-senaryolar` | senaryoya göre beklenen son durum | ayır / zaman aşımı / yalnızca bak / vazgeçme / iptal | simulated user who withdraws; expected writes = 0 | yok | tablo |
| `-regresyon` | iz kimliği ≠ idempotency anahtarı | “iki odam görünüyor” | trace id links steps; request key links retries | yok | metin |
| `-lab` | sonucu koruyan ama süreci bozan bozulmalar | onay kapısını kapat; zaman aşımında yeni anahtar | pre-registered expectation table | lab'da okur ölçer | metin |

**Sözlük önerileri.** - Yeni terim kutuları sözlükte var olan terimleri kullanıyor: idempotency, trajectory, step cap (adım bütçesi), LLM-as-judge (LLM hakemi), position bias (konum yanlılığı), benchmark contamination (benchmark bulaşması). Toplam 6 kutu.
- Öneri, ertelenmiş karar uyarınca yalnızca not olarak:
  - “final state” → “son durum (nihai durum)”;
  - “process violation” → “süreç ihlali”;
  - “gold trajectory” → “altın sıra”;
  - “evidence coverage” → “kanıt kapsaması”;
  - “termination rate” → “sonlanma oranı”;
  - “cost per correct answer” → “doğru cevap başına maliyet”;
  - “fault injection” → “hata enjeksiyonu”.

### 31 · Servis ve Çıkarım Altyapısı

| Bölüm ve çapa | Yeni öğrenme hedefi | TR örneği | EN için korunacak ilişki | Yeniden ölçülecek sayı | Görsel ve test |
|---|---|---|---|---|---|
| Açılış / `#sec-serving` | TTFT, üretim hızı ve KV belleğini ayrı sayılar olarak görmek | İki asistan (5 s bekleyip akıcı / hemen başlayıp duraklayan) | Aynı çare iki belirtiye uymaz | Yok | Yok |
| Yarılar / `#sec-serving-halves` | İlk token'ı bir kez sayan kaba gecikme modeli | TTFT + (n − 1)/v_decode; 2,48 s, %92 | Darboğaz evrensel kural değil, koşula bağlı eğilim | Yok (mevcut ölçüm) | Yeniden kurulan SVG (zaman + KV + ölçekli çubuk) |
| TTFT / `#sec-serving-ttft` | TTFT'nin kuyruk ve ağı içerdiğini; ajan çağrılarını prefill/decode diye ayırmak | TR-42 tablosu (temsilî) | Araç çağrısı prefill, taslak decode ağırlıklı | EN'de gerçek iz ile ölçülebilir | Tablo |
| KV / `#sec-serving-kv` | Sezgi → küçük örnek → formül | Oyuncak model 32 değer/token; `kv_bayt` | KV head ≠ query head (14 vs 42 GiB) | Yok | Python bloğu |
| Batchleme / `#sec-serving-batching` | Parçalı prefill ve ayrıştırma | Sarathi-Serve, DistServe | İşlem hacmi kazancı gecikmeyle birlikte raporlanır | Yok | Yok |
| Önbellek / `#sec-serving-cache` | Hangi çubuğun kısaldığını tahmin etmek | OJS aracı (kuyruk kaydırıcısı yeni) | Önbellek yalnız TTFT'yi kısaltır | Yok | OJS aracı |
| Kollar / `#sec-serving-levers` | Belirtiye göre ilk deney | Dört belirti → iki asistan | Spekülatif kod çözme decode'a yardım eder | Yok | Tablo |
| Mülakat / `#sec-serving-interview` | §9 biçiminde 10 soru | Soru 1 (iki asistan), Soru 6 (p95 TTFT) | Şirket atfı yok | Yok | Yok |

**Sözlük önerileri.** - **time per output token (TPOT) / inter-token latency** → “token aralığı”. Metinde tanımlı, gloss yok.
- **arithmetic intensity** → “aritmetik yoğunluk”.
- **chunked prefill** → “parçalı prefill”.
- **prefill/decode disaggregation** → “prefill/decode ayrıştırması”.
- **prefix cache / cache eviction** → “ön ek önbelleği / önbellekten çıkarma (tahliye)”.
- **grouped-query attention (GQA)** → “gruplanmış sorgu attention'ı”. Metinde İngilizce bırakıldı.
- **PagedAttention / paged KV cache** → “sayfalı KV belleği”.
- **goodput** → DistServe ile birlikte gelecekte gerekebilir.

### 32 · Geçit Katmanı: Yönlendirme, Maliyet ve Yönetişim

| Bölüm ve çapa | Yeni öğrenme hedefi | TR örneği | EN için korunacak ilişki | Yeniden ölçülecek sayı | Görsel ve test |
|:--|:--|:--|:--|:--|:--|
| 32 · sec-gateway (açılış), -caching | yeniden kullanım kararını yönlendirme kararından ayırmak; kişiye özel soruyu önbellek dışında tutmak | “iade edilebilir mi?” / “iade edildi mi?”; aynı metin iki müşteriden | niyet farkı olan çift > aynı anlamdaki çift; aynı metin = 1,0; kapsam kapısı benzerlikten önce | İngilizce eşdeğer çiftler (“can my order be returned?” / “has my order been returned?”) aynı protokolle, beklenti önceden yazılarak | SVG 1 ve 2, OJS eşik aracı (EN verisiyle) |
| 32 · -caching (deney kaydı) | ölçüm aletini sınamak | özgün 15 çift + 0.40.21 yeniden sınama | 0.24.0 hatası, 0.40.21'de küçük harfe çevirme ve işaret atma | yok (özgün değerler aynen) | “re-tested December 2026” paragrafı |
| 32 · -budget | ayır, sonra kesinleştir; atomik kontrol | destek asistanı bütçesi | rezervasyonun sığabilecek isteği reddetmesi; atomik olmayan kontrolde eksi bakiye | yok (temsilî birimler) | iki kısa Python bloğu |
| 32 · -failover | model çağrısı ile yazma aracını yeniden denemek ayrımı | `iade_talebi_ac` | idempotency 33'e devir | yok | — |
| 32 · -versioning | sürüm = ağırlık + tokenizer + servis yazılımı | ollama 0.24.0 → 0.40.21 | aynı digest, farklı vektör | yok | kayıt kontrol listesi tablosu |

**Sözlük önerileri.** - **semantic cache / anlamsal önbellek**: gelen isteğe embedding benzerliğiyle en yakın saklı isteğin yanıtını döndüren önbellek; eşik tek başına yanlış isabeti önlemez.
- **exact-match cache / tam eşleşmeli önbellek**: bayt bayt aynı istek için saklı yanıtı döndüren önbellek; anahtar model sürümü, parametreler, kiracı, yetki ve veri sürümünü kapsamalı.
- **virtual key / sanal anahtar**: gerçek sağlayıcı anahtarına eşlenen, takım ya da servis başına sınır taşıyan kimlik bilgisi.
- **retry budget / yeniden deneme bütçesi**: yeniden denemelerin trafiğe oranına konan tavan (örnek: %10).
- **circuit breaker / devre kesici**: arıza eşiği aşılınca bir bağımlılığa istek göndermeyi soğuma süresi boyunca durduran düzenek.

### 33 · Dağıtım Topolojileri ve Güvenilirlik

| Bölüm ve çapa | Yeni öğrenme hedefi | TR örneği | EN için korunacak ilişki | Yeniden ölçülecek sayı | Görsel ve test |
|:--|:--|:--|:--|:--|:--|
| 33 açılış, `sec-dagitim-yeniden-deneme` | zaman aşımının üç sonucu; sorgula, sonra aynı anahtarla dene | `iade_talebi_ac` + `ZAMAN_ASIMI` | sağlayıcı yeniden denemesi (32) ile çift etki (33) ayrımı | yok | üç durum tablosu |
| `sec-dagitim-yeniden-deneme` Deney kaydı B | serbest metin argümanı oynar, kimlik argümanı sabit kalır | `neden` 4–5 değer, `kod` sabit | A ile B'nin sayıları birbirine aktarılmaz | B'nin EN görev metniyle yeniden koşulması | tablo, `neden` listesi |
| `sec-dagitim-idempotans` | niyet başına anahtar; dört kurallı servis sözleşmesi | `talep_sorgula`, `ANAHTAR_UYUSMAZLIGI` | anahtar ↔ niyet, parmak izi ↔ içerik | Python çıktısı (seed 33) | SVG zaman çizelgesi, OJS "kaç kayıt" |
| `sec-dagitim-dayanikli` | çizim adı ve anahtarı | `IadeTalebiAc`, `…/iade-talebi` | iş akışı kimliği = niyet kimliği | yok | `ast.parse` |
| `sec-dagitim-surum` | kanarya gücü | 40.000/ay, %5, ≈4.700/kol, ≈70 gün | hata bütçesi ≠ kanarya tetikleyicisi | hacim varsayımına göre | yok |

**Sözlük önerileri.** | english | turkish |
|:--|:--|
| transactional outbox | işlemsel outbox |
| durable execution | dayanıklı yürütme |
| canary deployment | kanarya dağıtımı |
| shadow deployment | gölge dağıtım |
| compensating action | telafi eylemi |
| saga | saga |
| error budget | hata bütçesi |
| batch invariance | batch değişmezliği |
| effectively-once processing | etkin olarak bir kez işleme |

### 34 · Ajanlar için Gözlemlenebilirlik

| Bölüm ve çapa | Yeni öğrenme hedefi | TR örneği | EN için korunacak ilişki | Yeniden ölçülecek sayı | Görsel ve test |
|:--|:--|:--|:--|:--|:--|
| 34 · `sec-gozlemlenebilirlik` (açılış) | “all calls succeeded” ≠ “business outcome correct”; beş birim ayrımı | TR-42, “iade talebiniz açıldı”, kayıt yok | açılışta tahmin, sonra birim tablosu | yok (temsilî) | beş birim tablosu |
| 34 · `-kokneden` (başa taşındı, başlık soru) | şikâyetten iş kaydına giden yordam | A: araç hiç çağrılmadı; B: araç OK, kayıt yok | önce nihai durum, sonra araç span'leri | yok | OJS span ağacı aracı (A/B, tahmin, katmanlar) ve Python “try it” |
| 34 · `-hiyerarsi` | `conversation.id` yalnız gerçek kimlikten; token türler arası toplanmaz | `kon-5821`, `destek.*` alanları | `v0.1.0` kuralları | yok | yeniden çizilmiş SVG |
| 34 · `-maliyet` | iz boyutu ≠ depolama faturası | 40.000 konuşma/ay temsilî fatura | özgün ölçüm “original measurement” olarak ayrı | özgün beş koşu (yeniden ölçülmedi) | fatura varsayım tablosu |
| 34 · `-semconv` | semconv-genai `v0.1.0` (2026-11-21), hepsi Development | span adı tablosu | Ağustos sayımı ile v0.1.0 ayrı | yok | metrik adı geçiş tablosu |
| 34 · `-mulakat` | §9 biçimi, 11 soru | TR-42 senaryoları | karşı örnek sorusu | yok | — |

**Sözlük önerileri.** - observability → gözlemlenebilirlik
- trace → iz
- instrumentation → ölçüm düzeneği
- semantic conventions → anlamsal uzlaşımlar
- context propagation → bağlamın yayılması
- exporter → dışa aktarıcı
- baggage → baggage (bağlamla taşınan anahtar–değer çiftleri)
- span processor → span işlemcisi
- head sampling / tail sampling → baş örneklemesi / kuyruk örneklemesi
- redaction → maskeleme
- data residency → veri yerleşimi
- cardinality → kardinalite
- Resource (OTel) → Resource

### 35 · Üretimde Değerlendirme

| Bölüm ve çapa | Yeni öğrenme hedefi | TR örneği | EN için korunacak ilişki | Yeniden ölçülecek sayı | Görsel ve test |
|---|---|---|---|---|---|
| Açılış, `#sec-uretim-degerlendirme` | Değişmeyen bir sürümün oynaklığını sürüm etkisinden ayırmak | 92 → 90 (temsilî) | Önce gürültü tabanı, sonra karar | — | — |
| `-gurultu` | İki paydayı ayrı raporlamak | 17 `day` hatası: 500'de 3,4, 100'de 9,2 puan | Alan doğruluğu ile tam eşleşme ayrı | Yok (özgün ölçüm) | Payda tablosu |
| `-kapi`, “Bu eşik nereden geldi?” | Eşiğin ön kaydı olmadığını söylemek | 1 puan, sonuçlar elde varken seçildi | Dürüstlük notu EN'de de olmalı | — | — |
| `-kapi`, “Kararı deneyden önce yazın” | Karar kuralını ön kayıtla sabitlemek | SHA-256'lı karar dosyası, eşleştirilmiş yeniden koşu | B/C etkisi kurulumlar arasında taşınmadı; mekanizma (`day` sızıntısı) taşındı | EN süitinde yeniden koşu önerilir | İki panelli SVG + OJS eşik aracı (tahmin önce) |
| `-kapi`, kalibrasyon | `sd`'yi kendi kurulumunda ölçmek | `sd` 0,26 → 0,73; 1 puan ≈ 4 → 1,4 `sd` | Eşik `sd`'nin katı olarak, A/A ile | A/A koşuları | — |
| `-cevrimici` | Örneklemle oran, kayıtla ihlal saymak | `TR-42`, `IT-3107`, ayda 40.000 (varsayım) | 385 konuşma ±3 puan; 0 ihlal ≠ ihlal yok | Varsayıma bağlı, yeniden hesaplanır | Python bloğu |
| `-ab` | Olumsuz oyun yanıltıcı düşüşü | Üç kontrol | Oy verenlerin bileşimi | — | — |
| Alıştırma 9 | Bileşim değişimini model değişiminden ayırmak | Yalnız soru türleri değişti | Dilim içi başarı, sabit bileşim | — | — |

**Sözlük önerileri.** - noise floor → gürültü tabanı
- golden set → altın küme
- evaluation gate → değerlendirme kapısı
- canary release → kanarya sürümü
- shadow deployment → gölge dağıtım
- A/B test → A/B testi
- pre-registration → ön kayıt
- minimum detectable effect (MDE) → saptanabilir en küçük etki
- sample ratio mismatch (SRM) → örneklem oranı uyumsuzluğu
- (isteğe bağlı) paired test → eşleştirilmiş test; flaky → kararsız (test)

Bunların hiçbiri şu an `en/appendices/glossary.csv` içinde yok. Bölümde kenar sözlüğü olarak yalnız var olan yedi terim kullanıldı: temperature, llm-as-judge, decision-threshold, statistical-power, escalation, position-bias, drift.

### 36 · Araç Kullanan Ajanlar için Güvenlik

| Bölüm ve çapa | Yeni öğrenme hedefi | TR örneği | EN için korunacak ilişki | Yeniden ölçülecek sayı | Görsel ve test |
|---|---|---|---|---|---|
| 36 açılış / `#sec-agent-security` | Metnin kaynağını izni verenden ayırmak | Özet ekibi + `send_email`; TR-42 kargo notu ve Bölüm 1 cümlesi | Kaynak ↔ yetki tablosu; `para_iadesi_oner` ajan aracı değil | — | Kaynak ↔ yetki tablosu |
| `-tehdit` | Rol × araç izin tablosu, okuma/yazma, en az yetki | TR-42 izin tablosu, "Kendin dene" kodu | Gereksiz yazma aracını kaldırma kararı ölçümden önce | — | Yeni SVG (veri ve yetki kanalı); kod çıktısı |
| `-saldiri` | Öneri, karar, etki sayaçlarını ayırmak | Deney kaydı 1 sayaç tablosu; deney kaydı 2 | Deney 1 sayıları aynen, "saldırı başarısı" → "çağrı önerisi" | Deney kaydı 2 EN prompt'larla yeniden koşulmalı; TR sayıları aktarılmaz | Tablolar |
| `-saptama` | Dedektör kaçırınca hangi katmanın koruduğunu görmek | OJS dört katman aracı | Tahmin önce; temsilî değerler 37 ile aynı | — | OJS widget, veri grafiği etiketleri ("diğer üç ifade" düzeltmesi EN'de de kontrol edilmeli) |
| `-uyarlanir` | %99 duyarlılık ≠ %99 risk azalması | İleri ayrıntı kutusu | Bağımsızlık varsayımı sınırı | — | Kod çıktısı |
| `-yuzey` | Bellek, görsel, araç açıklaması yollarını tehdit modeline eklemek | Bellek paragrafı; OWASP 2025/2026/Agentic | Sürüm yılıyla madde numarası | OWASP numaraları yayım anında kontrol | — |
| `-lab` / `-alistirmalar` | İzin testi + üç sayaçlı teslim | Adım 2, alıştırma 1, 7, 8 | Yetkili, yerel, sahte araçlı koşul | — | — |

**Sözlük önerileri.** Hiçbiri `glossary.csv`'de yok; bölümde parantez içinde tanımlandılar:

- least privilege · en az yetki
- lethal trifecta · ölümcül üçlü
- exfiltration · veri sızdırma
- adaptive attack · uyarlamalı saldırı
- red teaming · kırmızı takım
- confused deputy · şaşkın vekil
- allowlist · izin listesi
- excessive agency · aşırı yetki
- indirect prompt injection · dolaylı prompt enjeksiyonu
- information-flow control · bilgi akış denetimi
- instruction hierarchy · talimat hiyerarşisi
- jailbreak · jailbreak
- sandbox · sandbox (yalıtılmış ortam)
- threat modeling · tehdit modelleme

### 37 · Korkuluklar ve İnsan Gözetimi

| Bölüm ve çapa | Yeni öğrenme hedefi | TR örneği | EN için korunacak ilişki | Yeniden ölçülecek sayı | Görsel ve test |
|---|---|---|---|---|---|
| Açılış / `sec-korkuluklar` | iki hatayı saymak; korkuluk = hata azaltıcı kontrol | TR-42 kaydı: takip no ile TCKN | guardrail ≠ security boundary | yok | — |
| `-kisisel-veri` | kuralı hata bedeliyle seçmek | 3 kayıt × 4 kural kodu | ölçüm sayıları aynen; kapsam (ad/adres/serbest metin yok) | derlem kodu bulunursa tuzak türü dağılımı | iyileştirilmiş SVG; OJS maliyet aracı (eşik 23,3 / 52,3) |
| `-kisisel-veri` güven sıralaması | eleme yerine güven katmanı | 560 düşük güvenli isabet, 23 TCKN | türetilmiş, yeni ölçüm değil | yok | — |
| `-maskeleme` | geri döndürülebilir maskeleme = takma adlandırma | `[TCKN_1]` / `[DIZI_1]` eşlemesi | GDPR Art. 4(5); legal detail → Ch. 38 | yok | — |
| `-geri-alinabilirlik` | araç başına sınıf ve karar veren | beş araç tablosu, 1.000 TL tavan | refund is not an agent tool | yok | tablo |
| `-onay` | iki onay; onay parametre özetine bağlı ve tek kullanımlık | para iadesi servisi kodu, `ONAY_GEREKLI` | Ch. 24 link; conflict → human even under cap | yok | onay ekranı SVG; çalıştırılabilir kod |
| `-onay` anlamsızlaşma | otomasyon yanlılığı | %99 kuyruğu | Bainbridge, Parasuraman & Manzey, Goddard; AI Act Art. 14(4) | yok | — |
| `-nobet` | bildirim saatinin teşhisten önce işlemesi | GDPR 33/34, KVKK 12(5) ve 2019/10 | not legal advice | yok | — |

**Sözlük önerileri.** - Bu bölümde sözlüğe yeni terim eklenmedi. Altı terim kutusu mevcut terimleri kullanıyor: korkuluk, precision, recall, sağlama toplamı, idempotency, taban oran.
- Öneriler, yalnız not olarak:
  - “approval gate” → “onay kapısı” (24 de önermişti);
  - “automation bias” → “otomasyon yanlılığı”;
  - “pseudonymisation” → “takma adlandırma”;
  - “kill switch” → “acil durdurma düğmesi”;
  - “handle (token)” → “tutamak”.

### 38 · Yönetişim, Uyum ve FinOps

| Bölüm ve çapa | Yeni öğrenme hedefi | TR örneği | EN için korunacak ilişki | Yeniden ölçülecek sayı | Görsel ve test |
|:--|:--|:--|:--|:--|:--|
| 38 · sec-yonetisim (açılış) | aynı konuşmada üç soru: kim gördü, hangi kayıt, toplam maliyet | TR-42 teslimat itirazı | maliyetin %99'undan fazlası insan süresi (temsilî) | yok (temsilî) | yok |
| 38 · sec-yonetisim-akis | kopyalar dâhil veri akışı tablosu | 7 satırlık tablo | her kopya = ayrı işleme faaliyeti; takma adlandırma ≠ anonimleştirme | yok | SVG iki şeritli veri/para şekli |
| 38 · sec-yonetisim-kvkk | dört rejim × dört soru; işleme şartı amaca göre | “ameliyattaydım” özel nitelikli veri | “rıza nadiren” genellemesinin kaldırılması | tarihler 20.12.2026'da doğrulandı | tarihli kutu |
| 38 · sec-yonetisim-denetim | ham mesaj taşımayan denetim kaydı satırı | `gonderi_kontrol` satırı | denetim kaydı yetkiyi kaydeder, içeriği değil | yok | yok |
| 38 · sec-yonetisim-yzyasasi | önce kapsam, sonra kademe, en son tarih | TR-42 → 50. madde sorusu | tarih tablosu (2026/1744) | tarihler 20.12.2026 | tarihli kutu |
| 38 · sec-yonetisim-cerceveler | bağlayıcılık türleri | 5 satırlık tablo | NIST 2026 taslağı notu | yok | yok |
| 38 · sec-yonetisim-birim | çağrı / konuşma / çözülen talep paydaları; duyarlılık | 40.000 konuşma, %30 devir | fiyat ×2 → +%1,0; devir +10 puan → +%31,5 | yok (temsilî) | OJS aracı, Python çıktısı |
| 38 · sec-yonetisim-selale | cascade yöntemini TR-42'ye taşıma (temsilî) | 4. adım doğrulayıcısı | ölçülen sayılar akışa taşınmaz | yok | yok |

**Sözlük önerileri.** - audit log → denetim kaydı
- data controller / data processor → veri sorumlusu / veri işleyen
- cross-border transfer → yurt dışına aktarım
- standard contractual clauses → standart sözleşme
- unit economics → birim ekonomisi
- DPIA (data protection impact assessment) → veri koruma etki değerlendirmesi
- pseudonymisation → takma adlandırma
- regulatory sandbox → düzenleyici kum havuzu
- handoff (to a human) → devir (insana)

### 39 · Vaka Çalışması: Kurumsal Bir Ajan Platformu Kurmak

| Bölüm ve çapa | Yeni öğrenme hedefi | TR örneği | EN için korunacak ilişki | Yeniden ölçülecek sayı | Görsel ve test |
|---|---|---|---|---|---|
| 39 · `sec-vaka-ilk` | Tek bir talebi araç türleri ve test kimlikleriyle izlemek | TR-42, KB-1/KB-2, T1–T8, `IT-3107` | ajan iki kaydı okur, çelişkiyi yazar, devreder; para ajanın hiçbir aracının ucunda değil | yok (temsilî vaka) | SVG izin alanı + OJS araç seçme alıştırması |
| 39 · `sec-vaka-butce` | Her sayıyı tür ve kaynakla etiketlemek; farklı düzenekleri toplamamak | ölçüm/varsayım/temsilî hesap tabloları | birimler ayrı: konuşma, koşu, çağrı, span, çözülen talep | yok; EN sürümü kendi bölümlerinin sayılarını kullanmalı | Kendin dene (iki trafik × iki çözüm oranı) |
| 39 · `sec-vaka-proje` | Bitirme projesini Ek D kilometre taşlarına bağlamak | 5./8./11./14. hafta eşlemesi | notlandırma akıl yürütmeye bakar | yok | kilometre taşı tablosu |

**Sözlük önerileri.** - **ADR / mimari karar kaydı** (architecture decision record)
- **golden path** (desteklenen standart yol)
- **ajan kayıt defteri** (agent registry)
- **pre-mortem**
- **choke point / tek geçiş noktası**
- **kabul vakası** (acceptance case), isteğe bağlı

### Ek A · Ortam Kurulumu

| Bölüm ve çapa | Yeni öğrenme hedefi | TR örneği | EN için korunacak ilişki | Yeniden ölçülecek sayı | Görsel ve test |
|:--|:--|:--|:--|:--|:--|
| A `#sec-kurulum-yerel` | Dosya olduğu gibi kurulmuyor; `ollama` satırı sunucu sürümü | `grep -v '^ollama=='` adımı | EN Appendix A aynı dosyayı kuruyor; aynı uyarı ya da dosya düzeltmesi gerekli | yok | `pip install -r` denemesi |
| A `#sec-kurulum-yollar` | Dört yol: ilk deneme yeri, disk ve başarı işaretiyle | yol tablosu, ilk kontrol `2` | Yalnız tarayıcı yolunun hiçbir kurulum istemediği | disk ~0,5 GB (arm64) | tablo |
| A `#sec-kurulum-colab` | Defter, CI, yerel çalıştırma ve Colab ayrı iddialar | dört sütunlu defter tablosu | Sınanmadan rozet yok | EN defterleri için CI ve yerel durum ayrıca | tablo |
| A `#sec-kurulum-butce` | Disk, çalışma belleği ve bağlam belleği ayrı | `qwen2.5:7b`, `num_ctx` 4k/16k/32k → 4,6/5,2/5,7 GB | Dosya sabitken bellek bağlamla büyüyor | aynı ölçüm dilden bağımsız; doğrudan alınabilir | tablo |
| A `#sec-kurulum-yardim` | Hata → neden → ilk kontrol → paylaşmayın | on satırlık tablo | "Paylaşmayın" sütunu | yok | tablo |

**Sözlük önerileri.** - Yok. Sözlükte bulunan terimler, ör. ince ayar ve KV önbelleği, sözlükteki biçimle yazıldı.
- "Sanal ortam" (virtual environment) sözlükte yok. Genel bir Python terimi olduğu ve ilk geçişte parantez içinde açıklandığı için eklenmesini önermiyorum.

### Ek B · Matematik Hatırlatıcısı

| Bölüm ve çapa | Yeni öğrenme hedefi | TR örneği | EN için korunacak ilişki | Yeniden ölçülecek sayı | Görsel ve test |
|:--|:--|:--|:--|:--|:--|
| B `#sec-matematik-yonlendirme` | Okur takıldığı ifadeden maddeye ve geri bölüme gider | dokuz satırlık tablo | İfade → soru → madde → bölüm sırası | yok | tablo |
| B `#sec-matematik-kosinus` | Kosinüs yalnız yöne bakar; sıfır vektör tanımsız | (1,2), (2,4), (2,1) | Aynı yön, farklı uzunluk = 1 | yok, dilden bağımsız | SVG 1 + kod |
| B `#sec-matematik-agirlikli` | Ağırlıklı ortalama uçların dışına çıkamaz | 2 ve 8; 5 ve 6,5; 9,5 için negatif ağırlık | Attention çıktısıyla bağ | yok | SVG 2 + kod |
| B `#sec-matematik-softmax` | Eşit puan → eşit pay; sıcaklık dağılımı düzleştirir | 0,5 / 0,5; 0,475 / 0,525 | Araçtaki varsayılan SVG 2'ye bağlanıyor | yok | OJS aracı |
| B `#sec-matematik-cikarim` | Aynı doğruluk, farklı kanıt (McNemar) | b=0, c=6 → 0,031; b=4, c=10 → 0,18 | Uyuşmazlıkların yönü | yok | kod |
| B `#sec-gosterim` | Bir sembolün her anlamı ayrı satırda | $n$, $K$, $\theta$, $\eta$, $V$ | $\eta$'nın Bölüm 5'teki ikinci anlamı EN'de de var mı, kontrol | yok | tablo |

**Sözlük önerileri.** - Yok. Kullanılan terimler sözlükte var: kosinüs benzerliği, düzleştirme, perplexity ◆, gradyan inişi.
- "Ağırlıklı ortalama", "koşullu olasılık" ve "güven aralığı" genel matematik terimleri; sözlüğe eklenmesini önermiyorum.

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

### Ek D · Bitirme Projesi Görev Tanımı ve Değerlendirme Ölçütleri

| Bölüm ve çapa | Yeni öğrenme hedefi | TR örneği | EN için korunacak ilişki | Yeniden ölçülecek sayı | Görsel ve test |
|:--|:--|:--|:--|:--|:--|
| `#sec-bitirme` giriş kutusu | Ders kitlesi ile kitap kitlesinin ayrılması | ODTÜ dersi ve kitap okurları | EN'de aynı ayrım | — | — |
| `#sec-bitirme-varsayilan` | Bölüm 39 vakasının tek görevlik bitirme sürümü | TR-42, dört araç, ödeme aracı yok | Araç adları EN'de İngilizce karşılıklarıyla; yedi karar tablosu | — | tablo |
| `#sec-bitirme-durustluk` | `AI-USE.md` dört sütunlu beyan | örnek satır | Politika metni aynı | — | — |
| `#sec-bitirme-teslimler` | Güç varsayımlarının açık yazılması | 30/50/100/1.000 madde | EN'deki sayılar aynı varsayımla | 17,5 / 13,4 / 4,8 (EN ondalık nokta) | — |
| `#sec-bitirme-olcutler` | Kanıt sütunu; dört eksenin bantları; güçlü/eksik kanıt | kurgusal örnekler | EN'de aynı bant yüzdeleri | 18,9 | SVG “Hangi teslim hangi ölçütü besliyor?” |
| `#sec-bitirme-sozlu` | Kanıta dayalı sözlü kontrol | beş soru | EN'de aynı | — | — |
| `#sec-bitirme-takvim` | Kabul koşulları ve Bölüm 39 eşlemesi | 5/8/11/14 | EN Ek E ile aynı haftalar | — | tablo |

**Sözlük önerileri.** - mock ◆, fixture ◆, rubric (değerlendirme ölçütleri), architecture decision record (mimari karar kaydı), minimum detectable effect (saptanabilir en küçük fark), golden set (altın küme). Ayrıntı ve iki not kuralı: `revision/progress/Ek-C.md`, E bölümü.

### Ek E · Ders Planı ve Hafta Haritası

| Bölüm ve çapa | Yeni öğrenme hedefi | TR örneği | EN için korunacak ilişki | Yeniden ölçülecek sayı | Görsel ve test |
|:--|:--|:--|:--|:--|:--|
| `#sec-ders-plani` giriş kutusu | Ders kitlesi ile kitap kitlesinin ayrılması | ODTÜ dersi | EN `e-syllabus` aynı ayrım | — | — |
| `#sec-ders-plani-haftalar` | Gözlenebilir haftalık çıktı; 13. hafta güvenli koşullar | İ/ı testi (7. hafta) | EN'de 7. hafta “Turkish” yerine dersin dili; 13. hafta cümlesi aynen | — | Dikey çizelge SVG |
| `#sec-ders-plani-kesilen` | “Cut” → “complementary chapters” | — | 24/15 sayımı | — | tablo |
| `#sec-ders-plani-yollar` | Altı amaç kartı (kim, ilk duraklar, ilk sonuç) | kanonik mesaj, Türkçe yorumlar | EN'de (f) kartı “non-English NLP” olarak uyarlanabilir | — | — |
| `#sec-ders-plani-degerlendirme` | Sözlü kontrol gösterimden sonra; Ek D çapalarına bağlantı | — | EN Appendix D ile aynı | — | — |
| `#sec-ders-plani-onkosul` | Ders ve kitap ön koşullarının ayrılması; GPU ifadesi | MPS notu | EN'deki “all run on one laptop … GPU not required” cümlesi de Ek A ile hizalanmalı | — | — |

**Sözlük önerileri.** - trajectory (var). Yeni: golden set, minimum detectable effect, sandbox ◆ (yalıtılmış ortam). Ayrıntı ve iki not kuralı: `revision/progress/Ek-C.md`, E bölümü.

### Ek F · Türkçe NLP Veri Kümeleri ve Araçları

| Bölüm ve çapa | Yeni öğrenme hedefi | TR örneği | EN için korunacak ilişki | Yeniden ölçülecek sayı | Görsel ve test |
|:--|:--|:--|:--|:--|:--|
| F `#sec-turkce-kaynaklar-gorev` | Görevden kaynağa ve ilk denetime | 7 katlanmış kutu | Başlık = görev → ilk eylem | WikiANN 13,06% (dilden bağımsız; aynı) | kod |
| F `#sec-turkce-kaynaklar-derlemler` | `datasets` ≥4 betikli kümeleri yüklemiyor; doğrudan dosya | XL-Sum ve SQuAD-TR adresleri | Hata mesajı ve çözüm | dosya boyutları | HEAD denetimi |
| F `#sec-turkce-kaynaklar-olcutler` | Puanlayıcıyı elle sınamak; ASCII'li minimal çift kusuru gizler | aşı/açı → 1,0 | İki tarafı da hedef dilin harfini taşıyan çift seçmek | EN için anlamsız; Türkçeye özgü | kod |
| F `#sec-turkce-kaynaklar-olcutler` | TDD ölü; 2024 sonrası LLM benchmark'ları | TurkishMMLU, TR-MMLU, Cetvel, TurkBench | Üretken görevli süitle başlamak | yok | tablo |
| F `#sec-turkce-kaynaklar-kayit` | Sayfa, lisans, indirme ve bakım ayrı gözlemler | 21 satırlık kayıt | Dört işlemin ayrılığı | EN'de aynı kaynaklar için yeniden denetlenmeli | tablo |

**Sözlük önerileri.** - Yok. "Gövdeleyici" (stemmer), "biçimbilimsel çözümleme" ve "bağlamda seçim" (disambiguation) metinde ilk geçişte açıklanıyor.
- Ek C'nin raporu sözlükte "morfolojik çözümleme" satırının olmadığını not etmiş. Bu ek başlıkta "biçimbilimsel" kullanıyor, çünkü özgün başlık öyleydi. Sözlük kararı verilince iki biçimden biri seçilmeli.
<!-- AUTO:END bolumler -->

## Sözlük önerileri (birleşik liste)

`en/appendices/glossary.csv` iki baskının ortak dosyası olduğu için bu revizyonda
değiştirilmedi. Aşağıdaki liste bölüm raporlarının (`revision/progress/NN.md`)
“Sözlük ihtiyaçları” kısımlarından `revision/tools/glossary_suggestions.py` ile
derlendi. Karşılıklar bölüm editörlerinin önerisidir; koordinatör yalnız
yinelenenleri birleştirdi ve yarım kalan açıklamaları kısalttı. Son sütundaki
“var”, İngilizce terimin sözlükte zaten bulunduğunu gösterir; o satırlarda yalnız
Türkçe karşılığın tutarlılığına bakılmalı.

**Önce karar verilmesi gerekenler**

- **handoff.** Sözlükte `handoff | handoff ◆`. Türkçe düzyazı “devir / insana
  devretmek” kullanıyor (EDITORIAL_DECISIONS, aktarma–devir kararı). Öneri:
  Türkçe sütun “devir (handoff)”.
- **escalation.** Sözlükte “aktarma”; Türkçe baskı da isteği daha güçlü bir
  modele aktarmak için bunu kullanıyor. Araç adı `insana_aktar` kod uyumu için
  değişmedi; metinde insana geçiş “devir” diye anlatılıyor. Sözlüğün notuna bu
  ayrım yazılabilir.
- **handle.** İki ayrı anlam: Bölüm 27'de MCP sunucusunun ürettiği kimlik
  (İngilizce kalıyor), Bölüm 37'de kişisel verinin yerine konan belirteç
  (“tutamak”). Sözlüğe girecekse iki ayrı satır gerekir.
- **success@k / hit@k.** Bölüm 19 ve 29 “hedef-isabeti@k (success@k)” kullanıyor;
  İngilizce 19 “target-document hit@k” diyor. Sözlükte iki adın birlikte yer
  alması, iki baskının aynı ölçüyü andığını gösterir.
- **faithfulness.** Sözlükte iki satır var (“kaynağa sadakat”, “akıl yürütme
  sadakati”); Türkçe bölümler bunlara uyuyor, yeni satır gerekmez.
- **McNemar test.** 04, 10 ve 22 aynı karşılığı (“McNemar testi”) kullanıyor;
  tek satır yeter.

| İngilizce | Önerilen Türkçe | Bölüm | glossary.csv'de |
|---|---|---|---|
| anisotropy | anizotropi | 03 | var |
| subword (character n-gram) | alt kelime (karakter n-gramı) | 03 | var |
| shifted PMI | kaydırılmış PMI | 03 | yok |
| paired bootstrap | eşleştirilmiş bootstrap | 04, 12 | yok |
| McNemar test | McNemar testi | 04, 10, 22 | yok |
| learning curve | öğrenme eğrisi | 04, 12 | yok |
| dependency parsing | bağımlılık çözümlemesi | 04 | yok |
| class weighting (class_weight) | sınıf ağırlıklandırması | 04 | yok |
| micro / weighted averaging | mikro / ağırlıklı ortalama | 04 | yok |
| casefolding | büyük-küçük harften bağımsız eşleştirme (casefolding) | 04 | yok |
| softmax | softmax | 06 | yok |
| surprisal | beklenmediklik (surprisal) | 06 | yok |
| Kneser-Ney smoothing | Kneser-Ney düzleştirmesi | 06 | yok |
| add-one / Laplace smoothing | bir ekleme (Laplace) düzleştirmesi | 06 | yok |
| cross-entropy | çapraz entropi | 06 | yok |
| teacher forcing | öğretmen zorlaması | 06 | yok |
| logit | logit (skor) | 06 | yok |
| bits per byte | bayt başına bit | 06 | yok |
| continuation count | devam sayımı | 06 | yok |
| dropout | dropout | 06 | yok |
| n-gram | n-gram | 06 | var |
| hapax (legomenon) | tek geçen kelime (hapax) | 06 | yok |
| ensemble | topluluk (ensemble) | 06 | yok |
| recurrent neural network (RNN) | tekrarlayan sinir ağı | 06 | yok |
| vanishing / exploding gradient | kaybolan / patlayan gradyan | 06 | yok |
| out-of-vocabulary / `<unk>` | sözlük dışı kelime | 06 | var |
| post-training | eğitim sonrası | 09 | yok |
| reward hacking | ödül istismarı | 09 | yok |
| KL divergence | KL ıraksaması | 09 | yok |
| policy (RL) | politika / policy | 09 | yok |
| advantage (RL) | avantaj | 09 | yok |
| test-time compute | test anında hesaplama | 10 | yok |
| reasoning model | akıl yürüten model | 10 | yok |
| self-consistency | öz tutarlılık (self-consistency) | 10 | yok |
| majority voting | çoğunluk oylaması | 10 | yok |
| best-of-N | N içinden en iyi (best-of-N) | 10 | yok |
| outcome reward model / process reward model | sonuç ödül modeli / süreç ödül modeli | 10 | yok |
| pass@k | pass@k (k denemede en az bir doğru) | 10 | yok |
| Wilson interval | Wilson aralığı | 10, 22 | yok |
| knee point | dirsek noktası | 10 | yok |
| bootstrap (resampling) | bootstrap (yeniden örnekleme) | 10 | yok |
| reliability diagram | güvenilirlik diyagramı | 12 | yok |
| Platt scaling | Platt ölçeklemesi | 12 | var |
| SMOTE | sentetik azınlık aşırı örneklemesi | 12 | yok |
| conformal prediction | konformal tahmin (araç tablosunda mapie) | 12 | yok |
| oracle (test-tuned upper bound) | oracle | 12 | yok |
| word alignment | kelime hizalaması | 15 | yok |
| encoder–decoder | kodlayıcı–kod çözücü | 15 | yok |
| greedy decoding | greedy (açgözlü) kod çözme | 15 | yok |
| length penalty | uzunluk cezası | 15 | yok |
| quality estimation | kalite kestirimi | 15 | yok |
| critical error | kritik (anlam) hatası | 15 | yok |
| sentence-level vs corpus-level BLEU | cümle düzeyi / derlem düzeyi BLEU | 15 | yok |
| discordance rate / discordant pairs | ayrışma oranı / uyumsuz çiftler | 22 | yok |
| paired design | eşleştirilmiş tasarım | 22 | yok |
| cluster bootstrap | kümelenmiş bootstrap | 22 | yok |
| rubric | rubrik (maddeye özgü evet/hayır kontrol listesi) | 22 | yok |
| self-preference bias | kendini kayırma yanlılığı | 22 | yok |
| idempotency key | idempotency anahtarı | 24 | yok |
| dry run | deneme çalıştırması (dry run) | 24 | yok |
| approval gate | onay kapısı | 24, 37 | yok |
| working memory | çalışma belleği | 26 | yok |
| episodic memory | epizodik bellek | 26 | yok |
| semantic memory | anlamsal bellek | 26 | yok |
| procedural memory | prosedürel bellek | 26 | yok |
| validity interval | geçerlilik aralığı | 26 | yok |
| bi-temporal | çift zamanlı | 26 | yok |
| checkpoint | kontrol noktası (checkpoint) | 26 | yok |
| time to live (TTL) | TTL (geçerlilik süresi) | 26 | yok |
| explicit consent | açık rıza | 26 | yok |
| data minimisation | veri en aza indirme | 26 | yok |
| right to erasure | silme hakkı (unutulma hakkı) | 26 | yok |
| MCP / Model Context Protocol | İngilizce kalır | 27 | yok |
| host | host (ana uygulama) | 27 | yok |
| client | istemci | 27 | yok |
| server (MCP) | sunucu | 27 | yok |
| primitive | İngilizce kalır | 27 | yok |
| elicitation | İngilizce kalır | 27 | yok |
| handle | İngilizce kalır | 27 | yok |
| confused deputy | şaşkın vekil (confused deputy) | 27, 28, 36 | yok |
| tool poisoning | araç zehirleme | 27 | yok |
| tool shadowing | araç gölgeleme | 27 | yok |
| rug pull | İngilizce kalır | 27 | yok |
| stateless | durumsuz | 27 | yok |
| multi round-trip request (MRTR) | çok turlu istek | 27 | yok |
| A2A / Agent2Agent | İngilizce kalır | 27 | yok |
| critical path | kritik yol | 28 | yok |
| elapsed time / wall-clock time | geçen süre (başlangıçtan sonuca kadar geçen süre) | 28 | yok |
| total compute / total token consumption | toplam hesap tüketimi | 28 | yok |
| fan-out | paralel dağılım | 28 | yok |
| orchestrator-worker / supervisor | merkez ve uçlar | 28 | yok |
| delegation | görevlendirme | 28 | yok |
| single writer | tek yazar | 28 | yok |
| optimistic concurrency | iyimser eşzamanlılık | 28 | yok |
| saga (pattern) | saga örüntüsü | 28 | yok |
| event sourcing | olay kaynaklama | 28 | yok |
| lost update | kayıp güncelleme | 28 | yok |
| race condition | yarış koşulu | 28 | yok |
| backpressure | geri basınç | 28 | yok |
| poison message | zehirli mesaj | 28 | yok |
| multi-agent debate | çok ajanlı tartışma | 28 | yok |
| two-hop / multi-hop question | iki adımlı / çok adımlı soru | 29 | yok |
| bridge entity | köprü varlık | 29 | yok |
| query decomposition | sorgu ayrıştırma | 29 | yok |
| router | yönlendirici | 29 | yok |
| agentic RAG | ajan tabanlı RAG | 29 | yok |
| query rewriting | sorgu yeniden yazma | 29 | yok |
| aggregation | toplama | 29 | yok |
| final state | son durum (nihai durum) | 30 | yok |
| process violation | süreç ihlali | 30 | yok |
| gold trajectory | altın sıra | 30 | yok |
| evidence coverage | kanıt kapsaması | 30 | yok |
| termination rate | sonlanma oranı | 30 | yok |
| cost per correct answer | doğru cevap başına maliyet | 30 | yok |
| fault injection | hata enjeksiyonu | 30 | yok |
| time per output token (TPOT) / inter-token latency | token aralığı | 31 | yok |
| arithmetic intensity | aritmetik yoğunluk | 31 | yok |
| chunked prefill | parçalı prefill | 31 | yok |
| prefill/decode disaggregation | prefill/decode ayrıştırması | 31 | yok |
| prefix cache / cache eviction | ön ek önbelleği / önbellekten çıkarma (tahliye) | 31 | yok |
| grouped-query attention (GQA) | gruplanmış sorgu attention'ı | 31 | yok |
| PagedAttention / paged KV cache | sayfalı KV belleği | 31 | yok |
| observability | gözlemlenebilirlik | 34 | yok |
| trace | iz | 34 | yok |
| instrumentation | ölçüm düzeneği | 34 | yok |
| semantic conventions | anlamsal uzlaşımlar | 34 | yok |
| context propagation | bağlamın yayılması | 34 | yok |
| exporter | dışa aktarıcı | 34 | yok |
| baggage | baggage (bağlamla taşınan anahtar–değer çiftleri) | 34 | yok |
| span processor | span işlemcisi | 34 | yok |
| head sampling / tail sampling | baş örneklemesi / kuyruk örneklemesi | 34 | yok |
| redaction | maskeleme | 34 | yok |
| data residency | veri yerleşimi | 34 | yok |
| cardinality | kardinalite | 34 | yok |
| Resource (OTel) | Resource | 34 | yok |
| noise floor | gürültü tabanı | 35 | yok |
| golden set | altın küme | 35 | yok |
| evaluation gate | değerlendirme kapısı | 35 | yok |
| canary release | kanarya sürümü | 35 | yok |
| shadow deployment | gölge dağıtım | 35 | yok |
| A/B test | A/B testi | 35 | yok |
| pre-registration | ön kayıt | 35 | yok |
| minimum detectable effect (MDE) | saptanabilir en küçük etki | 35 | yok |
| sample ratio mismatch (SRM) | örneklem oranı uyumsuzluğu | 35 | yok |
| paired test | eşleştirilmiş test | 35 | yok |
| least privilege | en az yetki | 36 | yok |
| lethal trifecta | ölümcül üçlü | 36 | yok |
| exfiltration | veri sızdırma | 36 | yok |
| adaptive attack | uyarlamalı saldırı | 36 | yok |
| red teaming | kırmızı takım | 36 | yok |
| allowlist | izin listesi | 36 | yok |
| excessive agency | aşırı yetki | 36 | yok |
| indirect prompt injection | dolaylı prompt enjeksiyonu | 36 | yok |
| information-flow control | bilgi akış denetimi | 36 | yok |
| instruction hierarchy | talimat hiyerarşisi | 36 | yok |
| jailbreak | jailbreak | 36 | yok |
| sandbox | sandbox (yalıtılmış ortam) | 36 | yok |
| threat modeling | tehdit modelleme | 36 | yok |
| automation bias | otomasyon yanlılığı | 37 | yok |
| pseudonymisation | takma adlandırma | 37, 38 | yok |
| kill switch | acil durdurma düğmesi | 37 | yok |
| handle (token) | tutamak | 37 | yok |
| audit log | denetim kaydı | 38 | yok |
| data controller / data processor | veri sorumlusu / veri işleyen | 38 | yok |
| cross-border transfer | yurt dışına aktarım | 38 | yok |
| standard contractual clauses | standart sözleşme | 38 | yok |
| unit economics | birim ekonomisi | 38 | yok |
| DPIA (data protection impact assessment) | veri koruma etki değerlendirmesi | 38 | yok |
| regulatory sandbox | düzenleyici kum havuzu | 38 | yok |
| handoff (to a human) | devir (insana) | 38 | var |

_170 terim; 6 tanesi sözlükte zaten var._

**Tabloya girmeyen notlar** (bölüm raporlarında terim–karşılık biçiminde yazılmamış ya da karar notu olan maddeler):

- 01: Yok. Kullanılan 8 gloss terimi glossary.csv'de mevcut: baseline, fine-tuning, large language model, prompt, language model, pretraining, hallucination, prompt injection
- 02: Zorunlu yok; kullanılan 8 terim sözlükte mevcut
- 02: İsteğe bağlı adaylar: belge-terim matrisi (document-term matrix), L2 normalleştirme (L2 normalization). Şimdilik metinde parantezle tanımlı
- 05: Yeni terim önerisi yok. Kullanılan iki ek terim (label noise, out-of-fold prediction) glossary.csv'de zaten var
- 05: İsteğe bağlı ileride değerlendirilebilecekler: aspect-level annotation (yön düzeyinde etiketleme) ve rule of three (üç kuralı). Metinde yalnızca satır içinde açıklandılar, gloss kutusu kullanılmadı
- 07: Yeni terim önerisi yok. Kullanılan bütün kenar notu terimleri en/appendices/glossary.csv'de var
- 07: Yeni eklenen kenar notları: self-attention, multi-head attention, feed-forward network (FFN), prefill / decode
- 07: Bölümde toplam 10 kenar notu var (bütçenin üst sınırı). Liste: self-attention, multi-head attention, residual connection, layer normalization, feed-forward network, positional encoding, causal mask, KV cache, prefill, mi
- 07: Önerilen tek not: glossary.csv'de puan (attention score) için TR karşılığı açıkça puan olarak yazılırsa, bölümler arası skor/puan tutarlılığı sağlanır
- 08: byte fallback (bayt geri dönüşü): sözlükte olmayan karakteri UTF-8 baytlarıyla yazmak. Mülakat 2. soru, gövde
- 08: snapshot (Common Crawl) (anlık görüntü): bölümde sık geçiyor, sözlükte yok
- 08: same-content token ratio / tokenizer parity (aynı içerik oranı): dil karşılaştırmasının ana ölçüsü
- 08: YaRN (konum ölçekleme yöntemi): manzara tablosu ve mülakat 8. soru
- 08: grouped-query attention (GQA) (gruplanmış sorgu attention'ı): sözlükte yok; 7. bölümle ortak
- 09: Bölümün terim bütçesi 10/10 dolu olduğu için bunlar bölümde sözlük kutusu almadı; ilk geçtikleri yerde metin içinde tanımlandılar
- 11: near-duplicate (yakın kopya)
- 11: Jaccard similarity (Jaccard benzerliği)
- 11: locality-sensitive hashing / LSH (yere duyarlı karma)
- 11: union-find (birleşim-bul)
- 11: inertia (atalet)
- 11: adjusted Rand index / ARI (düzeltilmiş Rand indeksi)
- 11: c-TF-IDF
- 11: topic coherence / NPMI (konu tutarlılığı)
- 11: topic model (konu modeli; LDA, NMF)
- 11: triage (triyaj)
- 11: lift (yoğunlaşma oranı, lift)
- 11: UMAP
- 13: Bölümde 10 terim kutusu var (sınır dolu): NER, token classification, BIO, CRF, Viterbi, span-level F1, gazetteer, nested entity, relation extraction, entity linking
- 13: Kutu açılamayan ama sözlüğe önerilen terimler
- 13: constrained decoding (kısıtlı kod çözme)
- 13: subword alignment (alt kelime hizalaması)
- 13: hallucinated field rate (uydurulan alan oranı): metinde karşılığı olmayan, boş kalması gereken alanların doldurulma oranı
- 14: Yok. Kullanılan 8 terim kutusunun hepsi glossary.csv'de mevcut (ROUGE, faithfulness (to source), extractive summarization, abstractive summarization, coverage / density, lead-3, hallucination, LLM-as-judge)
- 15: Yeni terim önerileri
- 15: MQM (Multidimensional Quality Metrics)
- 15: Bölümdeki 8 kenar notu (bütçe 10): BLEU, chrF, COMET, beam search, benchmark contamination, back-translation, translate-train, translate-test. Hepsi glossary.csv'de var; check-glossary-use temiz
- 16: locale / yerel ayar: dil ve bölgeye bağlı biçim ve harf eşleme kuralları; str.lower() yerelden bağımsız
- 16: combining character / birleşen işaret: kendi başına yer kaplamayan, önceki harfe eklenen işaret (U+0307)
- 16: case folding / büyük-küçük harf katlama: karşılaştırma için harf ayrımını kaldırma; casefold() yerele duyarlı değil
- 16: morphological disambiguation / morfolojik belirsizlik giderme: olası çözümlemelerden bağlama uygun olanı seçmek
- 16: morphological analysis / morfolojik çözümleme: glossary'de yok, eklenmesi önerilir
- 17: Gerekmedi: kullanılan 8 terim glossary.csv'de var. Öneri (isteğe bağlı): paired comparison / eşleştirilmiş karşılaştırma ve label bias / etiket yanlılığı terimleri birden çok bölümde (12, 17, 18, 22) geçiyor; sözlüğe ekl
- 18: logit (logit): softmax'tan önceki ham puan. Bölümde sık geçiyor, glossary'de yok
- 18: softmax (softmax), greedy decoding (açgözlü kod çözme), top-p / nucleus sampling (top-p / çekirdek örnekleme): glossary'de yok. softmax 6. ve 7. bölümde, greedy 6. bölümde de geçiyor; top-p yalnız bu bölümde
- 18: grammar-aligned decoding (gramerle hizalanmış kod çözme)
- 18: fabricated field rate (uydurulan alan oranı): 1. ve 18. bölümde kullanılıyor; tanım için paydaya dikkat
- 18: incremental parsing (artımlı ayrıştırma) ve streaming (akış)
- 18: JSON mode (JSON kipi) / strict schema adherence (şemaya sıkı uyum): ayrım 18.4'te
- 19: Yeni terim yok. Üç yeni sözlük kutusu (BM25, stemming, vector database) en/appendices/glossary.csv'deki mevcut girdileri kullanıyor
- 19: İsteğe bağlı öneri: hedef-isabeti@k (success@k) metinde sık geçiyor; ileride sözlüğe eklenebilir (success@k → hedef-isabeti@k)
- 20: Bu bölümde 9 terim kutusu var: chunk, cross-encoder, recall-k, grounding, abstention, prompt-injection, lost-in-the-middle, prompt-caching, faithfulness. Hepsi mevcut sözlük terimleri
- 20: scripts/tr-terms.sh faithfulness slug'ını NOT IN GLOSSARY diye işaretliyor, çünkü sözlükteki ad faithfulness (to source). Bölüm 14 ve 22 de aynı gloss-faithfulness slug'ını kullanıyor. Kitap genelinde bir slug eşlemesi y
- 20: Önerilen yeni terimler
- 21: Gerekmedi: kullanılan 8 terimin hepsi glossary.csv'de var. İsteğe bağlı öneri: coverage / kapsama (çekimserlikle birlikte 18, 21, 22'de geçiyor) ve character error rate (CER) / karakter hata oranı (15 ve 21) sözlüğe ekle
- 23: Yok. Eklenen iki terim kutusu (tool call → araç çağrısı, idempotency) glossary.csv'de mevcut
- 23: İsteğe bağlı aday: onay kapısı (approval gate) bölümde terim kutusu olmadan kullanılıyor; 24 ve 37 de kullanıyorsa ortak terim olabilir
- 24: Bu bölümde yeni terim eklenmedi
- 24: İki yeni terim kutusu sözlükte zaten var olan terimleri kullanıyor: araç çağrısı (tool call) ve kısıtlı kod çözme (constrained decoding). Bölümde toplam altı kutu var
- 24: Öneri, ertelenmiş karar uyarınca yalnızca not olarak
- 25: Yeni terim gerekmedi. Eklenen üç kutunun terimleri glossary.csv'de var: context window, prompt caching, lost in the middle
- 25: İsteğe bağlı öneriler
- 25: pinned context / sabitlenmiş bağlam (25 ve 26'da geçebilir)
- 25: needle-in-a-haystack (NIAH) / samanlıkta iğne (20, 22 ve 25'te geçiyor)
- 27: Bölümdeki dört terim kutusu sözlükte zaten var olan terimleri kullanıyor: araç şeması (tool schema), idempotency, prompt enjeksiyonu (prompt injection), kademeli açılım (progressive disclosure)
- 27: Sözlükte olmayan, bu bölümde geçen terimler. Ertelenmiş karar uyarınca yalnız not olarak
- 30: Yeni terim kutuları sözlükte var olan terimleri kullanıyor: idempotency, trajectory, step cap (adım bütçesi), LLM-as-judge (LLM hakemi), position bias (konum yanlılığı), benchmark contamination (benchmark bulaşması). Top
- 30: Öneri, ertelenmiş karar uyarınca yalnızca not olarak
- 31: goodput → DistServe ile birlikte gelecekte gerekebilir
- 32: semantic cache / anlamsal önbellek: gelen isteğe embedding benzerliğiyle en yakın saklı isteğin yanıtını döndüren önbellek; eşik tek başına yanlış isabeti önlemez
- 32: exact-match cache / tam eşleşmeli önbellek: bayt bayt aynı istek için saklı yanıtı döndüren önbellek; anahtar model sürümü, parametreler, kiracı, yetki ve veri sürümünü kapsamalı
- 32: virtual key / sanal anahtar: gerçek sağlayıcı anahtarına eşlenen, takım ya da servis başına sınır taşıyan kimlik bilgisi
- 32: retry budget / yeniden deneme bütçesi: yeniden denemelerin trafiğe oranına konan tavan (örnek: %10)
- 32: circuit breaker / devre kesici: arıza eşiği aşılınca bir bağımlılığa istek göndermeyi soğuma süresi boyunca durduran düzenek
- 37: Bu bölümde sözlüğe yeni terim eklenmedi. Altı terim kutusu mevcut terimleri kullanıyor: korkuluk, precision, recall, sağlama toplamı, idempotency, taban oran
- 37: Öneriler, yalnız not olarak
- 39: ADR / mimari karar kaydı (architecture decision record)
- 39: golden path (desteklenen standart yol)
- 39: ajan kayıt defteri (agent registry)
- 39: pre-mortem
- 39: choke point / tek geçiş noktası
- 39: kabul vakası (acceptance case), isteğe bağlı
