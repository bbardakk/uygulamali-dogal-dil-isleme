# Ek F · Türkçe NLP Veri Kümeleri ve Araçları

- **Durum:** VALIDATED (kendi dosyası için).
  - TR-MMLU'nun veri yeri ve lisansı doğrulanamadı; metinde bu açıkça yazıyor.
  - TurkBench lisansı denetlenmedi.
- **Dosya:** tr/appendices/f-turkce-kaynaklar.qmd · 176 → 509 satır (git diff: +483 / −150)
- **Çapalar:**
  - Korunanlar: `#sec-turkce-kaynaklar`, `-derlemler`, `-araclar`, `-modeller`, `-olcutler`, `-katki`. Diğer sayfalardan gelen `@sec-turkce-kaynaklar` (2) ve `-araclar` (1) göndermeleri çözülüyor.
  - Yeni çapalar: `-gorev` ve `-kayit`. İkisi de `.unnumbered`; markdown bağlantıyla çağrılıyor.

## Yapılan değişiklikler

- **Açılış yeniden yazıldı.** Okurun senaryosuyla başlıyor: "kişi adlarını bulacağım" diyen okur WikiANN'i seçer. Dört satırlık bir denetim test cümlelerinin %13,06'sının eğitimde birebir durduğunu gösteriyor ve @sec-dizi-etiketleme-denetim'e bağlanıyor. Ekin asıl işi vurgulu cümleyle söyleniyor.
- **"Bu eke ne zaman dönmeli?"** listesi beş durumu sayıyor: kendi verinizle deney, `datasets` yükleme hatası, lisans kontrolü, benchmark puanı aktarma, ölü bağlantı bildirme.
- **Yöntem notu.**
  - "Ek durumu" kutusu ve "Eylül 2026'da kontrol edildi" notu kaldırıldı.
  - Yerine katlanmış bir **Yöntem ve ortam notu** geldi. Not dört işlemi ayrı tanımlıyor: sayfa (HTTP), lisans (Hub üstverisi, kart ve depo dosyası ayrı ayrı), indirme/yükleme ve kurulum/bakım. Tarih 20.12.2026.
  - Bir uyarı kutusu katalogun hızlı eskidiğini söylüyor.
- **Yeni `#sec-turkce-kaynaklar-gorev` "Göreve göre başlangıç".**
  - 7 katlanmış kutu. Her başlık "görev → ilk eylem" biçiminde.
  - İçinde kaynak, ilk denetim, ilgili bölüm ve kullanım sınırı var.
  - Kutular: varlık tanıma/WikiANN (kodlu), ürün yorumları (kodlu), XL-Sum, biçimbilim ("yazar"), çeviri puanlama (sacrebleu imzası), BERTurk (cased, İ/ı), Türkçe LLM karşılaştırma.
- **Derlemler.**
  - Tablo yenilendi: lisans *nereden okunduğuyla* birlikte, `datasets` 5.0.1 yükleme durumu ve kitaptaki bölüm.
  - Çelişkiler kesinleştirilmeden yazıldı. Ürün yorumları: Hub "unknown", kart ve depo CC BY-SA 4.0. WikiANN: belirsiz.
  - Yeni alt bölüm "Yükleme betiği olan veri kümeleri". XL-Sum Türkçe arşivinin (31,5 MB) ve SQuAD-TR'nin iki dosyasının doğrudan adresleri verildi.
  - Yeni alt bölüm "Bir veri kümesine bağlanmadan önce üç denetim".
- **Araçlar.**
  - Sürüm ve bakım sütunu 20.12.2026 verisiyle yenilendi. Zemberek 0.22.0 etkin.
  - `zemberek-python` ana projeden ayrı izleniyor: Zemberek 0.17.1'in aktarımı, PyPI 0.2.3.
  - `zeyrek` 1.1.0, Rust çekirdekli.
  - `turkish-morphology` arşivlenmiş. `trnlp` GPL-3.0 uyarısıyla.
  - `zeyrek` ile "yazar" örneği eklendi: dört çözümleme ve iki cümlede lemmatizasyon. İkinci cümlede bağlamda seçim hatası gösteriliyor.
