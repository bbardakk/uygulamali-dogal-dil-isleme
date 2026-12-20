# Ek A · Ortam Kurulumu

- **Durum:** VALIDATED (kendi dosyası için). Colab, Windows, Linux, WSL2 ve NVIDIA GPU sınanmadı; metinde bu açıkça yazıyor.
- **Dosya:** tr/appendices/a-kurulum.qmd · 218 → 510 satır (git diff: +443 / −151)
- **Çapalar:** `#sec-kurulum`, `#sec-kurulum-yerel`, `-gpu`, `-ollama`, `-butce`, `-colab`, `-windows` ve `-yardim` korundu. Yeni çapa: `#sec-kurulum-yollar`. Ana sayfanın `a-kurulum.qmd#sec-kurulum-colab` bağlantısı çalışıyor. Diğer sayfalardan gelen `@sec-kurulum` (5) ve `@sec-kurulum-gpu` (1) göndermeleri çözülüyor.

## Yapılan değişiklikler

- **Açılış yeniden yazıldı.** İlk cümle "okumak için hiçbir şey kurmanız gerekmiyor". Ardından dört yol ve hangisinin gigabaytlarca indirme istediği, daha indirme komutu görülmeden söyleniyor. Hemen altında "Bu eke ne zaman dönmeli?" paragrafı var: kod çalıştırma, farklı çıkan sayı, IV. kısımda yerel model, Windows'ta bozulan Türkçe harfler ve hata mesajıyla gelen okur için doğrudan @sec-kurulum-yardim.
- "Ek durumu" kutusu kaldırıldı. Yerine katlanmış **Yöntem ve ortam notu** geldi: neyin hangi makinede sınandığı, `uv` kuru çalıştırma sonucu, ollama sürüm farkı ve **sınanmayanlar** listesi.
- **Yeni `#sec-kurulum-yollar` "Hangi kurulum size yeter?"**
  - Dört yolun tablosu: tarayıcı, standart Python, bölüm paketleri ve yerel model.
  - Her satırda ne kurulacağı, ilk denenecek yer, disk ihtiyacı (ölçülen ya da kaynağı yazılan) ve başarı işareti var.
  - Bilinmeyen boyutlar için tahmin yazılmadı ("bölümlerin indirdiği veri ayrıca", "ölçülmedi").
- **İlk kontrol** (iki satır, beklenen çıktı `2`) ve neyi sınamadığını söyleyen cümle eklendi.
- **Yerel kurulum yeniden kuruldu.**
  - `requirements-chapters.txt` kurulumu bozan `ollama==0.24.0` satırı yüzünden başarısız oluyor. Bunu açıklayan bir uyarı kutusu ve satırı ayıklayan komutlar eklendi.
  - Komutlar dört ayrı kopyalama kutusunda: macOS/Linux için `venv` ve `uv`, Windows için PowerShell ve cmd.
  - Bir içe aktarma testi ve beklenen çıktısı eklendi.
  - Bir kenar notu üç paket listesinin farkını anlatıyor: kökteki `requirements-chapters.txt`, kökteki `requirements.txt` ve defter deposunun `requirements.txt` dosyası.
  - Sürüm tablosu yenilendi. İki bölüm farklı sürüm raporladığında ikisi de gösteriliyor ve dosyanın seçtiği kalın yazılıyor.
  - `datasets` ≥4 betik hatası için @sec-turkce-kaynaklar-derlemler'e yönlendirme eklendi.
  - Quarto 1.11.9 notu kenara alındı.
- **Hızlandırıcılar** seçimden sonraya taşındı.
  - Hangi bölümlerin gerektirdiği yazıldı.
  - NVIDIA komutu "sınanmadı" diye işaretlendi; cu126 dizininde cp314 paketlerinin varlığı kontrol edildi.
  - Seed ve paket sürümü de olası fark nedenleri olarak eklendi.
- **Yerel bir model.**
  - Model, indirme boyutu (ollama.com) ve onu kullanan bölümler bir tabloda toplandı.
  - Sunucunun zaten çalışıp çalışmadığını gösteren `curl /api/version` eklendi.
  - Gerçek bir ilk çağrı ve gerçek yanıtı eklendi.
  - "Model etiketi bir sürüm değildir" paragrafı eklendi: aynı etiketin yerel kimliği ile ollama.com'daki kimliği farklı çıktı.
  - Ücretli hizmet zorunlu değil.
- **Diskte ve bellekte maliyeti.**
  - İndirilen dosya, çalışma belleği ve bağlam belleği ayrıldı.
  - `qwen2.5:7b` üç `num_ctx` değeriyle yeniden ölçüldü: 4,6 / 5,2 / 5,7 GB, dosya hep 4,7 GB.
  - Bileşenlerine ayrılmış bir disk bütçesi tablosu eklendi.
  - Yazarın bellek önerilerinin ölçülmediği belirtildi.
