# Revizyonda yapılan yerel deneylerin kayıtları

Bu klasör, Türkçe baskının revizyonu sırasında (20 Aralık 2026) **yeniden koşulan
ya da yeni yapılan** üç yerel deneyin betiklerini ve ham çıktılarını saklar.
Bölüm editörleri bunları önce geçici bir çalışma dizinine yazmıştı. Koordinatör,
kitaptaki sayıların kaynağı kaybolmasın diye kayıtları buraya kopyaladı. Kitabın
render'ı bu klasörü kullanmaz.

Ortak koşullar: yerel `ollama` 0.40.21 sunucusu; ücretli API, ücretli GPU ya da
model indirme yok (modeller makinede önceden vardı). Bütün veriler kurgusal ya da
sentetiktir (TR-42 siparişi, örnek mesajlar).

| Klasör | Bölüm ve deney | Model | Ne var | Yeniden üretim |
|---|---|---|---|---|
| `33/` | Bölüm 33, Deney kaydı B: aynı `iade_talebi_ac` çağrısı yeniden üretilince argümanlar değişiyor mu (72 çağrı) | `llama3.2:3b` | `olcum_iade.py` (koşu), `ham_iade.json` (ham çağrılar), `ozet_iade.py` / `ozet_kitap.py` (özet) | Tek koşu; alan sırası farkının kaynağı belirsiz (bkz. `progress/33.md`). Deney kaydı A'nın ham kayıtları hiç yok |
| `35/` | Bölüm 35, ön kayıtlı eşleştirilmiş yeniden koşu (2.000 çağrı) | `qwen2.5:7b` | `onkayit.md`, `onkayit_v2.md` ve SHA-256 özetleri, `suite.py` / `suite.jsonl`, `run.py`, `results.jsonl`, `analyze.py`, `ek_analiz.py` ve çıktıları, `v1_durduruldu/` (467 çağrıda durdurulan ilk koşu) | Koordinatör `analyze.py` ve `ek_analiz.py`'yi `results.jsonl` üzerinde yeniden çalıştırdı; çıktılar saklanan `analiz_cikti.txt` ve `ek_analiz_cikti.txt` ile birebir aynı. `onkayit_v2.md`'nin SHA-256'sı kayıtlı özetle (`e3d950b2…`) eşleşiyor |
| `36/` | Bölüm 36, Deney kaydı 2: TR-42 kargo notuna gömülü talimat, 4 koşul × 25 koşu | `qwen2.5:7b` | `tr42_deney.py`, `tr42_sonuc.jsonl`, `tr42_log.txt`, `tr42_zaman.txt`, `etiketler.json` (elle etiketler), `analiz.py`, `asimetri.py`, `izin.py`, `pilot.jsonl` | “Kayıtsız iade sözü” sayısı tek editörün elle etiketlemesine dayanır |

Kitaptaki diğer ölçümlerin (özgün İngilizce baskıdan gelen sayılar ve bölüm
editörlerinin kod bloklarında yeniden çalıştırdığı örnekler) kaynağı bölüm
metnindeki koddur ya da `revision/progress/NN.md` raporlarında anlatılır.
