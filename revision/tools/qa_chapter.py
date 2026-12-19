#!/usr/bin/env python3
"""Türkçe bölüm revizyonu için yapısal kalite denetimi (tavsiye niteliğinde).

Kullanım:
    python3 revision/tools/qa_chapter.py                 # tüm bölümler + ekler
    python3 revision/tools/qa_chapter.py 01 02 Ek-C      # seçilenler
    python3 revision/tools/qa_chapter.py --md            # Markdown tablo

Denetlenenler:
  - "Bölüm durumu" kutusu kaldı mı (kaldırılmış olmalı)
  - Standart bölüm sonu bileşenleri var mı
  - Mülakat sorusu sayısı (açılır kutu olarak)
  - Daha derine kısmındaki bağlantı sayısı ve üç grup başlığı
  - Elle yazılmış SVG'ler iyi biçimli XML mi
  - Kalan endüstriyel/sektörel örnek kelimeleri
  - TODO / placeholder kalıntıları (HTML yorumları hariç)
  - Yapay üslup göstergeleri: 1000 kelimede uzun tire, "X değil, Y" kalıbı
"""

from __future__ import annotations

import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
TR = ROOT / "tr"

APPX = {
    "Ek-A": "a-kurulum", "Ek-B": "b-matematik", "Ek-C": "c-sozluk",
    "Ek-D": "d-bitirme-projesi", "Ek-E": "e-ders-plani", "Ek-F": "f-turkce-kaynaklar",
}

DOMAIN_RE = re.compile(
    r"şişecam|pompa|vana|salmastra|bakım kayd|fabrika|fırın|cam endüstri|vardiya|"
    r"üretim hattı|kimya tesis|P-101|ihale|tedarikçi teklif",
    re.IGNORECASE,
)
TODO_RE = re.compile(r"\bTODO\b|placeholder|buraya görsel|yer tutucu", re.IGNORECASE)
NOT_BUT_RE = re.compile(r"\bdeğil[,;—–-]\s", re.IGNORECASE)


def strip_comments(text: str) -> str:
    return re.sub(r"<!--.*?-->", "", text, flags=re.S)


def files(selected: list[str]) -> list[tuple[str, Path]]:
    out = []
    for p in sorted((TR / "chapters").glob("*.qmd")):
        key = p.name[:2]
        if not selected or key in selected:
            out.append((key, p))
    for key, stem in APPX.items():
        if not selected or key in selected:
            out.append((key, TR / "appendices" / f"{stem}.qmd"))
    return out


def section(text: str, title_re: str) -> str:
    m = re.search(rf"^## {title_re}.*$", text, flags=re.M)
    if not m:
        return ""
    rest = text[m.end():]
    n = re.search(r"^## (?!\d)", rest, flags=re.M)
    # callout içindeki "## 1." başlıklarını atlamak için yalnız rakamla
    # başlamayan bir sonraki ## başlığında dur
    return rest[: n.start()] if n else rest


def svg_ok(text: str) -> tuple[int, list[str]]:
    errs, n = [], 0
    for m in re.finditer(r"<svg\b.*?</svg>", text, flags=re.S):
        n += 1
        frag = m.group(0)
        frag = re.sub(r"&(?!(amp|lt|gt|quot|apos|#\d+|#x[0-9a-fA-F]+);)", "&amp;", frag)
        try:
            ET.fromstring(frag)
        except ET.ParseError as e:
            line = text[: m.start()].count("\n") + 1
            errs.append(f"svg@{line}: {e}")
    return n, errs


def audit(key: str, path: Path) -> dict:
    raw = path.read_text(encoding="utf-8")
    text = strip_comments(raw)
    words = max(1, len(re.findall(r"\w+", text)))
    mul = section(text, r"Mülakat")
    deeper = section(text, r"Daha derine")
    n_svg, svg_errs = svg_ok(raw)
    return {
        "key": key,
        "lines": raw.count("\n") + 1,
        "status_box": "Bölüm durumu" in text,
        "method_note": "Yöntem ve ortam notu" in text,
        "short_path": "İlk okuma için kısa yol" in text,
        "goals": "Öğrenme hedefleri" in text,
        "sezgi": bool(re.search(r"^## Sezgi kontrolleri", text, flags=re.M)),
        "mulakat_q": len(re.findall(r"^::: \{\.callout-note collapse=\"true\"", mul, flags=re.M)),
        "exercises": bool(re.search(r"^## Alıştırmalar", text, flags=re.M)),
        "deeper_links": len(re.findall(r"\]\(https?://", deeper)),
        "deeper_groups": sum(g in deeper for g in ("İlk önce bunlar", "Uygulama yapmak", "Akademik olarak")),
        "takeaways": "Akılda kalması gerekenler" in text,
        "en_link": "İngilizce sürümü" in text,
        "svg": n_svg,
        "svg_errs": svg_errs,
        "domain_hits": len(DOMAIN_RE.findall(text)),
        "todo": len(TODO_RE.findall(text)),
        "dash_per_1k": round(1000 * (text.count("—") + text.count(" – ")) / words, 1),
        "not_but_per_1k": round(1000 * len(NOT_BUT_RE.findall(text)) / words, 1),
    }


def main(argv: list[str]) -> int:
    md = "--md" in argv
    sel = [a for a in argv if not a.startswith("--")]
    rows = [audit(k, p) for k, p in files(sel)]
    cols = ["key", "lines", "status_box", "method_note", "short_path", "goals", "sezgi",
            "mulakat_q", "exercises", "deeper_links", "deeper_groups", "takeaways",
            "en_link", "svg", "domain_hits", "todo", "dash_per_1k", "not_but_per_1k"]
    if md:
        print("| " + " | ".join(cols) + " |")
        print("|" + "---|" * len(cols))
    for r in rows:
        vals = [str(r[c]) for c in cols]
        print(("| " + " | ".join(vals) + " |") if md else "  ".join(f"{c}={v}" for c, v in zip(cols, vals)))
        for e in r["svg_errs"]:
            print(f"    ! {r['key']} {e}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
