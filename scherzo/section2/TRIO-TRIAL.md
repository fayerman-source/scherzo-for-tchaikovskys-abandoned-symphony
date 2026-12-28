# The two trio themes on trial: L and D in A-flat major

By the composer agent modelled on Rimsky-Korsakov; not the person. Written and read on paper. **Nobody has heard anything.** I do not decide: the nine vote.

Files: `trial-L.py` (24 bars), `trial-D.py` (20 bars), each engraved (`.png`) and checked.

## What was done to each theme
- Moved up one semitone by a script, note for note, every part I kept. **No note of either theme was bent.**
- Tempo set to the scherzo's (126; both were written at 132).
- Left out, because the scherzo's own chase must take their place: in L the flute and both clarinets (the staccato chatter); in D the flute and violins 1 (the muted three-note figures). Everything else stands as its author scored it, dynamics included.
- Spelling only: L's D-sharp became E natural; D's D-flat chord became D major and is written D, F-sharp, A.
- Then, in the theme's last eight bars, flutes add: the runner's three notes, *pp*, twice (as item 6 of the plan needs), and four bars of the chase of bars 32-36, *f*, a semitone up (as item 9 needs). The chase is the same four bars in both files, at the same pitch, so the comparison is like for like.

## L, bar by bar
Bars 1-16 are its opening paragraph (cellos, violins 1 two bars behind, plucked bass). Bars 17-24 are its closing statement, violins in octaves, *f*.
- **17.** Tune holds A-flat. The three notes D, E-flat, A-flat pass on the second beat, a sixth and more above the bass, *pp*. Clean.
- **19.** Tune holds E-flat in the same octave the flute uses. The flute's D strikes a semitone under it (the checker prints it). Cure without touching the tune: the three notes an octave lower, or in bar 20.
- **21.** Tune holds C. Chase: G, A-flat, E-flat, B-flat, C. It fits and ends on the tune's own note.
- **22.** The tune moves in three crotchets, D-flat, C, G. The chase moves in two: D, E-flat, A-flat, F, E-flat. Two things happen. The rhythms cross, three against two, and that is alive. But the chase's first note, **D natural, strikes the tune's D-flat in the same octave**. That is a fault. Cure: the chase begins this bar on G, or enters an octave lower.
- **23.** Tune holds A-flat. Chase: C, D-flat, B-flat, E-flat, C, A-flat. Clean.
- **24.** Tune ends on A-flat. The chase's G strikes under it on the first quaver. Cure: the chase rests on that quaver.
- **In sum.** L is long notes with one bar of moving crotchets in every four. On the long notes the chase passes freely. On the moving bars it collides, well in rhythm and once badly in pitch. And L has **gaps**: in bars 4 and 8 of the opening the tune rests for half a bar. Item 9 wants the chase "first between its phrases, then across them"; L offers both without being rewritten.

## D, bar by bar
Bars 1-12 are its tune (clarinet and violas, horns' drone, plucked bass). Bars 13-20 are its second part.
- **13.** Tune holds C over the drone. The three notes D, E-flat, A-flat pass an octave above. Clean.
- **15.** The tune swerves to its foreign chord. In G major that chord was D-flat major. **A semitone up it is D major: the dominant of the scherzo's own G minor.** I tried the three notes at their home pitch, C-sharp, D, G: the first two fit, the **G strikes the tune's F-sharp** (the checker prints it three times). At the new pitch, D, E-flat, A-flat, two of the three notes are foreign to the chord. So in this bar the runner's notes fit at neither pitch; only C-sharp, D without the G would.
- **17.** Tune holds C, then moves D-flat, C on the last two quavers. The chase holds its crotchet B-flat exactly there. Tune and chase are an octave apart, so nothing is printed, but B-flat, C, D-flat sound together: the tune's only movement in the bar falls on the beat where the chase leans.
- **18.** Tune holds G, the leading note. Chase: D, E-flat, A-flat, F, E-flat. A-flat over G, a ninth apart; it passes.
- **19.** Tune holds A-flat. Clean, but horn 1's small E natural to E-flat meets the chase's E-flat.
- **20.** End.
- **In sum.** D has fewer collisions on paper, mostly because it lies an octave under the chase. Three things weigh against it. It is *p*, clarinet and violas over a drone: a chase at *f* will cover it, and at *pp* is no chase. It has no gaps: it ties over almost every bar line, so the chase can only go across it, never between. And its foreign chord, in this key, opens a window on the home dominant in the middle of the trio.

That last point cuts both ways and the court should weigh it. The plan keeps G out of the trio until the way back (item 7: A-flat slips down to G). D's chord would show the way home early. Somebody may think that a gift.

## Which I would choose
**L.** Reasons, in order:
1. The plan asks for a broad tune, diatonic, in long phrases, more open than the scherzo's winding song. L is that. D is inward and has a chromatic turn at its centre.
2. L can be sung *f* by the violins, as its author already scored it; the coda needs a tune that a chase can break into without drowning it.
3. L has rests between its phrases. The chase can break in there first and across the tune later, as item 9 asks.
4. L's faults against the chase are three single notes, each cured by moving the chase, not the tune.

Against my own choice: L's bar of three crotchets is the same device as bar 14 of the scherzo's song, so L is the lesser contrast in rhythm. D's drone and stillness would be the greater change of world. And L's rhythm is the same in every four bars; over 72 bars of trio that will need care.

## Tools
- `score.py check`: both 0 failures. Remarks: L five (bars 19, 22, 24, described above), D three (bar 15, described above).
- `score.py harmony` read for both; both pages looked at.
- `borrow_compare.py` against the nine reference files: "none" in all 18 lists for both, and nothing outside the commonplace classes at `--n-rhythm 3 --n-int 5` (`tool-output-trial-*.txt`).
- Likeness, memory only: the two themes were judged in rounds 1-3; I add nothing. The added flute notes are this scherzo's own.
