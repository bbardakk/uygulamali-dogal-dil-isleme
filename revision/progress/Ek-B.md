# Ek B · Matematik Hatırlatıcısı

- **Durum:** VALIDATED
- **Dosya:** tr/appendices/b-matematik.qmd · 237 → 1028 satır (git diff: +984 / −193)
- **Çapalar:**
  - Korunanlar: `#sec-matematik`, `-dogrusal`, `-olasilik`, `-cikarim`, `-eniyileme`, `#sec-gosterim`. Diğer sayfalardan gelen `@sec-matematik` (2), `-cikarim` (2) ve `-eniyileme` (1) göndermeleri çözülüyor.
  - Yeni alt çapalar: `-yonlendirme`, `-kosinus`, `-agirlikli`, `-boyutlar`, `-kosullu`, `-logaritma`, `-softmax`, `-gradyan`. Bölümler bunlara doğrudan bağlanabilir.

## Yapılan değişiklikler

- **Açılış yeniden yazıldı.** Okurun gerçek takıldığı yerden açılıyor: @sec-transformerlar'de `içti` vektörü kurulurken `kedi`, `sütü` ve kendisine verilen 0,42 / 0,50 / 0,08 ağırlıkları.
  - Kitabın ileri matematik varsaymadığı söyleniyor: toplama, çarpma, kesir ve üs yeterli.
  - Her maddenin sırası veriliyor.
  - "Eki baştan sona okumanız gerekmiyor" cümlesi eklendi.
