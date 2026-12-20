# Ek D · Bitirme Projesi Görev Tanımı ve Değerlendirme Ölçütleri

- **Durum:** VALIDATED
- **Dosya:** tr/appendices/d-bitirme-projesi.qmd · 262 → 596 satır (git diff: +532 / −198)
- **Çapalar:** `#sec-bitirme` ve eski alt çapaların hepsi korundu: kapsam, durustluk, teslimler, olcutler, takvim, gecmis. Yeni çapalar: `#sec-bitirme-varsayilan`, `#sec-bitirme-sozlu`.

## Yapılan değişiklikler

- **Durum kutusu kaldırıldı.** Açılış kanonik mesajla başlıyor: “Siparişim teslim edilmiş görünüyor ama paket bende yok.” Mesajın Bölüm 1'den Bölüm 39'a izlediği yol veriliyor ve projenin bu iki nokta arasını doldurduğu söyleniyor.
- **Kitle ayrımı** (karar §1). “Bu görev tanımı kimin için?” kutusu iki şeyi ayırıyor:
  - ODTÜ dersi (bilgisayar mühendisliği dışından gelen mühendislik ve istatistik öğrencileri) ve o derse ait öğeler: hafta, kapı, geç teslim, sözlü kontrol;
  - kitabın okurları: aynı görev tanımını takvimi uyarlayarak, teslim ve ölçütleri değiştirmeden kullanabilir.
