# Bölüm 35 yeniden koşusu: ön kayda (onkayit.md) göre sırayla koşar.
# Kullanım: python run.py smoke | main
import json, re, sys, time, urllib.request, os
from suite import suit_uret, prompt_metni

URL = "http://localhost:11434/api/chat"
MODEL = "qwen2.5:7b"
ALANLAR = ["order_id", "day", "month", "city", "amount"]


def cagir(metin, seed, temperature=0.7):
    govde = {"model": MODEL, "messages": [{"role": "user", "content": metin}],
             "stream": False,
             "options": {"temperature": temperature, "seed": seed, "num_predict": 160}}
    req = urllib.request.Request(URL, data=json.dumps(govde).encode(),
                                 headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=300) as r:
        return json.loads(r.read())["message"]["content"]


def ayristir(cikti):
    """Önce katı JSON; olmazsa satır satır '"anahtar": değer' yedeği (v2).
    İkinci değer, ayrıştırma yolunu döndürür: 'json', 'yedek' ya da None."""
    m = re.search(r"\{.*\}", cikti, flags=re.S)
    if m:
        try:
            d = json.loads(m.group(0))
            if isinstance(d, dict):
                return d, "json"
        except json.JSONDecodeError:
            pass
    d = {}
    for a in ALANLAR:
        mm = re.search(r'"%s"\s*:\s*(?:"([^"\n]*)"|([^\n]*?))\s*,?\s*$' % a, cikti, flags=re.M)
        if mm:
            d[a] = mm.group(1) if mm.group(1) is not None else mm.group(2)
    return (d, "yedek") if d else (None, None)


def puanla(d, beklenen):
    if d is None:
        return {a: False for a in ALANLAR}, {a: None for a in ALANLAR}
    tahmin = {a: (None if d.get(a) is None else str(d.get(a)).strip()) for a in ALANLAR}
    return {a: tahmin[a] == beklenen[a] for a in ALANLAR}, tahmin


def main():
    maddeler = suit_uret()
    cikis = "results.jsonl"
    yapilan = set()
    if os.path.exists(cikis):
        for satir in open(cikis, encoding="utf-8"):
            x = json.loads(satir)
            yapilan.add((x["kosu"], x["id"]))
    plan = []
    for r in range(1, 6):
        plan += [("A", f"t{r}", r), ("A", f"a{r}", r + 5), ("B", f"b{r}", r), ("C", f"c{r}", r)]
    t0 = time.time()
    with open(cikis, "a", encoding="utf-8") as f:
        for surum, kosu, r in plan:
            for i, m in enumerate(maddeler):
                if (kosu, m["id"]) in yapilan:
                    continue
                seed = 1000 * r + i
                cikti = cagir(prompt_metni(surum, m["metin"]), seed)
                d, yol = ayristir(cikti)
                dogru, tahmin = puanla(d, m["beklenen"])
                f.write(json.dumps({"surum": surum, "kosu": kosu, "id": m["id"], "sablon": m["sablon"],
                                    "seed": seed, "ham": cikti, "ayristi": d is not None, "yol": yol,
                                    "tahmin": tahmin, "dogru": dogru}, ensure_ascii=False) + "\n")
                f.flush()
            print(kosu, "bitti", round(time.time() - t0), "s", flush=True)


def smoke():
    from suite import SABLONLAR, SEHIRLER, AYLAR, tutar_bicimle
    import random
    rng = random.Random(99)
    for k in range(3):
        s = SEHIRLER[rng.randrange(len(SEHIRLER))]
        metin = SABLONLAR[k].format(day=rng.randint(1, 28), month=AYLAR[rng.randrange(12)],
                                    code=f"TR-{rng.randint(1000, 9999)}",
                                    amount=tutar_bicimle(rng.randint(100, 9999), 50),
                                    city_e=s[1], city_de=s[2], city_den=s[3])
        cikti = cagir(prompt_metni("A", metin), 1, temperature=0.7)
        print(repr(cikti), "->", ayristir(cikti))


if __name__ == "__main__":
    {"smoke": smoke, "main": main}[sys.argv[1]]()
