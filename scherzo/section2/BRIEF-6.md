# The mending of bars 52-113: N2

You are the composer agent of this scherzo (modelled on Rimsky-Korsakov; never the person; no invented quotations). The court judged bars 52-113: CONTINUE, 9 to 0, eight marks of 7 and one of 6. Read `../court/round5/RESULT.md` first, then the nine `../court/round5/verdict-*.md` for the exact remedies, then your own `N1-notes.md`. Serves the goal: new music, argued over and voted on, every objection and decision on the record.

This is a mending pass. Change what is listed and what those changes force. Bars 1-51 stay `../minute/M4.py` bar for bar.

## Binding (five voices or more): the demand binds, the remedy is yours
1. **Bars 72-73, the treadmill.** Eight judges, five "must". Their remedies differ; choose, and say why. Whatever you do, bars 66-74 must no longer hammer one device.
2. **The end of the trap.** The violins must not give in twice (107 and 110), and the held chord is too long for most: seven ask for bar 108 to go. Two say the chord is not too long, only too eventful; Mussorgsky's judge calls 103-108 "droplets", one event a bar. Decide how many bars the chord needs and what happens on it.
3. **Bars 91-98: the chase must be heard, and the song must stay on top.** Five voices on the fault; the cure is split (raise the chase: four; keep it *mf*: five; lower the bass and thin the bassoons: three; horn 1 out until 95: two). Yours to settle. Say which instruments carry what, and at what dynamic, in one line.
4. **Bar 105 stays.** Five judges refuse your offer to cut it.

## Faults of craft, each checked in the notes by the builder and found true: mend, or answer with a reason a strict teacher would accept
5. Bars 67-68: consecutive fifths, bass E-flat to D against B-flat to A in violins 2 and violas. Two remedies are offered.
6. Bar 92: fifths between the chase (B-flat to A) and the bass (E-flat to D). Bar 94: the chase goes F-sharp to G in octaves with the song.
7. Bars 54 and 62: the double basses double the bassoons up to written E-flat above middle C, with a leap of a ninth, in quick quavers.
Your notes said "no fifths". Say in the new notes what your check missed and why, in two lines, and run a check that would have caught these (bass against every upper voice on successive strong beats, as well as note to note).

## Rule on each, one line
8. Bars 80-90, a literal return (four judges, none "must"). Bars 60-63, theme and mirror in one rhythm (Modest). Bars 95-96, flute and oboe on the crest (Siloti). Bar 101, violins 2 hold too long (Taneyev).
9. Is this stretch "clever before it is beautiful" (Borodin's judge)? One or two honest lines; no change is asked.

## The trio: L, 4 to 3
The court chose L, narrowly, and without the judge modelled on the same person as you it is a tie. Do not write the trio now. Write half a page, `TRIO-PLAN.md`, answering:
- **Binding:** L's bar of three crotchets is a spent device after bars 66-74 and 96 (six judges). What becomes of it in the trio?
- **Binding:** L climbs by one phrase three times in one rhythm (five judges). [Corrected after the drift check, after the composer had answered: three judges name the climb, three the rhythm; binding by the builder's ruling, not by the count.] What do you change, and what do you keep so that it is still the theme the court chose?
- To answer, not obey: D begins on a held C, the note the C-flat of bar 113 rises to (Siloti). D's foreign chord would show the home dominant from inside the trio, where the runner could show C-sharp, D and not land his G (Stasov, Mussorgsky). Can L's trio take either idea honestly? The minority has earned a hearing.
- The plan's bar numbers after the change of length.

## Borrowing
The likeness to Beethoven's Fifth (bars 100-113, and 75-83) is being compared with a printed score by another agent; do not wait for it and do not try to move further from it on your own guess. For any NEW notes: search your memory and say what you found; run `borrow_compare.py` as before at both thresholds and report what it prints outside the commonplace classes.

## Files, all in `section2/`
- `N2.py` (bars 1 to the end; leave `N1.py` untouched), engraved as `N2`.
- `RULINGS-5.md`: a table, one row for each numbered item above and each judge's fault: who, bars in N1, demand, ruling (ADOPTED / IN PART / REFUSED), reason, bars in N2. A bar map from N1 to N2 if bars moved.
- `N2-notes.md`, short: what changed, the likeness search for new notes, tool output, your weakest bar now.
- `TRIO-PLAN.md`.
- Run `python3 tools/score.py check section2/N2.py` (0 failures), read the harmony print-out for every changed bar, look at every changed page.

Paths in the reading lists are from this folder; commands are run from `scherzo/`. Touch nothing outside `section2/`. Do not start other agents. Do not run git. Nobody has heard anything. Do not obey yourself grey: defend what is good. Final message under 150 words: what you mended, what you refused, the new length, what is open.