- **Gözlenebilir beş çıktı.** “Proje bittiğinde gösterebilmeniz gerekenler.”
- **Kapsam.**
  - Gerçek araç tanımı ve “kaydı değiştirin, cevap değişmeli” sınaması.
  - Mock ve fixture ilk geçişte açıklanıyor.
  - Ajan döngüsü varsayılan; döngü şart değil (Bölüm 23'ün ölçütü).
  - Açıkça yapılmayacaklar ve takım büyüklüğü (1–3).
- **Yeni: “Varsayılan proje: teslimat itirazı asistanı”** (`#sec-bitirme-varsayilan`). Bölüm 39 vakasına somut bağ:
  - kabul vakası `TR-42`;
  - kurgusal veri: `data/siparisler.json`, `data/kargo.json`, `data/politika.md`;
  - dört araçlık tablo (`siparis_bul`, `gonderi_durumu`, `iade_talebi_ac`, `insana_aktar`) ve okuma/yazma, geri alınabilirlik sınıfları;
  - ödeme aracı yok ve bu sınır kodla sağlanıyor;
  - beklenen davranış ve Bölüm 39'un dört kapsam dışı maddesi;
  - Bölüm 39'daki **yedi kararın bitirme ölçeğindeki karşılığı ve kanıtın yeri** (tablo);
  - alternatifler: kütüphane asistanı (19→22) ve oda ajanı (23→30).
- **Akademik dürüstlük.** Politika aynı kaldı (revizyon dosyasının istediği gibi). Yeni olan, `AI-USE.md` kaydı: dört sütun (iş | araç | nasıl doğruladım | düzelttiğim hata) ve bir örnek satır. Kullanım türleri üç grupta: “Beyan ederek serbest”, “Ek koşulla serbest”, “Serbest değil”.
- **Teslimler.**
  - Teslim → puanlandığı eksen tablosu.
  - Depo düzeni: `AI-USE.md`, `data/`, `tests/` eklendi.
  - Varsayılan proje için değerlendirme kümesinin bileşimi: kanonik mesaj ve yazım çeşitleri, `TR42` / `tr-42` / `TR-24`, kapsam dışı sorular, gizli talimat, `İADE` / `ŞİKÂYET` / `KARGOM GELMEDI`.
  - Güç hesabı açık varsayımlarla yazıldı: %80 taban, iki bağımsız örneklem, iki yönlü α = 0,05, %80 güç. 30 madde ulaşamaz; 50 → 17,5; 100 → 13,4; 1.000 → 4,8 puan.
  - İki meşru küme türü. Raporda en az üç mimari karar kaydı (Bölüm 39.11, 4. adım).
  - Gösterim ve sözlü kontrol: on dakika gösterim, ardından on dakika soru.
  - Teslim yolu ve geç teslim kuralı.
- **Değerlendirme ölçütleri.**
  - Revizyon dosyasının istediği vurgu cümlesi eklendi: “Projenizi, mühendislik kararlarınızı açıklayabildiğiniz ve sonuçlarını ölçebildiğiniz ölçüde değerlendiriyoruz.”
  - Nihai teslimin Ek E'deki notlandırma şemasında %55 olduğu söyleniyor.
  - Ağırlıklar korundu: 15/20/25/20/20, toplam 100. Ölçüt tablosuna “kanıtın geldiği teslim” sütunu eklendi.
  - Bant yüzdeleri değerlendirme ekseninden türetildi (yeni aralık icat edilmedi): tam %92–100, güçlü %72–88, kısmi %52–68, yetersiz ≤ %48.
  - Öteki dört eksenin tam/güçlü/kısmi/yetersiz bantları katlanmış bir kutuda.
  - Her eksen için **güçlü ve eksik kanıt** örneği, kurgusal olduğu belirtilerek.
  - “Yaklaşık 19 puan” sayısının hesabı gösteriliyor. İki değerlendirici, dört pahalı hata (Bölüm 16.2'ye bağlantı) ve iki bonus davranış.
- **Yeni: “Sözlü kontrol”** (`#sec-bitirme-sozlu`). Beş soru. Güçlü cevabın biçimi: kaynak satırı, beklenen davranış ve doğrulayıcı birlikte. İlk soru: TR-42'nin kargo kaydı değişirse hangi test bozulur?
- **Takvim.** Hafta | teslim | kabul için gereken | Bölüm 39'daki karşılığı (`sec-vaka-gereksinimler`, `-ilk`, `-lab` adımları). Lab'ın 6. adımı isteğe bağlı. 8. hafta gerekçesi `.hl` ile vurgulandı.
- **İşe yarayan proje biçimleri.** Dört anonim geçmiş biçim korundu. İki **açıkça kurgusal** örnek eklendi: teslimat itirazı asistanı ve kütüphane çalışma saatleri asistanı (“Takvimdeki istisnayı kaldırırsak hangi test bozulur?”). İki başarısız biçim korundu.
- Türkçe dil düzeltmeleri: çeviri kokan yapılar ve ek uyumu (`check-suffixes`). İngilizce sürüm bağlantısı sonda.

## Uygulanmayan/değiştirilerek uygulanan öneriler

- **“148'deki kitle cümlesini değiştir, öykü önsözde kalsın”** → ders kitlesi silinmedi, ayrı bir kutuya taşındı. Gerekçe: koordinatör notu, dersin özgün kitlesinin korunmasını ve kitap kitlesinden ayrılmasını istiyor. Önerilen vurgu cümlesi aynen ölçütler bölümünün başında.
- **Kütüphane takvimi örnek teslim akışı** → ana varsayılan proje Bölüm 39'un e-ticaret vakası oldu (koordinatör notu). Kütüphane örneği kurgusal ikinci örnek ve alternatif proje olarak kaldı. Revizyon dosyasındaki hafta–kanıt tablosu, Takvim tablosuna daha ayrıntılı kabul ölçütleriyle girdi.

## Görseller

- **Yeni SVG “Hangi teslim hangi ölçütü besliyor?”** (viewBox 0 0 760 392, `role="img"`, ayrıntılı `aria-label`, marker `ekd-ok`). Üç sütun var: dört teslim haftası, altı kanıt ve beş eksen. Okur haftadan kanıta, kanıttan ölçüte gidebiliyor (revizyon dosyasının istediği akış). Altyazı, 8. haftadaki kümenin %45'lik iki ekseni beslediğini söylüyor.

## Kod

- Kod bloğu yok (depo düzeni `text` bloğu).
- Güç sayıları venv'deki Python/scipy ile normal yaklaşım kullanılarak yeniden hesaplandı: %80 taban, iki bağımsız örneklem, iki yönlü α = 0,05, %80 güç. Sonuçlar: 30 → ulaşılamaz, 40 → 18,9, 50 → 17,5, 100 → 13,4, 1.000 → 4,8 puan.

## Kaynaklar

- Yeni dış kaynak yok. Gönderimler kitabın kendi bölümlerine (5, 16, 22, 23, 30, 35, 39).

## Mülakat ve alıştırmalar

- Bu bir görev tanımı. Mülakat bölümü yok. Sözlü kontrol için beş soru ve her birinin güçlü cevap tarifi eklendi.

## Doğrulama

- `check-suffixes`: kendi dosyamda 0.
- `check-tables` OK, `check-markdown` OK (kendi dosyamda).
- `make check`: `check-links` Bölüm 08 yüzünden durdu (başka editör). Diğer hedefler tek tek koşuldu, kendi dosyama ait satır yok.
- SVG XML ayrıştırma (`xml.etree`): OK. `id` benzersiz (`ekd-ok`).
- Tarayıcıda geometri (sandbox): metin taşması 0, viewBox dışı metin 0, ok–metin çakışması 0.
- Sandbox render: uyarı yok, çözülmemiş çapraz gönderme 0.
- Tutarlılık: ağırlık toplamı 100. Haftalar 5/8/11/14 Ek E ile aynı. Final %55 Ek E ile aynı. Sözlü kontrolün yeri Ek E ile hizalandı (gösterimden sonra on dakika).

## Bekleyen işler / doğrulanamayanlar

- Örnek veri dosyaları (`data/siparisler.json` vb.) kitapta ya da defter deposunda yok. Görev tanımı öğrencinin bunları kurgusal olarak oluşturmasını varsayıyor. Bölüm 39 bir başlangıç verisi yayımlarsa bağlantı eklenmeli.
- Gerçek bir öğrenci teslimiyle bantlar sınanmadı. Bant yüzdeleri değerlendirme ekseninin oranlarından türetildi.

## Bağımlılıklar ve diğer bölümler için notlar

- **Bölüm 39 editörü:** Ek D şu çapalara gönderme yapıyor; korunmalı: `sec-vaka-gereksinimler`, `sec-vaka-kararlar`, `sec-vaka-ilk`, `sec-vaka-lab`. Bölüm 39.11'in 4. ve 6. adımları da adıyla anılıyor.
  - Bölüm 39'un “Bitirme projesi” kısmında eski kitle cümlesi duruyor (“Bu ders bilgisayar mühendisliği dışından gelen…”). Karar §1'e göre ders kitlesi olarak ayrılmalı.
  - Vakadaki üç araç adı ve “para iadesini ödeyen araç yok” kararı Ek D ile aynı kalmalı.
- **Bölüm 01:** kanonik mesaj ve `TR-42` Ek D'nin açılışında kullanılıyor (01 raporuyla tutarlı).
- **Bölüm 22:** güç hesabının varsayımları Ek D'de açıkça yazılı. Bölüm 22'deki sayılar değişirse Ek D'deki 17,5 / 13,4 / 4,8 / 18,9 güncellenmeli.

## İngilizce baskıya aktarılacaklar (ENGLISH_SYNC)

| Bölüm ve çapa | Yeni öğrenme hedefi | TR örneği | EN için korunacak ilişki | Yeniden ölçülecek sayı | Görsel ve test |
|:--|:--|:--|:--|:--|:--|
| `#sec-bitirme` giriş kutusu | Ders kitlesi ile kitap kitlesinin ayrılması | ODTÜ dersi ve kitap okurları | EN'de aynı ayrım | — | — |
| `#sec-bitirme-varsayilan` | Bölüm 39 vakasının tek görevlik bitirme sürümü | TR-42, dört araç, ödeme aracı yok | Araç adları EN'de İngilizce karşılıklarıyla; yedi karar tablosu | — | tablo |
| `#sec-bitirme-durustluk` | `AI-USE.md` dört sütunlu beyan | örnek satır | Politika metni aynı | — | — |
| `#sec-bitirme-teslimler` | Güç varsayımlarının açık yazılması | 30/50/100/1.000 madde | EN'deki sayılar aynı varsayımla | 17,5 / 13,4 / 4,8 (EN ondalık nokta) | — |
| `#sec-bitirme-olcutler` | Kanıt sütunu; dört eksenin bantları; güçlü/eksik kanıt | kurgusal örnekler | EN'de aynı bant yüzdeleri | 18,9 | SVG “Hangi teslim hangi ölçütü besliyor?” |
| `#sec-bitirme-sozlu` | Kanıta dayalı sözlü kontrol | beş soru | EN'de aynı | — | — |
| `#sec-bitirme-takvim` | Kabul koşulları ve Bölüm 39 eşlemesi | 5/8/11/14 | EN Ek E ile aynı haftalar | — | tablo |

## Sözlük ihtiyaçları (glossary.csv'ye önerilen terimler)

- mock ◆, fixture ◆, rubric (değerlendirme ölçütleri), architecture decision record (mimari karar kaydı), minimum detectable effect (saptanabilir en küçük fark), golden set (altın küme). Ayrıntı ve iki not kuralı: `revision/progress/Ek-C.md`, E bölümü.

## Koordinatör notu (20 Aralık 2026)

Bölüm 39 editörünün bildirdiği ad sapması giderildi. Varsayılan projenin araç tablosu ortak akışın kanonik adlarına çekildi: `siparis_bul(kod)`, `gonderi_kontrol(kod)` (eski `gonderi_durumu`), `iade_talebi_ac(kod, neden, istek_kimligi)` (`talep_no` döndürür) ve `insana_aktar(ozet)`. `istek_kimligi` için tek cümlelik bir @sec-dagitim göndermesi eklendi. `gonderi_durumu`'nun iki geçişi daha (yapay zekâ kullanım beyanı örneği ve kurgusal örnek) `gonderi_kontrol` oldu.
