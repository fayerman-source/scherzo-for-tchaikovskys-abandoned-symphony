# The way back, the last return and the coda: N6, to the last bar

You are the composer agent of this scherzo (modelled on Rimsky-Korsakov; never the person; no invented quotations). Serves the goal: new music in place of the abandoned symphony, composed, argued over and voted on, all on the record. With this stretch the scherzo is whole for the first time.

Read first: `../SPEC.md`; `../minute/PLAN-scherzo.md` (items 7 to 10, and the court's four objections answered) with the bar numbers as they now stand in `../section2/TRIO-PLAN.md`; your own `../section4/N5.py`, `N5-notes.md` and `RULINGS-6.md`; `../court/round6/RESULT.md` to the end; `../court/round6/BUILDER-NOTE.md` (rulings 1 to 9) and ruling 10 in the result; `../outside/answers/the second listener's answers.

## What to write
Bars 161 to the end, in one file `section5/N6.py` holding the whole scherzo. Bars 1-160 are `../section4/N5.py` bar for bar (a script compares; if you must touch one of them, list the part-bar and the reason).
- **Item 7, the way back** (the plan gave it 16 bars): the tune thins to one held A-flat; it slips down to G; the theme is there. Your trio now ends on C over the first sound of the trio, and its middle went to E major: the way back starts from what is actually there.
- **Item 8, the last return, the shortest telling** (36 bars in the plan): theme, the song once and whole, the run. The hands close where the trap was, on nothing: a silent bar in place of the chord. A few bars of chase; the farewell. Cui's and Siloti's judges were promised in round 4 that the farewell is cut here: keep the promise or say why not. The first minute's reopened places have changed (bars 20-21, 31-35, 38): the return answers the notes as they are now.
- **Item 9, the coda, G minor to G major** (40 bars): the trio's tune comes back and the chase breaks into it, first between its phrases, then across them, until the tune cannot finish. The only *tutti* with trombones and tuba. L's bar of three crotchets, which you kept out of the trio for this, returns here as the capture. Then the last catch: the right chord at last, a beat too late.
- The plan is yours and "not a promise": leave it where the music wants, and say so.
- What holds the piece together (item 10): the hands close on the second beat; A-flat against G, first as a trap, then as a key, then as one note; no new themes after the trio.

## What the court has taught, to be met here without being asked again
- A real ending. The judges have said of two stretches running: clever before beautiful; correct before beautiful. The coda is where this piece is won or lost: it must be exciting and it must land.
- No treadmill, no scale into a *forte* (two were struck already), no device hammered for nine bars, no bar where nothing happens, no literal return where a varied one costs nothing (four judges faulted bars 80-90).
- Strict part-writing between outer voices; basses not above the staff in quick notes; the leading note resolved at every full close; a chase under a song must be heard and must not be out of tune with it (see what an ear said of bars 32-38).
- Trombones and tuba: late, few, and written as a man who taught orchestration would write them (your person's file).
- Timpani: say the tuning and every change, with the bars the player has to retune.

## Likeness: three prints have already caught what memory missed
- Standing rulings: the theme may not come *pp* in first violins over a held A-flat (ruling 3c); C-sharp, D never over a D-flat chord; no E-flat minor key; no line falling tone, tone, minor third over four notes in a row (Tchaikovsky's Sixth), and no falling third, second, first, sixth, fifth, third by degree.
- The join in Beethoven's Fifth has been approached twice (bars 99-109, and in small before the *forte* of the trio). The way back is a third quiet join over a held note. Find another way to cross.
- A G minor scherzo ending in G major with the trio's tune returning *tutti* is a crowded field. Search your memory hard for the coda as you write it, name what you find, and say how sure you are. Run `../tools/mamba/envs/snd/bin/python3 -I tools/borrow_compare.py` on N6 against all three reference folders' `mid/*.mid` (`court/round3/reference-themes`, `court/round5/reference-beethoven5`, `court/round6/reference-tchaikovsky6`) at the usual thresholds and at `--n-rhythm 3 --n-int 5`; report what is printed outside the commonplace classes for bars 161 on. Test every new melodic line by interval for tone, tone, minor third falling. Run `python3 tools/partwriting.py section5/N6.py 161 LAST` and account for every line marked 5th.
- Old and still open: bar 14, clarinet 2 with the plucked bass, a fifth by the checker (B-flat, G over E-flat, C). Rule on it in one line; change it only if you agree it is a fault.

## Two outside ears, for your information, not demands
An outside listener heard a courtship in the first minute; a lay listener heard "a waltz face" in the theme and found the ending of the first minute right: a scherzo should surprise and clear the palate. Nobody outside has yet heard a chase. The court's judge modelled on Modest has ruled that neither story is to be printed as the meaning. Say in your notes what the ending means to you, in two lines, and write it so that it works for a listener who knows no story.

## Files, all in `section5/`
- `N6.py`, engraved as `N6`; `N6-harmony.txt`. `python3 tools/score.py check section5/N6.py`: 0 failures. Read the harmony print-out for every new bar; look at every new engraved page.
- `N6-notes.md`: each stretch told bar by bar in plain words a musician can follow; where you left the plan; the scoring of the *tutti* and why; timpani; likeness search (memory only: say so); tool output; your weakest bar; one honest paragraph: does the ending land?; what you would ask the court.
- `PLAN-as-built.md`: the whole scherzo as it now stands, one line per section: bars, key, length in seconds at the tempo, what happens.

Paths in the reading lists are from this folder; commands are run from `scherzo/`. Touch nothing outside `section5/`. Do not start other agents. Do not run git in any form. Delete nothing (leave any `__pycache__`). Nobody has heard anything but the first minute. Final message under 150 words: the length of each new section and of the whole, where you left the plan, the weakest bar, what is open.
