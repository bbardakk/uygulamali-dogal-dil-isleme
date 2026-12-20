# Revizyon İlerleme Kaydı

Durum değerleri: NOT_STARTED · IN_PROGRESS · REVISED · VALIDATED · BLOCKED · COMPLETED

Ayrıntılı bölüm raporları: `revision/progress/NN.md`. Bu tablo koordinatör tarafından güncellenir.

## Genel aşamalar

| Aşama | Kapsam | Durum | Not |
|---|---|---|---|
| 0 · Proje denetimi | Depo, araçlar, başlangıç build | COMPLETED | Klon `tr-revizyon` dalı; Quarto 1.11.9; baseline `make check` ve `quarto render tr` geçti |
| 1 · Editoryal temel | Ana sayfa, önsöz, künye, kararlar | REVISED | EDITORIAL_DECISIONS.md, CHAPTER_WORKFLOW.md; giriş sayfaları `6bc476f` |
| 2 · Temeller | 01–05 | REVISED | Beşi de kaydedildi; ortak vaka TR-42 |
| 3 · Dil modelleri | 06–10 | REVISED | Beşi de kaydedildi |
| 4 · Temel NLP | 11–16 | REVISED | Altısı da kaydedildi |
| 5 · LLM uygulamaları | 17–22 | REVISED | Altısı da kaydedildi; 19–22 kütüphane derlemi K1–K10 |
| 6 · Ajanlar | 23–30 | REVISED | Sekizi de kaydedildi; oda ayırma vakası, RZ numaraları CROSS notlarında |
| 7 · Üretim | 31–38 | REVISED | Sekizi de kaydedildi; 35'in ön kayıtlı yeniden koşusu ve 36'nın deney kaydı `revision/deneyler/` altında |
| 8 · Bitirme | 39 | REVISED | Kaydedildi (48b78ac); KB-1/KB-2 kabul vakaları, maliyet sayıları 38 ile aynı |
| 9 · Ekler | A–F | VALIDATED | Altısı da kaydedildi |
| 10 · Global tutarlılık | Tüm kitap | COMPLETED | Bib denetimi; 22 rubrik bağlantısı, 18 onay göndermesi, 28 K5 uyumu, 33 anahtarları, Ek D araç adları, 35 kabul kontrolü, 36/37 `para_iadesi_oner`, 34 KB-2 sıralı okuma; ⚡ işaretleri (39/39); birleşik sözlük önerileri ENGLISH_SYNC_NOTES sonunda; ana sayfa Güncellemeler notu |
| 11 · Final doğrulama | Build, bağlantı, tarayıcı | VALIDATED | 620f528'de `make check` (çıkış 0) ve temiz kopyada `quarto render tr` (49 HTML, uyarı yok); 49 sayfa 375 px + koyu temada tarandı. Son taramada ana sayfanın içeriğinin gizli kaldığı bulundu ve düzeltildi (yayındaki sitede de var). Ayrıntı VALIDATION_REPORT “Son tam render ve tarama” |

## Bölümler

