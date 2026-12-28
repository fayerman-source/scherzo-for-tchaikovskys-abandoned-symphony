#!/usr/bin/env python3
"""Find every quotation of the four St. Petersburg files in ../../primary/.

Checks every «...», however short, and every `find:` string. Case, punctuation, spacing, hyphens
and old spelling are ignored. Clean texts must match exactly; OCR texts may match at 85%+.
Also flags a match that lies only inside editors' notes. Usage: python3 check-stpetersburg.py [-v]
"""
import re, sys
from pathlib import Path
from rapidfuzz import fuzz

HERE = Path(__file__).resolve().parent
PRIM = HERE.parents[1] / "primary"
OCR = ("ocr",)
L, L28 = "rimsky-korsakov-letopis-full-ru.txt", "rimsky-korsakov-letopis-3rd-ed-1928-ocr.txt"
CUI = [f"cui-selected-articles-1952-ed-year-{y}-ru.txt" for y in (1894, 1896, 1897, 1898, 1899, 1900)]
ROM, M1, M3 = "cui-russkiy-romans-1896-ocr.txt", "modest-chaikovsky-life-vol1-1840-1877-ru.txt", "modest-chaikovsky-life-vol3-1902-ocr.txt"
ST, ST06 = "stasov-iskusstvo-xix-veka-1901-ru.txt", "stasov-druzheskie-pominki-1906-ru.txt"
GL = "glazunov-my-acquaintance-with-tchaikovsky-with-notes-ru.txt"
FILES = {
    "RIMSKY-KORSAKOV.md": [L, L28, "rimsky-korsakov-letters-to-modest-tchaikovsky-klin-archive-article-ru.txt", M3],
    "CUI.md": CUI + [M1, M3, ROM, L],
    "STASOV.md": [ST, ST06, L, M1, GL],
    "GLAZUNOV-BELYAYEV.md": [GL, "komarov-belyaev-article-archive-letters.txt", "taneev-belyaev-letters-pss-vol62-1948-preface-ocr.txt"],
}

def norm(s):
    s = re.sub(r"['’*-]\s?Ь", "ѣ", s).replace("1", "и")     # OCR habits of the 1896 book
    s = s.lower().translate(str.maketrans({"ё": "е", "ѣ": "е", "і": "и", "ї": "и", "ѳ": "ф", "ѵ": "и", "ъ": None}))
    return re.sub(r"[^a-zа-яà-ÿ]", "", s)

cache = {}
def load(f):
    if f not in cache:
        raw = (PRIM / f).read_text(encoding="utf-8", errors="replace")
        own = raw
        if f == L:      # editors' notes stand in [NN - ...] and are repeated after the memoir
            own = re.sub(r"\[\d+ - .*?\]", " ", raw[:887000], flags=re.S)
        elif f in (ST, ST06):
            own = raw.split("КОММЕНТАРИИ")[0]
        elif f == GL:
            own = raw.split("(Комментарии)")[0]
        cache[f] = (raw, norm(raw), norm(own))
    return cache[f]

def quotes(text):
    text = re.sub(r"(?m)^> ?", "", text)
    out, depth, start = [], 0, 0
    for i, c in enumerate(text):
        if c == "«":
            if depth == 0: start = i + 1
            depth += 1
        elif c == "»" and depth:
            depth -= 1
            if depth == 0:
                cite = re.match(r"\s*— `([^`]+)`", text[i + 1:])
                out.append((text[start:i], cite and cite.group(1)))
    return out

verbose, bad_total = "-v" in sys.argv, 0
for md, sources in FILES.items():
    text = (HERE / md).read_text(encoding="utf-8")
    n = exact = fuzzy = 0; notes, bad = [], []
    for q, cite in quotes(text):
        n += 1; k = norm(q)
        srcs = [cite] if cite else sources
        hit = next((f for f in srcs if k in load(f)[1]), None)
        if hit:
            exact += 1
            if k not in load(hit)[2]: notes.append((q[:70], hit))
            if verbose: print(f"  ok     {hit[:45]:45} {q[:70]}")
            continue
        best = max(((fuzz.partial_ratio(k, load(f)[1]), f) for f in srcs if "ocr" in f), default=(0, "-"))
        if best[0] >= 85:
            fuzzy += 1; print(f"  ~{best[0]:.0f}%   {best[1][:45]:45} {q[:70]}")
        else:
            bad.append((q[:90], best))
    finds = re.findall(r"find: `([^`]+)`", text)
    miss = [f for f in finds if not any(f in load(s)[0] for s in sources)]
    print(f"{md}: {n} quotations, {exact} exact, {fuzzy} close (OCR), {len(bad)} NOT FOUND; find-strings {len(finds)-len(miss)}/{len(finds)}")
    for q, f in notes: print(f"  in editors' notes: {q}  [{f}]")
    for b in bad: print("  NOT FOUND:", b)
    for m in miss: print("  find-string missing:", m)
    if md == "RIMSKY-KORSAKOV.md":   # second witness: the 1928 printed edition
        ks = [(q, norm(q)) for q, _ in quotes(text) if len(q.split()) >= 3 and norm(q) in load(L)[2]]
        low = [(round(fuzz.partial_ratio(k, load(L28)[1])), q[:70]) for q, k in ks]
        print(f"  1928 edition: {sum(s >= 85 for s, _ in low)}/{len(low)} memoir quotations agree at 85%+")
        for s, q in low:
            if s < 85: print(f"    {s}% {q}")
    bad_total += len(bad) + len(miss)
    card = text.split("## 6. Role card")
    if len(card) > 1: print(f"  role card: {len(card[1].split())} words")
sys.exit(bool(bad_total))
