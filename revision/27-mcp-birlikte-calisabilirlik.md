# 27 · MCP ve Ajan Birlikte Çalışabilirliği

**Türkçe revizyon talimatı · P1**  
[Yayımlanmış sayfa](https://bbardakk.github.io/uygulamali-dogal-dil-isleme/tr/chapters/27-mcp-birlikte-calisabilirlik.html) · [Quarto kaynağı](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/27-mcp-birlikte-calisabilirlik.qmd#L1) · İncelenen dosya sürümü `5eff8d3f2d`

Yalnız `tr/chapters/27-mcp-birlikte-calisabilirlik.qmd` üzerinde Türkçe revizyon yap. Önce güncel kaynağı aç. Satırlar kaydıysa başlık ve çapa üzerinden eşleştir. İngilizce metni değiştirme. Kaynağa erişemiyorsan bu notlardan ölçüm veya özgün pasaj uydurma. Düzenlenmiş Quarto metnini ve kısa değişiklik dökümünü teslim et.

## 1. Okur neyi yapabilmeli?

Ortak arayüzün hangi entegrasyon işini azalttığını açıklar. Ana okur bilgisayar mühendisliği öğrencisi veya uygulayıcı. Konuya başka bir alandan gelen okur da ilk örneği istatistik dersi almadan izleyebilmeli.

**Mevcut metne ilişkin karar** · N×M hesabını basitleştirici varsayım olarak sun. Host, istemci, sunucu ve asıl veri kaynağını oda sorgusuyla ayır. 2026-07-28 şartname bağlantısını ve kullanılan SDK sürümünü ayrı belirt. Dosya sistemi araçlarının tanım maliyetini bütün sunuculara genelleme.

### Önerilen açılış

> Kütüphanenin boş oda aramasını iki farklı asistan kullanacak. Her uygulama için baştan bağlayıcı yazmak yerine ortak bir arayüzde hangi bilgileri paylaşmaları gerekir?

**Başlık düzeltmesi** · [L148](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/27-mcp-birlikte-calisabilirlik.qmd#L148) “Bir sunucunun sunduğu ve bir client'ın karşılığında sunduğu” → **İstemci ve sunucu hangi bilgileri paylaşır?**

## 2. Ana metni bu sırayla kur

Satırlar mevcut kaynak dosyasını gösterir. Tabloyu yukarıdan aşağıya izle. Önce örneğe karar verdir, sonra kavramı adlandır. Her adımda yalnız bir yeni karar ekle.

| Sıra | Satırlar | Mevcut alt başlık | Yapılacak düzenleme |
|---:|---|---|---|
| 1 | [28–147](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/27-mcp-birlikte-calisabilirlik.qmd#L28-L147) | MCP'nin çözdüğü problem | İki uygulama ve iki kaynak çiz |
| 2 | [148–273](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/27-mcp-birlikte-calisabilirlik.qmd#L148-L273) | Bir sunucunun sunduğu ve bir client'ın karşılığında sunduğu | Araç listesini ve tek çağrıyı izle |
| 3 | [417–593](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/27-mcp-birlikte-calisabilirlik.qmd#L417-L593) | Sunucu kurmak | Salt okunur sahte hizmet ver |
| 4 | [594–650](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/27-mcp-birlikte-calisabilirlik.qmd#L594-L650) | Güvenlik: açıklama bir saldırı yüzeyidir | Yetki sınırını göster |
| 5 | [651–746](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/27-mcp-birlikte-calisabilirlik.qmd#L651-L746) | Neye mal olduğu, ölçülmüş hâliyle | Tanım maliyetini hesapla |
| 6 | [747–788](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/27-mcp-birlikte-calisabilirlik.qmd#L747-L788) | MCP, A2A değildir | A2A ayrımını bir soruyla bitir |

### Ayrıntıları yerleştir

| Satırlar | Mevcut alt başlık | Koru, kısalt veya taşı |
|---|---|---|
| [274–416](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/27-mcp-birlikte-calisabilirlik.qmd#L274-L416) | İletişim katmanı: durumsuz istekler ve değişimin nedeni | Revizyon farklarını tarihli kutuya taşı |
| [942–971](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/27-mcp-birlikte-calisabilirlik.qmd#L942-L971) | 2026 alet çantası | SDK bağlantılarını resmî kaynakla sınırla |
| [972–1033](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/27-mcp-birlikte-calisabilirlik.qmd#L972-L1033) | Lab: bir sunucu kurun, sonra ona saldırın | Laboratuvarı yerel izin ve hatalı girdi testleriyle sınırla |

## 3. Görseli bir soruyu yanıtlayacak biçimde tasarla

Host kutusunun içinde istemci, dışında sunucu ve takvim olsun. Araç keşfi ile oda sorgusunu iki farklı ok dizisiyle göster. Modelin doğrudan sisteme bağlandığı izlenimini önle. Yetki kararının verildiği yeri işaretle.

**Mevcut şekillerle ilişki** · [L77](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/27-mcp-birlikte-calisabilirlik.qmd#L77) Sunucu host'un modeliyle doğrudan konuşmaz — host aralarında durur. Aynı soruyu yanıtlayan şekli yerinde iyileştir. Yeni şekil gerekiyorsa mevcut figür numaralarını ve bağlantılarını koru.

Ölçü ve etiketler okunur kalsın. Şemayı SVG, veri grafiğini hesaplanan değerlerle üret. Rengi tek ayırt edici işaret yapma. Dar ekranda ve koyu temada sınayıp görselin sonucunu Türkçe alternatif metinle aktar.

## 4. Kısa uygulama · Bağlantı varsayımını tartışın

Mevcut Python blokları → [477–502](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/27-mcp-birlikte-calisabilirlik.qmd#L477-L502), [533–545](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/27-mcp-birlikte-calisabilirlik.qmd#L533-L545). Girdi hazırlığını bir kez göster. Aynı işlemi tekrarlayan blokları ana metinden uygulamaya taşı.

Aşağıdaki bağımsız Python örneği temsili verilerle çalıştırıldı. Kitaptaki deneylerin yerine geçmez. Okurdan çıktıyı görmeden önce tahmin iste.

```python
for apps, sources in [(1, 2), (2, 2), (4, 5)]:
    print(apps * sources, apps + sources)
```

Beklenen çıktı

```text
2 3
4 4
20 9
```

İlk değer özel çift sayısı, ikincisi ideal ortak arayüzde uygulama ve kaynak bileşeni sayısı. Bunlar iş günü veya açık bağlantı sayısı değildir.

## 5. Mülakat ve saha kararı

Mevcut [mülakat kısmını](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/27-mcp-birlikte-calisabilirlik.qmd#L880) koru. İlk soruyu gündelik örnekle cevaplat. Son soruda adayın kararını değiştirecek bir karşı örnek iste. [L893](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/27-mcp-birlikte-calisabilirlik.qmd#L893) ve [L931](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/27-mcp-birlikte-calisabilirlik.qmd#L931) bu iki düzenlemenin başlangıç noktalarıdır. Benzer soru varsa yeni sürümüyle birleştir. Şirket atfı ekleme. Aşağıdaki iki soru bu revizyon için özgün olarak hazırlandı. Cevapları kitapta açılır kutuda ver.

**1. Tek uygulama ve tek API için MCP gerekir mi?**

İyi yanıtta aranacaklar → Yeniden kullanım ve uyumluluk yararını ek işletme yüküyle karşılaştırırım.

**2. Keşfedilen araç yetkili mi?**

İyi yanıtta aranacaklar → Listelenme, kullanıcı izni ve sunucu tarafındaki erişim denetimi farklıdır. Her çağrı kapsamıyla değerlendirilir.

### Bölüm sonu uygulaması

[Sezgi kontrollerinde](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/27-mcp-birlikte-calisabilirlik.qmd#L789) okura önce kararını yazdır. [Alıştırmalarda](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/27-mcp-birlikte-calisabilirlik.qmd#L1034) aşağıdaki görevi ekle veya aynı hedefli bir alıştırmayla birleştir.

**Görev** · İki uygulama ve iki kaynak için keşif ve çağrı sırasını çiz.

**Başarı ölçütü** · Uygulama istemciyi yönetir. Araç tanımı ve çalışma sonucu ayrı iletilir. Yetkilendirme ayrıca gösterilir.

**Bağlantı** · 28’e tek uygulamanın birden çok bileşen yönetmesiyle geç.

## 6. Okuru doğru kaynağa götür

[Daha derine](https://github.com/bbardakk/uygulamali-dogal-dil-isleme/blob/main/tr/chapters/27-mcp-birlikte-calisabilirlik.qmd#L1059) kısmının başında bu kısa rotayı ver. Her bağlantıyı ilgili kavramın ilk uygulamasından da erişilebilir kıl. Uzun kaynak listesini ikinci katmanda koru.

- [MCP · Specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) · Sabitlenmiş MCP şartnamesinde rollerin tanımını oku.
- [GitHub · modelcontextprotocol/python-sdk](https://github.com/modelcontextprotocol/python-sdk) · Resmî Python SDK’sında aynı revizyona uygun örneği seç.
- [A2A Protocol — Agent2Agent Protocol, an open standard for AI agent interoperability](https://a2a-protocol.org/) · A2A sayfasıyla iletişim taraflarını karşılaştır.

Metin içindeki dayanaklardan `@cve2025mcpremote`, `@schick2023toolformer`, `@qin2024toolllm` için kanıtladıkları iddiayı koru. Yeni atıf gerekiyorsa önce ortak `en/references.bib` içinde mevcut anahtarı ara. İngilizce sürüme dokunmadan gerekli eklemeleri teslim notunda öner.

## 7. Teslim kontrolü

- [ ] İlk okumada gerekli kavramları birer Türkçe cümleyle tanımladın. Formül varsa birimi, bir sayısal adımı ve koşulu yazdın. İleri ayrıntıyı açmadan görev çözülebiliyor.
- [ ] `#sec-mcp` ve kullanılan alt çapalar korunuyor. “Bölüm durumu” kutusundaki ölçüm kapsamı ve sürüm bilgisi yöntem notuna, dil bağlantısı sayfa sonuna taşındı.
- [ ] Yeni örnek, gerçek deney ve varsayım ayrı etiketlendi. Değişen girdiyle üretilen bütün sayılar yeniden hesaplandı veya açıkça bekleyen iş olarak ayrıldı.
- [ ] Kaynak depoda `make check` ve `quarto render tr` sonuçlarını, mobil görünümü ve değişen etkileşimleri raporla. Yapmadığın kontrolü geçti diye işaretleme. Ortak sözlük ve İngilizce eşleme ihtiyaçlarını ayrı listele.
