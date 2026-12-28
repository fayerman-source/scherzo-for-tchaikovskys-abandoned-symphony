#!/usr/bin/env python3
"""Find every «quotation» in BALAKIREV.md, BORODIN.md, MUSSORGSKY.md in ../../primary/.
Ignores case, punctuation, spacing, hyphens and old spelling. Clean texts must match exactly;
files with "ocr" in the name may match at 85%+. A quotation with "..." is checked piece by piece.
A quotation followed by "— `file`" must be in that file. Run: python3 -I check-...py [-v]"""
import re, sys
from pathlib import Path
from collections import Counter
from difflib import SequenceMatcher
HERE = Path(__file__).resolve().parent
PRIM = HERE.parents[1] / "primary"
LET = "rimsky-korsakov-letopis-full-ru.txt"
BT, BS, Z = "balakirev-chaikovsky-letters-1912-ocr.txt", "balakirev-stasov-correspondence-1858-1869-wikisource-ru.txt", "zaitseva-2020-balakirev-chaikovsky-ru.txt"
BL, SB, SM = "borodin-letters-1861-1886-extract-from-1989-ed-ocr.txt", "stasov-borodin-biography-wikisource-ru.txt", "stasov-musorgsky-biography-1881-wikisource-ru.txt"
ML, LT, VM = "musorgsky-letters-1857-1872-azlibru-ru.txt", "levashev-teterina-2021-musorgsky-night-on-bald-mountain-ru.txt", "chaikovsky-to-von-meck-1877-12-24-on-the-five-ru.txt"
FILES = {"BALAKIREV.md": [BT, BS, Z, LET], "BORODIN.md": [BL, SB, SM, LET], "MUSSORGSKY.md": [ML, SM, LT, LET, Z, VM]}
def norm(s):
    s = s.lower().translate(str.maketrans({"ё": "е", "ѣ": "е", "ъ": None, "і": "и", "!": None}))
    return re.sub(r"[^a-zа-яà-ÿ]", "", s)
cache = {}
def load(f):
    if f not in cache: cache[f] = norm((PRIM / f).read_text(encoding="utf-8", errors="replace"))
    return cache[f]
def close(k, f):
    """Best % match of k against any same-length window of file f (windows found by shared 5-letter runs)."""
    t = load(f); votes = Counter()
    for i in range(len(k) - 4):
        j = t.find(k[i:i+5])
        while j >= 0: votes[(j - i) // 10] += 1; j = t.find(k[i:i+5], j + 1)
    best = 0
    for b, _ in votes.most_common(8):
        for a in range(max(0, b * 10 - 12), b * 10 + 22, 3):
            best = max(best, 100 * SequenceMatcher(None, k, t[a:a+len(k)], autojunk=False).ratio())
    return best
def quotes(t):
    t = re.sub(r"(?m)^> ?", "", t)
    for m in re.finditer(r"«([^»]+)»(?:\s*— `([^`]+)`)?", t): yield m.group(1), m.group(2)
v, total = "-v" in sys.argv, 0
for md, src in FILES.items():
    text = (HERE / md).read_text(encoding="utf-8"); ex = fz = 0; bad = []
    for q, cite in quotes(text):
        for piece in re.split(r"\.\.\.|…", q):
            k = norm(piece)
            if not k: continue
            fs = [cite] if cite else src
            hit = next((f for f in fs if k in load(f)), None)
            if hit: ex += 1; v and print("  ok  ", hit[:40], "|", piece[:70]); continue
            s, f = max(((close(k, f), f) for f in fs if "ocr" in f), default=(0, "-"))
            if s >= 85: fz += 1; print(f"  ~{s:.0f}% {f[:40]} | {piece[:80]}")
            else: bad.append((round(s), f, piece))
    miss = [f for f in set(re.findall(r"`([\w.-]+\.(?:txt|md))`", text)) if not (PRIM / f).exists()]
    print(f"{md}: {ex} exact, {fz} close (OCR), {len(bad)} NOT FOUND, missing files {miss}; role card {len(text.split('Role card')[-1].split())} words")
    for b in bad: print("  NOT FOUND", b)
    total += len(bad) + len(miss)
sys.exit(bool(total))
