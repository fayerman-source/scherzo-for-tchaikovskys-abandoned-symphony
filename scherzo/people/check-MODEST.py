#!/usr/bin/env python3
"""Checks every Russian quotation in NAME.md against its source (NAME comes from this file's name).
In the .md each quotation is written  «text» [KEY:line].  A «…» without a tag counts as a failure.
' … ' splits a quotation into pieces; each piece must be found.
Text is reduced to modern letters only, so spacing, hyphens, commas and old spelling do not matter.
EXACT = the piece is there letter for letter. CLOSE = found with a few wrong letters (bad scan);
those are printed next to the scanned text so a person can compare them.
Run: python3 -I check-NAME.py [-v]
"""
import re, sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
PRIMARY = os.path.normpath(os.path.join(HERE, '..', '..', 'primary'))
KEYS = {
 'LETTERS': 'chaikovsky-taneev-letters-1916-ocr.txt',
 'SILOTI': 'ziloti-memoirs-letters-1963-ocr.txt',
 'MODEST1': 'modest-chaikovsky-life-vol1-1840-1877-ru.txt',
 'MODEST3': 'modest-chaikovsky-life-vol3-1902-ocr.txt',
 'BELYAEV': 'taneev-belyaev-letters-pss-vol62-1948-preface-ocr.txt',
 'KOMAROV': 'komarov-belyaev-article-archive-letters.txt',
 'TCH8993': 'chaikovsky-letters-eflat-symphony-concerto3-1889-1893-ru.txt',
}
LIMIT = 0.80      # least similarity accepted for a CLOSE match
WINDOW = 45       # lines searched either side of the stated line
DIGIT = {'$':'е','%':'е'}

def norm(s):
    s = s.lower()
    s = s.translate(str.maketrans('ѣіѳѵё', 'еифие'))
    out = []
    for i, c in enumerate(s):
        c = DIGIT.get(c, c)
        if c == 'ъ':
            # in the 1916 scan the old letter yat was read as a hard sign
            nxt = s[i+1:i+2]
            c = 'е' if nxt.isalpha() and nxt not in 'еёюя' else ''
        if 'а' <= c <= 'я': out.append(c)
    return ''.join(out)

def best(q, t):
    """best approximate place of q in t: (errors, start, end)"""
    n = len(t)
    prev = [0]*(n+1); ps = list(range(n+1))
    for i, a in enumerate(q, 1):
        cur = [i]*(n+1); cs = [0]*(n+1)
        for j in range(1, n+1):
            d = prev[j-1] + (a != t[j-1]); s = ps[j-1]
            if prev[j]+1 < d: d, s = prev[j]+1, ps[j]
            if cur[j-1]+1 < d: d, s = cur[j-1]+1, cs[j-1]
            cur[j], cs[j] = d, s
        prev, ps = cur, cs
    e = min(range(n+1), key=prev.__getitem__)
    return prev[e], ps[e], e

cache = {}
def lines(k):
    if k not in cache:
        cache[k] = open(os.path.join(PRIMARY, KEYS[k]), encoding='utf-8').read().split('\n')
    return cache[k]

def find(piece, key, line):
    q = norm(piece)
    L = lines(key)
    lo, hi = max(0, line-1-WINDOW), min(len(L), line+WINDOW)
    chunk = []; where = []
    text = '\n'.join(L[lo:hi])
    # a hard sign before a line-end is dropped, so normalise line by line
    for n in range(lo, hi):
        t = norm(L[n]); chunk.append(t); where += [n+1]*len(t)
    t = ''.join(chunk)
    p = t.find(q)
    if p >= 0: return 'EXACT', 1.0, where[p], ''
    if not t or not q: return 'MISSING', 0.0, 0, ''
    if len(q) < 8: return 'MISSING', 0.0, 0, 'too short for a close match'
    e, a, b = best(q, t)
    r = 1 - e/len(q)
    return ('CLOSE' if r >= LIMIT else 'MISSING'), r, where[min(a, len(where)-1)], t[a:b]

def check(text, verbose=False):
    body = text
    n = {'EXACT':0, 'CLOSE':0, 'MISSING':0, 'UNTAGGED':0}
    for m in re.finditer(r'«([^»]+)»(\s*\[([A-Z0-9]+):(\d+)\])?', body):
        if not m.group(2):
            n['UNTAGGED'] += 1; print('UNTAGGED', m.group(1)[:80]); continue
        worst = None
        for piece in re.split(r'\s*…\s*', m.group(1)):
            if not norm(piece): continue
            r = find(piece, m.group(3), int(m.group(4)))
            if worst is None or r[1] < worst[1]: worst = r + (piece,)
        n[worst[0]] += 1
        if worst[0] != 'EXACT' or verbose:
            print(f"{worst[0]:8}{worst[1]:.2f} {m.group(3)}:{worst[2]} (stated {m.group(4)}) {worst[4]}")
            if worst[3]: print('          scan:', worst[3])
    return n

if __name__ == '__main__':
    name = re.sub(r'^check-|\.py$', '', os.path.basename(__file__))
    text = open(os.path.join(HERE, name + '.md'), encoding='utf-8').read()
    n = check(text, '-v' in sys.argv)
    # the check must also be able to say no
    fakes = ['Скерцо ужасное и звучит слабо, выбросьте его совсем', 'Я требую чтобы скерцо было написано в пять четвертей']
    ok = all(find(f, k, l)[0] == 'MISSING' for f in fakes for k, l in (('LETTERS', 2318), ('SILOTI', 8420), ('MODEST3', 32240)))
    card = text.split('## 6.')[1] if '## 6.' in text else ''
    card = card.split('\n', 1)[-1]
    words = len(card.split())
    print(f"{name}: {sum(n.values())} quotations: {n['EXACT']} exact, {n['CLOSE']} close, {n['MISSING']} missing, {n['UNTAGGED']} untagged")
    print('invented control sentences rejected:', 'yes' if ok else 'NO')
    print('role card words:', words, '' if words < 200 else 'TOO LONG')
    sys.exit(0 if ok and not n['MISSING'] and not n['UNTAGGED'] and 0 < words < 200 else 1)
