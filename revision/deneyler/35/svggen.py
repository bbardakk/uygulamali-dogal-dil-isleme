# Bölüm 35 şekli: özgün deney (A ham, B ve C yalnız ortalama) + yeniden koşu (hepsi ham).
# Değerler: özgün deneyin bölümde yazan sayıları ve results.jsonl'dan figdata.py çıktısı.
import json, subprocess, sys, math

d = json.loads(subprocess.check_output([sys.executable, "figdata.py"]))
TAB = d["taban"]; K = d["kosular"]

def tr(x, n=2):
    return f"{x:.{n}f}".replace(".", ",")

X0, X1 = 230, 742
out = []
def T(x, y, s, cls="t-sm"):
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" class="{cls}">{s}</text>')

def axis(y, lo, hi, step, sx, nd=0):
    out.append(f'<path d="M{X0},{y} H{X1}" class="ln-thin"/>')
    v = lo
    while v <= hi + 1e-9:
        x = sx(v)
        out.append(f'<path d="M{x:.1f},{y} v4" class="ln-thin"/>')
        T(x, y + 15, tr(v, nd), "t-xs t-muted t-mid")
        v += step

def dot(x, y, kind):
    if kind == "dolu":
        out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4.6" style="fill:var(--fig-accent);stroke:var(--fig-surface);stroke-width:1"/>')
    elif kind == "gri":
        out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4.6" style="fill:var(--fig-muted);stroke:var(--fig-surface);stroke-width:1"/>')
    elif kind == "elmas":
        out.append(f'<path d="M{x:.1f},{y-6:.1f} l6,6 l-6,6 l-6,-6 z" style="fill:var(--fig-surface);stroke:var(--fig-ink);stroke-width:1.4"/>')

def kritik(x, y):
    # renkten bağımsız işaret: noktanın üstünde içi boş üçgen
    out.append(f'<path d="M{x:.1f},{y-17:.1f} l5,9 h-10 z" style="fill:none;stroke:var(--fig-ink);stroke-width:1.3"/>')

def rows_dots(vals, y, sx, kind, flags=None):
    seen = {}
    for i, v in enumerate(vals):
        k = round(v, 2); n = seen.get(k, 0); seen[k] = n + 1
        yy = y + (0 if n == 0 else (7 if n % 2 else -7) * math.ceil(n / 2))
        x = sx(v)
        dot(x, yy, kind)
        if flags and flags[i]:
            kritik(x, y)

W = 760
# ---------- panel 1: özgün deney
y = 18
T(8, y, "ÖZGÜN DENEY · 0,7 SICAKLIK · ALAN DOĞRULUĞU, 500 ALAN KARARI ÜZERİNDEN (%)", "t-xs t-muted t-b")
lo1, hi1 = 78, 98
sx1 = lambda v: X0 + (v - lo1) / (hi1 - lo1) * (X1 - X0)
A = [95.4, 95.4, 95.6, 95.8, 96.0]; tabA = 95.64
r = [y + 34, y + 68, y + 102]
T(8, r[0] - 2, "A, değişmeyen sürüm", "t-sm t-b"); T(8, r[0] + 11, "beş koşu, ölçüm", "t-xs t-muted")
T(8, r[1] - 2, "C, kurallar yer değişti", "t-sm t-b"); T(8, r[1] + 11, "yalnız ortalama yayımlandı", "t-xs t-muted")
T(8, r[2] - 2, "B, bir kural silindi", "t-sm t-b"); T(8, r[2] + 11, "yalnız ortalama yayımlandı", "t-xs t-muted")
xs = sx1(tabA - 1.0)
out.append(f'<path d="M{xs:.1f},{y+12} V{r[2]+16}" class="ln-rose" style="stroke-dasharray:5 4"/>')
T(xs - 6, y + 14, f"karar sınırı {tr(tabA-1.0)} (taban {tr(tabA)} − 1,0)", "t-xs t-rose t-end")
rows_dots(A, r[0], sx1, "dolu")
T(sx1(96.3), r[0] + 19, "aralık 0,60", "t-xs t-muted t-mid")
dot(sx1(92.24), r[1], "elmas"); kritik(sx1(92.24), r[1]); T(sx1(92.24) - 10, r[1] + 4, "92,24 · day 91 → 74", "t-xs t-mono t-end")
dot(sx1(79.80), r[2], "elmas"); kritik(sx1(79.80), r[2]); T(sx1(79.80) + 10, r[2] + 4, "79,80 · city 100 → 29", "t-xs t-mono")
ya = r[2] + 26
axis(ya, lo1, hi1, 2, sx1)

# ---------- panel 2: yeniden koşu
y2 = ya + 46
T(8, y2, "EŞLEŞTİRİLMİŞ YENİDEN KOŞU · 20 ARALIK 2026 · AYNI ÖLÇÜ, YENİDEN KURULMUŞ SÜİT", "t-xs t-muted t-b")
allv = [x["alan"] for g in K.values() for x in g]
lo2 = math.floor(min(allv + [TAB - 1.0]) - 0.5); hi2 = math.ceil(max(allv) + 0.5)
sx2 = lambda v: X0 + (v - lo2) / (hi2 - lo2) * (X1 - X0)
rows = [("A taban", "A, taban", "t1–t5, sınırın dayanağı", "gri"),
        ("A yeni", "A, değişmeyen sürüm", "a1–a5, A/A koşuları", "dolu"),
        ("C", "C, kurallar yer değişti", "c1–c5", "dolu"),
        ("B", "B, bir kural silindi", "b1–b5", "dolu")]
rr = [y2 + 34 + 34 * i for i in range(4)]
xs2 = sx2(TAB - 1.0)
out.append(f'<path d="M{xs2:.1f},{y2+12} V{rr[-1]+16}" class="ln-rose" style="stroke-dasharray:5 4"/>')
T(xs2 + 6, y2 + 14, f"karar sınırı {tr(TAB-1.0)} (taban {tr(TAB)} − 1,0)", "t-xs t-rose")
for (key, a, b, kind), yy in zip(rows, rr):
    T(8, yy - 2, a, "t-sm t-b"); T(8, yy + 11, b, "t-xs t-muted")
    vals = [x["alan"] for x in K[key]]
    flags = [bool(x.get("kritik")) for x in K[key]]
    rows_dots(vals, yy, sx2, kind, flags)
ya2 = rr[-1] + 26
axis(ya2, lo2, hi2, 1, sx2)

# ---------- açıklama
yl = ya2 + 40
dot(14, yl - 4, "dolu"); T(24, yl, "bir koşu", "t-xs")
dot(94, yl - 4, "elmas"); T(104, yl, "beş koşunun ortalaması", "t-xs")
kritik(232, yl + 9); T(244, yl, "bir alanda tabandan 5'ten fazla düşüş (kritik alan kuralı)", "t-xs")
out.append(f'<path d="M560,{yl-4} h22" class="ln-rose" style="stroke-dasharray:5 4"/>'); T(588, yl, "taban − 1,0 puan", "t-xs")
H = yl + 14
print(H)
open("fig_body.svg", "w").write("\n".join(out))
