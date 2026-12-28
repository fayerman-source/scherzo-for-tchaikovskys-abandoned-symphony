# Borrowing check from a printed score: Beethoven's Fifth against bars 75-83 and 100-113

27 Dec 2026. Method as in round 3. Files: `reference-beethoven5/`, `evidence/`.

## Source
Full score, first edition, Leipzig, Breitkopf & Härtel [1826], plate 4302. Bayerische Staatsbibliothek: <https://api.digitale-sammlungen.de/iiif/presentation/v2/bsb11154819/manifest> (page images 114-126 = print pp. 108-120).

## Read
By eye, twice (whole page, then enlarged): pp. 108-109 (reprise), 116-119 (the join, 50 bars), first bar of p. 120. Pp. 110-115: kettledrum line only.
Not read with confidence: violins 2 and violas in the last seven bars; wind pitches in the last eight; the upbeat on p. 107.

## Likeness by trait
B = Beethoven, join counted 1-50 from the held A-flat. N = ours.

| Trait | B | N | |
|---|---|---|---|
| Theme in the quiet return | bassoon 1 with plucked cellos (pp. 108-109) | violins 1, bowed (80-83) | different |
| Bassoon 1: C-sharp3, D3, twice | p. 109 bars 1-3, solo, *p*, crotchets, cellos plucking with it | 76 and 78, *p*, *pp*, quavers, a pluck after | **near** |
| Drum in the quiet return | silent, pp. 108-116 (seen) | alone in 75; taps 76-83 | different |
| Bass of the held place | A-flat2 cellos, A-flat1 basses, 15 bars held (1-15) | the same two notes, 14 bars (100-113) | **same** |
| Chord | A-flat and C only, strings | A-flat minor triad, horns, clarinets; G against it | different |
| Drum | taps on C, set rhythm, all 50 bars | roll on A-flat 100-102, then silent | different |
| Scraps, violins 1 | theme's bars 1-3 (16-18), then E-flat5, D5, G4 (19-28) | C-sharp5, D5, G4 (105); D, E-flat, A-flat (106-107) | **near** |
| Dynamics | *ppp*, *sempre pp*, crescendo last 8 bars | *ff* fading to *ppp* | different |
| Turn to major | G pedal 23 bars, dominant seventh | not in these bars; unwritten, not checked | different |

## Shared notes
- **Seen:** B's violins 1, bars 20-22 (again 24-26, 28-30): D5, G4, E-flat5, D5. N's theme, bar 80 (and bar 1): C-sharp5, **D5, G4, E-flat5, D5**. Four notes, same pitches, same octave, same instrument, both *pp*. `hand_compare.py` finds it. Rhythm differs: B three bars with rests, N one bar.
- **Seen:** N bar 105 ends D5, G4 as B's scraps do, over the same bass note.
- **Seen:** the bassoon cell (table). Found by a windowed hand comparison; too short for the tool.
- Inferred: chance; the shapes are stock and N's theme stood in bar 1 from the start. But all three are at pitch.
- Inverted, backwards: nothing over three notes but that same cell.

## Tool
`borrow_compare.py`, usual thresholds and `--n-rhythm 3 --n-int 5`: **nothing outside the commonplace classes**.

## Verdicts
**Bars 75-83: WATCH.** The plan is not his: his reprise has no drum (the five judges' memory of taps is not borne out). But a solo bassoon, C-sharp3, D3 twice, quiet, among plucked strings, at a scherzo's return, is his sound at his pitch. To reach CLEAR: take the bassoon off the cell in 76 and 78 (clarinet, as in 77, or violas), or put it an octave higher. The four notes at pitch in bar 80 belong to our theme everywhere: for the court to weigh.

**Bars 100-113: WATCH.** Chord, drum, approach (ours an *ff* crash) and dynamics differ. The reason is bar 105: violins 1, *pp*, a scrap of the theme ending D5, G4, over A-flat held in cellos and basses at Beethoven's own pitches.
To reach CLEAR: cut 105 (the composer's own weakest bar), or give it to a clarinet or to violas an octave lower. The bass may stay.
