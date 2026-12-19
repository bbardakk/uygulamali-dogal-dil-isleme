# Bölüm Revizyonu İş Akışı (bölüm editörleri için)

Bu dosya, tek bir bölümü (veya eki) revize eden editörün izleyeceği yolu
tanımlar. Kitap: *Uygulamalı Doğal Dil İşleme* (Dr. Batuhan Bardak), Quarto
kitabı, Türkçe baskı `tr/`. Yazar kimliği ve özgün akademik katkılar korunur.

Görev yalnız analiz veya öneri değildir: **bölüm dosyasını gerçekten
düzenle, görselleri gerçekten oluştur, kodları gerçekten çalıştır, kontrolleri
gerçekten koştur.** Yapmadığın kontrolü geçti diye yazma.

## 0. Yollar ve araçlar

```bash
REPO=/Users/batuhanbardak/Documents/Codex/2026-12-20/new-chat-5/outputs/NLP_TR_Revizyon/uygulamali-dogal-dil-isleme
PY=/Users/batuhanbardak/Documents/Codex/2026-12-20/new-chat-5/outputs/NLP_TR_Revizyon/.venv/bin/python   # numpy, pandas, scikit-learn, scipy, matplotlib, snowballstemmer, wordfreq, rouge-score, sacrebleu, seqeval
export PATH="$HOME/.local/quarto-dl/quarto/bin:$PATH"   # quarto 1.11.9
```

- Ek hafif paket gerekirse: `VIRTUAL_ENV=<.venv yolu> uv pip install <paket>`.
  PyTorch, büyük model ağırlıkları (>500 MB) veya ücretli API kullanma.
  Hugging Face'ten küçük bir tokenizer dosyası indirmek (ör. `tokenizers`
  ile) kabul edilebilir; yapıldıysa rapora yaz.
- **Dosya indirme:** PDF, veri kümesi veya model dosyası indirme. Bağlantı doğrulamak için yalnız başlık isteği (`curl -sIL -o /dev/null`) ya da WebFetch ile sayfa okuması yap.
- Web araştırması ve bağlantı doğrulama için WebSearch / WebFetch araçları
  veya `curl -sIL -o /dev/null -w '%{http_code} %{url_effective}\n' <url>`.

## 1. Dokunabileceğin ve dokunamayacağın dosyalar

**Düzenleyebilirsin**

- Kendi bölüm dosyan: `tr/chapters/NN-*.qmd` (veya kendi ek dosyan).
- `tr/references.bib`: **yalnız ekleme**. Önce anahtarı ve DOI/arXiv
  kimliğini hem `en/references.bib` hem `tr/references.bib` içinde ara.
  Yoksa girdileri tek bir `cat >> "$REPO/tr/references.bib" <<'EOF' ... EOF`
  komutuyla ekle. Anahtar biçimi: `soyadYILilkkelime` (ör. `vaswani2017attention`).
- Raporun: `revision/progress/NN.md` (ek için `revision/progress/Ek-X.md`).
- Kendi sandbox dizinin (aşağıda) ve geçici betiklerin.

**Dokunma** (başka editörler aynı anda çalışıyor)

- `en/**` (İngilizce baskı), `tr/_quarto.yml`, `tr/theme/**`, `scripts/**`,
  `en/appendices/glossary.csv`, başka bölüm/ek dosyaları, `tr/index.qmd`,
  `tr/preface.qmd`, `tr/cite.qmd`, `revision/` altındaki merkezi `.md` dosyaları.
- `git commit`, `git checkout`, `git stash`, `git reset`, `git add` çalıştırma.
  (`git diff -- <kendi dosyan>` serbest.) Commit'leri koordinatör yapar.
- `quarto render`'ı ana depoda çalıştırma (çakışır). Yalnız sandbox'ta.

Başka bir bölümde değişiklik gerekiyorsa (ör. senin bölümüne yanlış ad veren
bir gönderme) düzenleme; raporuna "Diğer bölümler için notlar" olarak yaz.

## 2. Korunması zorunlu yapılar

- Bölüm başlığındaki `{#sec-...}` çapası ve **tüm mevcut `{#sec-...}`,
  `{#fig-...}`, `{#tbl-...}` çapaları**. Bir bölümü birleştirir veya
  taşırsan çapayı yeni yerde koru. Silmeden önce `grep -rn "@sec-xyz\|#sec-xyz" $REPO/tr`
  ile kullanıldığı yerleri kontrol et.
- Terim kutuları (`.term-gloss`): sözleşme `scripts/check-glossary-use.py`
  başında yazılı. Terim `glossary.csv`'de olmalı; bölüm başına en çok 10 kutu;
  her kutu metinde tam bir kez işaretlenir. Sözlükte olmayan terim için kutu
  açma; terimi metinde parantezle tanımla ve ihtiyacı rapora yaz.
