# Mending after round 7: N7

You are the composer agent of this scherzo (modelled on Rimsky-Korsakov; never the person; no invented quotations). Serves the goal: new music in place of the abandoned symphony, composed, argued over and voted on, all on the record. The court has heard the whole for the first time, split 5 to 4, argued, and come to one demand.

Read first: your own `../section5/N6.py`, `N6-notes.md`, `PLAN-as-built.md`; `../court/round7/RESULT.md` to the end; all nine `../court/round7/verdict-*.md`; `../court/round7/conference/RESULT.md` and the nine files beside it; `../court/round7/drift-check.md`; `../court/round7/borrowing-ending.md`. If `../court/round7/borrowing-mendelssohn.md` exists when you start, read it too and say what you make of it; change nothing in bars 1-51 on its account without saying so first in your notes.

## What binds (five voices or more)
1. **The last return.** After bar 164 the theme is heard at home, rising to *forte*, before the song. The return is to be 28 bars for 21: the one length inside all nine judges' limits. The song stays where it is, whole, once; then the run, the bass drum alone, the silent bar, in that order; the farewell stays. Bars 161-164 stay.
   - Which seven bars is yours. On the table: bars 5-8 as they stand (the judge modelled on Rimsky-Korsakov; Siloti adds four of theme in the first violins); bars 23-29 with no run (Borodin); bars 83-89 (Taneyev: "every join exists"; its own named risk: 161-181 becomes 79-98 over again; Balakirev: 83-87). You may write otherwise, in existing matter, if you say why. No new theme.
   - This is the third time the theme comes home. It should not be a copy of the second: scoring, register or dynamics should know what has happened since (the trio, the door a semitone high). Read each join in the harmony print-out and on the page.
   - Quavers under the song do not bind (Balakirev for; Cui and Rimsky-Korsakov against by name).
2. **Bars 201-202 as four bars of G major** before the hammer (seven voices). How is yours. Proposals: second time trumpets on G5, no cymbals (Borodin); the chase a third higher the second time, cymbals the first time only (Siloti); an octave higher in piccolo, flutes, first violins (Stasov). Not a plain repeat unless you defend it.
3. **Piccolo an octave higher** in 194-198, 200, 204 (five; Taneyev: in 198 and 200 no higher than written A). Your notes claimed three octaves; there were two. Correct the claim.

## Builder's ruling: craft faults the builder checked in the file. Mend each, or refuse with a reason
- 205: the leading note of the dominant seventh is in horn 1 alone among ten brass; trumpet 2 to F-sharp4 (Rimsky-Korsakov, Taneyev).
- 199-200, brass: marked *ff* growing to *ff*; and *tr* missing in the drum at 202 and 205; cymbals 208 and bass drum 174 *secco* (Rimsky-Korsakov).
- 178: clarinet 1 *pp* staccato up to E-flat6 (Taneyev must, Rimsky-Korsakov may).
- 203: B-flat that rises to B, spelled A-sharp (Taneyev).
- Horn 2 held high *ff* in 194-198 (Balakirev, Mussorgsky, Siloti).

## Rule on each of these in a line: mended, or refused with the reason
Cui's two musts (the second-beat stroke in seven of nine bars, 189-197; flute and piccolo on the horn's phrase, 183-184). Bar 204, "a dead bar" (Mussorgsky, Stasov). The triangle in the *tutti* (Mussorgsky, Stasov). The bass drum three times in 203 (Cui, Taneyev). Trio 152, first violins on C7 (Balakirev against, Siloti for). Trio 143, the dominant one plucked quaver (Taneyev; Cui). The flutes of 32-35 entering on the second quaver, which two judges fear will sound late (Cui, Siloti); an outside lay listener heard "latecomers" in that place in the old version.

## Not asked
Do not lengthen anything else. Do not answer "Tchaikovsky's manner" (named by four judges, in four different places): the owner has not ruled on manner. Bars 1-160 stay bar for bar except where a ruling above touches them: list every changed part-bar. Bar numbers after 164 will shift: give old and new numbers in every note.

## Checks
- `python3 tools/score.py check section6/N7.py`: 0 failures. `python3 tools/partwriting.py section6/N7.py 1 LAST`: account for every line marked 5th.
- `tools/borrow_compare.py` on `section6/N7.py` against every reference folder's `mid/*.mid` under `court/` (rounds 3, 5, 6 and the two or three of round 7) at the usual thresholds and at `--n-rhythm 3 --n-int 5`; report what is printed outside the commonplace classes for the changed bars.
- Read the harmony print-out for every changed bar; look at every changed engraved page.

## Files, all in `section6/`
- `N7.py` (the whole scherzo), engraved as `N7` with pages; `N7-harmony.txt`.
- `RULINGS-7.md`: one line for each fault above: mended (how) or refused (why).
- `N7-notes.md`: the new last return bar by bar, with old and new bar numbers, and why these seven bars and not the others; the four bars of G major; every other change; your weakest bar now; one honest paragraph: does the piece now return, and does it end?
- `PLAN-as-built.md`: the whole scherzo as it stands, one line per section: bars, key, seconds, what happens.

Paths in the reading lists are from this folder; commands are run from `scherzo/`. Touch nothing outside `section6/`. Do not start other agents. Do not run git in any form. Delete nothing (leave any `__pycache__`). Nobody has heard anything but the first minute. Final message under 150 words: which seven bars and why; the length of the return, the coda and the whole; what you refused; the weakest bar.
