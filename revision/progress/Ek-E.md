# Ek E · Ders Planı ve Hafta Haritası

- **Durum:** VALIDATED
- **Dosya:** tr/appendices/e-ders-plani.qmd · 185 → 336 satır (git diff: +304 / −153)
- **Çapalar:** `#sec-ders-plani` ve beş alt çapanın hepsi korundu: haftalar, kesilen, yollar, degerlendirme, onkosul. Başlıklar değişse de çapa adları aynı kaldı.

## Yapılan değişiklikler

- **Durum kutusu kaldırıldı.** Yeni açılış somut bir planlama sorusuyla başlıyor: otuz dokuz bölüm, on dört hafta. Ekin iki okura cevap verdiği söyleniyor: dersi verecek ya da alacak olan ve kitabı ders dışında okuyan.
- **Kitle ayrımı** (karar §1). “Bu plan kimin için?” kutusu ODTÜ dersini (bilgisayar mühendisliği dışından gelen mühendislik ve istatistik öğrencileri) kitabın okur kitlesinden ayırıyor. Ders dışı okuru doğrudan kısa yollara gönderiyor; planı uyarlayacak eğitmene bağımlılıkların yazılı olduğunu söylüyor.
- **Hafta tablosu.** 14 hafta ve 24 bölümlük seçim aynen korundu. “derste” sütunu gözlenebilir görevlere çevrildi.
  - 3. hafta: ön okumanın gerekçesi tabloda (“8. hafta teslimi için”).
  - 7. hafta: İ/ı ve birleşen nokta testiyle başlıyor, bilerek hatalı kurulmuş bir puanlayıcıyı yakalamakla bitiyor.
  - 13. hafta: “Birbirinizin ajanlarına saldırın” yerine “Yalıtılmış ders ortamında, izinli ve sahte araçlarla sınır kontrollerini doğrulayın”. Güvenli çalışma koşulları tabloda da görünüyor: yalnız sınıf düzeneği; bir arkadaşın ajanına yalnız yazılı onayıyla.
  - Teslim sütununa “Saldırı oturumu”, 14. haftaya “sözlü kontrol” eklendi.
- **Tablodan sonra.** 24 farklı bölüm sayısı ve ön okumanın ayrı bölüm sayılmadığı yazılı. Dört bitirme kapısının her biri Ek D'deki tam teslime bağlandı: kabul koşulları `#sec-bitirme-takvim`, kümenin bileşimi `#sec-bitirme-teslimler`, puanlama `#sec-bitirme-olcutler`, sözlü kontrol `#sec-bitirme-sozlu`.
- **Yeni SVG dikey çizelge** (aşağıda).
- **“Üç bilinçli seçim”** yeniden yazıldı.
  - 7. hafta şu kısımlara bağlandı: Bölüm 16.5 (örüntü), 16.2 (normalizasyon), Ek C.1 (sözlük arama kutusu, aynı testin küçük örneği) ve Bölüm 16.11 (lab).
  - Sıralama bedeli paragrafı sadeleştirildi.
  - 13. hafta koşullarına sahte araçlar, yalıtılmış ortam (sandbox) ve `@sec-ajan-guvenligi-lab` eklendi.
- **“Neyin kesildiği ve bunun neden sorun olmadığı” → “İhtiyaca göre tamamlayıcı bölümler”** (çapa `sec-ders-plani-kesilen` aynı). Tablo başlığı “kim, ne zaman okumalı” oldu. Grupların bölüm sayısı 6 + 4 + 4 + 1 = 15. Kısım VI paragrafı yeniden yazıldı.
- **“Üç kısa yol” → “Kendi başına okuyanlar için kısa yollar”** (çapa `sec-ders-plani-yollar` aynı). Altı giriş kartı var. Her kartta “kimler için”, “ilk duraklar” ve “ilk sonuç” yazılı:
  - (a) kod çalıştırmadan kavramlar: 1, 2, 3, 6, 7;
  - (b) ilk NLP deneyi: 2, 4, 5, 12, 16;
  - (c) belgeye dayanan LLM uygulaması: 17, 18, 19, 20, 22;
  - (d) ajan kurup işletmek: 23, 24, 25, 30, 31, 33–37, 39;
  - (e) ölçüm ve modelleme hikâyesi: istatistikçi rotası korundu ama veri bilimci ve ML mühendisini de kapsıyor;
  - (f) Türkçe NLP.
  - Kartlar dersin zorunlu akışını değiştirmiyor.
- **Değerlendirme.**
  - Ağırlıklar aynı: 25 + 5 + 5 + 10 + 55 = 100, öneri geçer/kalır. Tablo başlığına “toplam %100” eklendi.
  - “Ara go/no-go değerlendirmesi” → “Ara kontrol (go/no-go…)” (Ek D ile aynı ad). Final satırı `#sec-bitirme-olcutler`'e bağlandı.
  - Sözlü kontrol “gösterimin içindeki” yerine **“gösterimden sonraki on dakikalık”** (Ek D ile hizalı) ve `#sec-bitirme-sozlu` bağlantılı.
  - Lab'lar için bölüm sonu laboratuvarları başlangıç noktası olarak önerildi (7.9, 12.x, 20.8, 30.x), “bir haftaya sığacak biçimde kısaltın” uyarısıyla.
- **Ön koşullar.**
  - Kısım açıkça *dersin* ön koşulu olarak çerçevelendi. Kitabı okumak için Önsöz'deki üç düzeye gönderme var. Yalnız şekillerle izleyen okura kod koşulu yüklenmiyor (revizyon dosyasının istediği).
  - “Ölçümlerin tamamı tek dizüstünde” ve “GPU gerekmez” ifadeleri Ek A ile hizalandı. Ölçümler tek dizüstünde yapıldı; ince ayar ve embedding ölçümleri yerleşik hızlandırıcıyı kullandı (Apple Silicon/MPS, Ek A.2). Ayrı bir GPU gerekmiyor; bellek yeterse kod CPU'da da çalışıyor ama daha yavaş.