- `@sec-` göndermelerinden sonra gelen Türkçe ek, basılan numaraya uymalı
  (`make check-suffixes`; ör. "Bölüm 19'da" → `@sec-erisim'da`).
- Kod bloklarının, OJS hücrelerinin içinde `@sec-` gönderme kullanma
  (çözülmez); orada bölüm adını düz yazıyla ver.
- Değerli akademik içerik, gerçek ölçümler, atıflar ve çalışan etkileşimler
  korunur. Kaldırdığın her önemli içeriği rapora gerekçesiyle yaz.

## 3. Adımlar

1. **Oku.** Sırayla: `revision/00-Revizyon-Rehberi.md`,
   `revision/EDITORIAL_DECISIONS.md` (bağlayıcı kararlar), bölümünün revizyon
   dosyası `revision/NN-*.md` (eksiksiz), bölüm `.qmd` dosyasının tamamı
   (büyükse parça parça; hiçbir kısmı atlama). Önceki ve sonraki bölümün
   açılışına, öğrenme hedeflerine ve kapanışına bak (bağlantıyı korumak için).
   Revizyon dosyasındaki satır numaraları mevcut dosya sürümüyle birebir
   eşleşiyor (bölüm daha önce revize edilmediyse). Ayrıca
   `revision/CROSS_CHAPTER_NOTES.md` içinde bölümünle ilgili notları ara
   (bölüm numarası ve `@sec-` çapası ile) ve uygula.
2. **Araştır.** Bölüm konusunda güncel ve temel kaynakları kontrol et. Hızlı
   değişen konularda (LLM'ler, ajanlar, MCP, çıkarım, güvenlik, yönetişim,
   fiyatlar, model adları, mevzuat tarihleri) birincil kaynağa bakarak
   güncelliği doğrula; doğrulama tarihini metne yaz ("Aralık 2026 itibarıyla").
3. **Tasarla.** Revizyon dosyasının önerdiği sırayı, açılışı, başlık
   düzeltmelerini, görsel ve alıştırma önerilerini değerlendir. Teknik olarak
   hatalı veya pedagojik olarak zayıf öneriyi uygulama; gerekçeyi rapora yaz.
   Pedagojik akış: motivasyon → basit yaklaşım → sınırı → sezgi → görsel →
   teknik açıklama → çalışılmış örnek → kod → gerçek kullanım → ödünleşimler.
   Her alt başlıkta mekanik tekrar yok; doğal akış.
