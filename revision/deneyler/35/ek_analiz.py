# Ön kayıtta OLMAYAN, sonuçlar görüldükten sonra yazılmış betimleyici ek analiz.
import json, collections, re
import numpy as np

ALANLAR = ["order_id", "day", "month", "city", "amount"]
rows = [json.loads(l) for l in open("results.jsonl", encoding="utf-8")]
suite = {json.loads(l)["id"]: json.loads(l) for l in open("suite.jsonl", encoding="utf-8")}
K = collections.defaultdict(list)
for r in rows:
    K[r["kosu"]].append(r)
G = {"A taban": "t", "A yeni": "a", "B": "b", "C": "c"}

print("katı JSON dışı yol:", collections.Counter(r["yol"] for r in rows), "ayrışmayan:", sum(not r["ayristi"] for r in rows))

for g, p in G.items():
    rs = [r for i in range(1, 6) for r in K[f"{p}{i}"]]
    c = collections.Counter()
    for r in rs:
        if r["dogru"]["amount"]:
            continue
        want = suite[r["id"]]["beklenen"]["amount"]; got = r["tahmin"]["amount"] or ""
        if got.replace(".", "") == want.replace(".", ""):
            c["binlik noktası düşmüş"] += 1
        else:
            c["başka"] += 1
    per = {a: np.mean([sum(r["dogru"][a] for r in K[f"{p}{i}"]) for i in range(1, 6)]) for a in ALANLAR}
    print(f"{g}: alan ort {per} | amount hataları (25 koşu değil, 5 koşu toplamı) {dict(c)}")

# A/A: iki beşli grubun ortalama farkı; koşu etiketleri karıştırılarak permütasyon (post hoc)
ta = np.array([100 * sum(sum(r["dogru"].values()) for r in K[f"t{i}"]) / 500 for i in range(1, 6)])
aa = np.array([100 * sum(sum(r["dogru"].values()) for r in K[f"a{i}"]) / 500 for i in range(1, 6)])
both = np.concatenate([ta, aa]); obs = aa.mean() - ta.mean()
import itertools
cnt = tot = 0
for idx in itertools.combinations(range(10), 5):
    m = np.zeros(10, bool); m[list(idx)] = True
    d = both[m].mean() - both[~m].mean(); tot += 1
    cnt += abs(d) >= abs(obs) - 1e-12
print(f"A/A: taban {ta} ort {ta.mean():.2f} sd {ta.std(ddof=1):.2f}; yeni {aa} ort {aa.mean():.2f} sd {aa.std(ddof=1):.2f}; fark {obs:+.2f}; kesin permütasyon p = {cnt}/{tot} = {cnt/tot:.3f}")
print(f"A'nın on koşusu: aralık {both.min():.2f}-{both.max():.2f}, sd {both.std(ddof=1):.2f}")

# day sızıntısı: yanlış day, tutarın baştaki rakamları mı (analyze.py ile aynı ölçüt), grup başına
for g, p in G.items():
    y = s = 0
    for i in range(1, 6):
        for r in K[f"{p}{i}"]:
            if not r["dogru"]["day"]:
                y += 1
                got = r["tahmin"]["day"] or ""
                amt = re.sub(r"\D", "", suite[r["id"]]["beklenen"]["amount"])
                s += bool(got) and amt.startswith(got)
    print(f"{g}: yanlış day {y}, tutar sızıntısı {s}")