- **Modeller.** Tabloda Hub lisansı, son değişiklik tarihi ve revizyon (commit) ve kitapta sınandığı bölüm var. TURNA'nın kart metnindeki ticari olmayan kullanım sınırı vurgulandı. Ailelerde (`ytu-ce-cosmos`, `Trendyol`) lisans dağılımı sayıldı.
- **Benchmark'lar.**
  - Katalog tablosu: Mukayese, TDD ve `turkish-bert`. **TDD ölü olarak işaretlendi:** `tdd.ai` bir alan adı satış sayfasına yönleniyor; bağlantı kaldırıldı, GitHub `tdd-ai` hesabı verildi.
  - Yeni 2024 sonrası LLM benchmark tablosu: TurkishMMLU, TR-MMLU, Cetvel ve TurkBench. Erişim ve lisans durumu her biri için yazıldı.
  - "Üretken görev taşıyan süitle başlayın" önerisi Cetvel'in bulgusuna dayanıyor.
  - Yeni alt bölüm "Puanlayıcıyı elle sınamak": `rouge-score` için özdeşlik, token ve minimal çift denetimi.
- **Katkı.** Şablon şu alanlarla yeniden yazıldı: kalıcı adres, sorumlu kurum, lisans ve kaynağı, son kontrol (dört işlem ayrı), kullanım sınırı, ilk test. Örnek satırlar WikiANN'in gerçek kaydı.
- **Yeni `#sec-turkce-kaynaklar-kayit` "Doğrulama kaydı".** 21 satır; her kaynak için sayfa (HTTP), lisans kaynağı, indirme/yükleme/kurulum ve bakım işareti.
- **Bağlantılar.** mBERT adresi `google-bert/` ad alanına taşındı. Snowball bağlantısı Türkçe gövdeleyici sayfasına yöneltildi.
- **Diğer.**
  - İngilizce sürüm satırı sonda.
  - `check-markdown` uyarısı için iki liste devam satırı yeniden kuruldu: "doğrudan dosya yolu için @sec-…" ve "bildirme şablonu için @sec-…".
  - `@sec` sonekleri denetlendi.

## Uygulanmayan/değiştirilerek uygulanan öneriler

- **"Filtrelenebilir tablo, telefonda yalnız görev ve ilk eylem görünsün"** → OJS süzgeci yerine **7 katlanmış kutu**. Kutu başlığı görev ve ilk eylemi gösteriyor; ayrıntılar kutu açılınca görünüyor. Gerekçeler:
  - Telefonda istenen davranışı JavaScript'siz veriyor.
  - Baskıda ve ekran okuyucuda da çalışıyor.
  - Katalog tablolarını ikinci kez kodlamaya gerek bırakmıyor.
  - Görev bölümü numarasız, çünkü katalogun önünde bir giriş kapısı.
- **"Her satıra ayrı son kontrol bilgisi"** → katalog tablolarına dört sütun eklemek yerine ayrı bir **Doğrulama kaydı** tablosu kuruldu. Katalog tablolarının başlık notları tarihi taşıyor. Gerekçe: tablolar telefon genişliğinde okunur kalsın; dört işlem tek yerde karşılaştırılabilsin.
- **"Zemberek'te 'yazar' için iki bağlam"** → örnek, Zemberek'in Python aktarımı `zeyrek` 1.1.0 ile çalıştırıldı. Java aracı kurulmadı; kalıcı sistem paketi kurmak yasaktı. Metin bunu söylüyor.
- **"WikiANN %13,06'yı bölme ve eşleştirme tanımıyla Bölüm 13'e bağla"** → uygulandı. Tanım "test bölümü, eğitim bölümü, birebir aynı token listesi; yakın tekrarlar hariç" ve bağlantı @sec-dizi-etiketleme-denetim.

## Görseller