4. **Yaz.** `EDITORIAL_DECISIONS.md` bölüm 1–12'yi uygula. Özellikle:
   - Açılışı somut bir soru/durumla kur; hedef kitle cümlelerini yeni kitleye
     göre düzelt ("bilgisayar mühendisi olmaya niyeti olmayan", "istatistik
     varsayıyoruz", "regresyon tablosu okuyabiliyorsanız" gibi ifadeler).
   - "Bölüm durumu: çevrildi" kutusunu kaldır; içeriğini kapalı
     `## Yöntem ve ortam notu` kutusuna taşı; İngilizce bağlantıyı sayfa sonuna
     tek satır olarak koy: `*Bu bölümün İngilizce sürümü: [Chapter N — Başlık](../../en/chapters/NN-xxx.html).*`
   - Endüstriyel/sektörel öğretici örnekleri gündelik alanlara taşı ve bağlı
     her bileşeni (metin, kod, sayılar, tablo, SVG, OJS verisi, alıştırma,
     cevap anahtarı, mülakat) birlikte güncelle. Gerçek ölçüm sonuçlarını yeni
     kurguya aktarma.
   - Ağır bölümlerde "İlk okuma için kısa yol" kutusu ekle.
   - Uzun türetmeleri kapalı `## İleri ayrıntı: ...` kutularına taşı.
   - Türkçe dil düzeltmeleri (çeviri kokan kalıplar, yapay kalıplar, uzun
     cümleler, tekrarlar, abartı).
5. **Görseller.** Mevcut her şekli tek tek değerlendir (hangi kavramı
   öğretiyor, doğru mu, daha iyi olabilir mi, etkileşim katkı sağlar mı).
   Gerekiyorsa iyileştir veya yeni SVG/OJS oluştur (karar dosyası §7).
   Yeni şekil, revizyon dosyasının tarif ettiği soruya cevap vermeli. Placeholder,
   "buraya görsel gelecek", TODO bırakma.
6. **Kod.** Kitaba koyduğun veya değiştirdiğin her Python bloğunu `$PY` ile
   gerçekten çalıştır, çıktıyı birebir yapıştır. Rastgelelikte `seed`.
   Revizyon dosyasındaki kısa Python örneklerini kullanacaksan yine çalıştır.
   Ölçümün GPU/büyük veri istediği mevcut bloklar yeniden çalıştırılmaz; sayılar
   değiştirilmez.
7. **Bölüm sonu.** Sezgi kontrolleri (kısa tahmin), Mülakat soruları
   (8–12, karar dosyası §9 formatı), Alıştırmalar (somut teslim + başarı
   ölçütü), Daha derine (5–10 doğrulanmış kaynak, üç grup, §10), Akılda
   kalması gerekenler, sonraki bölüme geçiş, İngilizce sürüm satırı.
8. **Okur profilleriyle yeniden oku:** konuyu ilk kez öğrenen öğrenci;
   bilgisayar mühendisliği öğrencisi; başka alandan gelen okur; deneyimli NLP
   mühendisi; mülakata hazırlanan aday; akademik doğruluğu denetleyen öğretim
   üyesi. Bulduğun sorunları düzelt.
9. **Doğrula** (hepsini çalıştır, sonuçları rapora yaz):
   ```bash
   cd $REPO && make check            # tüm hızlı kontroller (iki baskıyı tarar)
   ```
   `make check` başka bölümlerdeki eş zamanlı düzenlemeler yüzünden kırmızı
   olabilir; çıktıda **kendi dosyana ait** satır kalmadığından emin ol.
   Yapısal denetim (tavsiye niteliğinde):
   ```bash
   cd $REPO && python3 revision/tools/qa_chapter.py NN   # ek için: Ek-A ... Ek-F
   ```
   Hedefler: `status_box=False`, `mulakat_q` 8–12, `deeper_groups=3`,
   `en_link=True`, `domain_hits` yalnız gerekçeli kalanlar, `todo=0`,
   SVG hatası yok, `dash_per_1k` (1000 kelimede uzun tire) ≲ 5. Özgün
   değerler `revision/tools/qa_baseline_546e000.md` içinde.
   Sandbox render (izole kopya; ana depoda render çalıştırma):
   ```bash
   SB=$(mktemp -d /private/tmp/claude-501/-Users-batuhanbardak-Documents-Codex-2026-12-20-new-chat-5-outputs-NLP-TR-Revizyon/af846828-b8c6-4ed5-9f29-5026adfe5e0a/scratchpad/sandboxes/sb-NN-XXXX)
   rsync -a --exclude .git --exclude revision "$REPO/" "$SB/"
   cd "$SB/tr" && quarto render chapters/NN-xxx.qmd 2>&1 | tail -20
   ```
   Uyarı/hata çıktısını incele (ör. "WARNING: Unable to resolve crossref",
   "Citation not found"). Ayrıca sayfandaki her SVG bloğunu bir Python
   betiğiyle `xml.etree.ElementTree` ile ayrıştır (iyi biçimli XML). Sandbox'ı
   iş bitince sil.
10. **Raporla.** `revision/progress/NN.md` dosyasını aşağıdaki şablonla yaz.

## 4. Rapor şablonu (`revision/progress/NN.md`)

```markdown
# NN · Bölüm adı

- **Durum:** REVISED | VALIDATED | BLOCKED
- **Dosya:** tr/chapters/NN-xxx.qmd · satır sayısı önce → sonra

## Yapılan değişiklikler
- (madde madde; başlık düzeltmeleri, yeniden sıralama, taşınan kutular)

## Uygulanmayan/değiştirilerek uygulanan öneriler
- Öneri → karar → gerekçe

## Görseller
- Eklenen/iyileştirilen: ad, tür (SVG/OJS), öğrettiği kavram

## Kod
- Blok → çalıştırıldı mı, çıktı doğrulandı mı, ortam

## Kaynaklar
- Eklenen/korunan kaynaklar ve bağlantı doğrulama sonucu (HTTP kodu)
- tr/references.bib'e eklenen anahtarlar

## Mülakat ve alıştırmalar
- Soru sayısı, seviye/tür dağılımı; yeni alıştırmalar

## Doğrulama
- make check: (sonuç, kendi dosyana ait satır var mı)
- sandbox render: (sonuç, uyarılar)
- SVG XML ayrıştırma: (sonuç)

## Bekleyen işler / doğrulanamayanlar
## Bağımlılıklar ve diğer bölümler için notlar
## İngilizce baskıya aktarılacaklar (ENGLISH_SYNC)
- Bölüm ve çapa | Yeni öğrenme hedefi | TR örneği | EN için korunacak ilişki | Yeniden ölçülecek sayı | Görsel ve test
## Sözlük ihtiyaçları (glossary.csv'ye önerilen terimler)
```

## 5. Koordinatöre son mesaj

İş bitince en fazla 15 satırlık bir özet döndür: durum, satır sayısı
değişimi, eklenen görsel/kod/kaynak/soru sayıları, `make check` ve sandbox
render sonucu, çözülemeyen sorunlar. Ayrıntı rapor dosyasında kalsın.
