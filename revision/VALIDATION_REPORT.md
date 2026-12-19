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

## Bölüm doğrulamaları

(Bölüm raporlarından toplanır.)

## Global doğrulama

(Faz 10–11'de doldurulur.)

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
<!-- AUTO:END bolumler -->
