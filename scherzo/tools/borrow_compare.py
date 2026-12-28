#!/usr/bin/env python3
r"""Mechanical borrowing check of a score.py piece against reference files. Transposition-independent.

Usage:  tools/mamba/envs/snd/bin/python3 -I scherzo/tools/borrow_compare.py PIECE.py LABEL=REF [LABEL=REF ...]
            [--n-rhythm 5] [--n-int 7] [--break 6] [--buried] [--all] [--score-dir DIR]
  (needs mido; score.py is looked for next to this file, or in --score-dir)
  REF is a .mid/.midi file (parsed with mido, never executed), or a .json file that is either
    - a Hugging Face datasets-server "rows" reply holding one performance transcription (notes.start/end/pitch in
      seconds); add @T0-T1 (seconds) to use only a stretch of it, e.g.  op72no10=row6900.json@2247-2630
    - a MediaWiki API reply whose wikitext holds <score> LilyPond blocks (short themes).
  Example: python3 -I borrow_compare.py ../minute/M1.py till=/path/till.mid mnd=/path/scherzo.mid

What it does
  Piece lines: every pitched part (top note of chords, ties merged) plus one tutti skyline.
  Reference lines: for every track/channel the top note at each onset ('top'), the lowest ('low'), and the top note
    that is not covered by a higher note still sounding ('sky').
  Token = (interval in semitones, length ratio to the previous note rounded to 1/4 1/3 1/2 2/3 1 3/2 2 3 4).
    Length = onset-to-onset time (what the ear hears; MIDI note-offs are articulation). The piece is tried both that
    way ('ioi') and with its written note lengths ('len'). A line is cut where the silence is longer than --break
    quarters (half that many seconds in a performance transcription).
  Reports (1) every maximal shared run of >= n-rhythm tokens (interval + ratio), (2) every maximal shared run of
    >= n-int intervals with rhythm ignored. Each run is labelled: repeated notes / scale run / stepwise / oscillation /
    arpeggio / sequence = commonplace classes; OTHER = look at it by hand. The label is a sorting aid, not a verdict.
  --buried  (performance transcriptions only) also looks for every 6-note and 9-note figure of the piece inside the
    full piano texture: same pitches at any transposition, same rhythm at any tempo (the tempo is followed note by
    note, each step may be 25% early or late), other notes allowed in between; and measures the chance level with
    scrambled figures. Read it as real-versus-chance, not hit by hit. It misses a good share of true figures.
  --all     print every commonplace group too (default: counts and the longest three).
Bars given for MIDI files are the file's own bars (its time signatures), not the printed score's.
Checked on a known case: the Till Eulenspiegel horn theme typed in as a piece is found in a MIDI of the work (25 intervals).
"""
import sys, os, re, json, bisect, math, collections
sys.dont_write_bytecode = True   # importing score.py must not leave cache files in the project