- Dil düzeltmeleri: “tokenlaştırın” → “tokenleştirin”; “kum havuzu” → “yalıtılmış ortam (sandbox)”. Çeviri kokan yapılar ve ek uyumu düzeltildi (`check-suffixes`, 13 ek). İngilizce sürüm bağlantısı sonda.

## Uygulanmayan/değiştirilerek uygulanan öneriler

- **“Mevcut kısa yolların yanına giriş kartları”** → mevcut üç yol ayrı bir başlıkta tutulmadı, kartlara dönüştürüldü. Ajan yolu (d), istatistikçi yolu (e), Türkçe yolu (f) oldu. Böylece aynı rota iki kez yazılmıyor.
- **Dikey çizelgede “ikinci sütunda gözlenebilir çıktı, üçüncüde Ek D teslimi”** → aynen uygulandı. Lab'lar ve 13. hafta oturumu da ayrı renkte gösterildi.

## Görseller

- **Yeni SVG “Dönem boyunca ne gösterilir, bitirme projesi hangi haftalara dayanır?”**
  - Teknik: viewBox 0 0 760 478, `role="img"`, ayrıntılı `aria-label`, marker `eke-ok`.
  - Düzen: 14 haftalık dikey zaman çizgisi; sütunlar hafta | öğrencinin gösterdiği çıktı | teslim.
  - Renkler: bitirme kapıları vurgulu, lab'lar gri, saldırı oturumu sıcak renkte.
  - İki ok, 3. haftadaki ön okumanın ve 7. haftadaki puanlayıcı atölyesinin 8. hafta teslimini beslediğini gösteriyor. Öğrettiği şey, 10. haftadan önce gelen 8. hafta teslimini mümkün kılan bağımlılık.

## Kod

- Kod bloğu yok.

## Kaynaklar

- Yeni dış kaynak yok.

## Mülakat ve alıştırmalar

- Ekte yok.

## Doğrulama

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

## Bekleyen işler / doğrulanamayanlar

- Lab önerilerinin (bölüm sonu lab'ları) bir haftaya sığıp sığmadığı denenmedi. Metin bu yüzden “kısaltılmalı” diyor.
- Çizelge yalnız açık temada ve masaüstü genişliğinde ölçüldü. Koyu tema sınıf tabanlı renklerle çalışıyor ama gözle bakılmadı.

## Bağımlılıklar ve diğer bölümler için notlar

- **`tr/index.qmd` (Eğitmenler için) ve Bölüm 01 (~1167–1173):** ikisi de “Kesilen on beş bölüm” diyor. Ek E artık “tamamlayıcı bölümler” diyor; aynı ifadeye çekilmesi önerilir. Sayılar tutarlı.
- **Bölüm 36:** Ek E, `#sec-ajan-guvenligi-lab`'in yetkili, yerel, sahte araçlı düzenek koşulunu anıyor; bu koşul korunmalı.
- **Bölüm 16:** Ek E şu çapalara gönderme yapıyor: `sec-turkce-nlp-oruntu`, `sec-turkce-nlp-normalizasyon`, `sec-turkce-nlp-lab`.
- **Başka editörlerin dosyaları:** `a-kurulum.qmd` ve `b-matematik.qmd`'de 16 ek bulgusu (`check-suffixes`) var. Bölüm 08'de kaynakçada olmayan `@penedo2025fineweb2`, Bölüm 03'te iç içe liste sorunu var.

## İngilizce baskıya aktarılacaklar (ENGLISH_SYNC)

| Bölüm ve çapa | Yeni öğrenme hedefi | TR örneği | EN için korunacak ilişki | Yeniden ölçülecek sayı | Görsel ve test |
|:--|:--|:--|:--|:--|:--|
| `#sec-ders-plani` giriş kutusu | Ders kitlesi ile kitap kitlesinin ayrılması | ODTÜ dersi | EN `e-syllabus` aynı ayrım | — | — |
| `#sec-ders-plani-haftalar` | Gözlenebilir haftalık çıktı; 13. hafta güvenli koşullar | İ/ı testi (7. hafta) | EN'de 7. hafta “Turkish” yerine dersin dili; 13. hafta cümlesi aynen | — | Dikey çizelge SVG |
| `#sec-ders-plani-kesilen` | “Cut” → “complementary chapters” | — | 24/15 sayımı | — | tablo |
| `#sec-ders-plani-yollar` | Altı amaç kartı (kim, ilk duraklar, ilk sonuç) | kanonik mesaj, Türkçe yorumlar | EN'de (f) kartı “non-English NLP” olarak uyarlanabilir | — | — |
| `#sec-ders-plani-degerlendirme` | Sözlü kontrol gösterimden sonra; Ek D çapalarına bağlantı | — | EN Appendix D ile aynı | — | — |
| `#sec-ders-plani-onkosul` | Ders ve kitap ön koşullarının ayrılması; GPU ifadesi | MPS notu | EN'deki “all run on one laptop … GPU not required” cümlesi de Ek A ile hizalanmalı | — | — |

## Sözlük ihtiyaçları (glossary.csv'ye önerilen terimler)

- trajectory (var). Yeni: golden set, minimum detectable effect, sandbox ◆ (yalıtılmış ortam). Ayrıntı ve iki not kuralı: `revision/progress/Ek-C.md`, E bölümü.
