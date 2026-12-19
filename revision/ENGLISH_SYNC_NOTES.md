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
<!-- AUTO:END bolumler -->
