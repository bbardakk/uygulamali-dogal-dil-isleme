# Ön kayda göre analiz (onkayit.md). Çıktı: özet tablo + karar sayıları + eşleştirilmiş testler.
import json, collections, re
import numpy as np
from scipy import stats

ALANLAR = ["order_id", "day", "month", "city", "amount"]
rows = [json.loads(l) for l in open("results.jsonl", encoding="utf-8")]
kosular = collections.OrderedDict()
for r in rows:
    kosular.setdefault(r["kosu"], []).append(r)

def ozet(rs):
    alan = sum(sum(r["dogru"].values()) for r in rs)            # /500
    tam = sum(all(r["dogru"].values()) for r in rs)              # /100
    per = {a: sum(r["dogru"][a] for r in rs) for a in ALANLAR}   # /100
    ayr = sum(not r["ayristi"] for r in rs)
    return {"alan": 100 * alan / (5 * len(rs)), "tam": 100 * tam / len(rs), "per": per, "ayrismadi": ayr, "n": len(rs)}

S = {k: ozet(v) for k, v in kosular.items()}
gruplar = {"A taban": [f"t{i}" for i in range(1, 6)], "A yeni": [f"a{i}" for i in range(1, 6)],
           "B": [f"b{i}" for i in range(1, 6)], "C": [f"c{i}" for i in range(1, 6)]}
for g, ks in gruplar.items():
    al = [S[k]["alan"] for k in ks]; tm = [S[k]["tam"] for k in ks]
    print(f"{g:8s} alan {' '.join(f'{x:6.2f}' for x in al)} | ort {np.mean(al):6.2f} sd {np.std(al, ddof=1):.2f} | "
          f"tam {' '.join(f'{x:4.0f}' for x in tm)} | ort {np.mean(tm):5.1f} sd {np.std(tm, ddof=1):.2f}")
    print("         alan başına doğru (100'de):", {a: [S[k]['per'][a] for k in ks] for a in ALANLAR},
          "ayrışmayan:", [S[k]["ayrismadi"] for k in ks])

taban = np.mean([S[k]["alan"] for k in gruplar["A taban"]])
taban_alan = {a: np.mean([S[k]["per"][a] for k in gruplar["A taban"]]) for a in ALANLAR}
print(f"\nTaban alan doğruluğu {taban:.3f}; sınır {taban - 1.0:.3f}")
print("Taban alan ortalamaları:", {a: round(v, 1) for a, v in taban_alan.items()})
for g in ("A yeni", "B", "C"):
    kararlar = []
    for k in gruplar[g]:
        dus = taban - S[k]["alan"]
        kritik = [a for a in ALANLAR if taban_alan[a] - S[k]["per"][a] > 5]
        engel = dus > 1.0 or bool(kritik)
        kararlar.append(engel)
        print(f"  {g:7s} {k}: alan {S[k]['alan']:.2f} düşüş {dus:+.2f} toplam_kurali={dus > 1.0} kritik={kritik} -> {'ENGELLE' if engel else 'geçer'}")
    print(f"  {g}: engellenen {sum(kararlar)}/5 -> sürüm {'DURDUR' if sum(kararlar) >= 3 else 'GEÇER'}")

# eşleştirilmiş: madde başına beş koşudaki tam eşleşme oranı
def madde_orani(ks, olcu="tam"):
    d = collections.defaultdict(list)
    for k in ks:
        for r in kosular[k]:
            d[r["id"]].append(all(r["dogru"].values()) if olcu == "tam" else sum(r["dogru"].values()) / 5)
    return {i: np.mean(v) for i, v in d.items()}

base_t = madde_orani(gruplar["A taban"]); base_f = madde_orani(gruplar["A taban"], "alan")
ids = sorted(base_t)
for g in ("A yeni", "B", "C"):
    ct = madde_orani(gruplar[g]); cf = madde_orani(gruplar[g], "alan")
    diff = np.array([ct[i] - base_t[i] for i in ids])
    up, down = int((diff > 0).sum()), int((diff < 0).sum())
    p_sign = stats.binomtest(min(up, down), up + down, 0.5).pvalue if up + down else 1.0
    fd = np.array([cf[i] - base_f[i] for i in ids])
    rng = np.random.default_rng(35)
    boots = [fd[rng.integers(0, len(ids), len(ids))].mean() for _ in range(10000)]
    lo, hi = np.percentile(boots, [2.5, 97.5])
    # McNemar t1 vs ilk aday koşusu, tam eşleşme
    k1 = gruplar[g][0]
    t1 = {r["id"]: all(r["dogru"].values()) for r in kosular["t1"]}
    c1 = {r["id"]: all(r["dogru"].values()) for r in kosular[k1]}
    b = sum(t1[i] and not c1[i] for i in ids); c = sum(c1[i] and not t1[i] for i in ids)
    p_mc = stats.binomtest(min(b, c), b + c, 0.5).pvalue if b + c else 1.0
    print(f"\n{g} vs A taban: tam eşleşmede madde: aday daha iyi {up}, daha kötü {down}, işaret testi p={p_sign:.2g}")
    print(f"   alan doğruluğu farkı (puan) {100*fd.mean():+.2f}, madde bootstrap %95 [{100*lo:+.2f}, {100*hi:+.2f}]")
    print(f"   McNemar t1 vs {k1}: yalnız taban doğru {b}, yalnız aday doğru {c}, p={p_mc:.2g}")

# betimleyici: yanlış day değerleri tutarın baştaki rakamları mı?
print()
suite = {json.loads(l)["id"]: json.loads(l) for l in open("suite.jsonl", encoding="utf-8")}
for g, ks in gruplar.items():
    yanlis = sizinti = 0
    for k in ks:
        for r in kosular[k]:
            if r["ayristi"] and not r["dogru"]["day"]:
                yanlis += 1
                got = r["tahmin"]["day"] or ""
                amt = re.sub(r"\D", "", suite[r["id"]]["beklenen"]["amount"])
                if got and amt.startswith(got):
                    sizinti += 1
    print(f"{g}: yanlış day {yanlis} (5 koşuda), tutarın baştaki rakamları {sizinti}")
