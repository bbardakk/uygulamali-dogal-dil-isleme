# Deney kaydı B'nin özet tablosu: ham_iade.json'daki 72 yanıttan (yeni model çağrısı yok)
import hashlib, json, sys
from collections import Counter

ham = json.load(open(sys.argv[1]))
gruplar = {}
for r in ham:
    gruplar.setdefault((r["gorev"], r["temp"], r["seed"]), []).append(r)

def arguman(r):
    c = r["mesaj"].get("tool_calls") or []
    return c[0]["function"]["arguments"] if c else None

print(f"{'görev':>8} {'temp':>5} {'seed':>5} {'çağrı':>6} {'özdeş':>6} {'kod':>4} {'neden':>6} {'hash':>5}")
for (g, t, s), rs in gruplar.items():
    args = [arguman(r) for r in rs]
    var = [a for a in args if a is not None]
    ozdes = len({json.dumps(a, sort_keys=True, ensure_ascii=False) for a in args}) == 1
    h = {hashlib.sha256(json.dumps(a, sort_keys=True, ensure_ascii=False).encode()).hexdigest() for a in var}
    print(f"{g:>8} {t:>5} {str(s):>5} {len(var):>6} {str(ozdes):>6} "
          f"{len({a['kod'] for a in var}):>4} {len({a['neden'] for a in var}):>6} {len(h):>5}")
print()
for a, n in Counter(arguman(r)["neden"] for r in gruplar[("gevsek", 0.7, None)]).most_common():
    print(f"  {n}x  {a}")
