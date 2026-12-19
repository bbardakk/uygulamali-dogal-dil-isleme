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
