"""Bölüm raporlarındaki "Sözlük ihtiyaçları" kısımlarından birleşik öneri listesi çıkarır.

Biçimler bölümden bölüme değişiyor; "İngilizce → Türkçe" ya da "İngilizce · Türkçe"
kalıbına uyan satırlar tabloya, uymayanlar bölüm numarasıyla serbest not olarak
listelenir. glossary.csv'de zaten bulunan İngilizce terimler işaretlenir.
Kullanım: python3 glossary_suggestions.py <repo kökü>  -> Markdown'ı stdout'a yazar
"""
import csv
import re
import sys
from collections import OrderedDict
from pathlib import Path

root = Path(sys.argv[1])
gl = {r["english"].strip().lower() for r in csv.DictReader(
    open(root / "en/appendices/glossary.csv", encoding="utf-8"))}

def forms(x):
    x = x.lower()
    out = {x, re.sub(r"\s*\(.*?\)", "", x).strip()}
    for part in re.split(r"\s+/\s+", re.sub(r"\s*\(.*?\)", "", x)):
        out.add(part.strip())
    return {f for f in out if f}

glf = set().union(*(forms(g) for g in gl))

def clean(s):
    s = re.sub(r"[*`“”\"]", "", s).strip()
    return re.sub(r"\s+", " ", s).strip(" .;:-")

terms = OrderedDict()   # en_lower -> [en, tr, set(chapters)]
notes = []
for p in sorted((root / "revision/progress").glob("[0-9][0-9].md")):
    ch = p.stem
    body = p.read_text(encoding="utf-8")
    m = re.search(r"^## Sözlük[^\n]*\n(.*?)(?=^## |\Z)", body, re.M | re.S)
    if not m:
        continue
    for line in m.group(1).splitlines():
        line = line.strip()
        if not line.startswith(("- ", "* ")):
            continue
        item = line[2:].strip()
        mm = re.match(r"(.+?)\s*(?:→|->|·|=)\s*(.+)", item)
        if mm and len(clean(mm.group(1))) < 70 and not re.search(
                r"(?i)yeni terim|öneri yok|yok\b", mm.group(1)):
            en, tr = clean(mm.group(1)), clean(re.split(r"\.\s|\(bu bölüm|;\s", mm.group(2))[0])
            en = re.sub(r"^\(isteğe bağlı\)\s*", "", en)
            en = en.replace("McNemar's test", "McNemar test")
            if tr.count("(") > tr.count(")"):          # kesik açıklamayı at
                tr = tr[:tr.rfind("(")].strip()
            if tr.lower().startswith("aynen"):
                tr = "İngilizce kalır"
            if re.search(r"gerekebilir|gelecekte", tr):   # öneri değil, not
                notes.append((ch, clean(item)[:220])); continue
            key = en.lower()
            if key not in terms:
                terms[key] = [en, tr, set()]
            terms[key][2].add(ch)
        else:
            notes.append((ch, clean(item)[:220]))

print("| İngilizce | Önerilen Türkçe | Bölüm | glossary.csv'de |")
print("|---|---|---|---|")
for key, (en, tr, chs) in terms.items():
    have = "var" if forms(en) & glf else "yok"
    print(f"| {en} | {tr} | {', '.join(sorted(chs))} | {have} |")
print()
print(f"_{len(terms)} terim; {sum(1 for k,(en,_,_) in terms.items() if forms(en) & glf)} tanesi sözlükte zaten var._")
print()
print("**Tabloya girmeyen notlar:**")
print()
for ch, n in notes:
    print(f"- {ch}: {n}")
