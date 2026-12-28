# M3: notes

51 bars at 126: about 49 seconds. Nobody has heard it. All of this is from the page.

## Bar map
| M3 | M2 | What |
|---|---|---|
| 1-2 | 1-2 | Unchanged |
| 3-4 | 3-4 | **New** second half of bar 3: A rising to B-flat |
| 5-8 | 5-8 | Unchanged |
| 9-16 | 9-16 | Cellos *mf* to *f*; violas join 13-15; bar 14 turned |
| 17-18 | 17-18 | Louder towards the run; flute's snap in 18 ends on B-flat |
| cut | 19-20 | |
| 19 | 21 | The run |
| 20-22 | 22-24 | **New** trap |
| 23-26 | 25-28 | Return, with the new bar 3; clarinet follows it |
| 27-28 | 29-30 | Unchanged |
| 29 | 31 | **New**: C, B-flat, A, a grab, the horns' D alone |
| 30-31 | 32-33 | Unchanged |
| 32-36 | 34-38 | Chase partly new; violins 2 silent; violas thinner in 36 |
| 37 | 39 | Chase begins A-flat, G, E-flat |
| 38-41 | 40-43 | Unchanged |
| 42 | 44 | Lone G, not C-sharp |
| 43-51 | 45-53 | Unchanged |

## Bars 20-22: three solutions
1. **The augmented sixth** (E-flat, G, B-flat, C-sharp), as the check suggests. Rejected: the C-sharp still hides in the chord and comes out as C-sharp, D. That is the old join in other clothes.
2. **E minor under the runner's G**, then a lone G. Rejected: the hands would be holding the runner's own note, so the runner is caught. It is also the old trick, one note shared by two chords, with another note.
3. **A-flat minor, late. Chosen.** The run at last reaches its goal: the violins and flute touch G alone, *staccato*, on the first beat. The hands close on the second beat, where every hand so far has closed, and every finger is a semitone too high: A-flat, C-flat, E-flat instead of G, B-flat, D. For once they hold on. The horns die away; silence. Then one quiet G, a semitone under the horns' top A-flat, on the third quaver, which is the G of the theme's own C-sharp, D, G. Then the theme.

Why 3: nothing is reinterpreted. The old trap was a pun on one pitch; this one is a miss by a semitone. The lone G after the silent bar (42) now also does a job: the run was cut off on D major at 40, and this is its missing last note, an octave below where it was due.

## Bar 3
Bar 1 leaps and sighs down (E-flat, D). Bar 3 now leaps and sighs up (A, B-flat), and then falls in thirds: B-flat, G, E-flat, C, A. The question opens at its end, and the answer in 5-8, whose sighs all rise, takes that up. Tried and dropped: E-flat for D (Op. 72 no. 10, see the rulings); C for D, which gives C up to B-flat, A, too like the leap that opens Bernstein's "Somewhere", as I remember it.

## A fault of mine, caught by a scan
With M2 19-20 cut, the flute's snap ended on G and ran straight into E-flat, D, C, B-flat: Lensky's figure again, exactly. The snap now ends on B-flat. After that I scanned every part for a leap of 7 to 9 semitones followed by two steps down. What is left:
- Violins 1, bars 1 and 23: G, E-flat, D, C-sharp. Two semitone steps, not the figure.
- Violas, 38-40: E-flat, C, B-flat, A. An inner part, a major sixth, spread over three bars.
- Flute, 20 to 30: ten bars apart.

## Likeness search
**From memory only; no score opened for these.**
- **Trap.** The general device, a loud wrong chord, silence, one quiet note, then the tune again, is old. Haydn jokes this way, and Dukas restarts *The Sorcerer's Apprentice* from single notes after a crash. The step to the chord a semitone above is Beethoven's (opening of the *Appassionata*, the E minor quartet op. 59), but there it is a major chord and the phrase is repeated on it. I can name no piece with this minor chord, a semitone up, answered by the tonic note alone. Moderately sure.
- **Bar 3-4** (D, A, B-flat, G, E-flat, C, A): I can name nothing. Fairly sure for the first five notes.
- **Song, bar 14:** nothing. The E-flat, D sigh of Mozart's no. 40 is still at the head of 13, two notes.
- **Bar 29, bars 32-36:** broken chords and scale steps; nothing to name.
- **Still shared with Op. 72 no. 10:** our theme begins C-sharp 5, D 5, and so does its second theme. Ours then falls to G; that one goes back to C-sharp. The join before it is gone, the two notes are not.

## The tools on M3
- `score.py check`: 0 failures, 0 remarks. Harmony read bar by bar; four pages looked at.
- `borrow_compare.py`, defaults, nine reference files: "none" in all 18 lists. M2 also passed at the defaults, so this proves little. At finer settings (3 intervals with rhythm) M2 shows Lensky's figure and M3 does not.
- `hand_compare.py` as supplied, and again from a scratch copy with the bar windows moved to fit M3 (the supplied windows are M2's). As written, no line of the theme (1-4, 23-26) shares four or more notes with any reference except stepwise ones. What it still prints, longest first:
  - The run E-flat to G (19-20) against a second-violin line of Op. 72 no. 10: six notes, a plain scale, lengths differ. M2 had five.
  - Bars 39-40, B-flat, E-flat, D, C, B-flat, against the trio of Symphony no. 1: five notes, lengths differ. It was in M2, and the printed-score check called that scherzo clear.
  - Scales of five notes against Mozart and Op. 72 no. 10, lengths differ.
  - The answer, bars 6-7, A, G, F, C, against the opening of Op. 72 no. 10: four notes as written, across our rest, lengths differ. It was in M2.
  - The song, bars 14-15, E-flat, F, D, C, against the scherzo of Symphony no. 1: four notes as written, lengths differ. This one is new, and comes from my change to bar 14.
  - Four- and five-note matches upside down or backwards.
- Not settled: the 51% figure from my earlier machine run. The passagework of Op. 72 no. 10 is still not typed.

## Weakest bar
**Bar 3.** The leap is now a fifth, smaller than the sixth in bar 1, where a second phrase should reach further. I gave up some lift to be rid of two likenesses. Second: bar 20, where a one-quaver *tutti* must make a chord nobody expects readable; if it is not, the semitone joke is lost.