- **Defterler ve Colab** (`#sec-kurulum-colab`). Altı defterin tablosunda dört iddia ayrı sütunlarda: defter bağlantısı, GitHub Actions sonucu, yerel çalıştırma ve Colab. Colab "sınanmadı". Rozet eklenmedi. Defterlerin yerelde açılması için sınanmış bir komut dizisi verildi. Colab'ı deneyecek okur için üç uyarı eklendi.
- **Windows.**
  - Etkinleştirme, UTF-8 kipi (PEP 686; varsayılan 3.15'ten itibaren) ve WSL2 adımları maddelendi.
  - PowerShell ve cmd için ayrı kutular var, her biri bir doğrulama satırıyla.
- **Yardım almak.** Dört sütunlu bir hata tablosu var: beklenen hata, olası neden, ilk kontrol ve paylaşılmaması gereken bilgi. On satır. Altında bir issue için gereken bilgilerin listesi var.
- **Resmî belgeler.** Beş bağlantı, kaynak, tür ve seviye bilgisiyle.
- İngilizce sürüm satırı sonda. Kendi dosyamda 9 `@sec` sonek düzeltmesi yapıldı.

## Uygulanmayan/değiştirilerek uygulanan öneriler

- **"31'deki hesap örneğine dön"** → eski hesap tek bir model için kaba bir toplamdı. Bunun yerine ölçülmüş `num_ctx` tablosu ve bileşenlere ayrılmış bir bütçe tablosu verildi. Gerekçe: üç bellek türünü aynı modelde ölçülmüş sayılarla ayırmak.
- **"Ana sayfadaki 149–152. satırlarla uyum"** → `tr/index.qmd` bu ekin yetkisinde değil. Ana sayfa şu an (179–184. satırlar) "1–5. ve 8. bölümlerin Türkçe Jupyter defterleri" diyor. Ek de aynı listeyi veriyor ve 8. bölüm için "alt kelime kısmı" diye daraltıyor. Çelişki yok. İsteğe bağlı bir düzeltme aşağıda.
- **"Gerçekten sınanan sürüm"** → kitabın ölçümleri ollama 0.24.0 ile yapıldı; bu ek 0.40.21 ile sınandı. İkisi de yazıldı. Eski sürüm yeniden kurulmadı.

## Görseller

- Yok. Bu ekte görsel gerektiren bir kavram yok; tablolar ve komut kutuları yeterli.

## Kod

Ortam: macOS 26.7.3, Apple M5 Max, 64 GB. Sınama tarihi 20.12.2026.

- **İlk kontrol** → Python 3.14.5 ile çalıştırıldı, çıktı `2`.
- **`requirements-chapters.txt` kurulumu.**
  - `uv` 0.11.14 ile kuru çalıştırma yapıldı.
  - Dosya olduğu gibi kurulamıyor: PyPI'da `ollama==0.24.0` yok, en yeni sürüm 0.6.5.
  - Satır ayıklanınca çözüm 3.12, 3.13 ve 3.14'te bulunuyor, 3.11'de bulunmuyor.
  - `torch`, `sentence-transformers` ve `umap-learn` dışındaki paketler gerçekten kuruldu (PyTorch kurulumu bu görevde yasaktı). Kurulu sanal ortam ~0,5 GB.
- **İçe aktarma testi** → `3.14.5 2.5.2 3.0.5 1.9.0 1.18.1`, metindeki çıktıyla aynı.
- **ollama** (0.40.21).
  - `curl /api/version` → `{"version":"0.40.21"}`.
  - `qwen2.5:7b` ile `generate` (temperature 0, seed 42) → "Merhaba! Size nasıl yardımcı olabilirim?", `done_reason` "stop", yükleme 5,3 sn.
  - `num_ctx` 4.096 / 16.384 / 32.768 için `ollama ps` sırasıyla 4,6 / 5,2 / 5,7 GB gösterdi.
  - `qwen3.5:9b` yerel kimliği `d63f830f28d5`, ollama.com'daki kimlik `fdf5fd4cd409`.
- **Defterler.**
  - Defter deposu Python 3.12.13 ve kendi `requirements.txt` dosyasıyla kuruldu (~0,6 GB).
  - 02 ve 08, `ANLP_SKIP_HEAVY=1` ve `nbconvert --execute` ile hatasız bitti: 54 sn ve 11 sn.
  - 01, 03, 04 ve 05 yerelde çalıştırılmadı. Tabloda "denenmedi" yazıyor.
  - GitHub Actions'ın son başarılı koşusu 13.10.2026.
- **NVIDIA komutu.** `torch` 2.13.0 için cu126 dizininde cp314 Linux ve Windows paketlerinin bulunduğu kontrol edildi; kurulmadı.
- **PowerShell ve cmd kutuları** çalıştırılmadı (Windows yok). Metinde "sınanmadı" yazıyor.

## Kaynaklar

- 17 dış bağlantının hepsi 20.12.2026'da yeniden açıldı ve HTTP 200 döndü. Bunlara Python venv, uv, PyTorch, Ollama API ve indirme, WSL, PEP 686, Quarto, cu126 dizini, defter deposu ve altı defter dahil. Localhost adresleri sayılmadı.
- `tr/references.bib`'e bu ek için anahtar eklenmedi.

## Mülakat ve alıştırmalar

- Yok; ekler için zorunlu değil. Bunun yerine her yolun başarı işareti ve yardım tablosundaki "ilk kontrol" sütunu var.

## Doğrulama

- `make check`: çıkış 0. Bu dosyaya ait satır yok. Kalan tek uyarı başka bir bölümde (ch35, elle kontrol edilecek sonek).
- `qa_chapter.py Ek-A`: status_box False, method_note True, en_link True, todo 0, dash_per_1k 1,9.
- Sandbox render (`quarto render appendices/a-kurulum.qmd`, Quarto 1.11.9): çıkış 0. Yalnız tek dosya render'ında beklenen dosyalar arası crossref uyarıları çıktı. `check-links` bunların çözüldüğünü doğruluyor. Sandbox silindi.
- SVG: yok.

## Bekleyen işler / doğrulanamayanlar

- Colab hiçbir defter için sınanmadı.
- Windows, Linux, WSL2 ve NVIDIA komutları sınanmadı; kaynakları belgeler ve paket dizini.
- `torch`, `sentence-transformers` ve `umap-learn` kurulmadı. `torch` için yalnız indirme boyutu (0,11 GB, macOS arm64) var.
- 01, 03, 04 ve 05 defterleri yerelde çalıştırılmadı.
- Bellek önerileri (8 / 16 / 20 / 24 GB) yazarın deneyimi. Yalnız `qwen2.5:7b` yeniden ölçüldü.
- Kitabın kendi ollama sürümü (0.24.0) ile bu ekin sınandığı sürüm (0.40.21) farklı.

## Bağımlılıklar ve diğer bölümler için notlar

- **Kök `requirements-chapters.txt`.** `ollama==0.24.0` satırı dosyanın kurulmasını engelliyor. Önerim: satırı yorum olarak bırakmak (`# ollama sunucusu 0.24.0; PyPI paketi değil`). Düzeltilince Ek A'daki uyarı kutusu ve `grep -v` adımı sadeleştirilmeli; adım düzeltmeden sonra da zararsız.
- **README.** `pip install -r requirements.txt  # sadece Python'lu bölümler için` yanıltıcı: o dosya kitabı derler, bölüm kodunu kurmaz.
- **Bölüm 7.** Colab rozetleriyle ilgili bir TODO var. Karar "sınanmadan rozet yok" olmalı.
- **`tr/index.qmd` 181.** "1–5. ve 8. bölümlerin" ifadesi 8. bölüm için "alt kelime kısmının" diye daraltılabilir (isteğe bağlı).
- **Bölüm 31.** KV önbelleği açıklaması için Ek A @sec-servis'e gönderiyor.

## İngilizce baskıya aktarılacaklar (ENGLISH_SYNC)

| Bölüm ve çapa | Yeni öğrenme hedefi | TR örneği | EN için korunacak ilişki | Yeniden ölçülecek sayı | Görsel ve test |
|:--|:--|:--|:--|:--|:--|
| A `#sec-kurulum-yerel` | Dosya olduğu gibi kurulmuyor; `ollama` satırı sunucu sürümü | `grep -v '^ollama=='` adımı | EN Appendix A aynı dosyayı kuruyor; aynı uyarı ya da dosya düzeltmesi gerekli | yok | `pip install -r` denemesi |
| A `#sec-kurulum-yollar` | Dört yol: ilk deneme yeri, disk ve başarı işaretiyle | yol tablosu, ilk kontrol `2` | Yalnız tarayıcı yolunun hiçbir kurulum istemediği | disk ~0,5 GB (arm64) | tablo |
| A `#sec-kurulum-colab` | Defter, CI, yerel çalıştırma ve Colab ayrı iddialar | dört sütunlu defter tablosu | Sınanmadan rozet yok | EN defterleri için CI ve yerel durum ayrıca | tablo |
| A `#sec-kurulum-butce` | Disk, çalışma belleği ve bağlam belleği ayrı | `qwen2.5:7b`, `num_ctx` 4k/16k/32k → 4,6/5,2/5,7 GB | Dosya sabitken bellek bağlamla büyüyor | aynı ölçüm dilden bağımsız; doğrudan alınabilir | tablo |
| A `#sec-kurulum-yardim` | Hata → neden → ilk kontrol → paylaşmayın | on satırlık tablo | "Paylaşmayın" sütunu | yok | tablo |

## Sözlük ihtiyaçları (glossary.csv'ye önerilen terimler)

- Yok. Sözlükte bulunan terimler, ör. ince ayar ve KV önbelleği, sözlükteki biçimle yazıldı.
- "Sanal ortam" (virtual environment) sözlükte yok. Genel bir Python terimi olduğu ve ilk geçişte parantez içinde açıklandığı için eklenmesini önermiyorum.