- SVG ya da OJS eklenmedi. Görev kutuları revizyon dosyasının istediği "görev → veri → ilk denetim → bölüm" akışını metin olarak veriyor.

## Kod

Ortam: geçici sanal ortam; Python 3.14.5, `datasets` 5.0.1, `rouge-score` 0.1.2, `zeyrek` 1.1.0; macOS arm64; 20.12.2026. Betikler `scratchpad/ekf/scripts/f1…f4`.

- **WikiANN tekrar denetimi** → `1306 / 10000 = 13.06%`.
- **Ürün yorumları** → `235165 Counter({1: 220284, 0: 14881})`, `farklı metin: 233508`.
- **`zeyrek` "yazar"**
  - Dört çözümleme: Adj; Verb+Aor+A3sg; AorPart→Adj; Noun.
  - Lemmatizasyon: `['yazar','yarın','yeni','bir','kitap','yazmak','.']` ve `['bu','yazar','çok','güzel','yazar','.']`. İkincisi bir bağlamda seçim hatası ve metinde öyle anlatılıyor.
- **`rouge-score` elle sınama**
  - Özdeşlik `1.0`.
  - Token listesi `['m','teri','kargo','irketiyle','g','r','t']`.
  - aşı/açı, kaş/kaç ve "kargo şubede"/"kargo çubede" çiftlerinin üçü de `1.0` aldı, yani kusur görünüyor.
  - Bulgu: bir tarafı ASCII olan çift (açık/acik) kusuru gizliyor. Bu yüzden iki tarafı da Türkçe harfli çiftler seçildi. Bölüm 14'ün bulgusuyla tutarlı.
- **`datasets` 5.0.1 ile yükleme**
  - XL-Sum ve SQuAD-TR `RuntimeError: Dataset scripts are no longer supported` verdi.
  - Doğrudan dosya adreslerine yalnız HEAD gönderildi, hepsi 200. İçerik açılmadı.

## Kaynaklar

- **HTTP.** Ekteki 27 benzersiz bağlantının hepsi 20.12.2026'da yeniden açıldı ve 200 döndü; iki SQuAD-TR dosyası ve XL-Sum arşivi HEAD ile.
  - `tdd.ai` de 200 döndürüyor ama satış sayfasına yönleniyor. Bu yüzden ölü sayıldı ve bağlantı kaldırıldı.
  - Daha önce yerel DNS hatası veren snowballstem.org da artık doğrudan 200.
- **Lisans, bakım ve tarih.** Her kaynak için ayrı ayrı okundu: Hub API üstverisi, kart metni, GitHub API (lisans, son commit, arşiv durumu) ve PyPI JSON. Ayrıntılar ekteki Doğrulama kaydı tablosunda.
- **`tr/references.bib`'e eklenen anahtarlar.** ACL Anthology ya da arXiv sayfasından doğrulandı:
  - `yuksel2024turkishmmlu`: Findings of EMNLP 2024, doi 10.18653/v1/2024.findings-emnlp.413.
  - `bayram2024setting`: arXiv 2501.00593.
  - `er2026cetvel`: EACL 2026 long 46, s. 1052–1085.
  - `toraman2026turkbench`: SIGTURK 2026, s. 126–154, 21 yazar.
  - `uludogan2024turna`: Findings of ACL 2024, s. 10103–10117.
  - Yinelenen anahtar yok.
- **Korunan atıflar:** `pan2017cross`, `rahimi2019massively`, `hasan2021xlsum`, `barmanbay2020turkishreviews`, `akin2019zemberek`, `post2018call`, `schweter2020berturk`, `safaya2022mukayese`, `turk2022resources`.
- **Uydurma kaynak eklenmedi.** Doğrulanamayan veri yeri ve lisans "doğrulayamadık" diye yazıldı.

## Mülakat ve alıştırmalar

- Yok; ekler için zorunlu değil. Her görev kutusundaki "İlk denetim" okurun kendi yapacağı ilk sınama.

## Doğrulama

