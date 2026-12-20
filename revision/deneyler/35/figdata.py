# Şekil ve OJS aracı için koşu düzeyinde veri (yalnız results.jsonl'dan; ön kayıttaki kurallar).
import json, collections, statistics as st

ALANLAR = ["order_id", "day", "month", "city", "amount"]
rows = [json.loads(l) for l in open("results.jsonl", encoding="utf-8")]
K = collections.OrderedDict()
for r in rows:
    K.setdefault(r["kosu"], []).append(r)

def ozet(rs):
    return {"alan": round(100 * sum(sum(r["dogru"].values()) for r in rs) / (5 * len(rs)), 2),
            "tam": sum(all(r["dogru"].values()) for r in rs),
            "per": {a: sum(r["dogru"][a] for r in rs) for a in ALANLAR},
            "json_hata": sum(r["yol"] != "json" for r in rs)}

G = {"t": "A taban", "a": "A yeni", "b": "B", "c": "C"}
out = {}
for p, ad in G.items():
    out[ad] = [ozet(K[f"{p}{i}"]) for i in range(1, 6)]
taban = round(st.mean(x["alan"] for x in out["A taban"]), 3)
taban_per = {a: st.mean(x["per"][a] for x in out["A taban"]) for a in ALANLAR}
for ad in ("A yeni", "B", "C"):
    for x in out[ad]:
        x["kritik"] = [a for a in ALANLAR if taban_per[a] - x["per"][a] > 5]
print(json.dumps({"taban": taban, "taban_per": taban_per, "kosular": out}, ensure_ascii=False))
