# M4: notes

51 bars, about 49 seconds, as M3. No bar moved. Nobody has heard it.

## What changed
- **3, 25:** low G for D before the leap. Clarinet, 25, the same.
- **20-22:** A-flat on top (oboe 1); horns *f*, then fading; a G inside their chord at 21.
- **35:** song E, C, D (horns 1-2, cellos).
- **36:** chase G, B, D rising.
- **38:** violas E-flat, B-flat.
- **42:** the G an octave higher.

## Checks
- `score.py check`: 0 failures, 1 remark: bar 21, G4 against A-flat 4. That is the binding demand, and meant.
- Harmony read at the changed bars; all four pages looked at.
- `borrow_compare.py`, usual thresholds: "none" in all 18 lists.
- `borrow_compare.py`, `--n-rhythm 3 --n-int 5`: outside scales, repeated notes and oscillations it prints two things, both in M3 already and both let stand by the builder: clarinet 2's held notes, bars 9-14, against Lensky's aria (rhythm ignored; its introduction and its voice), and the pizzicato bass, bars 10-12, against the second theme of Op. 72 no. 10.
- `hand_compare.py`, scratch copy with M3's bar windows: nothing new for the theme. New from the turned bar 35, as written: C, D, B, A against the scherzo of Symphony no. 1, four notes, lengths differ. Bar 14 has the same match.
- No part shows Lensky's figure.

## Likeness, memory only
Theme, bar 3 (F-sharp, G, low G, A, B-flat, then G, E-flat, C, A): I can name nothing. Fairly sure. The other changes are chord notes.

## Weakest bar
**21.** Whether a soft G is heard under fading horns, or only blurs them, cannot be told from the page.
