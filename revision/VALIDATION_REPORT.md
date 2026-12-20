# Doğrulama Raporu

Gerçekleştirilen kontroller, sonuçlar, tespit edilen sorunlar ve çözümler.
Yalnız gerçekten çalıştırılan kontroller "geçti" olarak yazılır.

## Ortam

| Bileşen | Sürüm / yol |
|---|---|
| Quarto | 1.11.9 (resmî macOS tarball, `~/.local/quarto-dl/quarto`) |
| Node | v24.15.0 (`check-ojs`) |
| Python (kontrol betikleri) | 3.15.2 (Homebrew `python3`) |
| Python (kod örnekleri) | 3.13.13 venv: `NLP_TR_Revizyon/.venv` — numpy 2.5.5, scikit-learn 1.10.0, pandas, scipy, matplotlib, snowballstemmer, wordfreq, rouge-score, sacrebleu, seqeval |
| Depo | `NLP_TR_Revizyon/uygulamali-dogal-dil-isleme`, dal `tr-revizyon`, temel `546e000` (GitHub `main` ile aynı, 20 Aralık 2026) |

## Faz 0 — Başlangıç durumu (revizyondan önce)

| Kontrol | Sonuç |
|---|---|
| Revizyon dosyalarının işaret ettiği dosya sürümleri | 45/45 dosyanın blob kimliği güncel kaynakla birebir aynı; satır referansları geçerli |
| `make check` | Geçti. `check-links`: 1 atıfsız bib girdisi (bilgi). `check-suffixes`: `tr/chapters/35-uretim-degerlendirme.qmd: @sec-llm-degerlendirme'deydi` elle kontrol edilecek (hata değil) |
| `quarto render tr` (izole kopya) | Geçti, 57,6 sn, uyarı yok |
| Türkçe defter deposu | `bbardakk/uygulamali-dogal-dil-isleme-notebooks` herkese açık; `tr/chapters/` altında yalnız 01, 02, 03, 04, 05, 08 defterleri var |

## Süreç notları

- **Bölüm 06:** Editör, Jurafsky & Martin SLP3 3. bölümün herkese açık PDF'ini bir kez onay almadan `curl` ile indirdi ve açmadan sildi; bir WebFetch denemesi de PDF'i araç çıktı klasörüne kaydetti. Bu dosyalardan içerik alınmadı. Sonraki editörlere dosya indirmemeleri hatırlatıldı.
- **Bölüm 04:** Uzun bağımlılık cümlesi ("Paket mağazadan geçen hafta yola çıkmasına rağmen gecikti") UDPipe 2 çevrimiçi hizmetiyle çözümlendi (kurgusal cümle; kişisel veri yok).
- **Bölüm 08:** Tokenizer sayımları için `tiktoken`, `tokenizers` ve `sentencepiece` proje venv'ine kuruldu. `tiktoken` ilk kullanımda cl100k_base (1,68 MB) ve o200k_base (3,61 MB) sözlük dosyalarını OpenAI'nin herkese açık deposundan indirdi. Model ağırlığı ve PyTorch indirilmedi; ücretli API kullanılmadı.
- **Ek A / Ek F:** Kurulum ölçümleri için makinede zaten kurulu olan ollama (0.40.21) ve 6 Aralık 2026'dan beri yerelde duran `qwen3.5:9b` modeli kullanıldı; yeni model indirilmedi. Defter deposunun paketleri geçici bir ortama kuruldu (~0,6 GB), iş bitince silindi. WikiANN ve 20 Newsgroups verileri makinedeki mevcut önbellekten okundu (önbellekte bugün oluşturulmuş dosya yok).
- **Kitap geneli (mobil):** Dar ekranda tablo ve uzun formül taşması `tr/_includes/tr-styles.html` ile çözüldü (tema dosyaları İngilizceyle aynı kalmak zorunda). Tarayıcıda 375 px'te Faz 11'de yeniden doğrulandı (aşağıda “Son tam render ve tarama”).

## Bölüm doğrulamaları

(Bölüm raporlarından toplanır.)

## Global doğrulama

