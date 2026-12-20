"""tr/index.qmd'deki ⚡ işaretlerini bölümdeki OJS hücrelerine göre ayarlar.

⚡ = bölüm tarayıcıda çalışan en az bir etkileşimli araç (```{ojs} hücresi) içerir.
Kullanım: python3 set_lightning.py <repo kökü>   (değişen satırları yazdırır)
"""
import re
import sys
from pathlib import Path

root = Path(sys.argv[1])
idx = root / "tr" / "index.qmd"
text = idx.read_text(encoding="utf-8")
out = []
for line in text.splitlines(keepends=True):
    m = re.search(r'<a href="chapters/([0-9]{2}-[a-z0-9-]+)\.html">(.*?)</a>', line)
    if m:
        qmd = root / "tr" / "chapters" / f"{m.group(1)}.qmd"
        has_ojs = bool(re.search(r"^```\{ojs\}", qmd.read_text(encoding="utf-8"), re.M))
        label = m.group(2).rstrip()
        bare = label.removesuffix("⚡").rstrip()
        new = f"{bare} ⚡" if has_ojs else bare
        if new != label:
            print(f"{m.group(1)}: {label!r} -> {new!r}")
            line = line.replace(f">{m.group(2)}</a>", f">{new}</a>")
    out.append(line)
idx.write_text("".join(out), encoding="utf-8")
