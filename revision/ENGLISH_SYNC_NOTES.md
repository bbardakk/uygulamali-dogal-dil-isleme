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
<!-- AUTO:END bolumler -->