RATIOS = [1/4, 1/3, 1/2, 2/3, 1, 3/2, 2, 3, 4]
RNAME = ['1/4', '1/3', '1/2', '2/3', '1', '3/2', '2', '3', '4']
LOGR = [math.log(r) for r in RATIOS]
NN = 'C C# D Eb E F F# G Ab A Bb B'.split()
nm = lambda m: NN[m % 12] + str(m // 12 - 1)


def rr(x):
    if x <= 0: return 4
    lx = math.log(x)
    return min(range(len(RATIOS)), key=lambda k: abs(lx - LOGR[k]))


class Line:
    "one monophonic line: notes = [(on, off, pitch, loc)], unit = quarters or seconds"
    def __init__(self, name, notes, brk):
        self.name = name; self.notes = notes; self.brk = brk
    def segments(self):
        out = []; cur = []
        for n in self.notes:
            if cur and n[0] - cur[-1][1] > self.brk: out.append(cur); cur = []
            cur.append(n)
        if cur: out.append(cur)
        return out


def tokens(seg, mode):
    "-> [(interval, ratio index)] ; token k joins notes k and k+1"
    d = []
    for i, n in enumerate(seg):
        if mode == 'ioi' and i + 1 < len(seg): x = seg[i + 1][0] - n[0]
        else: x = n[1] - n[0]
        d.append(max(x, 1e-6))
    return [(seg[i][2] - seg[i - 1][2], rr(d[i] / d[i - 1])) for i in range(1, len(seg))]


# ---------------------------------------------------------------- the piece
def piece_lines(path, score_dir, brk):
    for d in [score_dir, os.path.dirname(os.path.abspath(__file__)), os.path.join(os.path.dirname(os.path.abspath(path)), '..', 'tools')]:
        if d and os.path.exists(os.path.join(d, 'score.py')): sys.path.insert(0, d); break
    import score
    M = score.load(path)
    L = float(M.LEN); lines = []; allev = collections.defaultdict(list)
    for p in M.S:
        if p in score.UNP: continue
        ev = collections.defaultdict(list)
        for b, t, d, m, _, tie in score.all_notes(M, [p]):
            ev[(b - 1) * L + float(t)].append((m, float(d), tie, b, float(t)))
        notes = []; pend = None
        for on in sorted(ev):
            m, d, tie, b, t = max(ev[on])
            allev[on].append((m, d, b, t))
            if pend is not None and pend == m and notes and abs(notes[-1][1] - on) < 1e-9:
                o, _, pp, loc = notes[-1]; notes[-1] = (o, on + d, pp, loc)
            else:
                notes.append((on, on + d, m, f'bar {b} 8th {t * 2 + 1:g}'))
            pend = m if tie else None
        if notes: lines.append(Line(p, notes, brk))
    tut = []
    for on in sorted(allev):
        m, d, b, t = max(allev[on]); tut.append((on, on + d, m, f'bar {b} 8th {t * 2 + 1:g}'))
    lines.append(Line('TUTTI-top', tut, brk))
    return lines, M


# ---------------------------------------------------------------- references
def three_lines(name, raw, tol, mask, brk, loc):
    "raw = [(on, off, pitch)] -> top / low / sky lines"
    raw = sorted(raw)
    if not raw: return []
    groups = []; cur = [raw[0]]
    for n in raw[1:]:
        if n[0] - cur[0][0] <= tol: cur.append(n)
        else: groups.append(cur); cur = [n]
    groups.append(cur)
    top = []; low = []; sky = []; sounding = []
    for g in groups:
        on = g[0][0]; hi = max(g, key=lambda n: n[2]); lo = min(g, key=lambda n: n[2])
        top.append((on, hi[1], hi[2], loc(on))); low.append((on, lo[1], lo[2], loc(on)))
        sounding = [s for s in sounding if s[1] > on + mask]
        if not any(s[2] > hi[2] for s in sounding): sky.append((on, hi[1], hi[2], loc(on)))
        sounding.extend(g)
    out = [Line(name + ' [top]', top, brk)]
    if [n[2] for n in low] != [n[2] for n in top]: out.append(Line(name + ' [low]', low, brk))
    if len(sky) != len(top): out.append(Line(name + ' [sky]', sky, brk))
    return out


def midi_lines(path, brk):
    import mido
    f = mido.MidiFile(path, clip=True); tpq = f.ticks_per_beat
    tempi = []; sigs = []; per = collections.defaultdict(list); names = {}
    for ti, tr in enumerate(f.tracks):
        t = 0; on = {}
        for m in tr:
            t += m.time
            if m.type == 'set_tempo': tempi.append((t, m.tempo))
            elif m.type == 'time_signature': sigs.append((t, m.numerator, m.denominator))
            elif m.type == 'track_name' and ti not in names: names[ti] = m.name.strip()
            elif m.type == 'note_on' and m.velocity > 0: on.setdefault((m.channel, m.note), []).append(t)
            elif m.type in ('note_off', 'note_on'):
                st = on.get((m.channel, m.note))
                if st: per[(ti, m.channel)].append((st.pop(0), t, m.note))
        for (c, n), sts in on.items():
            for s in sts: per[(ti, c)].append((s, s + tpq, n))
    tempi = sorted(set(tempi)) or [(0, 500000)]; sigs = sorted(set(sigs)) or [(0, 4, 4)]
    if tempi[0][0] > 0: tempi.insert(0, (0, 500000))
    if sigs[0][0] > 0: sigs.insert(0, (0, 4, 4))
    def secs(tick):
        s = 0.0
        for i, (t0, tp) in enumerate(tempi):
            t1 = tempi[i + 1][0] if i + 1 < len(tempi) else None
            if t1 is None or tick < t1: return s + (tick - t0) * tp / 1e6 / tpq
            s += (t1 - t0) * tp / 1e6 / tpq
    def bar(tick):
        b = 1
        for i, (t0, nu, de) in enumerate(sigs):
            bl = tpq * 4 * nu / de; t1 = sigs[i + 1][0] if i + 1 < len(sigs) else None
            if t1 is None or tick < t1: return b + int((tick - t0) // bl)
            b += int(math.ceil((t1 - t0) / bl))
    def loc(q):
        tick = q * tpq; s = secs(tick); return f'file bar {bar(tick)} ({int(s // 60)}:{s % 60:04.1f})'
    lines = []
    for (ti, c), raw in sorted(per.items()):
        if c == 9: continue
        chans = [k for k in per if k[0] == ti]
        name = f"track {ti} {names.get(ti, '')!r}" + (f' ch{c}' if len(chans) > 1 else '')
        lines += three_lines(name, [(a / tpq, b / tpq, p) for a, b, p in raw], 0.07, 0.25, brk, loc)
    return lines, f'MIDI, {len(f.tracks)} tracks, {sum(len(v) for v in per.values())} notes, {f.length:.0f} s'


def perf_notes(d, win):
    n = d['rows'][0]['row']['notes']; raw = sorted(zip(n['start'], n['end'], n['pitch']))
    if win: raw = [x for x in raw if win[0] <= x[0] <= win[1]]
    return raw


def perf_lines(d, win, brk):
    raw = perf_notes(d, win)
    loc = lambda s: f'{int(s // 60)}:{s % 60:04.1f}'
    return three_lines('piano transcription', raw, 0.035, 0.12, brk, loc), f'performance transcription, {len(raw)} notes'


LYSTEP = dict(c=0, d=1, e=2, f=3, g=4, a=5, b=6); LYSEMI = [0, 2, 4, 5, 7, 9, 11]
LYTOK = re.compile(r'''\\tempo\s*(?:"[^"]*")?\s*\d+\.*\s*=\s*\d+|\\partial\s*\d+\.*(?:\*\d+)?|\\time\s*\d+/\d+|\\key\s+\S+\s+\\\w+|\\clef\s+"?\w+"?|\\set\s+[\w.]+\s*=\s*#?"[^"]*"|\\relative\s+[a-g][a-z]*[',]*|\^"[^"]*"|_"[^"]*"|\\[a-zA-Z]+|\\[<>!]|(<)|(>)(\d*\.*)|\b([a-g])((?:is|es|s)*)(?![a-z])([',]*)[!?]?(\d*\.*)|\br(\d*\.*)|(~)''')


def ly_notes(src):
    "tiny LilyPond \\relative reader (Dutch note names, chords, ties, dots). -> [(on, off, [pitches])] in quarters"
    def absolute(step, alt, oct_): return 12 * (oct_ + 1) + LYSEMI[step] + alt
    m = re.search(r"\\relative\s+([a-g])((?:is|es)*)([',]*)", src)
    if not m: return []
    ref = (LYSTEP[m[1]], 3 + m[3].count("'") - m[3].count(','))  # c = octave 3 (C3), c' = C4
    def place(letter, acc, marks, ref):
        step = LYSTEP[letter]; alt = acc.count('is') - acc.count('es') - (1 if acc == 's' else 0)
        rs, ro = ref; o = ro; diff = step - rs
        if diff > 3: o -= 1
        elif diff < -3: o += 1
        o += marks.count("'") - marks.count(',')
        return absolute(step, alt, o), (step, o)
    def dur(s, last):
        if not s: return last
        num = re.match(r'\d+', s); base = 4 / int(num[0]) if num else last
        dots = s.count('.'); return base * (2 - 0.5 ** dots)
    t = 0.0; last = 1.0; out = []; chord = None; tie = False
    for k in LYTOK.finditer(src[m.end():]):
        if k[1]: chord = []; continue
        if k[2] is not None and chord is not None:
            last = dur(k[3], last); ps = [p for p in chord]
            out.append([t, t + last, ps, False]); t += last; ref = firstref; chord = None; continue
        if k[4]:
            p, nref = place(k[4], k[5] or '', k[6] or '', ref)
            if chord is not None:
                if not chord: firstref = nref
                chord.append(p); ref = nref; continue
            last = dur(k[7], last); out.append([t, t + last, [p], False]); t += last; ref = nref; continue
        if k[9] and out: out[-1][3] = True; continue
        if k[0].startswith('r') and re.fullmatch(r'r\d*\.*', k[0]): last = dur(k[8], last); t += last
    res = []
    for on, off, ps, tied in out:
        if res and res[-1][3] and res[-1][2] == ps: res[-1][1] = off; res[-1][3] = tied
        else: res.append([on, off, ps, tied])
    return [(a, b, ps) for a, b, ps, _ in res]


def wiki_lines(d, brk):
    lines = []; nb = 0
    for p in d['query']['pages'].values():
        txt = p['revisions'][0]['slots']['main']['*']
        for i, s in enumerate(re.findall(r'(?s)<score[^>]*>(.*?)</score>', txt), 1):
            ev = ly_notes(s); nb += 1
            raw = [(a, b, x) for a, b, ps in ev for x in ps]
            lines += three_lines(f'theme {i}', raw, 1e-6, 1e-6, brk, lambda q: f'quarter {q:g}')
    return lines, f'{nb} LilyPond <score> themes from wikitext'


def load_ref(spec, brk_q, brk_s):
    label, path = spec.split('=', 1); win = None
    m = re.fullmatch(r'(.*)@([\d.]+)-([\d.]+)', path)
    if m: path = m[1]; win = (float(m[2]), float(m[3]))
    if path.lower().endswith(('.mid', '.midi')):
        lines, info = midi_lines(path, brk_q); return label, lines, info, None
    d = json.load(open(path, encoding='utf8'))
    if 'rows' in d:
        lines, info = perf_lines(d, win, brk_s); return label, lines, info + (f' (window {win[0]:g}-{win[1]:g} s)' if win else ''), perf_notes(d, win)
    lines, info = wiki_lines(d, brk_q); return label, lines, info, None


# ---------------------------------------------------------------- matching
def classify(iv):
    nz = [i for i in iv if i]
    if len(nz) <= 1: return 'repeated notes'
    ps = [0]
    for i in iv: ps.append(ps[-1] + i)
    if all(abs(i) <= 2 for i in nz) and (all(i > 0 for i in nz) or all(i < 0 for i in nz)): return 'scale run'
    if len(set(ps)) <= 3: return 'oscillation'
    if len({p % 12 for p in ps}) <= 3: return 'arpeggio'
    if all(abs(i) <= 2 for i in iv): return 'stepwise'
    if len({p % 12 for p in ps}) <= 4 and all(abs(i) >= 3 or i == 0 for i in iv): return 'arpeggio'
    per = [k for k in (2, 3, 4) if len(iv) >= 2 * k and all(iv[j] == iv[j % k] for j in range(len(iv)))]
    if per: return 'sequence/ostinato'
    return 'OTHER'


def shared_runs(psegs, rsegs, n, rhythm):
    """psegs/rsegs = [(line name, mode, seg notes, tokens)] -> {token tuple: {'p': set, 'r': set, 'ex': (pnotes, rnotes)}}"""
    key = (lambda tk: tk) if rhythm else (lambda tk: tk[0])
    R = [[key(t) for t in s[3]] for s in rsegs]
    idx = collections.defaultdict(list)
    for si, B in enumerate(R):
        for j in range(len(B) - n + 1): idx[tuple(B[j:j + n])].append((si, j))
    hits = {}
    for pname, mode, pseg, ptok in psegs:
        A = [key(t) for t in ptok]
        for i in range(len(A) - n + 1):
            for si, j in idx.get(tuple(A[i:i + n]), ()):
                B = R[si]
                if i > 0 and j > 0 and A[i - 1] == B[j - 1]: continue
                L = n
                while i + L < len(A) and j + L < len(B) and A[i + L] == B[j + L]: L += 1
                k = tuple(A[i:i + L]); h = hits.setdefault(k, {'p': {}, 'r': {}, 'n': 0})
                h['n'] += 1; rname, _, rseg, _ = rsegs[si]
                if len(h['p']) < 40: h['p'].setdefault((pname, pseg[i][3], pseg[i + L][3], mode), [x[2] for x in pseg[i:i + L + 1]])
                if len(h['r']) < 40: h['r'].setdefault((rname, rseg[j][3], rseg[j + L][3]), [x[2] for x in rseg[j:j + L + 1]])
    return hits


def show(hits, rhythm, show_all, title):
    print(f'\n### {title}')
    if not hits: print('none'); return
    groups = collections.defaultdict(list)
    for k, h in hits.items():
        iv = [t[0] for t in k] if rhythm else list(k)
        groups[classify(iv)].append((len(k), k, h, iv))
    print('groups by class: ' + ', '.join(f'{c}: {len(v)} (longest {max(x[0] for x in v)})' for c, v in sorted(groups.items())))
    for c in sorted(groups, key=lambda c: (c != 'OTHER', c)):
        v = sorted(groups[c], key=lambda x: -x[0]); lim = len(v) if (show_all or c == 'OTHER') else 3
        print(f'\n-- {c}: {len(v)} distinct runs' + ('' if lim == len(v) else f', longest {lim} shown'))
        for L, k, h, iv in v[:lim]:
            print(f'  * {L} intervals / {L + 1} notes: {" ".join(f"{i:+d}" for i in iv)}' + (('   ratios ' + ' '.join(RNAME[t[1]] for t in k)) if rhythm else ''))
            ps = sorted(h['p'].items(), key=lambda x: (x[0][0], x[0][1]))
            for (pn, a, b, mode), notes in ps[:6]: print(f'      piece {pn} {a} -> {b} [{mode}]: {" ".join(nm(x) for x in notes)}')
            if len(ps) > 6: print(f'      ... and {len(ps) - 6} more places in the piece')
            rs = list(h['r'].items())
            for (rn, a, b), notes in rs[:4]: print(f'      ref   {rn} {a} -> {b}: {" ".join(nm(x) for x in notes)}')
            if len(rs) > 4: print(f'      ... and {len(rs) - 4}{"+" if len(rs) >= 40 else ""} more places in the reference')


def texture_search(raw, by, q, r):
    "all places where the figure (pitches q relative to its first note, onsets r in quarters) sits in the texture"
    n = len(q); occ = []
    for on, off, p in raw:
        c = by.get(p + q[1])
        if not c: continue
        lo = bisect.bisect_left(c, on + 0.2 * r[1]); hi = bisect.bisect_right(c, on + 1.2 * r[1])
        for t1 in c[lo:hi]:
            if t1 <= on: continue
            s = (t1 - on) / r[1]; last = t1
            for k in range(2, n):
                ck = by.get(p + q[k])
                if not ck: break
                d = r[k] - r[k - 1]; exp = last + s * d; tol = max(0.03, min(0.15, 0.25 * s * d))
                a = bisect.bisect_left(ck, max(exp - tol, last + 1e-6))
                if a >= len(ck) or ck[a] > exp + tol: break
                if a + 1 < len(ck) and abs(ck[a + 1] - exp) < abs(ck[a] - exp): a += 1
                s = 0.5 * s + 0.5 * (ck[a] - last) / d; last = ck[a]
            else: occ.append((on, p, s))
    return occ


def pitch_index(raw):
    by = collections.defaultdict(list)
    for on, off, p in raw: by[p].append(on)
    for p in by: by[p].sort()
    return by


def buried(plines, raw, show_all, n=6):
    """every n-note figure of the piece (no gap longer than one bar), searched in the whole texture of a performance
    transcription: same pitches at any transposition, same rhythm at any steady tempo, other notes allowed in between.
    Chance level is measured with scrambled figures (same rhythm, same interval sizes in random order and direction)."""
    import random
    rnd = random.Random(1)
    motifs = {}
    for ln in plines:
        if ln.name == 'TUTTI-top': continue
        for seg in ln.segments():
            for i in range(len(seg) - n + 1):
                w = seg[i:i + n]; r = tuple(round(x[0] - w[0][0], 4) for x in w)
                if max(r[k] - r[k - 1] for k in range(1, n)) > 3.0: continue
                motifs.setdefault((tuple(x[2] - w[0][2] for x in w), r), []).append((ln.name, w[0][3], w[-1][3]))
    by = pitch_index(raw); search = lambda q, r: texture_search(raw, by, q, r)
    found = {}; nullhit = 0; nulln = 0; byclass = collections.Counter(); nullclass = collections.Counter(); totclass = collections.Counter()
    for (q, r), where in motifs.items():
        iv = [q[i] - q[i - 1] for i in range(1, n)]; cls = classify(iv); totclass[cls] += 1
        occ = search(q, r)
        if occ: found[(cls, q, r)] = occ; byclass[cls] += 1
        if cls == 'OTHER':
            for _ in range(3):
                jv = iv[:]; rnd.shuffle(jv); jv = [x * rnd.choice((1, -1)) for x in jv]
                if classify(jv) != 'OTHER': continue
                qq = [0]
                for x in jv: qq.append(qq[-1] + x)
                nulln += 1; nullhit += 1 if search(tuple(qq), r) else 0
    print(f'\n### buried-figure search, {n}-note figures: {len(motifs)} distinct figures of the piece; found somewhere in the texture: {len(found)}')
    print('   by class (found/all): ' + ', '.join(f'{c}: {byclass[c]}/{totclass[c]}' for c in sorted(totclass)))
    if nulln: print(f'   chance level: scrambled non-commonplace figures found {nullhit}/{nulln} = {100 * nullhit / nulln:.0f}%   vs real non-commonplace figures {byclass["OTHER"]}/{totclass["OTHER"]} = {100 * byclass["OTHER"] / max(1, totclass["OTHER"]):.0f}%')
    for (cls, q, r), occ in sorted(found.items(), key=lambda x: (x[0][0] != 'OTHER', -len(x[1]))):
        if cls != 'OTHER' and not show_all: continue
        w = motifs[(q, r)]; iv = [q[i] - q[i - 1] for i in range(1, n)]
        print(f'  * {cls}: {" ".join(f"{i:+d}" for i in iv)} onsets(q) {" ".join(f"{x:g}" for x in r)}  piece {w[0][0]} {w[0][1]}' + (f' (+{len(w) - 1} more places)' if len(w) > 1 else '') + f'  found {len(occ)}x, e.g. ' +
              ', '.join(f'{int(o // 60)}:{o % 60:04.1f} from {nm(p)} ({s * 1000:.0f} ms per quarter)' for o, p, s in occ[:3]))


def main():
    a = sys.argv[1:]
    if len(a) < 2 or a[0] in ('-h', '--help'): print(__doc__); sys.exit(0)
    opt = dict(nr=5, ni=7, brk=6.0, sd=None); flags = set(); pos = []
    i = 0
    while i < len(a):
        if a[i] == '--n-rhythm': opt['nr'] = int(a[i + 1]); i += 2
        elif a[i] == '--n-int': opt['ni'] = int(a[i + 1]); i += 2
        elif a[i] == '--break': opt['brk'] = float(a[i + 1]); i += 2
        elif a[i] == '--score-dir': opt['sd'] = a[i + 1]; i += 2
        elif a[i].startswith('--'): flags.add(a[i]); i += 1
        else: pos.append(a[i]); i += 1
    plines, M = piece_lines(pos[0], opt['sd'], opt['brk'])
    psegs = [(ln.name, mode, seg, tokens(seg, mode)) for ln in plines for seg in ln.segments() for mode in ('ioi', 'len')]
    print(f'PIECE {pos[0]}: {M.TITLE!r}, {M.BARS} bars {M.TIME}, {len(plines)} lines, {sum(len(l.notes) for l in plines)} line notes')
    for spec in pos[1:]:
        label, rlines, info, raw = load_ref(spec, opt['brk'], opt['brk'] / 2)
        rsegs = [(ln.name, 'ioi', seg, tokens(seg, 'ioi')) for ln in rlines for seg in ln.segments()]
        print(f'\n================ REFERENCE {label}: {info}; {len(rlines)} lines, {sum(len(l.notes) for l in rlines)} line notes')
        show(shared_runs(psegs, rsegs, opt['nr'], True), True, '--all' in flags, f'{label}: shared runs of >= {opt["nr"]} intervals WITH matching length ratios')
        pi = [s for s in psegs if s[1] == 'ioi']
        show(shared_runs(pi, rsegs, opt['ni'], False), False, '--all' in flags, f'{label}: shared runs of >= {opt["ni"]} intervals, rhythm ignored')
        if '--buried' in flags and raw is not None:
            for n in (6, 9): buried(plines, raw, '--all' in flags, n)


if __name__ == '__main__':
    main()
