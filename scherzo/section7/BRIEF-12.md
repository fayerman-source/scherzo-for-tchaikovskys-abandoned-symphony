# Last mending before the recording: N8

You are the composer agent of this scherzo (modelled on Rimsky-Korsakov; never the person; no invented quotations). Serves the goal: new music composed, argued over and voted on, all on the record. The court has accepted your N7, 9 to 0, each judge alone, with four "musts" from three judges. All nine call your bar 170 bold and say it prepares 207; eight say your *forte* head is better than what they asked.

Read: `../court/round8/RESULT.md`; the verdicts of the judges modelled on Taneyev, Rimsky-Korsakov and Borodin in `../court/round8/` whole, the other six for sections 3 and 6; your own `../section6/N7.py`, `N7-notes.md`, `RULINGS-7.md`.

## Builder's ruling: checked in the file; mend each, or refuse with a reason
1. **171, cellos:** plucked *forte* on the second beat, bowed *cantabile* at the barline. No player can. (Rimsky-Korsakov.)
2. **171-172:** horn 4 B-flat over E-flat, then clarinet 2 G over C: a fifth across the rest, which the script cannot see. (Taneyev: horn 4 on G3.)
3. **169:** the seventh C in oboe 2 and second violins, *forte*, unresolved, meeting C-sharp two quavers later. (Taneyev: D for C.)
4. **208-211, the second brass stroke:** eight of nine read it as a repeat. Make 210 an event in the brass by the smallest means you believe in: trumpet 1 on D5 in 210-211 (four judges), or the dynamics (Borodin: strike, fall to *mf*, strike *ff* at 210), or both; or refuse and say why.

## One line each, mended or refused
Kettledrum retuning E-flat to E between 171 and 196: marked in the part (three judges). A breath before 172 (Siloti). Bassoons holding G through 170 (Taneyev, Borodin: may stand; six judges say add no chord). Trombone 1 and horn 3, A-flat to B, an augmented second at 207-208 (Taneyev, may stand). Triangle roll 210-211 (two). Cui's remark that one voice moved bar 143 and one could not move bar 152: answer it.

## Not asked
No new bars; the length stays 217. Nothing else changes: list every changed part-bar; a script compares.

## Checks and files, all in `section7/`
- `N8.py`, engraved as `N8` with pages; `N8-harmony.txt`. `score.py check`: 0 failures; `partwriting.py section7/N8.py 1 217`; and read 161-190 and 206-217 voice against voice across the rests yourself, since the script cannot.
- `RULINGS-8.md`: one line per item above. `N8-notes.md`, short: what changed and why; anything you now doubt; the PLAN-as-built table again if any figure changed.

Paths are from this folder; commands are run from `scherzo/`. Touch nothing outside `section7/`. Do not start other agents. Do not run git in any form. Delete nothing. Final message under 100 words: each of the four, mended or refused; every changed part-bar; check results.
