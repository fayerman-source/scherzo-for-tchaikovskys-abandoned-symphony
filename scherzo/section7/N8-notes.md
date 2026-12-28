# N8: the last mending before the recording

By the composer agent modelled on Rimsky-Korsakov; not the person; no words here are his. Composed on paper. **Nobody has heard a bar of what is changed here.**

`N8.py`: 217 bars, as N7. No bar added or taken out. 56 part-bars differ from N7; notes differ in 9 of them. `build-N8.py` makes `N8.py` from `../section6/N7.py` and states each change as old bar, new bar; it is kept this time.

## What changed and why
- **169.** Oboe 2 D5, second violins A4 and F-sharp5: the hands close on a plain D major triad. The seventh is gone from the chord; the tune's C, B-flat, A above it has it and resolves it. No C sounds two quavers before the C-sharp of 170.
- **170.** The two bassoons hold G through the bar. The second half of the bar was my weakest place and Taneyev's "thin".
- **171.** Horn 4 on G3. The cellos do not pluck the E-flat. A comma before the barline.
- **208-211.** The held chord strikes *ff*, falls to *mf* in the second bar, strikes *ff* again in the third with trumpet 1 on D5. Trumpet 1 now goes G4, D5, then the hammer's B, A, E, and holds D5 through 213-214: one rising line. The triangle is as it was.
- **Kettledrums.** Both retunings marked: low drum at 162, high drum at 172.

## Read across the rests, voice against voice (161-190, 206-217)
- **168 to 169.** Second violins with D5 in 169 would have followed the bass from G to D in octaves. Changed to A4 before it left my desk. The violas' A3 and the second violins' A4 are the same octave doubling they have had since 165.
- **169 to 171, the hands' two chords.** Bass D to E-flat. Oboe 1 F-sharp to G (thirds). Oboe 2 D5 to B-flat4, contrary to the bass, octave to fifth. Clarinet 2 D4 to G4, octave to third. Kettledrum D to E-flat is the bass. Clean.
- **171 to 172.** E-flat major to C minor, bass E-flat to C. Horn 4's G3 is taken up by clarinet 2's G3: the same note. Clarinet 1 comes to C4 from G5 of the theme. The cellos begin on the chord's E-flat. The only fifth over the E-flat is oboe 2's B-flat4; it goes nowhere, and the nearest G in 172 is an octave and a third below it in another instrument.
- **207 to 208.** As in N7: A-flat to G in four voices, A-flat to B in two (refused above).
- **209 to 210, 211 to 212.** Only trumpet 1 moves (G4 to D5; D5 to B4); every other held voice restrikes its own note. Nothing to run parallel with.
- **`across-rests.py`** (mine, new, in this folder): it lets each part's last note stand through its rests, up to a bar and a half, and prints fifths and octaves. 161-190: **3 lines marked 5th**, all one note: oboe 2, D5 (169) to B-flat4 (171), against the bass G to E-flat in bassoons and plucked basses. I keep it. The oboe's D sounded over D, not over G; the bass went D, G, G, E-flat while the oboe was silent for eight quavers. Between the oboe's two notes and the bass notes under them the motion is contrary. A stricter reader may call it; the cure would be to take the B-flat out of the chord of 171, and it is now the chord's only fifth. 206-217: **0 marked 5th.** The tool does not see a voice passing from one instrument to another (it does not print Taneyev's horn 4 and clarinet 2 in N7): that I read by eye, as above.

## Tool output (run from `scherzo/`, plain `python3`)
- `python3 tools/score.py check section7/N8.py`: **FAILURES 0.** 14 remarks, the same 14 as N7, to the letter (`tool-output-N8-check.txt`).
- `python3 tools/partwriting.py section7/N8.py 1 217`: **no line marked 5th** (`tool-output-N8-partwriting.txt`, 4603 lines). Against N7: three octave lines gone, all the cellos' plucked E-flat in 171; none new.
- `python3 tools/score.py harmony section7/N8.py`: `N8-harmony.txt`. Two lines differ from N7: 169, second beat, {D F# A} for {C D F# A}; 170, second beat, bass G2 and {D Eb G} for {D Eb}.
- `python3 section7/across-rests.py section7/N8.py 161 190` and `206 217`: `tool-output-N8-across-rests.txt`; told above.
- `python3 section7/compare-N7-N8.py`: 56 part-bars differ (`tool-output-N8-compare.txt`).
- Engraved as `N8`, 15 pages. Looked at: 12 and 15. Two warnings, both about page 15: "compressing over-full page by 8.8 staff-spaces", "page 15 has been compressed". No errors.
- **Not run:** `borrow_compare.py`. No melodic line is changed: the new notes are one held trumpet D, two held bassoon Gs, and three notes inside chords. The two bars 210-211 have still not been read against the print of the Sixth's third movement by eye.

## What I now doubt
1. **208-209, the fall to *mf*.** The A-flat has waited two bars to fall to G; now the chord it falls to gives way after one bar. On paper the chase comes through and 210 becomes a stroke. In sound the arrival may seem to flinch. If so: keep the trumpet's D and take the marks out again.
2. **170, the bassoons.** Nine called the bar bold as it stood. Two bassoons on one G are not a chord, but the bar is no longer one voice over one plucked note.
3. **171, the chord.** With horn 4 on G the E-flat chord has one B-flat (oboe 2) among many Gs. It will sound as a third more than as a triad.
4. **The comma before 172** costs the scherzo its pulse for a moment, and the recording will not have it unless it is put in by hand.
5. **169, second violins on A.** Not Taneyev's letter. His point was the C; the C is gone.
6. Oboe 2, 169 to 171, as told above.

## PLAN-as-built
No figure changes: 217 bars, 207 seconds, every section as in `../section6/PLAN-as-built.md`. Its words for 208-214 ("the brass chord struck twice") still hold. Not written again.
