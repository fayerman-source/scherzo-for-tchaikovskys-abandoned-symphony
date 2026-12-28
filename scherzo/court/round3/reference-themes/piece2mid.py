#!/usr/bin/env python3
"""piece2mid.py PIECE.py OUT.mid [--score-dir DIR]
Turns a score.py piece (a typed-in reference theme) into a MIDI file, one track per part, so that
scherzo/tools/borrow_compare.py can take it as a reference. Needs mido. Ties are merged. Nothing is executed
except the piece file itself (as score.py always does), so only use it on files you typed."""
import sys, os
sys.dont_write_bytecode = True
a = sys.argv[1:]; sd = None
if '--score-dir' in a: i = a.index('--score-dir'); sd = a[i + 1]; del a[i:i + 2]
src, out = a
for d in [sd, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'tools'), os.path.dirname(os.path.abspath(__file__))]:
    if d and os.path.exists(os.path.join(d, 'score.py')): sys.path.insert(0, d); break
import score, mido
M = score.load(src); TPQ = 480; L = M.LEN
mf = mido.MidiFile(ticks_per_beat=TPQ)
num, den = map(int, M.TIME.split('/'))
beatq = {'4.': 1.5, '4': 1, '2': 2, '2.': 3, '8': 0.5}[M.BEAT]
meta = mido.MidiTrack(); mf.tracks.append(meta)
meta.append(mido.MetaMessage('time_signature', numerator=num, denominator=den, time=0))
meta.append(mido.MetaMessage('set_tempo', tempo=int(60e6 / (M.TEMPO * beatq)), time=0))
for p in M.S:
    if p in score.UNP: continue
    notes = []
    for b, t, d, m, _, tie in sorted(score.all_notes(M, [p])):
        on = (b - 1) * L + t
        prev = next((n for n in notes if n[2] == m and n[3] and n[1] == on), None)
        if prev: prev[1] = on + d; prev[3] = tie
        else: notes.append([on, on + d, m, tie])
    ev = []
    for on, off, m, _ in notes:
        ev.append((int(round(on * TPQ)), 1, m)); ev.append((int(round(off * TPQ)), 0, m))
    ev.sort(key=lambda e: (e[0], e[1]))
    tr = mido.MidiTrack(); mf.tracks.append(tr); tr.append(mido.MetaMessage('track_name', name=p, time=0)); last = 0
    for tick, kind, m in ev:
        tr.append(mido.Message('note_on' if kind else 'note_off', note=m, velocity=80 if kind else 0, time=tick - last)); last = tick
mf.save(out); print(out, len(mf.tracks) - 1, 'parts')
