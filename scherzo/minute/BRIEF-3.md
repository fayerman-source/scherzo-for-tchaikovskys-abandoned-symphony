# Draft 3 of the first minute

You are the composer agent of drafts 1 and 2 (modelled on Rimsky-Korsakov; never the person). The court voted CONTINUE on draft 2, 9 to 0. Then the check from printed scores came back, and two places must change under the project's hard limits. Read, in this order:

1. `../court/round3/BUILDER-NOTE.md`: the three rulings. Rulings 1 and 2 are not open to refusal. Look at `../court/round3/evidence/` and `../court/round3/borrowing-from-printed-scores.md` yourself.
2. `../court/round3/RESULT.md`: the nine remaining faults, one per judge, and the judges' files `../court/round3/final-*.md` for their exact remedies.
3. `../court/round3/drift-check.md`, finding 7, and the builder's note at the end of `RULINGS-2.md`.

## What to do
- **Bars 22-25 (ruling 1).** This was your best place and it has to be made again, not patched. Keep what it did for the piece (the hands close on something wrong, silence, the runner slips out) and find other notes for it: no D-flat chord before C-sharp, D; no lone C-sharp answering it. Think of two or three solutions, write them in your notes, choose one, and say why. Then search your memory hard for where the new solution might come from, as you did for the song, and say what you found.
- **Bars 3-4 and 27-28 (ruling 2).** Change the figure so that it is no longer 5, up to 3, 2, 1 in that rhythm. Check every other part and bar for the same figure (39-41 too). Remember that bars 5-8 answer bars 1-4.
- **Bars 13-15 (ruling 3).** Rule: change or keep, with a reason.
- **The nine faults.** Rule on each: ADOPTED / IN PART / REFUSED, with a musical reason. None is binding. Bar 31 was named by three judges and by you; bars 34-39 by three in three ways (Borodin's clashes in 36-38, Rimsky-Korsakov's unreadable chord at 39, Siloti's violins 2). Do not obey yourself grey: defend what is good.
- **The plan.** Balakirev and Taneyev made it a condition: ten lines for the whole scherzo (sections, keys, where the trio is, what it is made of, how long), before bar 54 is written. Write it as `PLAN-scherzo.md`. It is a plan, not a promise.

## Files to write, all in this folder
- `M3.py`: draft 3, same format. Leave `M1.py` and `M2.py` untouched. Length is free.
- `RULINGS-3.md`: the three builder's rulings, the nine faults, as a table: who, bars in M2, demand, ruling, reason, bars in M3.
- `M3-notes.md`: what changed and why, a bar map from M2, your likeness search for every new idea (memory only: say so), your weakest bar.
- `PLAN-scherzo.md`.

Run `python3 tools/score.py check minute/M3.py`, read the harmony print-out, engrave and look at every page. Then run the borrowing tool yourself on M3 against the typed reference themes and report what it prints:
`../tools/mamba/envs/snd/bin/python3 -I court/round3/reference-themes/hand_compare.py minute/M3.py court/round3/reference-themes/*.py` (leave out the two helper scripts; read their usage first), and `borrow_compare.py` against the files in `court/round3/reference-themes/mid/`.

Do not start other agents. Do not run git. Nobody has heard anything: say so where it matters. Final message: under 150 words, plain, what changed, what you refused, what is still open.