- `make check`: çıkış 0. Bu dosyaya ait satır yok.
- `qa_chapter.py Ek-F`: status_box False, method_note True, en_link True, todo 0, dash_per_1k 0,2.
- Sandbox render (Quarto 1.11.9): çıkış 0.
  - Yalnız tek dosya render'ında beklenen dosyalar arası crossref uyarıları çıktı.
  - Atıf uyarısı yok; yeni beş anahtar çözülüyor.
  - Sandbox silindi.
- SVG: yok.

## Bekleyen işler / doğrulanamayanlar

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

## Bağımlılıklar ve diğer bölümler için notlar

- **Bölüm 16, satır 1524.** `https://tdd.ai/` bağlantısı ölü; bir alan adı satış sayfasına yönleniyor. `https://github.com/tdd-ai` ile değiştirilmeli ya da "alan adı ölü" diye işaretlenmeli.
- **Bölüm 16, 1377 ve Bölüm 13, 2200.** `zeyrek` 0.1.3 yazıyor; güncel sürüm 1.1.0 (18.12.2026), Rust çekirdekli ve Python ≥3.11 istiyor.
  - Bölümlerin ölçümü 0.1.3 ile yapıldıysa sürüm doğru kalabilir.
  - Ancak "saf Python" nitelemesi artık yalnız eski sürüm için geçerli.
- **Bölüm 2.** `zemberek-python` 0.2.3 kullanıyor. Bu, Zemberek 0.17.1'in aktarımı; Zemberek 0.22.0'a ulaştı. Bölüm 2'nin yöntem notunda bu fark belirtilebilir.
- **Bölüm 13.** `@sec-dizi-etiketleme-denetim` ve `-encoder` çapaları bu ekten çağrılıyor; korunmalı.
- **Ek A** `@sec-turkce-kaynaklar-derlemler`'e, `datasets` betik hatasının çözümü için bağlanıyor.

## İngilizce baskıya aktarılacaklar (ENGLISH_SYNC)

| Bölüm ve çapa | Yeni öğrenme hedefi | TR örneği | EN için korunacak ilişki | Yeniden ölçülecek sayı | Görsel ve test |
|:--|:--|:--|:--|:--|:--|
| F `#sec-turkce-kaynaklar-gorev` | Görevden kaynağa ve ilk denetime | 7 katlanmış kutu | Başlık = görev → ilk eylem | WikiANN 13,06% (dilden bağımsız; aynı) | kod |
| F `#sec-turkce-kaynaklar-derlemler` | `datasets` ≥4 betikli kümeleri yüklemiyor; doğrudan dosya | XL-Sum ve SQuAD-TR adresleri | Hata mesajı ve çözüm | dosya boyutları | HEAD denetimi |
| F `#sec-turkce-kaynaklar-olcutler` | Puanlayıcıyı elle sınamak; ASCII'li minimal çift kusuru gizler | aşı/açı → 1,0 | İki tarafı da hedef dilin harfini taşıyan çift seçmek | EN için anlamsız; Türkçeye özgü | kod |
| F `#sec-turkce-kaynaklar-olcutler` | TDD ölü; 2024 sonrası LLM benchmark'ları | TurkishMMLU, TR-MMLU, Cetvel, TurkBench | Üretken görevli süitle başlamak | yok | tablo |
| F `#sec-turkce-kaynaklar-kayit` | Sayfa, lisans, indirme ve bakım ayrı gözlemler | 21 satırlık kayıt | Dört işlemin ayrılığı | EN'de aynı kaynaklar için yeniden denetlenmeli | tablo |

## Sözlük ihtiyaçları (glossary.csv'ye önerilen terimler)

- Yok. "Gövdeleyici" (stemmer), "biçimbilimsel çözümleme" ve "bağlamda seçim" (disambiguation) metinde ilk geçişte açıklanıyor.
- Ek C'nin raporu sözlükte "morfolojik çözümleme" satırının olmadığını not etmiş. Bu ek başlıkta "biçimbilimsel" kullanıyor, çünkü özgün başlık öyleydi. Sözlük kararı verilince iki biçimden biri seçilmeli.
