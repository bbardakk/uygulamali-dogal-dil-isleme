import hashlib, json, sys
from collections import Counter

ham = json.load(open(sys.argv[1]))


def payload(m):
    cagrilar = m.get("tool_calls") or []
    out = []
    for c in cagrilar:
        f = c.get("function", {})
        out.append({"name": f.get("name"), "arguments": f.get("arguments")})
    return out


gruplar = {}
for r in ham:
    gruplar.setdefault((r["gorev"], r["temp"], r["seed"]), []).append(r)

print(f"{'gorev':>8} {'temp':>5} {'seed':>5} {'arac':>5} {'ozdes':>6} {'kod':>4} {'neden':>6} {'hash':>5}")
for (g, t, s), rs in gruplar.items():
    pls = [payload(r["mesaj"]) for r in rs]
    arac = sum(1 for p in pls if p)
    ozdes = len({json.dumps(p, sort_keys=True, ensure_ascii=False) for p in pls}) == 1
    args = [p[0]["arguments"] for p in pls if p]
    kod = len({a.get("kod") for a in args})
    neden = len({a.get("neden") for a in args})
    hashes = len({hashlib.sha256(json.dumps(a, sort_keys=True, ensure_ascii=False).encode()).hexdigest() for a in args})
    print(f"{g:>8} {t:>5} {str(s):>5} {arac:>5} {str(ozdes):>6} {kod:>4} {neden:>6} {hashes:>5}")

print()
for (g, t, s), rs in gruplar.items():
    if t == 0.7 or g == "serbest":
        print("==", g, t, s)
        c = Counter()
        for r in rs:
            p = payload(r["mesaj"])
            if p:
                c[json.dumps(p[0]["arguments"], ensure_ascii=False, sort_keys=True)] += 1
            else:
                c["(araç çağrısı yok) " + (r["mesaj"].get("content") or "")[:80]] += 1
        for k, v in c.most_common():
            print(f"  {v}x {k}")