(İki ara tarama ve Faz 11'deki son tarama tarihleriyle aşağıda.)

### Ara tam render ve tarayıcı taraması (20 Aralık 2026, koordinatör)

- **Tam render.** `quarto render tr` (Quarto 1.11.9), scratchpad'teki temiz bir kopyada çalıştırıldı. Kopya, 26. bölümün kaydedildiği 424b421 commit'inden `git archive` ile alındı. 49 dosya, çıkış kodu 0, süre 72 sn. İki Citeproc uyarısı ("citation 1/5 not found") 20. bölümün o anki eski sürümünden geliyordu; yeni 20'de düzyazıdaki `@1`/`@5` giderildi. HTML'de çözülmemiş çapraz bağlantı (`?@…`) yok.
- **375 px taraması.** Ölçütler: sayfa yatay taşması, `.observablehq--error` sayısı, bekleyen OJS hücresi ve konsol hatası. Şekil, kod, tablo ve formül kutularının dışında sağ kenarı aşan öğe de arandı. Taranan sayfalar: ana sayfa, önsöz, künye, 01–19, 21–26 ve Ek A–F.
  - Hiçbir sayfada sayfa taşması, OJS hatası ya da konsol hatası çıkmadı.
  - 17. bölümde OJS'nin gerçekten çalıştığı ayrıca doğrulandı: 21 hücre, 9 girdi, bekleyen hücre yok.
  - Ana sayfadaki token şeridi ekranın dışına uzanıyor, ama sayfa taşmıyor (dekoratif, kırpılıyor).
  - 23. bölümde bir şekil kendi kaydırma kutusunda 640 px kalıyor; bu bilerek yapılmış.
- **Şekil okunurluğu.** 760 birimlik şekiller 375 px'te yaklaşık 0,4 ölçeğe iniyor ve içlerindeki yazılar 5–6 px kalıyordu. eafc7be ile şekiller viewBox genişliğinin %80'inin altına inmiyor ve kendi kutularında kaydırılıyor. 5. ve 19. bölümde ölçüldü: şekil 608 px, sayfa taşması 0, OJS ve konsol hatası 0.
- **Henüz yapılmayanlar.** 27–39. bölümler bu taramaya girmedi. Koyu tema bu taramada açılmadı; bölüm editörleri kendi bölümlerinde denetledi. Son tam render ve tarama, bütün bölümler bitince Faz 11'de yinelenecek.

### Ara tam render ve tarama 2 (20 Aralık 2026, koordinatör)

- **Tam render.** 4179b9a commit'inden (`git archive`, bölüm 22 kaydı) temiz kopyada `quarto render tr`: 49 dosya, çıkış kodu 0, süre 95 sn, uyarı yok.
- **375 px, 27–34.** 27, 28, 29, 30, 31, 32, 33 ve 34'te sayfa taşması, OJS hatası ve konsol hatası yok. OJS bloklarının sayısı bölüm başına 9–14.
- **Koyu tema, 49 sayfa.** Quarto'nun tema düğmesiyle koyu temaya geçildi. Bütün sayfalar 375 px'lik iframe'lerde sırayla yüklendi. Her sayfada koyu sınıfı uygulanıyor ve OJS hatası yok. Koyu zeminde koyu SVG yazısı ya da büyük açık kutu arandı. İframe'de 02, 04, 07 ve 12 işaretlendi, ama gerçek sekmede sayfa baştan sona kaydırılarak (bütün OJS grafikleri çizildikten sonra) yeniden sayıldığında dördünde de sıfır çıktı. İşaretler, tema sınıfı uygulanmadan çizilen grafiklerden kaynaklanan iframe yan etkisiydi. 29'daki şekil koyu temada ekran görüntüsüyle de kontrol edildi.
- **Düzeltme: ilk ara taramanın kaçırdığı taşma.** Aynı taramada 07 (500 px), 11 (514 px), 18 (383 px), Kaynakça (833 px) ve Ek F (902 px) 375 px'te sayfayı genişletiyordu. İlk ara tarama bu sayfaları temiz göstermişti; o ölçüm yanlıştı. Neden, satır içi koddaki ve bağlantılardaki uzun dizgiler: `torch.nn.functional.scaled_dot_product_attention`, JSON örnekleri, Hugging Face ve USENIX URL'leri. Tema satır içi koda `white-space: pre` veriyor. 6309cf2 ile `tr-styles.html`'e dar ekran kuralı eklendi. Kural canlı sayfalara enjekte edilerek beş sayfanın da 375 px'e indiği doğrulandı. Son render'da yeniden ölçülecek.
- **Henüz yapılmayanlar.** 35, 38 ve 39 bu render'a girmedi. 36 ve 37 render'dan sonra kaydedildi. Son render ve son tarama Faz 11'de yapılacak.


### Son tam render ve tarama (20 Aralık 2026, koordinatör, Faz 11)

Bütün bölümler kaydedildikten sonra, son commit'te (620f528) yapıldı.

- **`make check` (tam hedef, `make -k` değil).** Çıkış kodu 0. glossary-check (239 terim; `c-glossary.qmd` ve `c-sozluk.qmd` güncel), check-numbering, check-links (bütün çapraz bağlantılar, atıflar ve bölüm bağlantıları çözülüyor), check-glossary-use (428 terim açıklaması, hepsi çözülüyor), check-ojs (777 hücre ayrışıyor, 611 adlı hücre, yineleme yok), check-themes (iki stil dosyası İngilizceyle aynı), check-tables, check-markdown, check-suffixes (0 ek sorunu). `check-links --strict` tek uyarı veriyor: `mikolov2018advances` tanımlı ama atıf yok. Girdi iki baskının ortak `en/references.bib` dosyasında ve revizyondan önce de vardı; dokunulmadı.
- **Tam render.** 620f528'den `git archive` ile alınan temiz kopyada `quarto render tr` (Quarto 1.11.9): 49 HTML, çıkış kodu 0, 78 sn, günlükte uyarı yok. HTML'de çözülmemiş çapraz bağlantı (`?@sec`, `?@fig`, `?@tbl`) yok.
- **375 px + koyu tema, 49 sayfanın tamamı.** Sayfalar 375 px'lik iframe'lerde koyu temayla sırayla yüklendi ve sonuna kadar kaydırıldı. Ölçütler: sayfa yatay taşması, koyu tema sınıfı, `.observablehq--error`, koyu zeminde zeminle aynı parlaklıkta SVG yazısı ve yeni olarak gizli kalan içerik (yüksekliği 2 px'ten az olup 300 karakterden uzun metin taşıyan öğe). Sonuç: 49 sayfada taşma yok, 49'unda koyu tema uygulanıyor, 732 OJS çıktısında hata yok, gizli içerik yok. İframe ölçümü 02, 04 ve 07'de koyu SVG yazısı işaretledi; aynı sayfalar gerçek sekmede ve daha uzun beklemeyle yeniden ölçüldüğünde sayı 0. Grafik renkleri sayfa yüklenirken okunduğu için kısa beklemeli iframe ölçümü yanlış alarm veriyor (ara tarama 2'deki gözlemle aynı).
- **Kod bloklarının toplu yeniden koşusu.** 620f528'deki bütün TR bölüm ve eklerindeki ```` ```python ```` blokları (42 dosyada 212 blok) proje venv'inde (Python 3.13.13) bölüm sırasıyla, her dosya kendi ad alanında çalıştırıldı; çıktı, hemen ardından gelen ```` ```text ```` bloğuyla karşılaştırıldı. Model ya da veri indirmesi gerektiren dört dosya atlandı (08: `transformers`; 13 ve Ek F: `datasets`; 32: `urlopen`; 35 blok). 02'deki `fetch_20newsgroups` makinedeki önbellekten okundu; 03'teki GloVe ve text8 `~/gensim-data` önbelleğinden yüklendi (gensim'in kendi `information.json` güncellemesi dışında indirme yok). 21'deki bilet bloğu, kodun istediği gibi Türkçe harfleri kapsayan bir yazı tipiyle (macOS'taki Arial Unicode, geçici kopya) çalıştırıldı. Sonuç, çalışan 38 dosyadaki 177 blok için:
  - **131 blok birebir eşleşti**; 19 blok hatasız çalıştı ama çıktı iddiası taşımıyor.
  - **8 fark.** 03'teki 6 blok hesabı gösteriyor, tablodaki çıktıyı basan satırlar kitapta yazılı değil (özgün baskının deseni; blok boş çıktı veriyor, sayı uyuşmazlığı yok). 04'teki 1 blok veri yüklenemediği için boş. Ek A'daki 1 blok kurulu sürümleri basıyor (3.14.5/2.5.2/3.0.5/1.9.0 yerine bu makinede 3.13.13/2.5.5/3.1.2/1.10.0); Ek A bu satırı kitabın başvuru ortamı olarak veriyor (“Sürümler bu satırla aynıysa…”); eşleşen 131 blok bu makinedeki farklı sürümlerle de aynı çıktıyı verdi.
  - **19 hata.** 15'i çıktı iddiası olmayan parçalar: önceki bölümün verisine (`df`, `test`, `clf`, `y`), metinde tanımlanan nesnelere ya da kurulu olmayan paketlere (27'de `pydantic`, `fastmcp`) dayanıyor. Çıktı iddiası taşıyan 4'ü özgün ölçümler: 04'te Türkçe ürün yorumları parquet'i (veri indirme izni yok; 04 raporunda yazılı), 14'te XL-Sum dosyası, 03'te tanımı sonraki yeniden üretim bloğunda olan `sents` (özgün baskıda da aynı sıra).
  - Koşucu ilk turda ```` ``` python ```` (boşluklu) çitleri atlıyordu; 12 ve 14 düzeltilmiş koşucuyla yeniden çalıştırıldı ve bu bloklar (14'te `TurkishTokenizer` / `OnEkTokenizer`) eşleşti.
- **Konsol.** Ana sayfa ve 34–39 iframe'lerde yüklendi, `error`, `unhandledrejection` ve `console.error` dinlendi; hiçbiri gelmedi. Sekmenin kendi konsolunda da hata yok. Dinleyici sayfa betiklerinden hemen sonra takıldığı için çok erken bir hata kaçmış olabilir.
- **Tıklama denemesi.** Bölüm 39'daki KB-1/KB-2 aracında bir tahmin düğmesine basıldı; adımlar açıldı, KB seçicileri ve araç düğmeleri göründü, hata yok, sayfa 375 px'te taşmıyor.
- **Bulunan ve düzeltilen hata: ana sayfanın içeriği hiç görünmüyordu.** `# Hoş geldiniz {.unnumbered .visually-hidden}` başlığının sınıfını Pandoc bölüm sarmalayıcısına (`section.level1`) da veriyor. Ana sayfanın bütün içeriği (hero, içindekiler, “Bu kitap nasıl çalışır”, Güncellemeler) 1×1 px'lik gizli bir kutudaydı; okur yalnız başlık bloğunu ve altbilgiyi görüyordu. Yayındaki sitede (Quarto 1.10.18) de durum aynı; İngilizce ana sayfada da (`#welcome`). 620f528 ile `tr/_includes/tr-styles.html`'e bu bölümü görünür kılan bir kural eklendi; `h1` ekran okuyucular için gizli kaldı, `index.qmd`'nin başlık ve çapa yapısı değişmedi. İçerik görünür olunca iki sorun daha çıktı ve aynı commit'te düzeltildi: “Ek D — Bitirme Projesi …” çapraz bağlantısı (`white-space: nowrap`) sayfayı 375 px'te 534 px'e genişletiyordu; Güncellemeler tablosunda tarih sütunu %42 genişlikteydi (şimdi %12).
- **Önceki taramalar hakkında düzeltme.** Ara tarama 1 ve 2 ana sayfayı temiz saydı. Ölçüt yalnız taşmaydı ve içerik gizli olduğu için taşma da yoktu; sayfanın görünmediği fark edilmedi. Faz 1'de yazılan ana sayfa metni ilk kez bu taramada okur gözüyle görüldü ve baştan sona okundu.
- **Yapılmayanlar.** Açık tema 375 px'te bu turda ayrıca taranmadı (yerleşim temadan bağımsız; açık tema ara tarama 1'de 01–26 için tarandı). OJS araçlarının etkileşimi bu turda yalnız Bölüm 39'da elle denendi; diğerleri için bölüm raporlarındaki tarayıcı denemelerine dayanılıyor, bazı bölümlerde yalnız kod düzeyinde denetim var (bölüm bölümlerinde yazılı). Ekran okuyucuyla gerçek erişilebilirlik testi yapılmadı. Kaynakta denetlenen: `viewBox`'lı 111 statik SVG'nin hepsinde `role="img"` ve `aria-label` var.

### EN ana sayfa düzeltmesi ve yayın öncesi son koşu (20 Aralık 2026, kullanıcının isteğiyle)

- **Değişiklik:** Yeni `en/_includes/home-visible.html` (TR'deki görünürlük kuralının aynısı), yalnız `en/index.qmd` ön bilgisinden eklendi. EN bölümleri ve tema dosyaları değişmedi.
- **`make check`:** rc 0.
- **Tam render:** `quarto render en` rc 0 (61 sn), `quarto render tr` rc 0 (83 sn). EN günlüğündeki iki “fenced div” uyarısı (02) ve 14'teki `@sec-summarization-proxy-bugs` uyarısı EN bölümlerinde önceden vardı; bu değişiklikten gelmiyor.
- **Render yan etkileri geri alındı:** Quarto 1.11.9 `en/_freeze/site_libs/clipboard/clipboard.min.js` dosyasını sildi ve `en/.gitignore`, `tr/.gitignore` oluşturdu; üçü de commit'e girmedi.
- **Tarayıcı:** CI'daki gibi birleştirilmiş site yerelde açıldı. EN ana sayfa 375 px (koyu) ve masaüstünde (açık) içeriğiyle görünüyor, gizli `h1` 1×1 px kalıyor, sayfa taşması yok; “Updates” tablosu 65/259 px. TR ana sayfa 375 px koyu temada görünüyor, taşma yok. Kök adres `/en/`'e yönleniyor.

<!-- AUTO:BEGIN bolumler -->
### 01 · NLP: Neden ve Neden Şimdi

- **make check:** Bu bölüme ait satır yok.
  - glossary-check, numbering, glossary-use (bölümde 8 gloss), ojs, themes, tables ve markdown temiz.
  - check-links başka bölümün satırıyla düşüyor (08: @penedo2025fineweb2; daha önce 07: jain/wiegreffe).
  - check-suffixes başka dosyaların satırlarıyla düşüyor (35, Ek D, Ek E).
  - Bölümdeki tek ek hatası (`@sec-karsilastirma'teki`) düzeltildi.
- **Sandbox render:** başarılı. Uyarıların tamamı tek dosya render'ına özgü "Unable to resolve crossref". Atıf uyarısı yok.
- **Tarayıcı (yerel sunucu, 127.0.0.1):**
  - 3 widget çalışıyor, OJS hatası yok, konsol hatası yok;
  - quiz, zaman çizelgesinin 7 görünümü ve alan seçicinin 6 seçeneği tıklanarak denendi;
  - SVG metin kutularında taşma yok (getBBox).
- **SVG XML ayrıştırma:** 2/2 başarılı (kaynak `.qmd` ve render HTML). Marker id'leri benzersiz.
- **Sandbox** silindi.

**Bekleyen / doğrulanamayan.**

- **Mobil tablo taşması (375 px, tema düzeyi):**
  - Kitabın markdown tablolarında dar ekranda yatay kaydırma kuralı yok.
  - Bu bölümde mevcut karşılaştırma tablosu yaklaşık 544 px'e taşıyor.
  - Yeni üç sütunlu tablonun en dar içerik genişliği yaklaşık 356 px; kullanılabilir alan 323 px.
  - Tema dosyaları yetki dışında. Öneri: `tr/theme` + `en/theme` içinde tablolar için `overflow-x: auto` sarmalayıcısı.
- **Defterin Colab'da çalışması** doğrulanmadı (yerelde de çalıştırılmadı; içerik okundu).
- **Defterin anlatımı** hâlâ ürün yorumları üzerine kurulu. TR-42 kural örneği defterde yok; ayrı depoda ileride eklenebilir.

### 02 · Veri Olarak Metin: Token'lar, Normalleştirme, Zipf

- **`make check` hedefleri tek tek çalıştırıldı.**
  - glossary-check, check-numbering, check-links, check-glossary-use, check-ojs, check-themes, check-tables, check-markdown: hepsi exit 0.
  - check-suffixes exit 1, ama yalnız `tr/appendices/b-matematik.qmd:321` yüzünden; 02 dosyasına ait satır 0.
  - Bir ara check-links Bölüm 8'deki `@penedo2025fineweb2` yüzünden kırmızıydı; son çalıştırmada yeşil.
- **`qa_chapter.py 02`:** status_box=False, method_note, short_path, goals, sezgi, exercises ve takeaways True; mulakat_q=12, deeper_groups=3, deeper_links=18, en_link=True, svg=2, domain_hits=0, todo=0, dash_per_1k=0,4, not_but_per_1k=0,5.
- **Sandbox render** (quarto 1.11.9, son düzenlemelerden sonra yeni sandbox): exit 0, citation uyarısı yok.
  - 46 “Unable to resolve crossref” uyarısının hepsi başka bölümlere ait çapalar (tek dosya render'ının beklenen sonucu; `sec-metin-veri-bpe/-baytlar` Bölüm 8'de tanımlı).
  - Tarayıcı denetimi (bir önceki render'da; OJS kodu sonradan değişmedi): OJS hata kutusu 0, araç 4.
- **SVG XML ayrıştırma:** 2 SVG, 0 hata.
- **Çapalar:**
  - Özgün dosyadaki 26 açık çapanın hepsi render çıktısında var.
  - Başlığı değişen bölümlerin eski otomatik id'leri boş span olarak eklendi ve çıktıda doğrulandı: `problem-tek-cümlede`, `adım-sözlük-sadece-bir-dizindir`, `adım-one-hot-vektör-olarak-kelime-ve-neden-yetmediği`, `adım-belge-one-hotlarının-toplamıdır`, `adım-belgeleri-kosinüs-benzerliği-ile-karşılaştırmak`.
  - Kalan eski otomatik id'ler kapalı kutu başlıklarıydı; Quarto bunlara id vermiyor. Eski SVG marker id'leri (`geo-a/b/c`, `pl-a`) tema kuralı gereği `ch02-` önekiyle yeniden adlandırıldı. tr/ ve en/ içinde bu id'lere bağlantı yok.
  - Defterin bağlandığı 12 çapa da var. Yedisi açık id (`sec-metin-veri-tokenlar`, `-normallestirme`, `-kelime-siniri`, `-zipf`, `-heaps`, `-vektorler`, `-sinirlar`), beşi otomatik ya da span id (`bütün-bunların-hâlâ-bir-önemi-var-mı`, `bunlar-gerçekte-nerede-çalışıyor`, `sezgi-kontrolleri`, `mülakat-soruları`, `alıştırmalar`).
- Sandbox silindi.

**Bekleyen / doğrulanamayan.**

- **Defter (ayrı depo) güncellenmedi.** Okundu, yerelde çalıştırılmadı; yapılacaklar aşağıda.
- **Dar ekran kontrolü:** yalnız SVG/OJS genişliği ve kod yorumları için yapıldı. Uzun tabloların telefonda yatay kaydırma isteyip istemediği gözle denetlenmedi.
- **Uzunluk:** bölüm 584 satır uzadı. Kısaltma gerekirse ilk aday “Bunlar gerçekte nerede çalışıyor” içindeki hashing/shingle paragraflarıdır.

### 03 · Embedding'ler (Kelime Temsilleri): Koordinat Olarak Kelimeler

- **make check:** Kendi dosyama ait satır yok. Hedefler tek tek koşturuldu:
  - geçti: check-ojs (545 hücre, çakışma yok), check-markdown, check-tables, check-glossary-use, check-themes, glossary ve numbering;
  - check-links yalnız 08 `@penedo2025fineweb2` yüzünden düşüyor;
  - check-suffixes yalnız 35 ve ek A/B yüzünden düşüyor.
- **qa_chapter.py 03:**
  - `status_box=False`, `method_note=True`, `short_path=True`, `mulakat_q=12`, `deeper_groups=3`, `en_link=True`, `svg=5`, `dash_per_1k=0.6` (önce 3,8).
  - `todo=1`: `Inputs.text`'in `placeholder:` özelliği, yanlış pozitif.
  - `domain_hits=2`: yukarıda gerekçeli.
- **Sandbox render** (`sb-03-EttP`, `quarto render chapters/03-gommeler.qmd`): rc = 0, iki kez (son düzenlemelerden sonra da). Uyarıların tamamı tek dosya render'ında beklenen “Unable to resolve crossref @sec-…”; atıf uyarısı yok.
- **Tarayıcı** (yerel sunucu): 8 widget, 5 grafik, OJS hatası yok, okumalar doğru. Eksen etiketleri Türkçe biçimde (“−0,5”, “200.000”).
- **SVG XML ayrıştırma:** 5/5 `xml.etree` ile ayrıştı.
- Sandbox, yerel sunucu ve tarayıcı sekmelerim silindi/kapatıldı.

**Bekleyen / doğrulanamayan.**

- **Defter deposu:** bölümle tutarlılık için şu hücrelerdeki endüstriyel örneklerin tren/train örneğine güncellenmesi gerekiyor: 19, 20, 21, 23, 33, 34, 43, 53, 54, 74, 83, 96. Ayrı depo olduğu için dokunulmadı.
- Koyu tema ve 375 px yalnız kod düzeyinde ele alındı (`--fig-*` belirteçleri, `Math.max(300, …)` genişlikleri); ekran görüntüsüyle denetlenmedi.
- Tam kitap render'ı yapılmadı; çapraz referans çözümü yalnız etiketlerin `tr/**/*.qmd` içinde var olmasıyla denetlendi.

### 04 · Metin Temsillerini Karşılaştırmak: Sayımlar ve Embedding'ler

- **make check:** `check-links` başka bölümlerdeki eksik bib anahtarları yüzünden düşüyor ve zinciri durduruyor: 05 `calderon2025alternative`, 07 `jain2019attention` / `wiegreffe2019attention`, 08 `penedo2025fineweb2`. Kalan hedefler tek tek koşturuldu:
  - glossary-check, check-numbering, check-glossary-use, check-ojs, check-themes ve check-tables geçti;
  - check-markdown (05:2058) ve check-suffixes (35 ve ek A) yalnız başka dosyalar yüzünden hata veriyor.
  - **Bu bölüme ait satır yok** (links, markdown ve suffixes çıktılarında 04 için 0 satır).
- **Sandbox render** (`sb-04-xrtK`, `quarto render chapters/04-karsilastirma.qmd`):
  - rc = 0.
  - Uyarıların tamamı “Unable to resolve crossref @sec-…”; tek dosya render'ında beklenen durum, özgün baseline'da da vardı.
  - Bütün @sec hedefleri `tr/**/*.qmd` içinde bulundu.
  - Atıf uyarısı yok; iki yeni bib anahtarı render edildi.
  - 21 çapa/id render HTML'inde var; sayfa içi `](#…)` bağlantılarının hepsi çözülüyor.
- **Tam kitap render'ı:** sandbox'ta `quarto render` (49 dosya) rc = 0. 04 için hiçbir uyarı yok; bu bölümdeki 30 çapraz referansın tamamı çözüldü (“Bölüm 2”, “Bölüm 3” …). Kitaptaki diğer uyarılar başka dosyalara ait: 02'de açık kalan `:::`, 07/08/19/20'de bulunamayan atıflar, 14'te bir çapa.
- **SVG XML ayrıştırma:** 3/3 SVG `xml.etree` ile ayrıştı.
- **Taşma denetimi:** tarayıcıda (1400 px) `getBBox` ile yapıldı; viewBox ya da kutu taşması yok.
- **Görsel kontrol:** OJS etkileşimi ve iki SVG tarayıcıda incelendi. Dar ekranda çubuk grafiğin kesilen yüz etiketleri düzeltildi: tek eksenli satır etiketleri ve çubuk içi değerler.

**Bekleyen / doğrulanamayan.**

- Yoğun satırların ve tabloların yeniden ölçümü yapılmadı (veri indirme izni yok). Sayılar özgün ölçümlerdir ve defter onları yeniden üretiyor.
- Karışıklık matrisi ön ayarları ölçüm değil, türetilmiş değerler (metinde böyle yazıyor).
- Koyu tema yalnız kod düzeyinde ele alındı: widget renkleri `--fig-*` belirteçlerinden okunuyor, çubuk içi yazı `--fig-surface`. Koyu temada ekran görüntüsüyle denetlenmedi.
- Telefon genişliğinde (375 px) render denetlenmedi; widget genişliği `Math.max(320, …)`.

### 05 · Veri, Etiketleme ve Referans Etiketler

- **make check** (`make -k check`): kendi dosyama ait satır yok.
  - Çalıştırma sırasında bulunan bir `check-markdown` hatası (L2058, satır başında "19.") düzeltildi.
  - Kalan kırmızılar başka dosyalarda: `check-links` için `tr/chapters/08-on-egitim.qmd:531 @penedo2025fineweb2` (bir ara 07'deki iki anahtar da görünüyordu); `check-suffixes` için 35 ve Ek A.
  - glossary-use, ojs, themes, tables ve markdown geçiyor.
- **Sözlük kutuları:** 9 (sınır 10).
  - 7'si önceden vardı: gold-standard, annotation-guideline, inter-annotator-agreement-iaa, cohen-s-kappa, adjudication, class-imbalance, label-leakage.
  - Yeni 2'si: `label-noise`, `out-of-fold-prediction`.
  - Hepsi glossary.csv'de; metinde her biri tek kez işaretli.
- **qa_chapter.py 05:** status_box=False, method_note=True, short_path=True, mulakat_q=10, deeper_groups=3, deeper_links=10, en_link=True, svg=4, domain_hits=0, todo=0, dash_per_1k=0,6, not_but_per_1k=1,4.
- **Sandbox render:** üç kez çalıştırıldı, sonuncusu son düzenlemelerden sonra; exit 0. Bir kez yerel sunucuyla tarayıcıda test edildi. Sandbox'lar silindi.
  - Uyarıların hepsi başka bölümlere giden `@sec-` çapraz göndermeleri (25 uyarı, 10 hedef). Tek dosya render'ında beklenen durum; hedeflerin hepsi `check-links` ile doğrulandı.
  - "Citation not found" yok. Bölüm içi göndermeler (`@sec-etiket-denetimi`, `@sec-sizinti`) çözülüyor.
- **SVG XML ayrıştırma:** 4/4 SVG `xml.etree.ElementTree` ile ayrıştı. viewBox genişlikleri ≤ 760; marker id'leri ch5a1–ch5a3, tekrar yok.

**Bekleyen / doğrulanamayan.**

- Elle okumaya dayanan sayımlar (100 satır, 40 itiraz) hâlâ tek okuyucuya ait. İkinci bir kör okuyucu yok; metin bunu her yerde söylüyor.
- Ölçüm bloklarının yeniden çalıştırılması (out-of-fold, ızgara, sızıntı) bu revizyonun kapsamı dışında kaldı. Defterle farklar yöntem notunda belirtildi.
- Sözlük kuralının ifade listeleri sayfada yok; 2×2 tablo sayfadan yeniden üretilemiyor (metinde açıkça yazılı).
- Bölüm uzadı (ana metin +%10). Bunun büyük kısmı kılavuz v2 tablosu, kappa sezgisi ve iki türetimden geliyor. İkinci bir turda kısaltma adayları:
  - "Temizlik gerçekte ne kazandırdı" kısmındaki iki not,
  - bütçe bölümünün emek paragrafı.

### 06 · Dil Modelleri: Saymaktan Sinir Ağlarına

- **make check:** tam hedef, başka bölümlerdeki sorunlar yüzünden `check-links` adımında duruyor (05: `calderon2025alternative`; 07: `jain2019attention`, `wiegreffe2019attention`; 08: `penedo2025fineweb2`). Kalan hedefler tek tek çalıştırıldı:
  - `check-glossary-use`, `check-ojs`, `check-tables`, `check-themes`, `glossary-check`, `check-numbering`: geçti.
  - `check-markdown` ve `check-suffixes`: başka dosyalardaki sorunlar yüzünden hata veriyor (05, 35, Ek A).
  - `check-links`, `check-markdown`, `check-suffixes` çıktılarında **06 dosyasına ait satır yok.**
- **Sandbox render** (`quarto render chapters/06-dil-modelleri.qmd`, ayrı kopyada; son sürümle yeniden yapıldı): çıkış kodu 0. 32 uyarının hepsi tek dosya render'ında beklenen "Unable to resolve crossref" uyarısı; başka uyarı yok. Sandbox silindi.
- **SVG XML ayrıştırma:** kaynakta ve render edilmiş HTML'de 4/4 SVG `xml.etree` ile ayrıştı.
- **Tarayıcı (yerel sunucu, sandbox çıktısı):**
  - İki OJS aracı hatasız yüklendi; varsayılanlar ve uç durumlar (0, $10^{-6}$; 4 ve 239.055 olay; cümle ve bağlam değişimi) denendi.
  - 375 px genişlikte araçların SVG'leri sığıyor.
  - Koyu temada yeni ağaç şekli ve sayfa doğru renklerle görünüyor.
- **Çapalar:** `#sec-dil-modelleri`, `#felaket`, `#düzleştirme-başka-bir-adla-düzenlileştirmedir` ve `#sayım-modelinin-asla-yapamayacağı-iki-şey` korundu. `#sec-dil-modelleri-sezgi` ve `#sec-dil-modelleri-mulakat` eklendi.
- **Ek eşleri:** bütün `@sec-` ekleri basılan numarayla elle eşleştirildi (3'te, 4'teki, 5'in, 7'den, 7'nin, 8'deki, 10'a, 18'de, 22'de); `check-suffixes` 06 için sorun bildirmiyor.

**Bekleyen / doğrulanamayan.**

- **Mobil:** 375 px'te üç formül hâlâ birkaç piksel taşıyor; bunlar özgün metindeki formüller (Markov yaklaşımı 372 px, karışım 367 px) ve üç mesaj çarpımı (352 px). Kitap genelinde MathJax ekran formülleri taşma kaydırması almıyor. Tema dosyaları bu bölümün yetkisinde değil; ortak bir `mjx-container { overflow-x: auto }` kuralı önerilir.
- Karar tablosu tek dosya render'ında 396 px (çözülmemiş `?@sec-on-egitim'de` yüzünden). Tam kitap render'ında daralması beklenir, ama denenmedi.
- Tam kitap render'ı (`quarto render tr`) bu turda yasak olduğu için yapılmadı.
- PyTorch kodu ve bütün derlem ölçümleri yeniden çalıştırılmadı (özgün sayılar korundu).
- Koyu tema yalnız yeni SVG için ekran görüntüsüyle denendi; OJS çubuk renkleri sayfa yüklenirken okunuyor. Kullanıcı temayı sonradan değiştirirse renkler sayfa yenilenene kadar güncellenmiyor (kitaptaki mevcut `figVars` deseni).
- Video süreleri ("yaklaşık iki saat", "10 dakikadan kısa") sayfadan ölçülmedi; özgün metindeki bilgiyle tutarlı yazıldı.

### 07 · Transformer'lar ve Attention

- **make check:**
  - `make check` ilk hatada durduğu için `make -k check` ile hepsi çalıştırıldı.
  - Temiz geçenler: glossary-check, check-numbering, check-glossary-use, check-ojs (540 hücre, isim çakışması yok), check-themes, check-tables, check-markdown.
  - Kırmızı kalanlar başka dosyalardan, bu bölüme ait satır yok:
    - check-links: `tr/chapters/08-on-egitim.qmd:531 @penedo2025fineweb2`
    - check-suffixes: 35. bölüm ve ekler A/B
  - Ara bulgu: 07'de bir `check-markdown` uyarısı (satır başında `(@sec-karsilastirma)`) çıktı ve düzeltildi.
- **qa_chapter.py 07:** `status_box=False`, `method_note=True`, `short_path=True`, `mulakat_q=10`, `deeper_groups=3`, `takeaways=True`, `en_link=True`, `domain_hits=0`, `todo=0`, `dash_per_1k=0.3` (önce 7,3), `not_but_per_1k=1.1`.
- **Sandbox render:** `quarto render chapters/07-transformerlar.qmd`, çıkış kodu 0.
  - Uyarıların tamamı (24) tek bölüm render'ında beklenen, başka bölümlere giden `@sec-` crossref'leri: dil-modelleri, gommeler, karsilastirma, servis, siniflandirma*, on-egitim, erisim, promptlama, cok-modlu, baglam-muhendisligi.
  - Bölüm içi çapa ya da “Citation not found” uyarısı yok; üç yeni atıf HTML'de çözüldü.
  - Sandbox silindi.
- **Tarayıcı testi** (sandbox `_book`, yerel sunucu):
  - 8 aracın hepsi çalıştı; OJS hata hücresi 0, `NaN` transform 0.
  - Tek satır aracında `sütü` + maske → `[0,2046; 0,7954; 0]`.
  - KV aracında GQA-8 → 4,0 kat.
  - Açık↔koyu tema geçişinde Plot renkleri güncellendi.
  - 375 px genişlikte araçlar taşmıyor (scrollWidth = clientWidth).
  - Not: tarayıcı paneli eş zamanlı editörlerle paylaşıldığı için ekran görüntüsüyle görsel inceleme yapılmadı; kontroller DOM üzerinden.
- **SVG XML ayrıştırma:** 7/7 SVG `xml.etree.ElementTree` ile hatasız ayrıştı.

**Bekleyen / doğrulanamayan.**

- **Tohumlu deneylerin özgün tohumu bilinmiyor.** Kitapta özgün sayılar kaldı; yeniden koşu farkı Yöntem notunda.
- **`qwen3.6:35b-a3b` süre ölçümleri** (0,353 / 0,365 / 0,592 s, 23,9 GB) 12. bölümden alıntı; burada yeniden ölçülmedi.
- **Kitabın tamamı render edilmedi.** Çapraz bölüm crossref'leri yalnız `check-links` ve `check-suffixes` ile doğrulandı (07 için temiz).

### 08 · Ön Eğitim ve Model Manzarası

- **make check:** bölüme ait satır yok.
  - Temiz geçenler: glossary, links, glossary-use, ojs, themes, tables, markdown, numbering.
  - `check-suffixes` kırmızısı yalnız Ek A, Ek B ve 35. bölümde. `check-links --strict` uncited `mikolov2018advances` için uyarıyor; o kayıt bu bölüme ait değil.
- **qa_chapter.py 08:** satırı aşağıda; özgün değerler parantez içinde.

  ```
  status_box=False  method_note=True  short_path=True  goals=True  sezgi=True
  mulakat_q=11 (0)  deeper_links=15  deeper_groups=3 (0)  takeaways=True  en_link=True
  svg=8 (7)  domain_hits=0  todo=0 (1)  dash_per_1k=0.3 (4.5)  not_but_per_1k=1.3 (1.6)
  ```
- **Sandbox render:** çıkış kodu 0.
  - Uyarıların hepsi, tek dosya render'ında beklenen başka bölüm çapalarına ait “Unable to resolve crossref @sec-…” uyarıları.
  - Bölüm içi çözülmeyen çapraz başvuru yok. “Citation not found” yok. HTML'de `?@` yok.
  - Mülakat başlıkları ve `Bölüm 8.5'teki` gibi ekler doğru basılıyor. Sandbox silindi.
- **SVG XML ayrıştırma:** 8 SVG'nin hepsi `ElementTree` ile iyi biçimli; marker kimlikleri tekil.
- **Sözlük kutuları:** `.term-gloss` sayısı 10, önce de 10.

**Bekleyen / doğrulanamayan.**

- OJS widget'larıyla tarayıcıda etkileşim denenmedi. Ayrıştırma, render ve mantığın Python eşdeğeriyle tutarlılığı kontrol edildi.
- Defter Colab'da çalıştırılmadı.
- Çaydanlık sayfasının yolculuğu temsilî bir örnek; metinde öyle etiketlendi. Gerçek bir sayfa FineWeb hattından geçirilmedi.
- **İndirmeler:**
  - `tiktoken` kodlamaları `cl100k_base` (1,68 MB) ve `o200k_base` (3,61 MB), openaipublic'ten scratchpad önbelleğine.
  - pip paketleri scratchpad venv'ine: tiktoken 0.13.0, tokenizers 0.22.2, sentencepiece 0.2.2.
  - Model ağırlığı indirilmedi, PyTorch kurulmadı.

### 09 · Eğitim Sonrası: Uyarlama ve Hizalama

- `python3 revision/tools/qa_chapter.py 09`: status_box=False, method_note, short_path, goals, sezgi, mulakat_q=11, exercises, deeper_groups=3, deeper_links=11, takeaways, en_link=True, svg=6, todo=0, dash_per_1k=0,4, not_but_per_1k=1,1.
- `make check`: bu dosyaya ait tek satır grubu `check-links`'te `@sec-turkce-nlp-ekosistem` ve `@sec-turkce-nlp-karar` (özgün metinden; 16. bölüm şu an yeniden yazılıyor ve bu çapalar dosyada henüz yok; 16. bölümün kendi kısa yolu ve Ek F de aynı çapalara atıf yapıyor). `check-suffixes`, `check-markdown`, `check-glossary-use`, `check-ojs`, `check-numbering`, `check-tables`, `check-themes`, `glossary-check`: bu dosyaya ait satır yok.
- Terim sözlüğü: 10 terim, her biri tam bir kez işaretli; sözlük kutusu başları ch01 ile aynı biçimde.
- Sandbox render (`quarto render chapters/09-egitim-sonrasi.qmd`): çıkış 0; atıf uyarısı yok, altı yeni bib anahtarı çözüldü; yalnız tek dosya render'ında beklenen 13 bölüm dışı çapa uyarısı. Bölüm içi numaralar doğrulandı: karar 9.2, SFT 9.4, LoRA 9.5, tercih 9.6, rlaif 9.6.7, unutma 9.7, damıtma 9.8, sürdürülen 9.9, lab 9.10. Sandbox silindi.
- SVG XML ayrıştırma: 6/6 iyi biçimli; marker kimlikleri benzersiz (`dt-a`, `pt-a`, `lo-a`, `rl-a`); hepsinde Türkçe aria-label.
- Tarayıcı: iki widget hatasız çalıştı (yerel sandbox sunucusu); 375 px mobil görünüm denetlendi.

**Bekleyen / doğrulanamayan.**

- 16. bölüm `#sec-turkce-nlp-ekosistem` ve `#sec-turkce-nlp-karar` çapalarını geri getirmezse 9.9'daki atıf cümlesi güncellenmeli.
- Labın özgün koşularının öğrenme oranı, kodu ve donanım modeli kayıtlı değil; tablo bu eksikliği açıkça gösteriyor. Yeniden koşu betikleri depoda yayımlanmadı.
- Tam kitap render'ı (`quarto render tr`) koordinatöre bırakıldı; tek dosya render'ı yapıldı.
- Dört eksik türü kutusu 375 px'te 2 px taşıyor (tema düzeyinde, ihmal edilebilir). Koyu tema görsel olarak ayrıca sınanmadı.

### 10 · Akıl Yürüten Modeller ve Test Anında Hesaplama

- **make check:** Kendi dosyama ait satır yok.
  - Düzeltilen ekler: gecit-yonlendirme'teki, unutma'deki, paralel-hesap'ün, sadakat'daki.
  - check-links'te kalan tek sorun 12. bölümde (`@TPLC`). 14. bölümdeki eksik anahtarlar o bölümün editörüne ait.
  - check-suffixes'in elle bakılmasını istediği tek satır 35. bölümde.
- **Sandbox render:** Başarılı. Uyarıların tamamı tek dosya render'ında çözülemeyen bölümler arası çapralar (14 çapa). Hepsinin tr/chapters içinde var olduğu tek tek doğrulandı. Atıf uyarısı yok.
- **SVG XML ayrıştırma:** 7/7 tamam.
- Sandbox silindi.

**Bekleyen / doğrulanamayan.**

- Sadakat sondasında **plasebo kolu** çalıştırılmadı (metinde açıkça söyleniyor). Etkinin ne kadarının "yanlış sayı" ne kadarının "herhangi bir cümle" etkisi olduğu belirsiz.
- GSM8K taraması **problem düzeyinde kaydedilmedi**. McNemar, TOST ve bootstrap bu tablo için yapılamadı; kesilme bayrağı yalnızca düşünme fazı için var.
- Beş örnekli koşunun seri taramadan yaklaşık 5 kat yavaş olmasının nedeni açıklanamadı (metinde belirtildi).
- Kendi ölçümlerimizde (GSM8K) bulaşma denetimi yapılmadı; yalnızca literatürle uyarıldı.
- API ayarları ve Qwen sürümleri hızlı değişiyor. "Aralık 2026 itibarıyla" etiketli tablo bir sonraki baskıda yeniden kontrol edilmeli.

### 11 · Benzerlik, Kümeleme ve Konu Keşfi

- **make check:** temiz (exit 0).
  - Kendi dosyama ait satır yok.
  - Suffix kontrolü bu bölüm ve 11'e atıf yapan 02/08/12/18/B dosyaları için temiz.
  - Son koşuda `18-cozumleme.qmd:1893 @sec-neden-nlp'nin` uyarısı çıktı. O dosya başka bir editörde; 18. bölüm editörüne not.
  - 35. bölümde elle bakılacak bir ek var (benimle ilgisiz).
- **qa_chapter 11:**

  | Ölçüt | Değer |
  |---|---|
  | status_box | False |
  | method_note, short_path, goals, sezgi, exercises, takeaways, en_link | True |
  | mulakat_q | 10 |
  | deeper_links | 10 |
  | deeper_groups | 3 |
  | svg | 5 |
  | domain_hits | 0 |
  | todo | 0 |
  | dash_per_1k | 0,8 |
  | not_but_per_1k | 1,5 |

- **Sözlük ve OJS:** 9 terim notu, her biri bir kez işaretli; `check-glossary-use` temiz. `check-ojs` parse oldu, ad çakışması yok.
- **Sandbox render** (Quarto 1.11.9, `sb-11-*`, rsync `--exclude .git --exclude revision`): iki kez başarılı.
  - Tek uyarı türü, yalnız bu bölüm render edildiği için başka bölüm çapalarının çözülememesi (31 adet); `check-links` bunların çözüldüğünü doğruluyor.
  - Eksik atıf 0.
  - HTML'de bölüm numaraları doğrulandı: 11.7 / 11.8 / 11.11 / 11.14 / 11.16 / 11.18.
  - Sandbox silindi.
- **SVG XML ayrıştırma:** 5/5 geçti. role=img ve Türkçe aria-label var, id çakışması yok.

**Bekleyen / doğrulanamayan.**

- **Tarayıcı kontrolü yapılmadı.** Gerçek tarayıcıda dar ekran (≤400 px) ve koyu tema kontrolü, iki OJS aracında tıklama testi. Mantık node ile sınandı, görünüm sınanmadı.
- **20 yorumluk kesit ölçülmedi.** Kesitteki sayılar beklenen değer; gerçek okuma sırasıyla ölçülecekse yorum düzeyinde sıra gerekir.
- **Adlandırma deneyi çalıştırılmadı.** Adlandırma kısmındaki LLM deneyi hâlâ çalıştırılmamış bir tasarım; sınırlar kutusunda yazıyor.

### 12 · Metin Sınıflandırma

- **make check:** zincir `check-suffixes` adımında Hata 1 ile durdu. Hatalar yalnız başka bölümlere ait:
  - `tr/chapters/18-cozumleme.qmd:1893: @sec-neden-nlp'nin → 'in`
  - `tr/chapters/35-uretim-degerlendirme.qmd: @sec-llm-degerlendirme'deydi` (elle denetlenecek)

  **12. bölüme ait satır yok.** Zincirdeki öteki denetimler geçti: glossary-check, renumber-chapters, check-links (yalnız uncited `mikolov2018advances` notu; bu bölüme ait değil), check-glossary-use, check-ojs (618 hücre), check-themes, check-tables, check-markdown.
- **qa_chapter.py 12:** `status_box=False method_note=True short_path=True goals=True sezgi=True mulakat_q=10 exercises=True deeper_links=10 deeper_groups=3 takeaways=True en_link=True svg=3 domain_hits=0 todo=0 dash_per_1k=0.9 not_but_per_1k=0.4`. Özgün değerler: dash 7,3, not_but 1,9, domain 1.
- **Sandbox render** (`quarto render chapters/12-siniflandirma.qmd`, iki kez): başarılı.
  - Uyarılar yalnız tek dosya render'ında çözülemeyen başka bölüm çapalarıyla ilgili (karsilastirma, kumeleme-konu, transformerlar, moe, promptlama, cozumleme, etiket-denetimi, neden-nlp, dizi-etiketleme). `check-links` bunların tam kitapta çözüldüğünü doğruluyor.
  - "Citation not found" yok. Bölüm içi bütün çapraz başvurular çözüldü.
  - Bölüm numaraları 12.1–12.18. Sandbox silindi.
- **SVG XML ayrıştırma:** render edilmiş sayfadaki 3 SVG `xml.etree` ile hatasız.
- **Ekler:** `check-suffixes` bu dosya için temiz. Dış ekler de geçerli: Ek F `@sec-siniflandirma-dengesizlik'te` (12.3) ve 10. bölüm `@sec-siniflandirma-llm'de` (12.8).

**Bekleyen / doğrulanamayan.**

- Bölümün tam kitap render'ı (`quarto render tr`) ana depoda çalıştırılmadı; kural gereği yalnız sandbox'ta tek dosya render edildi.
- Kalibrasyon bölümündeki "ECE'nin gürültü payı yaklaşık yarım puan" kaba hesabı ölçülmüş bir aralık değil; metin bunu söylüyor. Simülasyon ya da bootstrap aralığı hâlâ yok.
- `mmBERT` araç tablosunda atıfsız anılıyor (`en/references.bib`'de girdisi yok). İngilizce kaynakçaya eklenmesi önerilir.
- Bölüm hâlâ uzun (4450 satır). Uzama kapalı kutular, iki yeni kod bloğu, genişletilmiş araçlar ve §9 biçimli mülakattan geliyor; ana metin kısa yol kutusuyla iki katmana ayrıldı.

### 13 · Dizi Etiketleme ve Bilgi Çıkarma

- **make -k check:** son çalıştırma, son düzenlemeden sonra.
  - glossary: up to date;
  - links: hepsi çözülüyor; 1 atıfsız bib girdisi bu bölüme ait değil;
  - glossary-use: OK;
  - ojs: 618 hücre, çakışma yok;
  - themes, tables, markdown: OK.
  - check-suffixes: "0 suffix(es) found; 1 to check by hand". Kalan tek satır `35-uretim-degerlendirme.qmd`'ye ait.
  - Bölüm 13 dosyasına ait uyarı yok.
  - Bölümdeki 19 ekli göndermenin hepsi `check-suffixes`'in etiket tablosuyla tek tek karşılaştırıldı. Örnekler: `hizalama'te`, `metrikler'teki`, `sezgi'teki`, `ic-ice'daki`, `ozetleme'te`.
- **qa_chapter.py 13:** `status_box=False method_note=True short_path=True goals=True sezgi=True mulakat_q=11 exercises=True deeper_links=11 deeper_groups=3 takeaways=True en_link=True svg=5 domain_hits=0 todo=0 dash_per_1k=0.4 not_but_per_1k=1.3`.
  - `svg=5` sayısı, bütçe grafiğinin açıklama satırındaki iki küçük gösterge SVG'sini de sayıyor; şekil sayısı 3.
- **Sandbox render:** `quarto render chapters/13-dizi-etiketleme.qmd` iki kez çalıştı, ikisi de çıkış kodu 0.
  - Uyarıların tamamı tek dosyalı render'da çözülemeyen başka bölüm çapaları (13 benzersiz). Her birinin tanımlı olduğu dosya bulundu: 01, 03, 05, 08, 12, 14, 16, 18, 19.
  - `?@` (çözülmemiş atıf) yok.
  - 18 `##` başlığı 13.1–13.18 olarak numaralandı.
  - Sandbox silindi.
  - Not: GLiNER kenar notundaki tek cümlelik düzyazı düzeltmesi ikinci render'dan sonra yapıldı. Ondan sonra `make -k check` ve `qa_chapter` yeniden çalıştırıldı.
- **SVG XML ayrıştırma (`xml.etree.ElementTree`):** 5/5 geçti (3 şekil, 2 gösterge).
- **Diğer:**
  - Kod ve OJS hücreleri içinde `@sec-` yok (betikle denetlendi).
  - Başka dosyalarda 13.x bölüm numarasını elle yazan metin yok (grep).

**Bekleyen / doğrulanamayan.**

- **Mülakat kaynağı doğrulanamadı.** Önceki sürüm bazı soruları Huyen ve AIMLInterviews kaynaklarına dayandırıyordu. Hangi soruya birebir karşılık geldikleri doğrulanamadı; bu yüzden hiçbir soru bir kaynağa atfedilmiyor. Giriş paragrafı bunu açıkça söylüyor.
- **zeyrek sürümü.** Koordinatör notu: Ek F PyPI'da 1.1.0 buldu, bölüm 0.1.3 diyordu.
  - zeyrek bu bölümün **hiçbir ölçümünde kullanılmadı**. Eski "alet çantası" tablosunda yalnız öneri olarak ve bir sürümle anılıyordu.
  - Yeni 13.12 tablosunda sürüm sütunu yok. Tablo altyazısı ve giriş paragrafı, bu araçların hiçbirinin bölümde çalıştırılmadığını söylüyor.
  - Bölümde artık "0.1.3" geçmiyor; düzeltilecek ölçüm de yok.
- **Çalıştırılmayan özgün bloklar.**
  - `torch` maske/Viterbi bloğu: venv'de `torch` yok. Değişmedi; mantığı NumPy kopyasıyla denendi.
  - Veri ve model gerektiren dört özgün blok çalıştırılmadı.
- **Kelime sayısı sınırı.** Dosya %52 büyüdü. Koordinatör kısaltma isterse aday yerler başta yazılı.

### 14 · Özetleme

- **make check:** `make -k check` son koşuda tamamen temiz: glossary-check, check-numbering, check-links ("all cross-references, citations and chapter links resolve"), check-glossary-use (324 kutu), check-ojs (604 hücre, isim çakışması yok), check-themes, check-tables, check-markdown, check-suffixes (0 hata; elle bakılacak tek madde 35. bölümün `'deydi` eki, bu bölüme ait değil). Ara koşularda görülen ch10/ch12/ch35 kırmızıları başka editörlerin dosyalarındaydı ve son koşuda kalmadı.
- **qa_chapter.py 14:** `status_box=False`, `method_note=True`, `short_path=True`, `goals=True`, `sezgi=True`, `mulakat_q=10`, `exercises=True`, `deeper_links=15`, `deeper_groups=3`, `takeaways=True`, `en_link=True`, `svg=2`, `domain_hits=0`, `todo=0`, `dash_per_1k=0.1` (önce 8,2), `not_but_per_1k=1.2` (önce 2,2).
- **Çapalar:** özgün 22 çapanın (sec/gloss/term) hepsi yerinde; yeni çapalar yalnız 6 terim kutusu çifti.
- **Ölçümler:** özgün 16 `text` çıktı bloğunun hepsi aynen duruyor; özgün dosyadaki ondalıklı sayıların hepsi yeni dosyada var (eksik çıkan 4 değer yalnız `tbl-colwidths`). Değişen tablo satırları yalnız em-dash/biçim ve araç sürümleri.
- **Sandbox render:** `quarto render chapters/14-ozetleme.qmd`, çıkış kodu 0 (üç kez). 20 uyarının hepsi tek dosya render'ında beklenen, başka bölümlere giden `@sec-` atıfları; bölüm içi çözülmeyen atıf ve "citation not found" yok. Sandbox silindi.
- **Tarayıcı (sandbox `_book`, yerel sunucu):** iki araç da çalıştı; C + ön ek → 1,00/1,00/1,00; E → 0,10/0,11/0,11 (F1 0,11, metinle tutarlı); büyük harf örneği 4 kelimede 3 bozuk, 7 parça. 375 px'te `scrollWidth = clientWidth` (düzeltmeden sonra). Koyu temada sadakat şekli okunur.
- **SVG XML ayrıştırma:** 2/2 SVG `xml.etree.ElementTree` ile hatasız.

**Bekleyen / doğrulanamayan.**

- Özgün bölümün kendi bekleyenleri değişmedi ve metinde açıkça yazıyor: LLM satırındaki vekil ölçü sayımları (0 sayı + 3 isim → 5 özet) ham çıktılardan yeniden sayılmalı; hakem prompt'u, model digest'leri, 500/150 seçim tohumu yayımlanmalı.
- Mobilde SVG metinleri (9,5 px'lik `t-xs`) küçülüyor; kitabın diğer şekilleriyle aynı davranış, tema düzeyinde bir karar.

### 15 · Makine Çevirisi

- **make check:** `glossary-check`, `check-numbering`, `check-ojs` (585 hücre, çakışma yok), `check-themes`, `check-tables` geçti.
  - `check-links`, `check-glossary-use`, `check-markdown` ve `check-suffixes` başka dosyalar yüzünden kırmızı. **15-makine-cevirisi.qmd'ye ait satır yok.**
  - Kalan sorunlar: 09, 12, 16, 17 ve 35. bölümler ile Ek E ve Ek F.
  - Ara düzeltmeler:
    - 4 Türkçe ek: `'nda→'da`, `'in→'nin`, `'deki→'teki`, `'de→'da`;
    - bir satır başı `(@sec-…)` liste işareti.
- **qa_chapter.py 15:** status_box=False, method_note, short_path, goals, sezgi True. mulakat_q=11, deeper_groups=3, en_link=True, svg=2, domain_hits=0, todo=0, dash_per_1k=0,5.
  - todo, "yer tutucu" ifadesi yüzünden 1 çıkıyordu. Cümle "geçici simge" diye yeniden yazıldı.
- **Sandbox render** (quarto 1.11.9; `.git` ve `revision` hariç kopya):
  - Tek dosya render'ında yalnız 13 "Unable to resolve crossref" uyarısı vardı. Hepsi başka bölümlere giden atıflar.
  - Atıf yapılan 01, 02, 07, 08, 09, 12, 13, 16 ve 18 sandbox'ta render edildikten sonra 15'in render'ı **0 uyarı** verdi. Bütün `@sec` atıfları numara aldı (15.1, 15.3, 15.4, 15.5, 16.1, 8.3.1 vb.).
  - Sandbox silindi.
- **Tarayıcı** (yerel http.server, kendi sekmesi):
  - OJS hatası yok; 4 hazır örnek doğru.
  - 375 px'te sayfada yatay kaydırma yok: scrollWidth 375. `Inputs.text` 285 px'e daralıyor; tablo kendi kabında.
  - Koyu temada iki SVG ve araç okunur.
  - Açılıştaki kod bloğu dar ekranda kendi içinde yatay kayıyor (`pre`); kabul edildi.
- **SVG XML ayrıştırma:** 2/2 iyi biçimli.
- **Çapalar:** 16 `sec-` çapasının hepsi korundu; `fig-` ve `tbl-` çapası yoktu, yok. Ek A, Ek B, Ek E, Ek F ve 14, 16, 18, 19, 21. bölümlerdeki atıflar çözülüyor.

**Bekleyen / doğrulanamayan.**

- Türkçe bozma deneyinde ek değişikliği ile anlam değişikliğini ayrı ölçmek. WMT16 verisi gerekiyor, indirme bu görevde yasaktı. Alıştırma 4 aynı tasarımı tarif ediyor.
- Bütün kitabın render'ı (`quarto render tr`) yapılmadı.
- Huyen 8.2.1 "soru 10" eşleşmesi önceki oturumda sayfa okunarak belirlendi. Bu oturumda yalnız HEAD 200 doğrulandı.
- Umar Jamil videosunun süresi doğrulanmadı ve yazılmadı. 07'de "2 sa 59 dk" yazıyor.

### 16 · Türkçe ve Morfolojik Olarak Zengin Diller

- **QA** (`qa_chapter.py 16`):
  - status_box=False, method_note=True, short_path=True, goals=True
  - mulakat_q=11, deeper_groups=3, deeper_links=13, en_link=True
  - svg=2 (parse hatası yok), domain_hits=0, todo=0
  - dash_per_1k=0,5, not_but_per_1k=1,2
- **make check:** Bölüm 16'ya ait satır yok.
  - check-links'te kalan tek sorun başka bölümde: `12-siniflandirma.qmd:3829 @TPLC`.
  - check-suffixes'te elle bakılacak tek satır da başka bölümde: `35-uretim-degerlendirme.qmd`.
  - check-glossary-use, check-ojs, check-tables ve check-markdown temiz.
  - `oflazer2018turkish` eklendikten sonra 16'dan check-links satırı kalmadı.
- **Çapalar:** Özgün dosyadaki (HEAD) bütün `#sec-…`, `#fig-…` ve `#tbl-…` çapaları yeni dosyada da var; eksik 0.
- **Basılan numaralar** dış atıflarla uyumlu:
  - normalizasyon 16.1, eklemeli 16.2, cozumleme 16.3, erisim 16.4
  - oruntu 16.5, ekosistem 16.6, karar 16.7, araclar 16.10, lab 16.11
- **Sandbox render:** İki kez çalıştırıldı, exit 0.
  - Uyarıların tamamı tek bölüm render'ında beklenen “Unable to resolve crossref @sec-…” uyarıları; hepsi başka bölümlere işaret ediyor.
  - Bölüm içi çapalarda çözülemeyen atıf 0.
  - Sandbox silindi.
- **SVG XML ayrıştırma:** İki SVG de geçti.

**Bekleyen / doğrulanamayan.**

- Erişim deneyinde kesme işaretinden kırpma adımının payını ayıran iki satır hâlâ ölçülmedi (bölümde sınırlılık olarak yazılı).
- 0,84 F1 farkı için çok tohumlu tekrar yapılmadı.
- `snowballstemmer` 3.1.1 ile 3.2.1 arasında bu bölümdeki kelimeler için fark olup olmadığı denenmedi; ortamda 3.1.1 yok.
- Doi 10.1093/llc/9.2.137 (oflazer1994two) OUP bot engeli nedeniyle 403 döndü; künye Crossref'te doğru.
- TabiBERT yalnızca adıyla anılıyor (HF sayfası 200); bağlantı Ek F'de.

### 17 · Prompting ve Bağlam İçi Öğrenme

- **make check:** zincir `check-links`'te duruyor; 13 sorunun hiçbiri bu bölüme ait değil (09, 12, 16, Ek E, Ek F: `sec-turkce-nlp-*` çapaları ve `@TPLC`). Kalan hedefler tek tek çalıştırıldı: glossary-check, check-numbering, check-glossary-use (312 gloss, hepsi çözülüyor), check-ojs (577 hücre ayrışıyor, yineleme yok), check-themes, check-tables, check-markdown temiz. check-suffixes: 17'de sorun yok (6 ek düzeltildi); kalan 1 elle bakılacak satır `35-uretim-degerlendirme.qmd`. `--strict` uyarısındaki 3 atıfsız girdi (ester1996density, mikolov2018advances, wattenberg2016how) başka bölümlerin.
- **qa_chapter.py 17:** `lines=2479 status_box=False method_note=True short_path=True goals=True sezgi=True mulakat_q=11 exercises=True deeper_links=10 deeper_groups=3 takeaways=True en_link=True svg=3 domain_hits=0 todo=0 dash_per_1k=0.6 not_but_per_1k=1.7` (son düzenleme sonrası dosya 2478 satır).
- **Sandbox render:** `quarto render chapters/17-promptlama.qmd` çıkış 0. Uyarıların tamamı tek bölüm render'ında beklenen başka bölüm çapaları (`Unable to resolve crossref @sec-egitim-sonrasi` vb., 35 satır); bölüm içi `@sec-promptlama-*` çapalarının hepsi çözüldü; atıf uyarısı yok. Sandbox silindi.
- **SVG XML ayrıştırma:** 3/3 geçti.
- **Terim kutuları:** 8 (in-context-learning, instruction-tuning, demonstration, few-shot, abstention, prompt-injection, format-sensitivity, prompt-template); her terim metinde bir kez işaretli. OJS ve kod hücrelerinde `@sec-` yok.

**Bekleyen / doğrulanamayan.**

- **Tarayıcıda görsel sınama yapılamadı:** yerel sunucuya gezinme tarayıcı panelinde reddedildi. Dar ekran (≤375 px), koyu tema, iki OJS aracının varsayılan ve uç durumları (CI kapalı + “değişikliğin türü”; “temsilî” + “ikisi de yanlış”) görsel olarak kontrol edilmeli. SVG metin genişlikleri 11 px yazı boyuna göre hesapla kontrol edildi.
- On iki prompt'un tam metni, model digest'i, oybirliğine varılan 104 yorumun doğruluğu, varyant başına olumlu tahmin oranı ve madde düzeyindeki tahminler yok; permütasyon testi, Cochran Q ve Holm bu yüzden çalıştırılamadı. Metin bunları açıkça eksik ölçüm olarak işaretliyor.
- `khattab2023dspy` yazar alanı “Khattab, Omar and others”; tam yazar listesi sayfa içeriği indirilmeden doğrulanamadığı için kısaltıldı.
- Dosya büyüdü (+%75 satır). Artışın çoğu zorunlu yeni bileşenlerden: 11 §9 mülakat sorusu (~300 satır), 2 yeni SVG ve 2×2 aracı (~250 satır), 3 yeni çalıştırılmış kod bloğu, kapalı İleri ayrıntı kutuları. Ana anlatı kısa yol kutusuyla izlenebilir.

### 18 · Kod Çözme ve Yapılandırılmış Çıktı

- **make check:** `check-markdown` adımında duruyor. Tek sorun başka bir bölümde: `tr/chapters/13-dizi-etiketleme.qmd:3587` (iç içe liste). Kalan adımları tek tek çalıştırdım:
  - glossary-check, numbering, links, glossary-use (331 kutu), ojs (çakışan hücre adı yok), themes, tables temiz.
  - check-markdown'da 18 için satır yok.
  - check-suffixes: 18 için 0 sorun. Bulunan bir sorun (`@sec-neden-nlp'nin` → `'in`) düzeltildi. Elle bakılacak tek satır 35. bölümde.
- **qa_chapter.py 18:** status_box=False, method_note/short_path/goals/sezgi/exercises/takeaways=True, mulakat_q=10, deeper_groups=3, deeper_links=14, en_link=True, svg=2, todo=0, dash_per_1k=0,1, not_but_per_1k=1,0.
- **Çapalar:** özgün 18 çapanın hepsi duruyor (14 `sec-`, 2 `gloss-`, 2 `term-`). Yeni çapalar: gloss/term-decoding, -temperature, -tool-call, -calibration, -abstention. Bölümde `fig-`/`tbl-` çapası yoktu, eklenmedi.
- **Sandbox render:** başarılı (son değişiklikten sonra yeniden yapıldı). Uyarılar yalnız tek dosya render'ında beklenen, başka bölümlere giden `@sec-…` göndermeleri; `check-links` hepsinin çözüldüğünü doğruluyor. Atıf uyarısı ve OJS hatası yok. Sandbox silindi.
- **SVG XML ayrıştırma:** iki SVG de ElementTree ile ayrıştı (400×504 ve 760×310). Marker kimliği `ch18-ok-a` kitapta tek.
- **Tarayıcı:** Ortak tarayıcı panelinde aracın bütün durumları JS ile sınandı. Sayılar metinle aynı; dar ekranda (383 px) `scrollWidth = clientWidth`. Panel başka editörlerle paylaşıldığı için sekmem el değiştirdi. Koyu tema ve 375 px görünümü yerel headless Chromium ile ekran görüntüsü alınarak denetlendi (araç, yeni SVG; açık ve koyu tema, 375 px ve masaüstü).

**Bekleyen / doğrulanamayan.**

- **Tema düzeyi:** `echo: false` OJS hücrelerine Quarto'nun kopyalama düğmeleri ekleniyor (`tr/_quarto.yml` `code-copy: true`). Dar ekranda bu düğmeler aracın metniyle hafifçe çakışıyor. Kitap genelinde bir CSS kuralı önerilir: kodu görünmeyen OJS hücrelerinde `.code-copy-outer-scaffold` düğmesini gizlemek. Tema dosyaları bu bölümün yetkisinde değil.
- Python çıktı blokları 375 px'te yatay kaydırılıyor (kitap genelindeki kod bloğu davranışı).
- Ölçüm sayıları yeniden üretilmedi (ücretli API ya da model indirme yok). Ölçümler özgün metindeki gibi.

### 19 · Erişim: Üretimden Önce Arama

- **make check:** temiz; kendi dosyama ait satır yok. Başka dosyalara ait iki not: `check-suffixes` → `tr/chapters/35-uretim-degerlendirme.qmd: @sec-llm-degerlendirme'deydi` (elle bakılacak); `check-links` → `mikolov2018advances` atıfsız bib girdisi (uyarı).
- **qa_chapter.py 19:** status_box=False, method_note=True, short_path=True, goals=True, sezgi=True, mulakat_q=11, exercises=True, deeper_links=9, deeper_groups=3, takeaways=True, en_link=True, svg=3, domain_hits=0, todo=0, dash_per_1k=0,4 (yalnız 8 sözlük kutusu + EN bağlantı başlığı), not_but_per_1k=0,0.
- **Sandbox render:** başarılı. Yalnız tek bölüm render'ında beklenen "Unable to resolve crossref" uyarıları (başka bölümlere `@sec-` bağları; hepsi `check-links` ile çözülüyor). Citeproc uyarısı yok. Sandbox silindi.
- **SVG XML ayrıştırma:** 3/3 iyi biçimli; viewBox genişliği ≤ 760, içerik sınır içinde, SVG metninde "—" yok.
- **Tarayıcı (375 px, koyu tema):** yatay taşma yok, OJS hatası yok; iki araç tahmin → sonuç akışıyla çalışıyor. Görünüm masaüstüne döndürüldü.
- **Ek kontroller:** eski dosyadaki bütün çapalar mevcut; bütün `@sec-` hedefleri var; ek uyumu elle kontrol edildi (ör. @sec-cozumleme'in, @sec-erisim-sonuclar'teki, @sec-makine-cevirisi'te).

**Bekleyen / doğrulanamayan.**

- Deney tablolarının E5 ön eki, normalleştirme, RRF k'sı, aday derinliği ve tam model kimlikleri hâlâ kayıtsız; metinde açıkça söyleniyor. Yeniden koşu (ve B′ koşulu) gerekirse ağırlık indirme izni olan bir ortamda yapılmalı.
- IIR kitabının bağlantısı (nlp.stanford.edu) doğrulanamadı; erişilebilir olduğunda "İlk önce" maddesine bağlantı geri eklenebilir.
- Oyuncak anlam uzayı bilerek basit; gerçek bir modelle aynı dört sorgunun sıralaması ölçülürse araç verisi güncellenebilir.

### 20 · Erişimle Zenginleştirilmiş Üretim (RAG)

- **make check:** kendi dosyama ait satır yok.
  - check-markdown bir kez yakaladı: madde içinde satır başı “4. bölüm”. Düzeltildi.
  - check-links “1 uncited bib entry” notu veriyor; benim girdim değil.
  - check-suffixes yalnız Bölüm 35'in elle bakılacak satırını gösteriyor. Bu bölümün bütün ekleri yeni numaralarla doğru.
  - Diğer bölümlerin alt çapa ekleri de geçerli kaldı: 22'deki `@sec-rag-kusurlar'ün` ve 30'daki `@sec-rag-kusurlar'teki` (20.4 → 20.3; dört/üç aynı eki alıyor). 19 ve Ek E'nin göndermelerinde ek yok.
- **Kum havuzu render** (`rsync`, revision ve .git hariç; `quarto render chapters/20-erisimle-uretim.qmd`, Quarto 1.11.9): çıkış 0.
  - Kalan uyarıların tamamı tek bölüm render edildiği için çözülemeyen bölümler arası `@sec-` uyarıları; check-links hepsini çözüyor.
  - İlk render'da “Citeproc: citation 1/5 not found” vardı: boşluktan sonra gelen `@1` / `@5`. “isabet@5” biçimine çevrildi; uyarı kalmadı.
  - Kum havuzu silindi.
- **SVG XML ayrıştırma** (`xml.etree.ElementTree`): 2/2 iyi biçimli. Metin taşması tarayıcıda gerçek fontla ölçüldü.
- **qa_chapter 20:**

  | Ölçüt | Önce | Sonra |
  |---|---|---|
  | status_box | True | False |
  | method_note | False | True |
  | short_path | False | True |
  | mulakat_q | 0 | 11 |
  | deeper_groups | 0 | 3 |
  | deeper_links | 5 | 10 |
  | en_link | False | True |
  | svg | 2 | 2 |
  | todo | | 0 |
  | dash_per_1k | 8,9 | 0,0 |
  | not_but_per_1k | 1,1 | 0,0 |

- Kaldırılan çapa yok: bütün `{#sec-…}` ve iki özel başlık çapası (`yapı-aritmetiği-yener`, `adım-3-…`) yerinde. Bölümde `{#fig-…}` ya da `{#tbl-…}` çapası yoktu.

**Bekleyen / doğrulanamayan.**

- SVG'ler kitabın genel desenine göre 375 px'te yaklaşık 281 px'e ölçekleniyor. 9,5 px metin telefonda küçük kalıyor. Kitap genelinde bir karar gerektiriyor (dar ekranda yatay kaydırma ya da yakınlaştırma).
- Tam kitap render'ı yapılmadı (talimat). Bölümler arası çapraz başvurular yalnız check-links ile doğrulandı.
- Parçalama deneyi ve iğne testi için yöntem notunda listelenen kayıtlar (digest, prompt şablonu, madde düzeyindeki sonuçlar) hâlâ yayımlanmamış. Eşleştirilmiş testler bu yüzden yapılamıyor.
- `fixed 86w` eş uzunluk kontrolü, small-to-big ve contextual retrieval ölçülmedi. Metinde “ölçülmedi” diye yazılı.

### 21 · Çok Modlu Modeller

- **make check:** ilk koşuda zincir `check-links`'te başka bölümün (26, eş zamanlı düzenleme) atıfları yüzünden durdu; hedefler `make -k` ile tek tek çalıştırıldı. Son koşu: check-links “all cross-references, citations and chapter links resolve”; glossary-check, check-numbering, check-glossary-use (354 gloss), check-ojs (675 hücre, yineleme yok), check-themes, check-tables, check-markdown temiz; check-suffixes 0 sorun (elle bakılacak 1 satır `35-uretim-degerlendirme.qmd`). “1 uncited bib entry” notu bu bölümün değil.
- **qa_chapter.py 21:** `lines=2418 status_box=False method_note=True short_path=True goals=True sezgi=True mulakat_q=11 exercises=True deeper_links=10 deeper_groups=3 takeaways=True en_link=True svg=3 domain_hits=0 todo=0 dash_per_1k=0.3 not_but_per_1k=0.5` (özgün: 1206 satır, mulakat_q 0, deeper_groups 0, en_link False, dash 7,7).
- **Sandbox render:** son düzenlemelerden sonra `quarto render chapters/21-cok-modlu.qmd` çıkış 0. 19 uyarının hepsi tek bölüm render'ında beklenen başka bölüm çapaları (`@sec-turkce-nlp`, `@sec-erisim` …); bölüm içi `@sec-cok-modlu-*` hepsi çözüldü; atıf uyarısı yok. Sandbox'lar silindi, yerel sunucu durduruldu.
- **SVG XML ayrıştırma:** 3/3 geçti.
- **Terim kutuları:** 8 (patch-embedding, contrastive-pretraining, zero-shot-classification, benchmark-contamination, abstention, vision-language-model-vlm, optical-character-recognition-ocr, prompt-injection); her biri bir kez işaretli; OJS ve kod hücrelerinde `@sec-` yok.

**Bekleyen / doğrulanamayan.**

- **Bib alanları içerikten doğrulanamadı.** Altı girdinin varlığı HEAD ile doğrulandı (arXiv 200, DOI 302), ama başlık, yazar ve sayfa alanları sayfa indirilmeden okunamadı. Özellikle POPE sayfaları (292–305), LLaVA-1.5 CVPR sayfaları (26296–26306) ve OCRBench cilt/sayı (67(12), 220102) bir kez gözle kontrol edilmeli. `bai2025qwen25vl` yazar listesi “and others” ile kısaltıldı.
- **Eksik ölçümler (model çağrısı yasak):** yokluk deneyinin 11 px'te tekrarı, görüntüsüz (E) koşu ve rakam değişimi (C) koşusu, OCR motoru karşılaştırması. Metin bunları açıkça yapılmamış diye işaretliyor.
- Dar ekranda SVG şekillerindeki `t-xs` metinler küçük kalıyor (SVG 1 375 px'te ~281 px genişlikte). Bu, kitabın bütün SVG şekillerindeki ortak durum; viewBox 520 seçilerek 760'a göre biraz iyileştirildi.
- Tarayıcı paneli başka editörlerle paylaşılıyordu; OJS arka plandaki sekmede çalışmadığı için kendi sekmem sınama sırasında kısa süre öne alındı, sonra önceki etkin sekme (tab-30) geri getirildi ve kendi sekmem kapatıldı.
- Dosya iki katına çıktı (+1212 satır). Artışın çoğu: 11 §9 mülakat sorusu (~290 satır), iki OJS aracı (~280 satır), yeni SVG (~110 satır), 4 çalıştırılmış kod bloğu ve çıktıları (~150 satır), kapalı İleri ayrıntı kutuları. Ana anlatı kısa yol kutusuyla izlenebilir.

### 22 · LLM Sistemlerini Değerlendirmek

- `make check`: ilk tam koşu (yazım anında) temiz geçti; kendi dosyama ait satır yok. Sonraki koşuda `check-links` Bölüm 19 ve 26'daki eksik bib anahtarları yüzünden kırmızı, `check-markdown` Bölüm 26'da, `check-suffixes` Bölüm 19/26/35'te satır gösteriyor; hiçbiri bu dosyaya ait değil. Hedefleri ayrı ayrı çalıştırdım: glossary-use, ojs (benzersiz adlar), tables, themes, numbering temiz; 22 için suffix/markdown/link satırı 0.
- `qa_chapter.py 22`: `status_box=False method_note=True short_path=True mulakat_q=11 deeper_links=10 deeper_groups=3 en_link=True svg=2 domain_hits=0 todo=0 dash_per_1k=0.2 not_but_per_1k=1.4` (taban: 8,7 ve 1,9). Ara sürümde domain_hits=1 (mülakat örneğinde “fırın”) çıktı; örnek lokantaya çevrildi.
- Sandbox render: başarılı. Uyarılar yalnız başka bölümlere giden çapraz bağlantılar (tek bölüm render'ında beklenen “Unable to resolve crossref @sec-rag …”); bölüm içi çapa ya da atıf uyarısı yok. Sandbox silindi.
- SVG XML ayrıştırma: 2/2 iyi biçimli (viewBox 760×312, 760×318).
- Çapalar: özgün dosyadaki bütün `{#…}` çapaları yeni dosyada (eksik 0); sözlük kutusu 3 → 7 (faithfulness, inter-annotator-agreement-iaa, held-out-data, llm-as-judge eklendi).

**Bekleyen / doğrulanamayan.**

- Hakem denetiminin madde düzeyindeki iki sıralı hükümleri, prompt'lar ve digest'ler yayımlanmadıkça hakem tablosu betimsel kalıyor; McNemar, haber düzeyinde bootstrap ve kendini kayırma probe'u yapılamadı (model çağrısı yasaktı).
- Eugene Yan ve Hamel Husain yazılarının içeriği yalnız başlık isteğiyle doğrulanabildi; açıklamalar yazıların bilinen içeriğine dayanıyor.

### 23 · Ajan Anatomisi: Döngü, Durum ve Denetim

- **make check:** `check-links`'te duruyor; neden 19'daki `@lin2020pretrained` (benden değil). Denetimleri tek tek çalıştırdım:
  - glossary-check, check-numbering, check-glossary-use (354 kutu, hepsi çözülüyor), check-ojs (çakışan ad yok), check-themes, check-tables, check-markdown: temiz.
  - `check-suffixes`: 23'e ait satır yok. Çalışma sırasında bulduğum `@sec-ajan-anatomisi-durum'da` → `'de` düzeltildi. Kalanlar 19 (iki ek) ve 35 (elle bakılacak).
  - `check-links` notu “1 uncited bib entries” benden değil.
- **qa_chapter.py 23:** `status_box=False method_note=True short_path=True goals=True sezgi=True mulakat_q=11 exercises=True deeper_links=10 deeper_groups=3 takeaways=True en_link=True svg=2 domain_hits=0 todo=0 dash_per_1k=0.1 not_but_per_1k=1.5` (başlangıç: todo=2, dash 9,2, mulakat_q 0, en_link False).
- **Sandbox render:** rsync kopyasında `quarto render chapters/23-ajan-anatomisi.qmd` başarılı.
  - Uyarıların tamamı başka bölümlere giden çapraz atıflar (tek dosya render'ında beklenen); bölüm içi atıflar ve 11 atıf anahtarı çözüldü.
  - Sayfa yerel sunucuyla tarayıcıda açıldı: 375 px'te sayfa genişliği 375, yatay taşma yok; OJS aracı açık ve koyu temada denendi (beş ölçü, tahmin seçimi, açılan eğri, geri bildirim), hata ve Plot uyarısı yok; Şekil 1 koyu temada ve kart içinde kayarak okunuyor.
  - Sandbox silindi, sunucu durduruldu, tarayıcıda açtığım sekme kapatıldı ve önceki etkin sekme geri getirildi.
- **SVG XML ayrıştırma:** iki SVG de `xml.etree.ElementTree` ile ayrıştı (760×406, 760×300).
- **Çapalar:** özgün dosyadaki bütün `{#…}` çapaları yerinde (eklenen yalnız `gloss-/term-tool-call` ve `gloss-/term-idempotency`). Diğer 13 bölüm ve 2 ekten gelen `@sec-ajan-anatomisi` atıfları (01, 22, 24–30, 32–34, 39, Ek D, Ek E) etkilenmiyor; alt çapalar (-dongu, -durum, -bozulma, -karar) yalnız 23 içinden çağrılıyor.
- **Sayılar:** Fisher (25/25–10/25 p = 2,9×10⁻⁶; 17/25–10/25 p = 0,088; k = 4 p = 0,77), χ² (p = 0,0088), p^k, 1,52 ve 3,68 oranları scipy ile yeniden hesaplandı; metindekilerle aynı.

**Bekleyen / doğrulanamayan.**

- Ölçülen deneyin görev kimlikleri, üretim betiği, tam prompt'ları, model digest'i ve çağrı/yanıt günlükleri yok; madde düzeyindeki analizler (hatanın argümanda mı toplamada mı olduğu, eşleştirilmiş testler) yapılamadı. Metinde bekleyen iş olarak yazıyor.
- Sabit hattın ajanla karşılaştırması kurulmadı ve ölçülmedi (metinde böyle yazıyor).
- `check-readability.py` çalıştırılmadı; 35 kelime sınırı küçük bir betikle denetlendi.
- Tema düzeyi (benim yetkimde değil): `echo: false` OJS hücrelerindeki kopyalama düğmeleri dar ekranda araç metniyle çakışıyor; VALIDATION_REPORT'ta zaten kayıtlı.

### 24 · API Tasarımı Olarak Araç Tasarımı

- **make check:** aşağıdaki denetimler temiz: glossary-check, check-numbering, check-links, check-glossary-use, check-ojs, check-themes, check-tables, check-markdown.
  - `check-links` notu: “1 uncited bib entries”; benden değil, ekleme yapmadım.
  - `check-suffixes`'te 24'e ait satır yok. Kalan tek uyarı 35. bölümde elle bakılacak `@sec-llm-degerlendirme'deydi`.
  - Çalışma sırasında 25. bölümdeki `@sec-bellek'e/'in` hataları da görünüyordu; ikinci koşuda düzelmişlerdi.
  - Kendi yazdığım ek hatası (`@sec-ajan-guvenligi'na` → `'ya`) düzeltildi.
  - **Son koşu** (raporu yazdıktan sonra): `make check` bu kez `check-links`'te durdu. Nedeni, eşzamanlı revize edilen 26. bölümdeki dört bib anahtarı: `maharana2024locomo`, `wu2025longmemeval`, `sumers2024coala`, `park2023generative`. Diğer denetimleri tek tek çalıştırdım:
    - `check-markdown`: 26:94'te bir sorun;
    - `check-suffixes`: 26:818 (`'deki` → `'daki`) ve 35;
    - `check-glossary-use`, `check-ojs`, `check-tables`: temiz.
    - Bu koşuların hiçbirinde 24'e ait satır yok.
- **qa_chapter.py 24:** `status_box=False method_note=True short_path=True goals=True sezgi=True mulakat_q=11 exercises=True deeper_links=10 deeper_groups=3 takeaways=True en_link=True svg=2 domain_hits=0 todo=0 dash_per_1k=0.5 not_but_per_1k=0.5`
- **Sandbox render:** rsync kopyasında `quarto render chapters/24-arac-tasarimi.qmd` başarılı.
  - Uyarıların tamamı başka bölümlere giden çapraz atıflar; tek dosya render'ında beklenen durum, `check-links` hepsini çözüyor.
  - Bölüm içi atıflar ve 9 atıf anahtarı çözüldü.
  - Sayfa yerel sunucuyla tarayıcıda açıldı.
  - 375 px'te sayfa genişliği 375; yatay taşma yok.
  - İki OJS aracı açık ve koyu temada çalıştı: tahmin seçimi, açılan çubuklar ve geri bildirim metni denendi. Koyu temada renk değişkenleri geçiyor.
  - Yeni SVG koyu temada metin taşması olmadan görüntülendi.
  - Sandbox ve sunucu silindi/durduruldu.
  - Tarayıcı paneli sekme sınırına takıldığı için 04. bölümün eski bir sandbox dosya sekmesi kapatıldı.
- **SVG XML ayrıştırma:** iki SVG de `xml.etree.ElementTree` ile ayrıştı (640×452, 760×308).
- **Çapalar:** özgün dosyadaki bütün `{#sec-…}` / `{#fig-…}` / `{#tbl-…}` çapaları ve Adım 6 çapası yerinde. 24'e dışarıdan gelen 42 çıplak `@sec-arac-tasarimi` atfı ve 28'deki `-hatalar` atfı etkilenmiyor.
- `check-readability.py` çalıştırılamadı (`wordfreq` kurulu değil). 35 kelime sınırı küçük bir betikle denetlendi.

**Bekleyen / doğrulanamayan.**

- Ölçülen deneylerin ham kayıtları yayımlanmamış (yöntem notunda yazıyor). `traceback` satırındaki iki eksik görev çözülemedi.
- Oda vakası kodları temsilî. v1/v2 açıklamalarının seçim üzerindeki etkisi hiçbir modelde ölçülmedi; metinde de böyle belirtildi, ölçümü Alıştırma 6'ya bırakıldı.
- 640 genişlikli yeni SVG 375 px'te ~281 px'e ölçekleniyor. Metin küçük ama okunuyor; kitabın 760'lık şekillerinden daha iri.

### 25 · Bağlam Mühendisliği

- **make -k check:** bu dosyaya ait satır **yok**. Kalan hatalar başka dosyalarda:
  - `tr/chapters/26-bellek.qmd`: 10 kaynakça anahtarı `references.bib`'de yok; 1 markdown liste işareti; 1 ek uyarısı. Bölüm 26 şu an revize ediliyor.
  - `tr/chapters/35-uretim-degerlendirme.qmd`: `'deydi` eki elle kontrol edilecek.
  - Benim dosyamda ek uyarısı çıkmıştı (`@sec-bellek'e/'in` → `'ya/'nın`); düzeltildi.
- **QA (`qa_chapter.py 25`):** status_box=False, method_note, short_path, goals, sezgi, mulakat_q=10, exercises, deeper_links=10, deeper_groups=3, takeaways, en_link, svg=3, todo=0, dash_per_1k=0,4, not_but_per_1k=1,2.
- **Çapalar:** özgün dosyadaki bütün `{#sec-…}` çapaları yeni dosyada var (`diff` boş). Gloss sayısı 6 (3 yeni), her terim bir kez işaretli.
- **Sandbox render** (quarto 1.11.9; son düzenlemeden sonra yeniden):
  - Başarılı.
  - Uyarılar yalnız tek dosya render'ında başka bölümlere giden `@sec-…` başvuruları (rag, ajan-anatomisi, bellek vb.); `check-links` bunların kitapta çözüldüğünü doğruluyor.
  - Kendi çapalarım ve atıflarım çözülüyor (iç başvurular 25.1 … 25.14 olarak basılıyor).
- **SVG:** üçü de `ElementTree` ile ayrıştı. Tarayıcıda her `<text>` için getBBox kontrolü yapıldı: viewBox dışına taşma 0, metin çakışması 0, kutudan taşma 0.
- **Tarayıcı** (sandbox `_book`, yerel sunucu):
  - Araç hatasız çalıştı (`observablehq--error` yok).
  - 375 px'te `scrollWidth = clientWidth = 375`.
  - Koyu temada çipler ve çubuk `--fig-*` renklerini izliyor.
  - Tahmin kapısı, dört strateji ve bütçe uçları sınandı.
  - Sunucu kapatıldı, sandbox silindi.

**Bekleyen / doğrulanamayan.**

- **Ölçüm kayıtları.** Yerel ölçümün kayıtları yayımlanmadı; bu bölüm onları üretemez:
  - sunucu token sayısı, `num_ctx`, kesilme kontrolü;
  - görev kimlikleri, prompt'lar, yanıtlar;
  - eşleştirilmiş karşılaştırma kodu.

  Metin bu eksikleri “yayımlanmadı” diye açıkça yazıyor ve tabloyu koşullu okuyor. Kayıtlar bulunursa 25.3'teki koşul cümleleri sadeleştirilebilir.
- **SVG'lerin mobil boyutu.** 375 px'te SVG'ler 760 genişlikten yaklaşık 281 px'e ölçekleniyor ve `t-xs` etiketler çok küçük kalıyor. Bu kitap genelinde ortak bir durum (öteki bölümlerin 760 genişlikli şekilleri de aynı). Tema düzeyinde bir çözüm (dar ekranda yatay kaydırma ya da büyütme) koordinatöre bırakıldı.
- **Kopyala düğmesi.** `echo: false` OJS hücrelerinde Quarto'nun “Panoya Kopyala” düğmesi dar ekranda görünür kalıyor. Bu da kitap genelinde ortak (14 ve 17 aynı hücre seçeneklerini kullanıyor); tema işi.

### 26 · Bellek Mimarileri

- `make -k check`: 26'ya ait satır **yok**. Kalan hatalar başka dosyalarda:
  - ch20: 7 eksik bib anahtarı ve 1 liste işareti;
  - ch35: elle bakılacak bir ek.
  Koordinatörün bildirdiği 26 sorunları giderildi: 4 bib anahtarı eklendi, 94. satırdaki liste işareti yeniden akıtıldı, 818. satırdaki `@sec-bellek-degerlendirme'deki` ayraç içine alındı.
- `qa_chapter.py 26`:
  - status_box=False, method_note/short_path/goals/sezgi/exercises/takeaways/en_link=True;
  - mulakat_q=10, deeper_links=10, deeper_groups=3, svg=1 (hatasız);
  - dash_per_1k=0,4, not_but_per_1k=1,4.
- Sandbox render (scratchpad/sandboxes, quarto 1.11.9): rc=0.
  - 29 uyarının hepsi tek bölüm render'ında çözülemeyen bölümler arası çapralar. 12 çapanın her biri ilgili bölüm dosyasında mevcut.
  - Bölüm içi çapralar ve 12 atıf anahtarının tamamı çözüldü.
  - Sandbox silindi.
- SVG XML ayrıştırma: 1 statik SVG, ElementTree ile hatasız. OJS çizimi d3 ile kuruluyor.
- Tarayıcı notu: Tarayıcı paneli başka editörlerle ortak. Bir `location.reload()` çağrım, o an önde olan başka bir sekmeye (tab-29, 21. bölüm önizlemesi) denk geldi; sayfa yalnız yeniden yüklendi. Sonraki adımlarda kendi sekmemi açtım. Görünüm ayarlarımı geri aldım, sekmelerimi kapattım.

**Bekleyen / doğrulanamayan.**

- Lab SQL'inin gerçek PostgreSQL'de çalıştırılması (eşzamanlı güncelleme testi dâhil).
- Yoklamanın prompt şablonları ve sınıflandırma kuralı yayımlanmamış; bağımsız yeniden üretim mümkün değil. Bu durum metinde yazıyor.
- Tam kitap render'ında bölümler arası çapraların çözüldüğünün kontrolü.

### 27 · MCP ve Ajan Birlikte Çalışabilirliği

- **make check:** çıkış 0, kendi dosyama ait satır yok.
  - Kalan tek uyarı 35. bölümde `@sec-llm-degerlendirme'deydi` (elle kontrol). Bir de 3 atıfsız bib girdisi notu var.
  - Daha önceki çalıştırmada görülen 20. bölüm hataları artık yok.
- **revision/tools/qa_chapter.py 27:** status_box=False, method_note, short_path, goals, sezgi, mulakat_q=10, exercises, deeper_links=15, deeper_groups=3, takeaways, en_link, svg=1, domain_hits=0, todo=0, dash_per_1k=0.1 (yalnız son satırdaki İngilizce bölüm adı), not_but_per_1k=0.0.
- **check-suffixes:** bölüm 27'de sorun yok.
  - Düzeltilenler: `@sec-mcp-maliyet'daki`, `@sec-mcp-tasima'te`, `@sec-mcp-kurma'teki` × 2, `@sec-bellek'daki`.
- **Sandbox render:** çıkış 0, yalnız dış bölüm crossref uyarıları. Sandbox: oturumun geçici klasöründe depo kopyası, `quarto render tr`.
  - Tarayıcıda bütün bölüm içi göndermeler çözülüyor. 4 terim kutusu ve bağlantıları, atıflar ve tablolar düzgün görünüyor.
  - Render'dan **sonra** iki küçük metin düzeltmesi yapıldı: bir "değil," kalıbı ve @sec-bellek geçiş paragrafı. Bunlar yalnız `make check`, check-suffixes ve QA betiğiyle denetlendi.
  - Sandbox ve yerel sunucu iş bitince silindi.
- **SVG XML ayrıştırma:** geçti.
- **Mobil ve koyu tema:** 375 px'te SVG ve OJS taşmıyor. İkisi de koyu temada okunuyor.

**Bekleyen / doğrulanamayan.**

- **TypeScript SDK.** `@modelcontextprotocol/sdk` 1.32.3'ün 2026-07-28'i destekleyip desteklemediği doğrulanamadı; tabloda böyle işaretli.
- **`fastmcp` örneği.** Özgün metne göre 4.0.9 içindi. Güncel sürüm 4.2.10 ve örnek yeniden çalıştırılmadı. Paketin 2026-07-28 uyumu doğrulanamadı; kutuda "özgün metne göre" diye işaretli.
- **Özgün metindeki 401/403 ayrımı** (eski istemciye geri dönüş koşulu) 2026-07-28 sayfalarında bulunamadı. Şartname iddiası olmaktan çıkarıldı, kitabın önerisi olarak yazıldı.
- **Handle'ın kimlik doğrulaması sayılmaması** ("must not") çekirdek şartnamede değil, Security Best Practices belgesinde. Metinde bu belgeye atfedildi.
- **Tasks satırı** ("çekirdekten eklentiye") değişiklik günlüğüne dayanıyor; eklenti sayfası ayrıca incelenmedi.
- **Ham ölçüm kayıtları.** Dosya sistemi ölçümünün serileştirilmiş araç listesi ve sayım kodu yayımlanmamış (özgün durum, Yöntem notunda yazıyor). Ölçüm yeniden yapılmadı.
- **Yeni temsilî öğeler.** `RZ-1041` (MK-201, 18 Aralık 13:00–15:00 mevcut kaydı), JSON id'leri (7, 12, 13), `oda:yaz` kapsamı ve "takvim yardımcısı / `etkinlik_ozetle`" gölgeleme örneği. Hiçbiri ölçüm değil.
- **Uzunluk.** Bölüm uzadı (8162 → 13920 sözcük). Ek uzunluğun çoğu kapalı kutularda, mülakatta ve kodda. Ana okuma yolu "İlk okuma için kısa yol"da tarif edildi.

### 28 · Çok Ajanlı Örüntüler

- **make check:** bütün hedefler geçti; bu dosyaya ait satır yok. `check-suffixes` tek elle kontrol satırı 35'te (`@sec-llm-degerlendirme'deydi`).
- **qa_chapter.py 28:** hedeflerin hepsi sağlandı (yukarıda); `dash_per_1k` 11,3 → 0,4.
- **Sandbox render** (`quarto` 1.11.9, izole kopya): çıktı oluştu. Uyarılar yalnızca tek dosya render'ında beklenen dış bölüm çapraz göndermeleri (`@sec-ajan-anatomisi`, `@sec-mcp` vb.); iç `@sec-cok-ajanli-*` göndermelerinin ve atıfların hepsi çözüldü. Numaralar planla aynı: 28.1 baseline … 28.9 lab.
- **SVG XML ayrıştırma:** 2/2 iyi biçimli (`xml.etree.ElementTree`).
- **Tarayıcı** (sandbox'tan yerel sunucu): 375 px ve koyu temada konsol hatası yok, sayfa yatay kaydırma yok (SVG'ler sitenin yatay kaydırma kabında), OJS etkileşimi (mod değişimi, N = 6) beklenen değerleri gösterdi. Plot arka planı ilk denemede beyazdı; `style: {background: "transparent"}` ile düzeltildi. Sandbox silindi.

**Bekleyen / doğrulanamayan.**

- Tam kitap render'ı yapılmadı (iş akışı gereği); dış çapraz göndermeler `check-links` ile doğrulandı.
- 23–27 eşzamanlı revize ediliyor; aşağıdaki bağımlılıklarda bir sayı değişirse 28'deki karşılığı güncellenmeli.
- OpenAI Agents SDK ve LangChain belge sayfalarının içeriği yalnızca başlık isteğiyle doğrulandı; sayfa başlıkları ileride değişebilir.

### 29 · Ajan Tabanlı RAG

- **make check:** Bu dosyaya ait satır yok. Kalan hatalar başka bölümlerden: 34 ve 35'te eksik bib anahtarları, 33 ve 35'te markdown sorunları, 33'te ek kontrolü.
  - check-glossary-use, check-ojs, check-themes ve check-tables geçti.
  - Bu bölümdeki “@sec + ek” kullanımları hem elle hem betikle denetlendi.
- **Sandbox render:** Yalnız beklenen bölümler arası çapraz başvuru uyarıları çıktı. Bölümler 29.1–29.13 numaralandı.
- **SVG XML ayrıştırma:** İki SVG de `xml.etree` ile hatasız ayrıştı.
- **Tarayıcı:** Headless Chrome ile 375 px'te, açık ve koyu temada denendi.
  - Sayfada yatay kaydırma yok (`scrollWidth` 375). Koyu tema uygulanıyor.
  - Widget cevabı tahminden önce göstermiyor; tahminden sonra izi, denetim adımını ve geri bildirimi doğru açıyor.
  - Şekiller kitap standardına uygun olarak kendi içinde yatay kayıyor.
- Çapaların hepsi özgünle aynı. Sandbox ve yerel sunucu silindi.

**Bekleyen / doğrulanamayan.**

- Sabit iki aramalı akış gerçek model ve 660 belgeyle ölçülmedi. Ölçülürse ölçüm tablosundaki ve SVG'deki “ölçülmedi” satırları doldurulmalı.
- Ölçüm bloğu (qwen3.5:9b) yeniden çalıştırılmadı; sayılar önceki çalıştırmadan aynen alındı.
- Widget gerçek bir mobil cihazda değil, yalnız headless Chrome emülasyonunda denendi.

### 30 · Ajanları Değerlendirmek

- **`make check`:** kırmızı, ama 30'a ait satır yok.
  - `check-links`: 12 sorun, hepsi 10, 32 ve 33'te (`sec-gecit-*` çapaları yok).
  - `check-suffixes`: 32'de bir hata (`@sec-dagitim'in` → `'ün`) ve 35'te elle bakılacak bir ek.
  - `glossary-check`, `check-numbering`, `check-glossary-use`, `check-ojs`, `check-themes`, `check-tables` temiz.
  - `check-markdown` ilk koşularda temizdi. Son koşuda 35'te iki iç içe liste sorunu çıktı (satır 779 ve 996); 30'a ait satır yok.
  - Bu bölümdeki iki ek hatası (`-lab'deki` → `'daki`, `@sec-uretim-degerlendirme'nin` → `'in`) düzeltildi.
- **`qa_chapter.py 30`:** status_box=False, method_note, short_path, goals, sezgi, exercises, takeaways ve en_link True; mulakat_q=11, deeper_links=10, deeper_groups=3, svg=2 (hatasız), domain_hits=0, todo=0, dash 0,4/1k, değil-kalıbı 0,7/1k.
- **Sandbox render:** başarılı. Yalnızca tek dosya render'ında beklenen bölümler arası çapraz başvuru uyarıları çıktı. Başka uyarı yok, atıflar çözüldü. Sandbox silindi.
- **SVG XML ayrıştırma:** render edilmiş HTML'deki iki SVG ElementTree ile ayrıştı. viewBox 620 ve 760; marker id yok.
- **Tarayıcı (375 px, koyu tema):** OJS'nin üç çifti denendi. SVG'ler temanın %80 alt sınırında (496/608 px) kutu içinde kayıyor; sayfa genişliği 375.

**Bekleyen / doğrulanamayan.**

- Yeni bağlantıların açıklamaları önceki bilgiye dayanıyor, sayfa içerikleri okunmadı (talimat gereği yalnız HEAD). Bunlar: Anthropic “Demystifying evals for AI agents”, Inspect, τ²-bench notu. Bir editör sayfaları bir kez göz atarak doğrulayabilir.
- Ölçümün ham kayıtları, adım bütçesi değeri ve token sütununun tanımı hâlâ yayımlanmadı (yöntem notunda yazıyor). Bütçe duyarlılık deneyi yapılmadı.
- Ekosistem tablosundaki sürümler 20 Aralık 2026 anlık görüntüsü.

### 31 · Servis ve Çıkarım Altyapısı

- **make check** (`make` ilk hatada durduğu için hedefler tek tek de çalıştırıldı). Bu dosyaya ait satır **yok**.
  - `check-links`: 14 sorun, hepsi başka dosyalarda:
    - 32'de olmayan `sec-gecit-*` çapaları ve 2 bib anahtarı (`gu2025auditing`, `schroeder2025vcache`);
    - 10'da ve 33'te `sec-gecit-*` başvuruları.

    32 şu an revize ediliyor.
  - `check-suffixes`: yalnız 35'te `'deydi` elle kontrol uyarısı.
  - `check-glossary-use`, `check-ojs`, `check-themes`, `check-tables`, `check-markdown`: temiz. Benim dosyamda `(@sec-servis-ttft)` satır başına düşüp örnek liste işaretine dönüşmüştü; satır yeniden kırıldı.
- **QA (`qa_chapter.py 31`):** status_box=False, method_note, short_path, goals, sezgi, mulakat_q=10, exercises, deeper_links=10, deeper_groups=3, takeaways, en_link, svg=1, domain_hits=0, todo=0, dash_per_1k=0,5, not_but_per_1k=1,1.
- **Çapalar:** özgün dosyadaki bütün `{#sec-…}` çapaları yeni dosyada var (`comm` farkı boş). Gloss sayısı 7 (2 yeni), her terim bir kez işaretli. Kod ve OJS hücrelerinde `@sec-` yok.
- **Sandbox render** (quarto, `mktemp` sandbox; her düzenlemeden sonra yeniden): başarılı.
  - Uyarıların tamamı, tek dosya render'ında başka bölümlere giden `@sec-…` başvuruları (gecit, yonetisim, gozlemlenebilirlik, attention-maliyeti, moe, dagitim vb.). `check-links` bunların kitapta çözüldüğünü doğruluyor.
  - Atıf uyarısı yok.
- **SVG:** `ElementTree` ile ayrıştı.
- **Tarayıcı** (sandbox `_book`, yerel sunucu):
  - 375 px'te `scrollWidth = 375`, sayfa düzeyinde yatay taşma yok.
  - SVG karar gereği %80 genişlikte (608 px) kutusu içinde kayıyor.
  - Display denklemler sayfayı taşırmıyor; MathJax kutusu gerekirse kendi içinde kayıyor. İlk ölçümde 600 px'e taşan gecikme formülü bölündü, KV ve maliyet formülleri kısaltıldı.
  - Koyu ve açık temada araç doğru: Plot arka planı saydam, eksen ve legend `--fig-*` renklerini izliyor.
  - `observablehq--error` yok, konsol hatası yok.
  - Görünüm desktop'a döndürüldü, sunucu kapatıldı, sandbox silindi.

**Bekleyen / doğrulanamayan.**

- **TR-42 sayıları temsilîdir.** Token sayıları ve süreler kaba modelden hesaplandı, ölçülmedi. Metin ve tablo başlığı bunu söylüyor. 32, 34 ve 38 aynı sayıları kullanacaksa bu tablo esas alınmalı.
- **Ölçülmeyenler.** Yük altında kuyruk, eşzamanlı batch, gerçek GPU ve sağlayıcı önbelleğinin tahliye davranışı ölçülmedi. Yöntem notunda ve sınırlar kutularında yazıyor.
- **Kopyala düğmesi.** `echo: false` OJS hücrelerinde dar ekranda görünür kalıyor. Kitap genelinde ortak; tema işi.

### 32 · Geçit Katmanı: Yönlendirme, Maliyet ve Yönetişim

- `make -k check`: **kendi dosyama ait satır yok** (`grep -c 32-gecit` = 0). Kalan hatalar başka bölümlerin: check-links (33 ve 35'te eksik bib anahtarları), check-markdown (33:85, 35:779, 35:996), check-suffixes (33:1179, 33:1363). check-glossary-use, check-ojs, check-tables, check-themes geçti. 10. bölüm (L2046) ve 33. bölüm (`@sec-gecit-surum`, `@sec-gecit-devretme`) atıfları çözülüyor.
- `qa_chapter.py 32`: status_box=False, method_note=True, short_path=True, goals=True, sezgi=True, mulakat_q=11, exercises=True, deeper_links=10, deeper_groups=3, takeaways=True, en_link=True, svg=2, domain_hits=0 (eski 4 “tavana⊃vana” yanlış pozitifi yeniden ifade edildi), todo=0, dash_per_1k=0,6, not_but_per_1k=1,2.
- Sandbox render (quarto 1.11.9): başarılı. Uyarılar yalnız tek bölüm render'ında beklenen bölümler arası `@sec-…` çapraz başvuruları; `sec-gecit-*` ve kaynakça uyarısı yok; kaynakçada 6 anahtar çıktı. Sandbox silindi.
- SVG XML ayrıştırma (ElementTree): 2/2 iyi biçimli; marker kimlikleri benzersiz (`ch32-ok-a/-b/-c/-r`).
- Çapalar: özgün 15 `{#sec-…}` çapasıyla birebir aynı küme (fig/tbl çapası yoktu).

**Bekleyen / doğrulanamayan.**

- Özgün ölçümün model digest'i kayıtlı değil; 0.24.0 ile 0.40.21 koşularının aynı ağırlıkları kullandığı sayıların örtüşmesiyle destekleniyor, kanıtlanmıyor (metinde böyle yazıldı).
- `/api/tokenize` 0.40.21'de 404; token kimlikleri kaydedilemedi, büyük harf mekanizması “uyumlu ama kanıtlanmamış” olarak bırakıldı.
- Kapsam kapısının (kişiye özel soru tanıma) hata oranı ölçülmedi; sınırlar kutusunda belirtildi.
- Tam kitap render'ı yapılmadı (yalnız bölüm render'ı); bölümler arası numaralı başvurular check-links ve check-suffixes ile doğrulandı.

### 33 · Dağıtım Topolojileri ve Güvenilirlik

- make check: kendi dosyama ait satır yok. Kalan hatalar başka bölümlerde:
  - check-markdown: 35:779, 35:997;
  - check-suffixes: 36'da 8 bulgu.
  - Kendi dosyamda iki sonek düzeltildi: 37 → `'nin`, 33.5 → `'teki`. Satır
    başındaki `(@` iç listeler de giderildi.
- qa_chapter 33:
  - status_box False, method_note True, short_path True;
  - mulakat_q 12, deeper_groups 3, en_link True, svg 1, todo 0.
- Sandbox render (scratchpad/sandboxes/sb-33-*, iş bitince silindi):
  - "Output created";
  - 33.1–33.9 numaraları beklenen sırada, `sec-dagitim-surum` = 33.9;
  - tek dosya render'ında yalnızca başka bölümlere giden 16 çapa için
    "Unable to resolve crossref" uyarısı var; bölüm içi çapada uyarı yok;
  - bütün atıflar çözüldü.
- SVG ElementTree ile ayrıştırıldı (OK). Tarayıcıda metin taşması yok.

**Bekleyen / doğrulanamayan.**

- Deney kaydı A yeniden üretilemez: ham kayıtlar ve prompt şablonları yok.
- B tek koşudur. Alan sırası farkının modelden mi sunucunun yeniden
  serileştirmesinden mi geldiği belirlenmedi.
- Google Agent Runtime için ayrı bir oturum süresi verilmedi; yalnızca ad ve
  yönlendirme doğrulandı.

### 34 · Ajanlar için Gözlemlenebilirlik

- **make check:**
  - Benim dosyama ait satır yok.
  - check-links: bütün referanslar çözülüyor (son çalıştırma temiz).
  - check-suffixes: 0. Çalışma sırasında 33'te 2 sorun göründü, son çalıştırmada temizdi.
  - check-markdown: iki sorun var, ikisi de 35'te (`35-uretim-degerlendirme.qmd:779, 996`).
  - check-ojs, check-glossary-use ve check-tables geçiyor.
- **QA (`qa_chapter.py 34`):** status_box=False, method_note=True, short_path=True, mulakat_q=11, deeper_groups=3, en_link=True, svg=1, domain_hits=0, todo=0, dash_per_1k=0,1, not_but_per_1k=1,9.
- **Sandbox render** (quarto 1.11.9, tek dosya): çıkış 0. Kalan uyarıların hepsi tek dosya render'ına özgü 44 “Unable to resolve crossref” (diğer bölümler render edilmediği için). Kaynakça atıfları çözüldü. Sandbox silindi.
- **SVG XML ayrıştırma:** ElementTree ile başarılı (viewBox 0 0 760 312).
- **Çapalar:** bütün `{#sec-…}` çapaları özgün dosyayla birebir aynı (diff boş).
- **Terim notları:** 7 (span, parallel-tool-calling, trajectory, idempotency, time-to-first-token-ttft, llm-as-judge, escalation). Her biri gövdede bir kez işaretli.

**Bekleyen / doğrulanamayan.**

- OpenTelemetry Collector contrib'in redaction ve tail sampling işlemcilerinin güncel sürümü sabitlenmedi.
- Ağustos 2026 sayımının commit kimliği hâlâ bilinmiyor; o anlık görüntü yeniden üretilemez.
- Özgün ölçümün görev metinleri ve düzenek kodu repoda yok.
- `gen_ai.server.*` metriklerinin belirli sunucularda (ollama, vLLM) uygulanıp uygulanmadığı kontrol edilmedi; metin bunu iddia etmiyor.

### 35 · Üretimde Değerlendirme

- **make check:** Bölüm 35'e ait satır yok.
  - Geçenler: glossary, numbering, links (“1 uncited”, aşağıda), glossary-use, ojs (775 hücre, çakışma yok), themes, tables, markdown.
  - check-suffixes yalnız şu satır yüzünden düşüyor: `tr/chapters/37-korkuluklar-gozetim.qmd:732: @sec-yonetisim-kvkk'te → 'de`. Bu satır 37. bölüme ait; `--fix` çalıştırılmadı.
- **qa_chapter.py 35:**
  - `lines=2385`, `status_box=False`, `method_note=True`, `short_path=True`, `goals=True`, `sezgi=True`, `mulakat_q=11`, `exercises=True`;
  - `deeper_links=12`, `deeper_groups=3`, `takeaways=True`, `en_link=True`, `svg=1`;
  - `domain_hits=0`, `todo=0`, `dash_per_1k=0.2`, `not_but_per_1k=0.9`.
- **Sandbox render** (`sb-35-3Uh5`, depo kopyası):
  - tam kitap `quarto render` başarılı; uyarı ve hata yok, çapraz referanslar çözülüyor;
  - tek bölüm render'ında yalnız beklenen “Unable to resolve crossref” uyarıları çıktı.
- **SVG XML ayrıştırma:** 1/1 `xml.dom.minidom` ile ayrıştı.
- **Tarayıcı** (kendi sekmem, yerel sunucu):
  - masaüstü ve 375 px, açık ve koyu tema (Quarto anahtarı ve `prefers-color-scheme`);
  - OJS hatası ve konsol hatası yok;
  - 375 px'te `scrollWidth` 375; araç SVG'si kutunun iç genişliğine sığıyor (279/284,6 px);
  - tahmin → sonuç akışı doğru çalışıyor; özet satırları alt alta iniyor.
  - Şekil daha önce `test-fig-light/dark` sayfalarında 375 px'te denetlendi.
- **Temizlik:** sekmem kapatıldı, yerel sunucu durduruldu, sandbox silindi. Ana depoda render yapılmadı.

**Bekleyen / doğrulanamayan.**

- Özgün deneydeki B (`city` 100 → 29) ve C (toplam −3,4) regresyonlarının nedeni sınanamadı. Özgün şablonlar, prompt'lar ve eşleştirilmiş sonuçlar yayımlanmadı; bölüm bunu açıkça söylüyor.
- A/A ayrışmasının nedeni bu veriden ayrılamadı (koşu sırası, sunucu durumu, seed kümesi ya da rastlantı). Daha çok A/A koşusu gerekiyor.
- Özgün deneyin model digest'i kayıtlı değil. Yeniden koşudaki `qwen2.5:7b` aynı ağırlıklar olmayabilir.

### 36 · Araç Kullanan Ajanlar için Güvenlik

- **make -k check:** bu dosyaya ait satır **yok** (ek, bağlantı, OJS, tablo, sözlük, markdown denetimleri). İlk turdaki 8 ek hatası düzeltildi.
  - 37'nin numaraları eş zamanlı düzenlemede değiştiği için (`-onay` 37.6 → 37.5), 37'nin alt çapalarına yapılan iki gönderme eksiz biçime çevrildi ("onay kapıları başlığında (@sec-korkuluklar-onay)").
- **Sandbox render** (iki kez; son dosyayla da): çıkış 0. Tek uyarı türü tek dosya render'ında beklenen "Unable to resolve crossref" (20 başka bölüm çapası; hepsi `make check-links` ile çözülüyor). Atıf uyarısı yok. Sandbox'lar silindi.
- **SVG:** iki SVG `ElementTree` ile ayrıştı (kaynak ve render). Tarayıcıda `getBBox` ile viewBox dışına taşma 0, metin çakışması 0.
- **Tarayıcı** (sandbox `_book`, kendi yerel sunucum ve kendi sekmem):
  - 375 px'te sayfa yatay taşması 0. Şekiller 608 px, kendi kutularında kayıyor (karar günlüğündeki kural). Widget 324 px, taşma yok.
  - Koyu temada widget ve SVG renkleri `--fig-*` değişkenlerini izliyor. OJS hatası 0, konsol hatası 0.
  - Görünüm ayarı ve tema geri alındı; sekme kapatıldı, sunucu durduruldu.
- **qa_chapter.py:** yukarıda; bütün hedefler sağlanıyor.

**Bekleyen / doğrulanamayan.**

- Deney kaydı 2'nin "kayıtsız iade sözü" sütunu tek kişinin etiketidir. İkinci bir etiketleyici ve uyuşma oranı yok; metin bunu söylüyor ve bir duyarlılık aralığı veriyor.
- Deney kaydı 2 tek turlu: sonraki adımlar (çok adımlı döngü) ölçülmedi. Metinde sınır olarak yazıldı.
- Deney kaydı 1 yeniden koşturulmadı (talimat gereği). Kabul ve gönderim sayaçları "ölçülmedi" olarak kalıyor.

### 37 · Korkuluklar ve İnsan Gözetimi

- **make -k check:** 37'ye ait satır yok.
  - Temiz: glossary-check, check-numbering, check-glossary-use, check-ojs, check-themes, check-tables, check-markdown.
  - check-links yalnız 38'deki `bourtoule2021unlearning` yüzünden kırmızı.
  - check-suffixes yalnız 26, 38 ve 39'daki satırlar yüzünden kırmızı.
  - Koordinatörün bildirdiği beş eksik bib anahtarı, iki check-markdown bulgusu ve 13 ek uyumsuzluğu giderildi. Satır 121'deki “m.” ve 1053'teki “(@…)” satır başından alındı.
  - 38'in alt başlık sırası değiştiği için `@sec-yonetisim-kvkk` artık 38.3 yazıyor ve ek `'te` oldu. 38 yeniden sıralanırsa ek yeniden denetlenmeli.
- **qa_chapter.py 37:** `status_box=False method_note=True short_path=True goals=True sezgi=True mulakat_q=11 exercises=True deeper_links=13 deeper_groups=3 takeaways=True en_link=True svg=2 domain_hits=0 todo=0 dash_per_1k=1.0 not_but_per_1k=1.2`
- **Cümle uzunluğu:** 35 kelimeyi aşan düzyazı cümleleri bölündü.
- **Sandbox render:** scratchpad'deki rsync kopyasında `quarto render chapters/37-korkuluklar-gozetim.qmd` iki kez başarılı oldu; son kopya son dosyayla. Sandbox silindi.
  - Tek uyarı türü, tek bölüm render'ında beklenen “Unable to resolve crossref @sec-…” (başka bölümlere atıflar).
  - Atıf ve bib uyarısı yok; altı atıf anahtarı HTML'de çözülüyor.
- **Tarayıcı:** kendi açtığım tek sekmede, yerel `http.server` ile denetlendi. Sekme kapatıldı, sunucu durduruldu.
  - Görünümler: 375×812 ve koyu tema (sayfanın kendi düğmesiyle).
  - Sayfada yatay kayma yok (`scrollWidth = 375`). SVG'ler sitenin `.anlp-fig-scroll` kabında kayıyor (ortak tasarım).
  - OJS hata vermedi. “yaklaşık 20 kat” ve “25 : 1” seçilince en ucuz kural örüntüye geçti ve yorum açıldı.
  - Koyu temada SVG ve widget renkleri değişkenlerden geliyor.
  - Bu denetimden sonra yapılan değişiklikler:
    - widget satır düzeni (yeniden render edilip tarayıcıda görüldü);
    - açılış kaydının satırları kısaltıldı;
    - Presidio ve NeMo metin içi bağlantıları eklendi (yeniden render edildi; tarayıcıda yeniden bakılmadı).
- **SVG XML ayrıştırma:** iki SVG de `xml.etree.ElementTree` ile ayrıştı (760×372, 760×452).
- **Çapalar:** özgün 17 `{#sec-…}` çapasının hepsi yerinde; `fig` / `tbl` çapası yoktu. 36'nın ve 33/34'ün ekleri olmadan başvurduğu alt çapalar (`-sinir`, `-onay`, `-geri-alinabilirlik`, `-kisisel-veri`, `-maskeleme`) korunuyor.
- **Kanonik değerler korunuyor** (koordinatör notu): TR-42 para iadesi 780,50 TL; otomatik para iadesi tavanı 1.000 TL; kayıt ile müşteri beyanı çelişince insan onayı. Bu değerler değiştirilmedi.

**Bekleyen / doğrulanamayan.**

- 480 mesajlık ölçüm yeniden koşulamadı, çünkü derlem kodu ve tohumu yok. Kodu bulunursa tuzak türü dağılımı (telefon, sipariş, takip, fatura, sayaç) raporlanmalı.
- Parasuraman & Manzey'in SAGE DOI'si ve Goddard'ın OUP DOI'si botlara 403 döndürüyor. Bağlantı yayıncı sayfasında elle açılmadı; meta veri Crossref'ten.
- Llama Guard 4'ün dil listesi ve Qwen3Guard'ın dil sayısı sürüme bağlı. Metin “Aralık 2026 itibarıyla” diyor.

### 38 · Yönetişim, Uyum ve FinOps

- **`make -k check`:** kendi dosyama ait satır yok. Tek hata `check-suffixes`, o da başka dosyada:

  ```text
  tr/chapters/37-korkuluklar-gozetim.qmd:732: @sec-yonetisim-kvkk'te → 'de  (prints 38.1)
  ```

  Diğer bütün kontroller geçti: glossary, renumber, links, glossary-use, ojs, themes, tables, markdown. Uncited `mikolov2018advances` notu önceden vardı.
- **`qa_chapter.py 38`:** status_box=False, method_note=True, short_path=True, goals=True, sezgi=True, mulakat_q=10, exercises=True, deeper_links=18, deeper_groups=3, takeaways=True, en_link=True, svg=1, domain_hits=0, todo=0, dash_per_1k=0,1, not_but_per_1k=2,0.
- **Sandbox render** (scratchpad, quarto 1.11.9): exit 0.
  - 54 uyarının hepsi başka bölümlere giden `@sec-` atıfları; tek bölüm render'ında beklenen durum.
  - 15 ana bölüm numarası doğru, bütün `sec-yonetisim-*` id'leri var, 5 atıf çözülmüş. Sandbox silindi.
- **SVG:** ElementTree ile ayrıştı, hata yok.
- **Başsız Chrome, 375 px ve koyu tema:**
  - yatay taşma yok (`scrollWidth` = 375);
  - SVG temanın “yana kaydırabilirsiniz” kabının içinde;
  - OJS kartları alt alta diziliyor;
  - tahmin seçilmeden hüküm gizli kalıyor, seçimden sonra açılıyor;
  - masaüstünde (1280 px) SVG metinlerinin hepsi kutulara sığıyor.

**Bekleyen / doğrulanamayan.**

- **ISO/IEC 42001.** iso.org 403 döndüğü için güncel durum (değişiklik ya da revizyon) doğrulanamadı. Metinde açıkça yazıyor.
- **NIST AI 600-1'in “on iki risk kategorisi”.** PDF indirilmediği için yalnız ikincil kaynaklarla doğrulandı. Yayım tarihi (26.7.2024) NIST sayfasından doğrulandı.
- **BDDK yönetmeliği.** Yalnız RG'deki ilk metin okundu; sonraki değişiklikler metinde “kontrol edin” notuyla bırakıldı.
- **VERBİS muafiyet eşikleri.** Somut rakam verilmeden genel ifadeyle bırakıldı.
- **Yeniden doğrulanamayan tarih yok.** Hiçbir tarih “Eylül 2026'da kontrol edildi, 20 Aralık 2026'da yeniden doğrulanamadı” notunu gerektirmedi; AB, KVKK ve RG tarihlerinin hepsi 20.12.2026'da resmî metinden doğrulandı.
- **İnsan süresi, ücret ve çözüm oranları** öğretim varsayımı. Gerçek veriyle hesap yapılmadı.

### 39 · Vaka Çalışması: Kurumsal Bir Ajan Platformu Kurmak

- **make check:** temiz. check-links, check-glossary-use, check-ojs, check-tables, check-markdown ve check-suffixes (0 sorun) geçti. Bu dosyaya ait satır yok. Tek not, başka bir dosyadaki kullanılmayan `mikolov2018advances` girdisi; benim değil.
- **qa_chapter.py 39:**
  - status_box=False, method_note, short_path, goals, sezgi, exercises, takeaways, en_link: True;
  - mulakat_q=10, deeper_groups=3, deeper_links=9, svg=1;
  - todo=0, domain_hits=0, dash_per_1k=0,4, not_but_per_1k=1,4.
- **Sandbox render** (scratchpad, tek bölüm; son sürümle yeniden yapıldı): rc=0. Uyarıların hepsi tek dosya render'ında beklenen “bölüm dışı crossref çözülemedi” uyarısı; `sec-vaka-*` için uyarı yok. Atıf eksiği yok. Başlık numaraları 39.1–39.14, lab 39.11. Sandbox silindi.
- **SVG XML ayrıştırma:** kaynak ve render edilmiş SVG ElementTree ile ayrıştı (91 öğe). Metin kutuları getBBox ile ölçüldü; taşma yok.
- **375 px ve koyu tema** (kendi açtığım tarayıcı sekmesinde, sandbox'a localhost sunucusuyla):
  - sayfada yatay kaydırma yok (docW 375); SVG evdeki `anlp-fig-scroll` kabında kayıyor;
  - widget düğmeleri tam genişlikte, metin sarılıyor;
  - koyu temada rozetler ve geri bildirim okunuyor.
  - Sekme kapatıldı, sunucu durduruldu, başka sekmeye dokunulmadı.
- **Anahtar ve tutarlılık:**
  - `k-cf53d7ff` depoda yalnız bu bölümde geçiyor;
  - `IT-3107` Bölüm 33/34/36 ile tutarlı;
  - 780,50 TL ve 1.000 TL kanonik;
  - “Ayda 40.000 konuşma” her geçtiği yerde varsayım diye etiketli.

**Bekleyen / doğrulanamayan.**

- Tam kitap render'ı yapılmadı (talimat gereği). Bölüm dışı crossref'ler check-links ile doğrulandı.
- Bölüm 36'daki 25/25 ve 23/25 ölçümleri ile Bölüm 31, 34, 35, 37, 38 sayıları yeniden koşulmadı; o bölümlerin metninden alındı.

### Ek A · Ortam Kurulumu

- `make check`: çıkış 0. Bu dosyaya ait satır yok. Kalan tek uyarı başka bir bölümde (ch35, elle kontrol edilecek sonek).
- `qa_chapter.py Ek-A`: status_box False, method_note True, en_link True, todo 0, dash_per_1k 1,9.
- Sandbox render (`quarto render appendices/a-kurulum.qmd`, Quarto 1.11.9): çıkış 0. Yalnız tek dosya render'ında beklenen dosyalar arası crossref uyarıları çıktı. `check-links` bunların çözüldüğünü doğruluyor. Sandbox silindi.
- SVG: yok.

**Bekleyen / doğrulanamayan.**

- Colab hiçbir defter için sınanmadı.
- Windows, Linux, WSL2 ve NVIDIA komutları sınanmadı; kaynakları belgeler ve paket dizini.
- `torch`, `sentence-transformers` ve `umap-learn` kurulmadı. `torch` için yalnız indirme boyutu (0,11 GB, macOS arm64) var.
- 01, 03, 04 ve 05 defterleri yerelde çalıştırılmadı.
- Bellek önerileri (8 / 16 / 20 / 24 GB) yazarın deneyimi. Yalnız `qwen2.5:7b` yeniden ölçüldü.
- Kitabın kendi ollama sürümü (0.24.0) ile bu ekin sınandığı sürüm (0.40.21) farklı.

### Ek B · Matematik Hatırlatıcısı

- `make check`: çıkış 0. Bu dosyaya ait satır yok.
- `qa_chapter.py Ek-B`: status_box False, method_note True, svg 2, deeper_links 7, deeper_groups 3, takeaways True, en_link True, todo 0, dash_per_1k 0,1.
- Sandbox render (Quarto 1.11.9): çıkış 0. Yalnız tek dosya render'ında beklenen dosyalar arası crossref uyarıları çıktı; atıf uyarısı yok. Sandbox silindi.
- SVG XML ayrıştırma: 2/2 başarılı (`xml.etree.ElementTree`).

**Bekleyen / doğrulanamayan.**

- SVG'ler koyu temada ayrıca ekran görüntüsüyle denetlenmedi. Renkler yalnız tema sınıflarından geliyor.
- Telefon genişliğinde OJS aracının yerleşimi elle denenmedi.

### Ek C · Sözlük · Glossary (TR ↔ EN)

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

**Bekleyen / doğrulanamayan.**

- `glossary.csv` ve `TR_GROUPS` önerileri (aşağıda) koordinatör onayı bekliyor. Onaydan sonra sırayla `make glossary`, `make glossary-check` ve `make check-glossary-use` koşulmalı. İngilizce `c-glossary.qmd` de yeniden üretilecek: A ve E önerileri EN notlarını da değiştirir.
- B uygulanınca `#sec-sozluk-karisanlar` altındaki “iki grup başlığı … henüz yansıtmıyor” cümlesi silinmeli.
- Dizin bağlantısından satıra kaydırma görünür bir tarayıcıda gözle kontrol edilmedi.

### Ek D · Bitirme Projesi Görev Tanımı ve Değerlendirme Ölçütleri

- `check-suffixes`: kendi dosyamda 0.
- `check-tables` OK, `check-markdown` OK (kendi dosyamda).
- `make check`: `check-links` Bölüm 08 yüzünden durdu (başka editör). Diğer hedefler tek tek koşuldu, kendi dosyama ait satır yok.
- SVG XML ayrıştırma (`xml.etree`): OK. `id` benzersiz (`ekd-ok`).
- Tarayıcıda geometri (sandbox): metin taşması 0, viewBox dışı metin 0, ok–metin çakışması 0.
- Sandbox render: uyarı yok, çözülmemiş çapraz gönderme 0.
- Tutarlılık: ağırlık toplamı 100. Haftalar 5/8/11/14 Ek E ile aynı. Final %55 Ek E ile aynı. Sözlü kontrolün yeri Ek E ile hizalandı (gösterimden sonra on dakika).

**Bekleyen / doğrulanamayan.**

- Örnek veri dosyaları (`data/siparisler.json` vb.) kitapta ya da defter deposunda yok. Görev tanımı öğrencinin bunları kurgusal olarak oluşturmasını varsayıyor. Bölüm 39 bir başlangıç verisi yayımlarsa bağlantı eklenmeli.
- Gerçek bir öğrenci teslimiyle bantlar sınanmadı. Bant yüzdeleri değerlendirme ekseninin oranlarından türetildi.

### Ek E · Ders Planı ve Hafta Haritası

- `check-suffixes`: kendi dosyamda 0. Rendered metinde örnekler: “Bölüm E.3'e”, “Bölüm D.4'te”, “Bölüm D.6'da”, “Bölüm 16.5'teki”, “Ek A'da”.
- `check-tables` OK, `check-markdown` OK (kendi dosyamda).
- `make check`: `check-links` Bölüm 08 yüzünden durdu (başka editör). Diğer hedefler tek tek koşuldu, kendi dosyama ait satır yok.
- SVG XML ayrıştırma: OK, `id` benzersiz.
- Tarayıcıda geometri (sandbox): metin taşması 0, viewBox dışı metin 0, ok–metin çakışması 0. İlk sürümde oklar satır metinlerinden uzak başlıyordu; yakınlaştırıldı ve yeniden ölçüldü.
- Sandbox render: uyarı yok, çözülmemiş çapraz gönderme 0. Ek D yeni çapalarıyla render edildikten sonra Ek E yeniden render edildi.
- **Bölüm sayımı.**
  - Planda 24 farklı bölüm var: 1–9, 12, 13, 16–20, 22–25, 30, 36, 37, 39.
  - Tamamlayıcı 15 bölüm: 10, 11, 14, 15, 21, 26–29, 31–35, 38.
  - 3. haftadaki ön okuma ayrı sayılmadı.
  - `tr/index.qmd` (“Kısım I'in tamamı, II ve IV'ün çoğu, III ve V'in yarısı, VI'dan güvenlik ve korkuluk”) ve Bölüm 01'deki anlatımla karşılaştırıldı: tutarlı.
- Ek D ile çapraz kontrol: haftalar 5/8/11/14, %55, sözlü kontrolün yeri ve “Ara kontrol” adı aynı.

**Bekleyen / doğrulanamayan.**

- Lab önerilerinin (bölüm sonu lab'ları) bir haftaya sığıp sığmadığı denenmedi. Metin bu yüzden “kısaltılmalı” diyor.
- Çizelge yalnız açık temada ve masaüstü genişliğinde ölçüldü. Koyu tema sınıf tabanlı renklerle çalışıyor ama gözle bakılmadı.

### Ek F · Türkçe NLP Veri Kümeleri ve Araçları

- `make check`: çıkış 0. Bu dosyaya ait satır yok.
- `qa_chapter.py Ek-F`: status_box False, method_note True, en_link True, todo 0, dash_per_1k 0,2.
- Sandbox render (Quarto 1.11.9): çıkış 0.
  - Yalnız tek dosya render'ında beklenen dosyalar arası crossref uyarıları çıktı.
  - Atıf uyarısı yok; yeni beş anahtar çözülüyor.
  - Sandbox silindi.
- SVG: yok.

**Bekleyen / doğrulanamayan.**

- **Benchmark'lar**
  - TR-MMLU'nun verisinin nerede olduğu ve lisansı doğrulanamadı.
  - TurkishMMLU'nun tam verisi yazarlara e-postayla isteniyor.
  - Cetvel ve `turkish-bert` depolarında lisans dosyası yok.
  - TurkBench lisansı denetlenmedi.
- **Araçlar ve veriler**
  - Zemberek (Java) ve `zemberek-python` kurulmadı.
  - UD Turkish BOUN indirilmedi.
  - Model ağırlıkları indirilmedi.
- **Yöntem sınırları**
  - TURNA'nın kullanım sınırı Hub üstverisinden değil, kart metninden okundu.
  - HTTP 200 yalnız sayfanın açıldığını gösteriyor; indirme ve lisans ayrı işlemler.
<!-- AUTO:END bolumler -->