| No | Bölüm | Dosya | Satır (önce) | Durum | Değişiklik özeti | Görsel | Kod | Kaynak | Test | Bekleyen | Bağımlılık |
|---|---|---|---:|---|---|---|---|---|---|---|---|
| 01 | NLP: Neden ve Neden Şimdi | `01-neden-nlp.qmd` | 1088 | REVISED | [rapor](progress/01.md) | 1729 satır · mülakat 11 · kaynak 9 · SVG 2 | rapora bkz. | rapora bkz. | qa: status_box=False, todo=0, svg_err=0 | rapora bkz. | rapora bkz. |
| 02 | Veri Olarak Metin: Token'lar, Normalleştirme, Zipf | `02-metin-veri.qmd` | 2655 | REVISED | [rapor](progress/02.md) | 3240 satır · mülakat 12 · kaynak 18 · SVG 2 | rapora bkz. | rapora bkz. | qa: status_box=False, todo=0, svg_err=0 | rapora bkz. | rapora bkz. |
| 03 | Embedding'ler (Kelime Temsilleri): Koordinat Olarak Kelimeler | `03-gommeler.qmd` | 4106 | REVISED | [rapor](progress/03.md) | 4711 satır · mülakat 12 · kaynak 9 · SVG 5 | rapora bkz. | rapora bkz. | qa: status_box=False, todo=1, svg_err=0 | rapora bkz. | rapora bkz. |
| 04 | Metin Temsillerini Karşılaştırmak: Sayımlar ve Embedding'ler | `04-karsilastirma.qmd` | 2272 | REVISED | [rapor](progress/04.md) | 2925 satır · mülakat 10 · kaynak 10 · SVG 3 | rapora bkz. | rapora bkz. | qa: status_box=False, todo=0, svg_err=0 | rapora bkz. | rapora bkz. |
| 05 | Veri, Etiketleme ve Referans Etiketler | `05-veri-etiketleme.qmd` | 1746 | REVISED | [rapor](progress/05.md) | 3197 satır · mülakat 10 · kaynak 10 · SVG 4 | rapora bkz. | rapora bkz. | qa: status_box=False, todo=0, svg_err=0 | rapora bkz. | rapora bkz. |
| 06 | Dil Modelleri: Saymaktan Sinir Ağlarına | `06-dil-modelleri.qmd` | 2293 | VALIDATED | [rapor](progress/06.md) | 3240 satır · mülakat 10 · kaynak 11 · SVG 4 | rapora bkz. | rapora bkz. | qa: status_box=False, todo=0, svg_err=0 | rapora bkz. | rapora bkz. |
| 07 | Transformer'lar ve Attention | `07-transformerlar.qmd` | 3581 | VALIDATED | [rapor](progress/07.md) | 4381 satır · mülakat 10 · kaynak 12 · SVG 7 | rapora bkz. | rapora bkz. | qa: status_box=False, todo=0, svg_err=0 | rapora bkz. | rapora bkz. |
| 08 | Ön Eğitim ve Model Manzarası | `08-on-egitim.qmd` | 4117 | VALIDATED | [rapor](progress/08.md) | 4959 satır · mülakat 11 · kaynak 15 · SVG 8 | rapora bkz. | rapora bkz. | qa: status_box=False, todo=0, svg_err=0 | rapora bkz. | rapora bkz. |
| 09 | Eğitim Sonrası: Uyarlama ve Hizalama | `09-egitim-sonrasi.qmd` | 2499 | REVISED | [rapor](progress/09.md) | 3374 satır · mülakat 11 · kaynak 11 · SVG 6 | rapora bkz. | rapora bkz. | qa: status_box=False, todo=0, svg_err=0 | rapora bkz. | rapora bkz. |
| 10 | Akıl Yürüten Modeller ve Test Anında Hesaplama | `10-akil-yuruten-modeller.qmd` | 2898 | REVISED | [rapor](progress/10.md) | 3436 satır · mülakat 10 · kaynak 10 · SVG 7 | rapora bkz. | rapora bkz. | qa: status_box=False, todo=0, svg_err=0 | rapora bkz. | rapora bkz. |
| 11 | Benzerlik, Kümeleme ve Konu Keşfi | `11-kumeleme-konu.qmd` | 2762 | REVISED | [rapor](progress/11.md) | 3685 satır · mülakat 10 · kaynak 10 · SVG 5 | rapora bkz. | rapora bkz. | qa: status_box=False, todo=0, svg_err=0 | rapora bkz. | rapora bkz. |
| 12 | Metin Sınıflandırma | `12-siniflandirma.qmd` | 3749 | VALIDATED | [rapor](progress/12.md) | 4450 satır · mülakat 10 · kaynak 10 · SVG 3 | rapora bkz. | rapora bkz. | qa: status_box=False, todo=0, svg_err=0 | rapora bkz. | rapora bkz. |
| 13 | Dizi Etiketleme ve Bilgi Çıkarma | `13-dizi-etiketleme.qmd` | 2467 | VALIDATED | [rapor](progress/13.md) | 3765 satır · mülakat 11 · kaynak 11 · SVG 5 | rapora bkz. | rapora bkz. | qa: status_box=False, todo=0, svg_err=0 | rapora bkz. | rapora bkz. |
| 14 | Özetleme | `14-ozetleme.qmd` | 1962 | VALIDATED | [rapor](progress/14.md) | 2904 satır · mülakat 10 · kaynak 15 · SVG 2 | rapora bkz. | rapora bkz. | qa: status_box=False, todo=0, svg_err=0 | rapora bkz. | rapora bkz. |
| 15 | Makine Çevirisi | `15-makine-cevirisi.qmd` | 1564 | VALIDATED | [rapor](progress/15.md) | 2523 satır · mülakat 11 · kaynak 13 · SVG 2 | rapora bkz. | rapora bkz. | qa: status_box=False, todo=0, svg_err=0 | rapora bkz. | rapora bkz. |
| 16 | Türkçe ve Morfolojik Olarak Zengin Diller | `16-turkce-nlp.qmd` | 1614 | REVISED | [rapor](progress/16.md) | 2421 satır · mülakat 11 · kaynak 13 · SVG 2 | rapora bkz. | rapora bkz. | qa: status_box=False, todo=0, svg_err=0 | rapora bkz. | rapora bkz. |
| 17 | Prompting ve Bağlam İçi Öğrenme | `17-promptlama.qmd` | 1411 | REVISED | [rapor](progress/17.md) | 2480 satır · mülakat 11 · kaynak 10 · SVG 3 | rapora bkz. | rapora bkz. | qa: status_box=False, todo=0, svg_err=0 | rapora bkz. | rapora bkz. |
| 18 | Kod Çözme ve Yapılandırılmış Çıktı | `18-cozumleme.qmd` | 1445 | REVISED | [rapor](progress/18.md) | 2371 satır · mülakat 10 · kaynak 14 · SVG 2 | rapora bkz. | rapora bkz. | qa: status_box=False, todo=0, svg_err=0 | rapora bkz. | rapora bkz. |
| 19 | Erişim: Üretimden Önce Arama | `19-erisim.qmd` | 1478 | REVISED | [rapor](progress/19.md) | 2596 satır · mülakat 11 · kaynak 9 · SVG 3 | rapora bkz. | rapora bkz. | qa: status_box=False, todo=0, svg_err=0 | rapora bkz. | rapora bkz. |
| 20 | Erişimle Zenginleştirilmiş Üretim (RAG) | `20-erisimle-uretim.qmd` | 1467 | REVISED | [rapor](progress/20.md) | 2537 satır · mülakat 11 · kaynak 10 · SVG 2 | rapora bkz. | rapora bkz. | qa: status_box=False, todo=0, svg_err=0 | rapora bkz. | rapora bkz. |
| 21 | Çok Modlu Modeller | `21-cok-modlu.qmd` | 1205 | REVISED | [rapor](progress/21.md) | 2418 satır · mülakat 11 · kaynak 10 · SVG 3 | rapora bkz. | rapora bkz. | qa: status_box=False, todo=0, svg_err=0 | rapora bkz. | rapora bkz. |
| 22 | LLM Sistemlerini Değerlendirmek | `22-llm-degerlendirme.qmd` | 1431 | REVISED | [rapor](progress/22.md) | 2580 satır · mülakat 11 · kaynak 10 · SVG 2 | rapora bkz. | rapora bkz. | qa: status_box=False, todo=0, svg_err=0 | rapora bkz. | rapora bkz. |
| 23 | Ajan Anatomisi: Döngü, Durum ve Denetim | `23-ajan-anatomisi.qmd` | 1241 | REVISED | [rapor](progress/23.md) | 2315 satır · mülakat 11 · kaynak 10 · SVG 2 | rapora bkz. | rapora bkz. | qa: status_box=False, todo=0, svg_err=0 | rapora bkz. | rapora bkz. |
| 24 | API Tasarımı Olarak Araç Tasarımı | `24-arac-tasarimi.qmd` | 1156 | REVISED | [rapor](progress/24.md) | 2038 satır · mülakat 11 · kaynak 10 · SVG 2 | rapora bkz. | rapora bkz. | qa: status_box=False, todo=0, svg_err=0 | rapora bkz. | rapora bkz. |
| 25 | Bağlam Mühendisliği | `25-baglam-muhendisligi.qmd` | 1106 | VALIDATED | [rapor](progress/25.md) | 2064 satır · mülakat 10 · kaynak 10 · SVG 3 | rapora bkz. | rapora bkz. | qa: status_box=False, todo=0, svg_err=0 | rapora bkz. | rapora bkz. |
| 26 | Bellek Mimarileri | `26-bellek.qmd` | 1039 | REVISED | [rapor](progress/26.md) | 2145 satır · mülakat 10 · kaynak 10 · SVG 1 | rapora bkz. | rapora bkz. | qa: status_box=False, todo=0, svg_err=0 | rapora bkz. | rapora bkz. |
| 27 | MCP ve Ajan Birlikte Çalışabilirliği | `27-mcp-birlikte-calisabilirlik.qmd` | 1128 | REVISED | [rapor](progress/27.md) | 2099 satır · mülakat 10 · kaynak 15 · SVG 1 | rapora bkz. | rapora bkz. | qa: status_box=False, todo=0, svg_err=0 | rapora bkz. | rapora bkz. |
| 28 | Çok Ajanlı Örüntüler | `28-cok-ajanli.qmd` | 983 | VALIDATED | [rapor](progress/28.md) | 2094 satır · mülakat 11 · kaynak 10 · SVG 2 | rapora bkz. | rapora bkz. | qa: status_box=False, todo=0, svg_err=0 | rapora bkz. | rapora bkz. |
| 29 | Ajan Tabanlı RAG | `29-ajan-rag.qmd` | 883 | REVISED | [rapor](progress/29.md) | 1963 satır · mülakat 11 · kaynak 10 · SVG 2 | rapora bkz. | rapora bkz. | qa: status_box=False, todo=0, svg_err=0 | rapora bkz. | rapora bkz. |
| 30 | Ajanları Değerlendirmek | `30-ajan-degerlendirme.qmd` | 944 | REVISED | [rapor](progress/30.md) | 2008 satır · mülakat 11 · kaynak 10 · SVG 2 | rapora bkz. | rapora bkz. | qa: status_box=False, todo=0, svg_err=0 | rapora bkz. | rapora bkz. |
| 31 | Servis ve Çıkarım Altyapısı | `31-servis.qmd` | 1318 | VALIDATED | [rapor](progress/31.md) | 2052 satır · mülakat 10 · kaynak 10 · SVG 1 | rapora bkz. | rapora bkz. | qa: status_box=False, todo=0, svg_err=0 | rapora bkz. | rapora bkz. |
| 32 | Geçit Katmanı: Yönlendirme, Maliyet ve Yönetişim | `32-gecit.qmd` | 1215 | VALIDATED | [rapor](progress/32.md) | 2356 satır · mülakat 11 · kaynak 10 · SVG 2 | rapora bkz. | rapora bkz. | qa: status_box=False, todo=0, svg_err=0 | rapora bkz. | rapora bkz. |
| 33 | Dağıtım Topolojileri ve Güvenilirlik | `33-dagitim-guvenilirlik.qmd` | 1074 | REVISED | [rapor](progress/33.md) | 2193 satır · mülakat 12 · kaynak 18 · SVG 1 | rapora bkz. | rapora bkz. | qa: status_box=False, todo=0, svg_err=0 | rapora bkz. | rapora bkz. |
| 34 | Ajanlar için Gözlemlenebilirlik | `34-gozlemlenebilirlik.qmd` | 1066 | REVISED | [rapor](progress/34.md) | 2086 satır · mülakat 11 · kaynak 16 · SVG 1 | rapora bkz. | rapora bkz. | qa: status_box=False, todo=0, svg_err=0 | rapora bkz. | rapora bkz. |
| 35 | Üretimde Değerlendirme | `35-uretim-degerlendirme.qmd` | 1246 | REVISED | [rapor](progress/35.md) | 2390 satır · mülakat 11 · kaynak 12 · SVG 1 | rapora bkz. | rapora bkz. | qa: status_box=False, todo=0, svg_err=0 | rapora bkz. | rapora bkz. |
| 36 | Araç Kullanan Ajanlar için Güvenlik | `36-ajan-guvenligi.qmd` | 1090 | VALIDATED | [rapor](progress/36.md) | 2120 satır · mülakat 11 · kaynak 13 · SVG 2 | rapora bkz. | rapora bkz. | qa: status_box=False, todo=0, svg_err=0 | rapora bkz. | rapora bkz. |
| 37 | Korkuluklar ve İnsan Gözetimi | `37-korkuluklar-gozetim.qmd` | 1147 | REVISED | [rapor](progress/37.md) | 2077 satır · mülakat 11 · kaynak 13 · SVG 2 | rapora bkz. | rapora bkz. | qa: status_box=False, todo=0, svg_err=0 | rapora bkz. | rapora bkz. |
| 38 | Yönetişim, Uyum ve FinOps | `38-yonetisim-finops.qmd` | 1007 | REVISED | [rapor](progress/38.md) | 1970 satır · mülakat 10 · kaynak 18 · SVG 1 | rapora bkz. | rapora bkz. | qa: status_box=False, todo=0, svg_err=0 | rapora bkz. | rapora bkz. |
| 39 | Vaka Çalışması: Kurumsal Bir Ajan Platformu Kurmak | `39-vaka-calismasi.qmd` | 781 | REVISED | [rapor](progress/39.md) | 1849 satır · mülakat 10 · kaynak 9 · SVG 1 | rapora bkz. | rapora bkz. | qa: status_box=False, todo=0, svg_err=0 | rapora bkz. | rapora bkz. |
| Ek A | Ortam Kurulumu | `a-kurulum.qmd` | 218 | VALIDATED | [rapor](progress/Ek-A.md) | 511 satır · mülakat 0 · kaynak 0 · SVG 0 | rapora bkz. | rapora bkz. | qa: status_box=False, todo=0, svg_err=0 | rapora bkz. | rapora bkz. |
| Ek B | Matematik Hatırlatıcısı | `b-matematik.qmd` | 237 | VALIDATED | [rapor](progress/Ek-B.md) | 1029 satır · mülakat 0 · kaynak 7 · SVG 2 | rapora bkz. | rapora bkz. | qa: status_box=False, todo=0, svg_err=0 | rapora bkz. | rapora bkz. |
| Ek C | Sözlük · Glossary (TR ↔ EN) | `c-sozluk.qmd` | 391 | VALIDATED | [rapor](progress/Ek-C.md) | 696 satır · mülakat 0 · kaynak 0 · SVG 0 | rapora bkz. | rapora bkz. | qa: status_box=False, todo=1, svg_err=0 | rapora bkz. | rapora bkz. |
| Ek D | Bitirme Projesi Görev Tanımı ve Değerlendirme Ölçütleri | `d-bitirme-projesi.qmd` | 262 | VALIDATED | [rapor](progress/Ek-D.md) | 600 satır · mülakat 0 · kaynak 0 · SVG 1 | rapora bkz. | rapora bkz. | qa: status_box=False, todo=0, svg_err=0 | rapora bkz. | rapora bkz. |
| Ek E | Ders Planı ve Hafta Haritası | `e-ders-plani.qmd` | 185 | VALIDATED | [rapor](progress/Ek-E.md) | 337 satır · mülakat 0 · kaynak 0 · SVG 1 | rapora bkz. | rapora bkz. | qa: status_box=False, todo=0, svg_err=0 | rapora bkz. | rapora bkz. |
| Ek F | Türkçe NLP Veri Kümeleri ve Araçları | `f-turkce-kaynaklar.qmd` | 176 | VALIDATED | [rapor](progress/Ek-F.md) | 510 satır · mülakat 0 · kaynak 0 · SVG 0 | rapora bkz. | rapora bkz. | qa: status_box=False, todo=0, svg_err=0 | rapora bkz. | rapora bkz. |

