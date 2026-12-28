#!/usr/bin/env python3
"""hand_compare.py PIECE.py REF.py [REF.py ...] [--score-dir DIR] [--min 3]
What borrow_compare.py does not do: for the named ideas of the piece (IDEAS below: part, first bar, last bar)
it finds the longest run of melodic intervals shared with each line of each reference theme, at any transposition,
in four forms: as written, inverted, backwards, backwards and inverted. Repeated notes are merged first
(so Mozart's D D counts once). For each hit it says whether the note lengths (ratios of onset distances) agree too.
Only run it on piece files you typed yourself: a piece file is Python and is executed on loading."""
import sys, os
sys.dont_write_bytecode = True
a = sys.argv[1:]; sd = None; MIN = 3
if '--score-dir' in a: i = a.index('--score-dir'); sd = a[i + 1]; del a[i:i + 2]
if '--min' in a: i = a.index('--min'); MIN = int(a[i + 1]); del a[i:i + 2]
here = os.path.dirname(os.path.abspath(__file__))
for d in [sd, os.path.join(here, '..', '..', '..', 'tools'), here]:
    if d and os.path.exists(os.path.join(d, 'score.py')): sys.path.insert(0, d); break
import score
IDEAS = [('theme', 'vn1', 1, 4), ('answer', 'fl1', 5, 8), ('song', 'vc', 9, 16), ('song, violins', 'vn1', 17, 22),
         ('song, horns', 'hn1', 34, 40), ('theme, late form', 'vn1', 34, 42)]
NAMES = ['C', 'C#', 'D', 'Eb', 'E', 'F', 'F#', 'G', 'Ab', 'A', 'Bb', 'B']
def nm(m): return NAMES[m % 12] + str(m // 12 - 1)
def line(M, part, b0=None, b1=None):
    ns = sorted((b, t, d, m) for b, t, d, m, _, tie in score.all_notes(M, [part]) if (b0 is None or b0 <= b <= b1))
    out = []; L = M.LEN; byon = {}
    for b, t, d, m in ns: byon.setdefault((b - 1) * L + t, []).append(m)
    for on in sorted(byon):
        m = max(byon[on])
        if out and out[-1][1] == m: continue          # merge repeats and ties
        out.append((on, m))
    return out
def runs(A, B, mode):
    ia = [A[i + 1][1] - A[i][1] for i in range(len(A) - 1)]
    Bm = B[::-1] if 'R' in mode else B
    ib = [Bm[i + 1][1] - Bm[i][1] for i in range(len(Bm) - 1)]
    if 'I' in mode: ib = [-x for x in ib]
    best = []
    for i in range(len(ia)):
        for j in range(len(ib)):
            k = 0
            while i + k < len(ia) and j + k < len(ib) and ia[i + k] == ib[j + k]: k += 1
            if k >= MIN and not (i and j and ia[i - 1] == ib[j - 1]): best.append((k, i, j))
    return sorted(best, reverse=True), Bm
def rat(X, i, k):
    d = [abs(X[i + n + 1][0] - X[i + n][0]) for n in range(k)]
    return [round(d[n + 1] / d[n], 3) for n in range(k - 1)]
piece = score.load(a[0])
for ref in a[1:]:
    R = score.load(ref); print('\n=====', os.path.basename(ref))
    for rp in R.S:
        B = line(R, rp)
        for label, part, b0, b1 in IDEAS:
            if part not in piece.S: continue
            A = line(piece, part, b0, b1)
            for mode, word in (('', 'as written'), ('I', 'inverted'), ('R', 'backwards'), ('RI', 'backwards+inverted')):
                found, Bm = runs(A, B, mode)
                for k, i, j in found[:2]:
                    step = all(abs(A[i + n + 1][1] - A[i + n][1]) <= 2 for n in range(k))
                    same = rat(A, i, k) == rat(Bm, j, k) if not mode.startswith('R') else rat(A, i, k) == [round(1 / x, 3) for x in rat(Bm, j, k)][::1]
                    print(f"  {label:17s} bars {b0}-{b1} vs {rp}: {k + 1} notes {word:19s} "
                          f"{' '.join(nm(A[i + n][1]) for n in range(k + 1))}  ~  {' '.join(nm(Bm[j + n][1]) for n in range(k + 1))}"
                          f"  lengths {'AGREE' if same else 'differ'}{'  (stepwise)' if step else ''}")
