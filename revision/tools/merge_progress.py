#!/usr/bin/env python3
"""Bölüm raporlarını (revision/progress/*.md) merkezi kayıtlara toplar.

    python3 revision/tools/merge_progress.py

- REVISION_PROGRESS.md: bölüm tablosundaki durum, satır ve ölçüm sütunları
- ENGLISH_SYNC_NOTES.md: her raporun "İngilizce baskıya aktarılacaklar" ve
  "Sözlük ihtiyaçları" kısımları
- VALIDATION_REPORT.md: her raporun "Doğrulama" ve "Bekleyen işler" kısımları

Merkezi dosyalardaki elle yazılmış kısımlar korunur; yalnız
<!-- AUTO:BEGIN x --> ... <!-- AUTO:END x --> arası yeniden yazılır.
"""

from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
REV = ROOT / "revision"
PROG = REV / "progress"

ORDER = [f"{i:02d}" for i in range(1, 40)] + [f"Ek-{c}" for c in "ABCDEF"]


def sections(text: str) -> dict[str, str]:
    out, cur, buf = {}, None, []
    for line in text.splitlines():
        m = re.match(r"^## (.+?)\s*$", line)
        if m:
            if cur is not None:
                out[cur] = "\n".join(buf).strip()
            cur, buf = m.group(1), []
        elif cur is not None:
            buf.append(line)
    if cur is not None:
        out[cur] = "\n".join(buf).strip()
    return out


def pick(secs: dict[str, str], prefix: str) -> str:
    for k, v in secs.items():
        if k.lower().startswith(prefix.lower()):
            return v
    return ""


def demote(md: str, levels: int = 2) -> str:
    return re.sub(r"^(#{1,4}) ", lambda m: "#" * (len(m.group(1)) + levels) + " ", md, flags=re.M)


def reports() -> list[tuple[str, Path, str]]:
    out = []
    for key in ORDER:
        p = PROG / f"{key}.md"
        if p.exists():
            out.append((key, p, p.read_text(encoding="utf-8")))
    return out


def qa_rows() -> dict[str, dict[str, str]]:
    res = subprocess.run([sys.executable, str(REV / "tools" / "qa_chapter.py")],
                         capture_output=True, text=True, cwd=ROOT)
    rows = {}
    for line in res.stdout.splitlines():
        if line.startswith("key="):
            d = dict(kv.split("=", 1) for kv in line.split("  "))
            d["svg_errs"] = "0"
            rows[d["key"]] = d
        elif line.strip().startswith("! "):
            k = line.strip().split()[1]
            if k in rows:
                rows[k]["svg_errs"] = str(int(rows[k]["svg_errs"]) + 1)
    return rows


def replace_block(path: Path, name: str, body: str) -> None:
    text = path.read_text(encoding="utf-8")
    begin, end = f"<!-- AUTO:BEGIN {name} -->", f"<!-- AUTO:END {name} -->"
    block = f"{begin}\n{body.rstrip()}\n{end}"
    if begin in text:
        text = re.sub(re.escape(begin) + r".*?" + re.escape(end), lambda _: block, text, flags=re.S)
    else:
        text = text.rstrip() + "\n\n" + block + "\n"
    path.write_text(text, encoding="utf-8")


def main() -> int:
    reps = reports()
    qa = qa_rows()

    # 1) İlerleme tablosu: satırları raporlardan güncelle
    prog = REV / "REVISION_PROGRESS.md"
    text = prog.read_text(encoding="utf-8")
    for key, p, body in reps:
        status = re.search(r"\*\*Durum:\*\*\s*([A-Z_]+)", body)
        status = status.group(1) if status else "REVISED"
        q = qa.get(key, {})
        label = key if key.startswith("Ek") else key
        rowkey = key.replace("-", " ") if key.startswith("Ek") else key
        summary = f"[rapor](progress/{key}.md)"
        metrics = (f"{q.get('lines','?')} satır · mülakat {q.get('mulakat_q','?')} · "
                   f"kaynak {q.get('deeper_links','?')} · SVG {q.get('svg','?')}")
        pat = re.compile(r"^\| " + re.escape(rowkey) + r" \|([^|]*)\|([^|]*)\|([^|]*)\|[^|]*\|[^|]*\|.*$", re.M)
        m = pat.search(text)
        if m:
            new = (f"| {rowkey} |{m.group(1)}|{m.group(2)}|{m.group(3)}| {status} | {summary} | "
                   f"{metrics} | rapora bkz. | rapora bkz. | qa: status_box={q.get('status_box','?')}, "
                   f"todo={q.get('todo','?')}, svg_err={q.get('svg_errs','?')} | rapora bkz. | rapora bkz. |")
            text = text[: m.start()] + new + text[m.end():]
    prog.write_text(text, encoding="utf-8")

    # 2) İngilizce senkron notları
    sync = []
    for key, p, body in reps:
        secs = sections(body)
        title = body.splitlines()[0].lstrip("# ").strip()
        en = pick(secs, "İngilizce baskıya")
        gl = pick(secs, "Sözlük ihtiyaçları")
        sync.append(f"### {title}\n\n{demote(en, 2) or '_(raporda kayıt yok)_'}\n\n"
                    f"**Sözlük önerileri.** {gl or '_(yok)_'}\n")
    replace_block(REV / "ENGLISH_SYNC_NOTES.md", "bolumler", "\n".join(sync))

    # 3) Doğrulama raporu
    val = []
    for key, p, body in reps:
        secs = sections(body)
        title = body.splitlines()[0].lstrip("# ").strip()
        dog = pick(secs, "Doğrulama")
        bek = pick(secs, "Bekleyen")
        val.append(f"### {title}\n\n{demote(dog, 2) or '_(kayıt yok)_'}\n\n"
                   f"**Bekleyen / doğrulanamayan.**\n\n{demote(bek, 2) or '_(yok)_'}\n")
    replace_block(REV / "VALIDATION_REPORT.md", "bolumler", "\n".join(val))

    # 4) Bölümler arası notlar
    cross = []
    for key, p, body in reps:
        secs = sections(body)
        title = body.splitlines()[0].lstrip("# ").strip()
        note = pick(secs, "Bağımlılıklar")
        if note:
            cross.append(f"### {title}\n\n{demote(note, 2)}\n")
    replace_block(REV / "CROSS_CHAPTER_NOTES.md", "raporlar", "\n".join(cross))

    print(f"merge_progress: {len(reps)} rapor işlendi")
    return 0


if __name__ == "__main__":
    sys.exit(main())
