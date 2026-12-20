# Bölüm 35 yeniden koşusu: beş şablonlu 100 mesajlık süit ve üç prompt.
# Özgün deneyin şablon üreticisi yayımlanmadı; bu, aynı tarife göre
# (beş şablon, beş alan: sipariş kodu, gün, ay, şehir, tutar) yeniden kurulmuş bir süittir.
import json, random

AYLAR = ["Ocak", "Şubat", "Mart", "Nisan", "Mayıs", "Haziran", "Temmuz",
         "Ağustos", "Eylül", "Ekim", "Kasım", "Aralık"]

# şehir: (yalın, yönelme -e, bulunma -de, ayrılma -den) elle yazıldı, ünlü uyumu hatası olmasın diye
SEHIRLER = [
    ("Ankara", "Ankara'ya", "Ankara'da", "Ankara'dan"),
    ("İzmir", "İzmir'e", "İzmir'de", "İzmir'den"),
    ("İstanbul", "İstanbul'a", "İstanbul'da", "İstanbul'dan"),
    ("Bursa", "Bursa'ya", "Bursa'da", "Bursa'dan"),
    ("Antalya", "Antalya'ya", "Antalya'da", "Antalya'dan"),
    ("Eskişehir", "Eskişehir'e", "Eskişehir'de", "Eskişehir'den"),
    ("Trabzon", "Trabzon'a", "Trabzon'da", "Trabzon'dan"),
    ("Konya", "Konya'ya", "Konya'da", "Konya'dan"),
    ("Gaziantep", "Gaziantep'e", "Gaziantep'te", "Gaziantep'ten"),
    ("Kayseri", "Kayseri'ye", "Kayseri'de", "Kayseri'den"),
]

SABLONLAR = [
    "Merhaba, {day} {month} tarihinde verdiğim {code} numaralı siparişin tutarı {amount} TL idi. Paket {city_e} gönderilecekti ama hâlâ gelmedi.",
    "{code} kodlu siparişim için {amount} TL ödedim. {day} {month} günü {city_de} teslim edilmiş görünüyor ama paket bende yok.",
    "{amount} TL tutarındaki {code} siparişimi {city_den} verdim; {day} {month} tarihinde kargoya verildiği yazıyor ama takip numarası çalışmıyor.",
    "{city_de} oturuyorum. {code} numaralı sipariş {day} {month} tarihinde gelecekti, {amount} TL ödedim ve iade istiyorum.",
    "Sipariş {code}, tutar {amount} TL. {day} {month} tarihinde {city_de} teslim edildi diyor ama ben teslim almadım.",
]


def tutar_bicimle(tl: int, kurus: int) -> str:
    """Türkçe biçim: binlik nokta, ondalık virgül (ör. 6.842,50)."""
    return f"{tl:,}".replace(",", ".") + f",{kurus:02d}"


def suit_uret(n=100, seed=35):
    rng = random.Random(seed)
    maddeler = []
    for i in range(n):
        s = SEHIRLER[rng.randrange(len(SEHIRLER))]
        gun = rng.randint(1, 28)
        ay = AYLAR[rng.randrange(12)]
        kod = f"TR-{rng.randint(1000, 9999)}"
        tutar = tutar_bicimle(rng.randint(100, 9999), rng.choice([0, 50, 90, 99]))
        sablon = i % len(SABLONLAR)
        metin = SABLONLAR[sablon].format(day=gun, month=ay, code=kod, amount=tutar,
                                         city_e=s[1], city_de=s[2], city_den=s[3])
        maddeler.append({"id": f"m{i:03d}", "sablon": sablon + 1, "metin": metin,
                         "beklenen": {"order_id": kod, "day": str(gun), "month": ay,
                                      "city": s[0], "amount": tutar}})
    return maddeler


GIRIS = "Aşağıdaki müşteri mesajından bilgileri çıkar. Kurallar:"
KURALLAR = [
    "- Çıktı yalnız tek bir JSON nesnesi olsun; anahtarlar sırasıyla order_id, day, month, city, amount ve bütün değerler çift tırnak içinde metin olsun. Açıklama yazma.",
    "- order_id: \"TR-\" ile başlayan sipariş kodu, mesajdaki gibi.",
    "- day: tarihteki gün, yalnız rakamla (ör. 7).",
    "- month: tarihteki ay adı, Türkçe ve ilk harfi büyük (ör. Mart).",
    "- city: şehir adı, eksiz yalın hâliyle (ör. \"İzmir'e\" yerine \"İzmir\").",
    "- amount: tutar, mesajdaki biçimiyle ve para birimi olmadan (ör. 1.289,50).",
]


def prompt_metni(surum: str, mesaj: str) -> str:
    if surum in ("A", "A2"):
        kurallar = KURALLAR
    elif surum == "B":  # city kuralı silindi, geri kalanı bayt bayt aynı
        kurallar = [k for k in KURALLAR if not k.startswith("- city:")]
    elif surum == "C":  # aynı altı kural, ters sırada
        kurallar = list(reversed(KURALLAR))
    else:
        raise ValueError(surum)
    return GIRIS + "\n" + "\n".join(kurallar) + "\n\nMesaj: " + mesaj


if __name__ == "__main__":
    m = suit_uret()
    with open("suite.jsonl", "w", encoding="utf-8") as f:
        for x in m:
            f.write(json.dumps(x, ensure_ascii=False) + "\n")
    for s in ("A", "B", "C"):
        with open(f"prompt_{s}.txt", "w", encoding="utf-8") as f:
            f.write(prompt_metni(s, "{MESAJ}"))
    print(len(m), "madde yazıldı")
    for x in m[:5]:
        print(x["metin"], "->", x["beklenen"])
