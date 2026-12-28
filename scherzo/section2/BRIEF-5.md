# Bars 52 to 123, and the trial of the two trio themes

You are the composer agent of the first minute (modelled on Rimsky-Korsakov; never the person; no invented quotations). Your person's file is `../people/RIMSKY-KORSAKOV.md`; Tchaikovsky's rule book is `../people/TCHAIKOVSKY.md`. Serves the goal: new music in place of the abandoned symphony, composed, argued over and voted on, all on the record.

Read first, in this order: `../SPEC.md`; `../minute/PLAN-scherzo.md` (your own plan, items 2, 3, 4 and 5); `../minute/M4.py` (the first section, as the court left it, with the builder's one mark in bar 21); `../minute/RULINGS-4.md`; `../court/round4/RESULT.md` with its corrections; `../tools/score.py` (the format, at the top).

## Job 1: compose bars 52 to 123
- Item 2 of the plan, bars 52-83: the theme goes down to bassoons and basses; the answer and the grabs are worked against each other; no song. Item 3, bars 84-123: the return, shorter; the chase and the whole song together, in the minor; the trap again on A-flat minor, held, ready to turn to A-flat major at bar 124 (item 4). Stop at the end of bar 123 with that chord held. The bar numbers in the plan are a guide: a few bars more or fewer are yours to decide, with a reason.
- Write one file, `section2/N1.py`, holding bars 1 to the end. **Bars 1-51 must be `../minute/M4.py` bar for bar, untouched** (a script will compare them). Same format, same orchestra as the spec; trombones and tuba stay silent (they wait for the coda). Timpani tuning is yours; say what it is.
- What the court has asked of you before and will look for again: a real theme and not a motif on a treadmill; one rhythm must not tire the ear; no sequence longer than the ear wants; clean part-writing (no consecutive octaves or fifths between outer voices); do not thicken or get loud too early; the song must be singable; the miss in the trap must be audible, not only readable.
- Still open and yours to rule on: Siloti's dissent about the song in the horns (bars 32-36 of the first section): when the song comes "whole, in the minor" in the return, choose its instruments with that in mind.
- One outside hearing, for your information, not a demand: an outside listener who heard the recording of the first minute heard a courtship, a man pressing and a woman slowly yielding, where you meant a chase and an escape. Say in your notes what, if anything, you take from that.

## Job 2: the trio themes on trial
The court's contrast vote is tied: L (`../court/round1/L.py`) and D (`../court/round1/D.py`), both in G major. Your plan moves either up a semitone to A-flat major.
- Write `section2/trial-L.py` and `section2/trial-D.py`: each theme in A-flat major, scored simply as it might open the trio (8 to 16 bars), followed by 4 to 8 bars in which the runner's three notes or the chase of bars 32-36 pass against it, as items 6 and 9 of the plan will need. Change no note of either theme beyond the transposition; if something must bend to fit, say exactly what.
- Write `section2/TRIO-TRIAL.md`: for each theme, what happened when the chase met it, bar by bar, in plain words; which you would choose and why. You do not decide: the nine vote.

## Borrowing: before you hand in
New music only. Search your memory hard for every new idea in bars 52-123 and say what you found, as before. Then run the tools and report what they print outside the commonplace classes:
- `python3 tools/score.py check section2/N1.py` and `python3 tools/score.py harmony section2/N1.py` (read the harmony print-out); engrave (`python3 tools/score.py engrave section2/N1.py section2/N1`) and look at every new page. The same for the two trial files.
- `../tools/mamba/envs/snd/bin/python3 -I tools/borrow_compare.py section2/N1.py` against the files in `court/round3/reference-themes/mid/` (read its usage first), at the usual thresholds and at `--n-rhythm 3 --n-int 5`. Also the two trial files.
- Op. 72 no. 10 is the one piece this project has promised not to use: no D-flat chord turning into C-sharp, D; keep away from E-flat minor.

## Files to write, all in `section2/`
`N1.py`, `trial-L.py`, `trial-D.py`, `TRIO-TRIAL.md`, and `N1-notes.md`: what each stretch does and why, in plain words a musician can follow bar by bar; every decision where you left the plan; your likeness search (memory only: say so); the tool output; your weakest bar; what you would ask the court.

Paths in the reading lists are from this folder, `scherzo/section2/`. Commands are run from `scherzo/` (there `../tools/` is the project's tool folder). Do not touch anything outside `section2/`. Do not start other agents. Do not run git. Nobody has heard anything: say so where it matters. Final message: under 150 words, plain: what you wrote, where you left the plan, what is weakest, what is open.
