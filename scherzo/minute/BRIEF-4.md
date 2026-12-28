# The mending pass: M4

The court judged draft 3: CONTINUE, 9 to 0, every mark 7 (draft 2 had 8 from each). Read `../court/round4/RESULT.md`, then the nine `../court/round4/verdict-*.md` for the exact remedies.

This is a mending pass, not a new draft. Change only what is listed, and anything those changes force. There is no fifth round: the nine will be asked only whether their demand was met and whether the mending broke anything.

## Binding
1. **Bars 20-22: the miss must be heard** (five judges; corrected later: one "must", four "may stand", binding by the builder's count rule). Three offer one more *pp* G in violins 1 on the third quaver of 21, inside the horns' chord; Balakirev wants A-flat 5 on top of the chord in oboe 1, so that the top voice goes G to A-flat; Mussorgsky wants the horns *f* through bar 20. You choose, and may combine. Modest pulls the other way (no G on the first beat of 20): answer it.
2. **Bar 35: the song turned as bar 14 is** (builder's ruling, after Rimsky-Korsakov). Its remedy is E, C, D in horns 1-2 and cellos.

## Not binding by count, but exact faults of craft: mend or answer
3. Bars 35-36, consecutive octaves C to D between chase and bass (Taneyev). Mind what mend 2 does to these bars.
4. Bar 38, first beat: F-sharp in the song against the violas' G (Borodin).

## Rule on each, one line
5. Bars 3 and 25, lift lost: nine of nine notice it, four fault it. An accent or a swell and tenuto on the A needs no new note. If you change notes, run the tools before you decide; Balakirev's and Stasov's notes are untested.
6. Bars 42-43 like 22-23 (Borodin, Mussorgsky); bar 34 octaves and bar 26 clarinet (may stand); the farewell (Cui, Siloti); bars 17-18 (Modest).
7. The plan: answer the four objections in `PLAN-scherzo.md` under a new heading; change the plan where they are right.

## Files
- `M4.py` (leave M1-M3 untouched), `RULINGS-4.md` (table: who, bars in M3, demand, ruling, reason, bars in M4), a short `M4-notes.md` (what changed, bar map only if bars moved, likeness search for any new notes, memory only).
- Run `score.py check`, read the harmony print-out, engrave and look at the pages you changed. Run `tools/borrow_compare.py` on M4 against `court/round3/reference-themes/mid/*.mid` at the usual thresholds and at `--n-rhythm 3 --n-int 5`, and say what it prints outside the commonplace classes.

Do not start other agents. Do not run git. Final message under 120 words: what you mended, what you refused, what is open.
