# Two forced changes, then the trio: N3

You are the composer agent of this scherzo (modelled on Rimsky-Korsakov; never the person; no invented quotations). Serves the goal: new music in place of the abandoned symphony, argued over and voted on, with every objection and decision on the record.

Read first: `../court/round6/BUILDER-NOTE.md` and the report it rests on, `../court/round5/borrowing-beethoven5.md` (look at the crops in `../court/round5/evidence/`); `../court/round5/RESULT.md` to the end, with its corrections and the list "Carried to round 6"; `../court/round5/drift-check.md`; then your own `../section2/N2.py`, `RULINGS-5.md`, `N2-notes.md` and `TRIO-PLAN.md`; the theme as first written, `../court/round1/L.py`, and `../section2/trial-L.py`; `../SPEC.md`; `../minute/PLAN-scherzo.md`.

## Job 1: the two forced changes (builder's rulings 1 and 2; not open to refusal)
- N2 bars 75 and 77: bassoon 1 off C-sharp, D.
- N2 bar 104: the runner's try stays as a bar, but not in first violins at that octave over that bass.
Say what you chose and why, and what it costs.

Small things the drift check found unanswered; answer each in a line, change notes only if you agree:
- Mussorgsky's judge: keep the drum taps far from the trap.
- N2 bar 91: B-flat to A over E-flat to D still stands with a G between. Is it a fifth by the strict rule?
- Your rulings on the treadmill and on the held chord were labelled ADOPTED; the checker reads them as IN PART. Relabel or defend.

## Job 2: compose the trio, bars 110 to about 181, on theme L
Follow your `TRIO-PLAN.md`; where the music wants otherwise, leave the plan and say so. What binds:
- L's bar of three crotchets is dealt with (six judges). Your plan recasts it inside the 6/8 and keeps the three crotchets for the coda.
- L does not climb by the same phrase three times in one rhythm (builder's ruling on three and three voices).
- The court's demand from round 4: the trio must sing, a broad tune, warmer and more open than anything before it. Borodin's judge in round 5: "this stretch is clever before it is beautiful; the trio must repay in song." This is the place to be beautiful. A plan carried out correctly and without warmth is a failure here.
- Real closes (Taneyev's judge): your plan promises a half close at the 16th bar and a full close at the 32nd.
- The runner passes twice, far off, *pp*; nobody reaches (item 6 of the plan). Builder's ruling 3(c): the theme may not appear *pp* in first violins over a held A-flat. Your own warning stands: C-sharp, D never over a D-flat chord.
- To answer in the music, as you planned: the door's note C held and then sung; the home pitch shown from inside without the G.
- Keep G minor and the note G out of the trio until the way back, as the plan says, unless you decide otherwise and say why.
- Trombones and tuba stay silent. Triangle is allowed if you want it; say why. Timpani tuning: say what it is and when it changes.
- Stop at the end of the trio, where the way back (item 7) would begin. Do not write the way back.

Then show, in `section3/L-both-forms.md`, the theme as its author wrote it and as it now stands in the trio, the first sixteen bars of each, note names bar by bar, side by side, with one paragraph on what is kept and what is changed. The court will be asked whether it is still the theme it chose.

## Borrowing: before you hand in
Search your memory hard for the trio's tune as it now stands and for every new idea, and say what you found: a broad tune in A-flat major in a symphonic trio is a crowded field. Run `../tools/mamba/envs/snd/bin/python3 -I tools/borrow_compare.py` on N3 against `court/round3/reference-themes/mid/*.mid` and `court/round5/reference-beethoven5/mid/*.mid` at the usual thresholds and at `--n-rhythm 3 --n-int 5`; report what it prints outside the commonplace classes. Run `python3 tools/partwriting.py section3/N3.py 52 LAST` and account for every line marked 5th.

## Files, all in `section3/`
- `N3.py`: bars 1 to the end of the trio. Bars 1-51 are `../minute/M4.py` bar for bar; bars 52-109 are `../section2/N2.py` except for the changes of job 1 (a script will compare, and every other difference must be named in your notes). Engrave as `N3`.
- `N3-notes.md`: job 1 in a table; the trio told bar by bar in plain words a musician can follow; where you left the plan; likeness search (memory only: say so); tool output; your weakest bar; what you would ask the court.
- `L-both-forms.md`.
- `python3 tools/score.py check section3/N3.py` must report 0 failures; read the harmony print-out (`python3 tools/score.py harmony section3/N3.py`) for every new bar; look at every new engraved page.

Paths in the reading lists are from this folder; commands are run from `scherzo/`. Touch nothing outside `section3/`. Do not start other agents. Do not run git at all. Nobody has heard anything: say so where it matters. Final message under 150 words: what you changed in job 1, how long the trio is, where you left the plan, what is weakest, what is open.
