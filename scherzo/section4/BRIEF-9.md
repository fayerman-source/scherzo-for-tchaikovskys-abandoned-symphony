# The trio mended, and two places of the first minute reopened: N5

You are the composer agent of this scherzo (modelled on Rimsky-Korsakov; never the person; no invented quotations). Serves the goal: new music, argued over and voted on, every objection and decision on the record.

Read `../court/round6/RESULT.md` first, then all nine `../court/round6/verdict-*.md` for the exact remedies, then `../outside/answers/the second listener's answers, then your own `../section3/N4.py`, `N3-notes.md` and `N4-notes.md`.

## What the court said, plainly
CONTINUE, 9 to 0, and every mark is 6. You were asked for the most beautiful place in the piece and were told you delivered the most correct one. Everybody agrees where it is beautiful: the long limb, bars 118-121 and 134-139. Everybody agrees where it fails: bars 146-149. This pass is not for tidying. Where the court's demands leave you free, write better music, and say in your notes what you did to make it sing and not only to make it right.

## Job 1: the trio. Binding (five voices or more): the demand binds, the remedy is yours
1. **Bars 146-149**: the clarinet may not copy the oboe (nine judges). Four would cut the bars; five would rewrite them, each differently.
2. **Bars 142-153 stand on one bass note for twelve bars** (five judges), and the judge modelled on your own person adds that the whole trio never leaves A-flat. You are free to rewrite 142-153 altogether, with another bass and another key if the music wants it. The runner's two passes may move, change or go (one judge calls them effects for score-readers; five call bar 151 one of the living bars: weigh it).
3. **Bars 152-153, a scale into the *forte*** for the second time in the piece (five judges; two say strike both).
4. **The off-beat pulse** (six judges): under 126-141 with the plucked bass it is called dance accompaniment by two; under 154-165 on one note all nine call it Tchaikovsky's manner. Find the trio's own way of moving. Whatever stays under 154-165 will be compared with a print.

## Faults of craft: mend, or answer as to a strict teacher
5. Bars 140-141: no leading note is resolved at the full close (the violas' G leaps to C and the seventh rises). The builder checked: true. Two judges offer A-flat and C for the violas in 141; one calls the tune's C falling to A-flat there a salon cadence. Bar 140 was changed in haste after the print: you may find it again, so long as violas and cellos do not fall third, second, first, sixth as they did.
6. Rule on each, one line: 126-133 repeat 110-117 note for note (Cui, Stasov: must; Siloti); the *forte* at 134-141 on a plucked bass alone (Borodin: must); the top note F spent at *forte* in 155 while the *fortissimo* at 162 reaches lower (Siloti: must); the tune landing in unison on the violas' held E-flat, 110-116 (three); the bass on A-flat since 99 (Cui); the routine close at 161-164 (Borodin).

## Job 2: the first minute, two places reopened by nine voices
The first minute was closed. An outside listener (a lay ear, on a recording with free samples) said the miss in bars 20-23 is not heard and that bars 32-38 sound false. All nine judges then found the cause in the notes. Change as little as answers it.
7. **Bars 20-21: the miss must be heard.** In bar 20 the violins' G is gone before the horns' chord comes; in bar 21 it is one staccato quaver inside four horns. Six would lengthen the G of bar 21; three would hold the G of bar 20 through the chord, as you yourself did at the return; one would mark the horns *fp*. Four say: no play with tempo. No bar may be added or cut in bars 1-51 (the bar numbers of the record depend on them).
8. **Bars 32-38: "false".** On each first beat, *forte*, the chase sets a note a semitone under the chord against a held note of the song, and in bar 33 the song holds C-sharp half a bar while the chase has already resolved it. Cures offered: flutes out of 32-36 (four); the song's C-sharp in 33 shortened or resolved (four); the chase's first quaver a rest in some bars (three); the song's F-sharp in 38 shortened (two). The builder's measurement, for what it is worth: the sampled flute is about 15 cents sharp on some of these notes, so part of what was heard is the recording. Taneyev's mend of bars 35-36 from round 4 must survive.
The court kept the theme's cell (the semitone from below) in round after round: do not remove it from the chase; make it sound meant.

## Borrowing
New notes: search your memory and say what you found. Then run `../tools/mamba/envs/snd/bin/python3 -I tools/borrow_compare.py` on N5 against `court/round3/reference-themes/mid/*.mid`, `court/round5/reference-beethoven5/mid/*.mid` and `court/round6/reference-tchaikovsky6/mid/*.mid`, usual thresholds and `--n-rhythm 3 --n-int 5`; report what is printed outside the commonplace classes. Check every line of the trio by degree against his second subject (3, 2, 1, 6, 5, 3 falling), as you did for N4. Run `python3 tools/partwriting.py section4/N5.py 1 LAST` and account for every line marked 5th in bars you changed.

## Files, all in `section4/`
- `N5.py`: bars 1 to the end of the trio (its length may change; say the new bar numbers). Outside the places named above it must equal `../section3/N4.py`; every changed part-bar is listed in your notes. Engrave as `N5`. `python3 tools/score.py check section4/N5.py`: 0 failures. Write the harmony print-out to `N5-harmony.txt` and read it for every changed bar. Look at every changed page.
- `RULINGS-6.md`: a table, one row for each numbered item and each judge's fault: who, bars in N4, demand, ruling (ADOPTED / IN PART / REFUSED), reason, bars in N5. Label honestly: last time two rulings called ADOPTED were IN PART. A bar map if bars moved.
- `N5-notes.md`: the trio's rewritten stretch told bar by bar in plain words; the two places of the first minute, old notes and new, and what each change is meant to let an ear hear; likeness search (memory only: say so); tool output; your weakest bar now; and one honest paragraph: is the trio beautiful yet, and if not, what stands in the way.

Paths in the reading lists are from this folder; commands are run from `scherzo/`. Touch nothing outside `section4/`. Do not start other agents. Do not run git in any form. Nobody has heard the trio. Do not obey yourself grey. Final message under 150 words: what changed in the trio, what changed in the first minute, what you refused, the new length, what is open.

## Addendum after the recount (same day; sent to the composer while at work)
A separate agent recounted the result (`../court/round6/drift-check.md`). Corrections and additions to this brief:
- **Bar 31 must change. Not open to refusal** (builder's ruling 10). Its four even quavers E, D, C, A fall tone, tone, minor third: the opening of the second subject of Tchaikovsky's Sixth, in his rhythm. The trio's bars 123-124 were made to change for less. The run must still land where it lands.
- **Test by interval, not only by degree.** Any single line falling tone, tone, minor third over four notes in a row is to be found and accounted for, in the trio and in the two reopened places. The checker names violins 131-134 (G, F, E-flat, C) and cellos 128-131 (F, E-flat, D-flat, B-flat), across phrase joints: change or defend.
- Item 2 above said five judges call bar 151 one of the living bars. Wrong: one does (Mussorgsky); four more say the trio belongs to the piece by it.
- Item 6: Siloti's fault at 126-133 is that both violin sections play in unison from the first note (firsts alone until 134), not the repetition. The repetition is Cui's and Stasov's. Left out of item 6: Cui's "C, B-flat, F six times" (must; cellos hold C in 128-129, no echo), and Mussorgsky's remark that 150-153 is the Beethoven join in small, "the second time here".
- Bar 140 was your own choice for consistency, not forced by the builder; the fault at 140-141 is still to be mended.