## Giriş sayfaları

| Sayfa | Dosya | Durum | Değişiklik özeti |
|---|---|---|---|
| Ana sayfa | `tr/index.qmd` | REVISED | Yeni hedef kitle ve lede; önerilen tanıtım; ortak vaka; üç katmanlı ön koşul; 'Önce sezgi, sonra formül'; defter deposu bağlantısı; 'aracına da'; mülakat/alıştırma vaadi. Faz 10'da ⚡ işaretleri bölümlerdeki OJS hücrelerinden yeniden hesaplandı (39/39) ve Güncellemeler kısmına 2026-12 Türkçe revizyon satırı eklendi |
| Önsöz | `tr/preface.qmd` | REVISED | Kitle ve ders kökeni ayrıldı; ön koşul üç katman; iki söz yeniden yazıldı; kısa okuma yolu ve bölüm sonu yapısı; ortak vaka; sayı türleri (ölçüm/alıntı/temsilî) |
| Künye | `tr/cite.qmd` | REVISED | Revizyon satırı (yeni etiket/DOI/ISBN yazılmadı); yazar notu; ölçüm iddiası temsilî değerleri kapsayacak biçimde düzeltildi |
| Kitap ayarı | `tr/_quarto.yml` | REVISED | Alt başlık; `tr/references.bib` kaynakçaya eklendi |