- **Yeni `#sec-matematik-yonlendirme` "Nerede takıldınız?"** Bu, ekin "ne zaman dönmeli" yolu. Dokuz satırlık bir tablo: takılınan ifade → kendinize sorun → bu ekteki madde → geri dönülecek bölüm (mümkünse alt başlık).
- "Ek durumu" kutusu kaldırıldı. Yerine katlanmış **Yöntem ve ortam notu** geldi: Python 3.14.5, NumPy 2.5.2, SciPy 1.18.1, seed 42, kod çıktılarında nokta, metinde virgül.
- **Beş ana başlık korundu.** Her kavram aynı sırayı izliyor: **Neden gerekli? → Sezgi → Küçük örnek (çalıştırılmış kod) → Formül → Sınır durumu → Kitapta.**
  - **İç çarpım ve kosinüs.**
    - (1, 2)·(2, 4) = 10 ve kosinüs 1; (2, 1) ile kosinüs 0,8; (10, 20) ile kosinüs yine 1.
    - Sıfır vektörün yönü yok, kosinüsü tanımsız.
    - SVG 1 bu örneği çiziyor.
  - **Ağırlıklı ortalama** (yeni).
    - 2 ve 8, eşit ağırlıkla 5; 0,25 ve 0,75 ağırlıkla 6,5.
    - Ağırlıklar negatif değil ve toplamları 1 ise sonuç iki ucun dışına çıkamaz. 9,5'e ulaşmak için negatif bir ağırlık gerekir.
    - SVG 2 bunu çiziyor. Attention bağlantısı @sec-attention-ornek.
  - **Matris çarpımı ve boyutlar** (yeni).
    - 3 mesaj × 4 kelime sayım matrisi ile 4 kelime × 2 puan matrisi çarpılıyor ve 3 × 2 çıkıyor.
    - Sonra sıra ters çevrilince alınan boyut hatası gösteriliyor ve hata mesajı okunuyor.
    - @sec-blok'a dönüş.
  - **SVD ve Eckart–Young** silinmedi, "İleri ayrıntı" adlı katlanmış bir kutuya taşındı.
  - **Koşullu olasılık.**
    - "paket" bigram örneği: doğru payda 3, sonuç 2/3.
    - Okura paydayı seçtiren bir tuzak var: 4 seçilirse yanlış sonuç çıkıyor.
  - **Logaritma** (yeni).
    - Küçük olasılıkların çarpımı sıfıra düşüyor (underflow); log toplamı düşmüyor.
    - Ardından çapraz entropi ve perplexity, aynı sayılarla.
  - **Beklenti** kısa tutuldu.
  - **Softmax ve sıcaklık** (yeni).
    - İki eşit logit 0,5 / 0,5 veriyor; 0,1'lik fark 0,475 / 0,525 veriyor.
    - Puanlara sabit eklemek sonucu değiştirmiyor.
    - Sıcaklığın etkisi gösteriliyor.
    - Bir OJS aracı var, aşağıda.
  - **Ölçümler üzerinde çıkarım.**
    - Wilson: 30/30 → [88,6; 100], 27/30 ve 1/30. Wald'ın negatif alt sınırı (−%3,1) sınır durumu olarak verildi. Yöntem ve güven düzeyi (%95) her satırda görünür.
    - McNemar iki senaryoyla: b=0, c=6 → p≈0,031; b=4, c=10 → p≈0,18.
    - Bootstrap (seed 42).
    - Güç: madde sayısı 199. İki oranlı formül katlanmış "İleri ayrıntı" kutusunda.
  - **Gradyan.**
    - Türev önkoşul değil. Sıra: eğimi ölç, küçük bir adım at, kaybı yeniden ölç.
    - Sayısal bir örnek ve çok büyük öğrenme oranıyla ıraksama.
    - Geri yayılım ve genelleme kısa bir alt bölüm olarak kaldı.
  - **Gösterim.** Aynı sembolün her anlamı ayrı satırda: $n$ (iki anlam), $K$ (iki), $\theta$ (iki), $\eta$ (öğrenme oranı ve Bölüm 5'teki etiket gürültüsü oranı), $V$ ve $\lvert V \rvert$. Altında üç uzlaşım ve çakışma paragrafı var.
  - **Daha derine** (3 grup, 7 bağlantı) ve **Akılda kalması gerekenler** eklendi.
  - İngilizce sürüm satırı sonda.
- **Diğer bölümlere yapılan atıfların doğruluğu.**
  - Bölüm 15 (`-cozumleme`) ve Bölüm 22 (`-boyut`, `-raporlama`) hakkındaki cümleler o bölümlerin güncel metniyle karşılaştırılıp düzeltildi.
  - Erken bir taslakta Bölüm 7'ye atfedilen ama orada olmayan bir cümle vardı. Yerine Bölüm 7'deki gerçek ağırlıklar kondu.
- **Dil.**
  - "yumuşatma" → "düzleştirme" (sözlük: smoothing).
  - Ondalık virgül her yerde. Kod çıktıları kodun bastığı biçimde.
  - Kendi dosyamda 7 `@sec` sonek düzeltmesi.

## Uygulanmayan/değiştirilerek uygulanan öneriler

- **"Gündelik soru → iki sayılık örnek → sembol → sınır durumu → dönüş"** (revizyon dosyası) ile koordinatörün **"neden gerekli → sezgi → örnek → formül → kitapta"** sırası birleştirildi.
  - Gündelik soru "Neden gerekli?" paragrafına ve yönlendirme tablosunun ikinci sütununa yazıldı.
  - Sınır durumu formül paragrafının içinde kalın etiketle veriliyor.
- **"Onar hatanın tamamı ortaksa 0, hiçbiri ortak değilse 20 ayrışma"** → bu örnek bir *sınır durumu* olarak metinde duruyor.
  - Ana örnek 10'a karşı 4 hatayla kuruldu, çünkü eşit hata sayısında her iki senaryoda da b = c ve p = 1 çıkıyor. Bu, "aynı doğruluk, farklı kanıt" fikrini öğretmiyor.
  - Bu karar kodla doğrulandı.
- **"Dönüş bağlantısını bölümün tam ilgili alt başlığına ver"** → alt çapası olan yerlerde uygulandı: @sec-attention-ornek, @sec-blok, @sec-cozumleme-ornekleme, @sec-llm-degerlendirme-boyut, `-raporlama` ve @sec-makine-cevirisi-cozumleme.
  - Alt çapası olmayan bölümlerde bölüm düzeyinde bırakıldı: Bölüm 2, 3, 6 ve 19.
  - Başka bölümlere çapa eklemek bu görevin yetkisi dışında.
- **SVD/Eckart–Young ve iki oranlı güç formülü** silinmedi, katlanmış kutulara alındı. Gerekçe: SVD'yi Bölüm 3 doğrudan kullanıyor, Bölüm 11 onun sezgisine dayanıyor; güç formülü Bölüm 22'deki örneklem hesabının arka planı. Ama ikisi de yeni okurun yolunu kesmemeli.

## Görseller

- **SVG 1 "Aynı yön, farklı uzunluk: kosinüs yalnız yöne bakar".**
  - Koordinat düzleminde a = (1, 2), b = (2, 4) ve c = (2, 1), yanında iç çarpım ve kosinüs tablosu.
  - Öğrettiği: uzunluğun kosinüsü değiştirmediği ve sıfır vektörün tanımsız olduğu.
- **SVG 2 "Ağırlıklar uçların arasındaki noktayı seçer, dışarı çıkamaz".**
  - 2…8 sayı doğrusu; 5, 6,5 ve dışarıdaki 9,5.
  - Öğrettiği: dışbükey birleşim ve attention çıktısının değerlerin arasında kalması.
  - Revizyon dosyasının istediği gibi iki geometri ayrı şekillerde.
- **OJS aracı "Softmax ve sıcaklık"** (7 hücre, `echo: false`).
  - İki kaydırıcı var: puan farkı ve sıcaklık. Çıktılar ağırlık çubukları, 2 ve 8 değerlerinin ağırlıklı ortalaması ve virgüllü sayı biçimi.
  - Varsayılanda puanlar eşit, ağırlıklar 0,5 / 0,5 ve ortalama 5. Böylece SVG 2'ye bağlanıyor.
- **Denetim.**
  - Tema sınıfları (box, ln, head, t-*) kullanıldı; işaretçi kimlikleri benzersiz (`ekb-ok`, `ekb-ok-vurgu`, `ekb-ok2`); `viewBox` ≤ 760; `role="img"` ve `aria-label` var.
  - Headless Chrome ekran görüntüsüyle iki etiket çakışması bulundu ve düzeltildi: "a = (1, 2)" ile y ekseni, "≈ 37°" ile c oku.

## Kod

- **12 Python bloğu.** Hepsi Python 3.14.5, NumPy 2.5.2 ve SciPy 1.18.1 ile geçici bir sanal ortamda çalıştırıldı. Çıktılar birebir metne kondu. Bootstrap'ta seed 42.
- **Örnek sayılar ve doğrulama.**
  - Kosinüs: 1,0 / 0,8 / 1,0; sıfır vektörde `nan`.
  - Ağırlıklı ortalama: 5,0 / 6,5.
  - Matris çarpımı (3, 2) boyut verdi; ters sırada `ValueError`.
  - Bigram: 2/3.
  - Underflow: çarpım 0,0, log toplamı sonlu.
  - Softmax: 0,5 / 0,5 ve 0,475 / 0,525.
  - Wilson: 30/30 → [88,6; 100,0], 27/30 → [74,4; 96,5], 1/30 → [0,6; 16,7].
  - McNemar: 0,031 ve 0,18.
  - Güç: 199.
  - Gradyan: w = 0 → 1,771 dört adımda; öğrenme oranı 1,1 ile w ≈ −3,22, kayıp 38,7.
- **OJS hücreleri.** Sandbox render'ında tarayıcıda açıldı. Kaydırıcı değiştikçe grafik ve metin güncelleniyor.

## Kaynaklar

- "Daha derine" bölümündeki 7 bağlantının hepsi 20.12.2026'da açıldı ve HTTP 200 döndü: MML Book, 3Blue1Brown doğrusal cebir, Seeing Theory, SLP3, NumPy başlangıç, SciPy `binomtest` ve ACL Anthology P18-1128.
- Metindeki atıflar (`@jurafsky2025slp`, `@dror2018hitchhikers`) var olan bib kayıtlarından.
- `tr/references.bib`'e bu ek için anahtar eklenmedi.

## Mülakat ve alıştırmalar

- Yok; ekler için zorunlu değil. Yönlendirme tablosunun "önce kendinize sorun" sütunu ve her kavramdaki "Küçük örnek" bu işi görüyor.

## Doğrulama

- `make check`: çıkış 0. Bu dosyaya ait satır yok.
- `qa_chapter.py Ek-B`: status_box False, method_note True, svg 2, deeper_links 7, deeper_groups 3, takeaways True, en_link True, todo 0, dash_per_1k 0,1.
- Sandbox render (Quarto 1.11.9): çıkış 0. Yalnız tek dosya render'ında beklenen dosyalar arası crossref uyarıları çıktı; atıf uyarısı yok. Sandbox silindi.
- SVG XML ayrıştırma: 2/2 başarılı (`xml.etree.ElementTree`).

## Bekleyen işler / doğrulanamayanlar

- SVG'ler koyu temada ayrıca ekran görüntüsüyle denetlenmedi. Renkler yalnız tema sınıflarından geliyor.
- Telefon genişliğinde OJS aracının yerleşimi elle denenmedi.

## Bağımlılıklar ve diğer bölümler için notlar

- Bölüm 2, 3, 6 ve 19'a kosinüs, koşullu olasılık ve logaritma için alt çapa eklenirse bu ekin yönlendirme tablosu oraya bağlanabilir.
- Bölüm 5 $\eta$'yı etiket gürültüsü oranı olarak kullanıyor. Gösterim tablosu bunu ayrı satırda veriyor; bölümün kendisinde değişiklik gerekmiyor.
- Bölüm 7'deki `içti` örneği (0,42 / 0,50 / 0,08) bu ekin açılışında kullanılıyor. Bölüm 7'de bu sayılar değişirse açılış da güncellenmeli.

## İngilizce baskıya aktarılacaklar (ENGLISH_SYNC)

| Bölüm ve çapa | Yeni öğrenme hedefi | TR örneği | EN için korunacak ilişki | Yeniden ölçülecek sayı | Görsel ve test |
|:--|:--|:--|:--|:--|:--|
| B `#sec-matematik-yonlendirme` | Okur takıldığı ifadeden maddeye ve geri bölüme gider | dokuz satırlık tablo | İfade → soru → madde → bölüm sırası | yok | tablo |
| B `#sec-matematik-kosinus` | Kosinüs yalnız yöne bakar; sıfır vektör tanımsız | (1,2), (2,4), (2,1) | Aynı yön, farklı uzunluk = 1 | yok, dilden bağımsız | SVG 1 + kod |
| B `#sec-matematik-agirlikli` | Ağırlıklı ortalama uçların dışına çıkamaz | 2 ve 8; 5 ve 6,5; 9,5 için negatif ağırlık | Attention çıktısıyla bağ | yok | SVG 2 + kod |
| B `#sec-matematik-softmax` | Eşit puan → eşit pay; sıcaklık dağılımı düzleştirir | 0,5 / 0,5; 0,475 / 0,525 | Araçtaki varsayılan SVG 2'ye bağlanıyor | yok | OJS aracı |
| B `#sec-matematik-cikarim` | Aynı doğruluk, farklı kanıt (McNemar) | b=0, c=6 → 0,031; b=4, c=10 → 0,18 | Uyuşmazlıkların yönü | yok | kod |
| B `#sec-gosterim` | Bir sembolün her anlamı ayrı satırda | $n$, $K$, $\theta$, $\eta$, $V$ | $\eta$'nın Bölüm 5'teki ikinci anlamı EN'de de var mı, kontrol | yok | tablo |

## Sözlük ihtiyaçları (glossary.csv'ye önerilen terimler)

- Yok. Kullanılan terimler sözlükte var: kosinüs benzerliği, düzleştirme, perplexity ◆, gradyan inişi.
- "Ağırlıklı ortalama", "koşullu olasılık" ve "güven aralığı" genel matematik terimleri; sözlüğe eklenmesini önermiyorum.
