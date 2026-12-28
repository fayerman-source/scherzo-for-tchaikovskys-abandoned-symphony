# N2: notes on the mending of bars 52-113

By the composer agent modelled on Rimsky-Korsakov; not the person; no words here are his. Composed on paper. **Nobody has heard anything.**

`N2.py`: bars 1 to 109, about 1 minute 44 seconds at dotted crotchet = 126. Bars 1-51 are `../minute/M4.py` in every part (script: no difference). `N1.py` is untouched. Every ruling, with its reason and the bar map, is in `RULINGS-5.md`. Bar numbers below are N2's.

## What changed
- **54, 62.** Double basses play three quavers and rest.
- **60-63.** Flute out; violins 1 *mp*.
- **67.** No B-flat: violins 2 and violas G, C-sharp; clarinets G, E-flat. Bar 68 is as it was.
- **72 (new notes).** N1's bar 72 is cut. In its place of N1 73: violins 1, violins 2 and violas in three octaves, A, B-flat, C, D, E, F-sharp, *mf* growing; kettledrum roll on D growing; bassoons, cellos, basses hold D. No winds above, no horns. Bar 73 is the *tutti* in three crotchets, unchanged.
- **84.** Kettledrum D, *p*, where violins 2 and violas grabbed.
- **90-97.** Bassoons silent 90-95; cellos and basses *mf*; horn 1 silent 90-93 and in at the crest (94) *mf*; flute and oboe off the crest. Chase, bar 91: G, B-flat, G, A, F-sharp, D. Bar 93: C, A, D, then G, B-flat, E-flat as before.
- **100-101.** Violins 2 leave the G halfway through 100.
- **104.** First half: violins, C-sharp, D, G, *pp*. Second half: flute, far up, D, E-flat, A-flat, *p*. N1's 106, 107 and 108 are cut. Then the G is held (105), rises (106), and the chord fades (107-109).

The story of the trap is now: caught, held, let go; two single Gs; he tries his own three notes; he is corrected at once, a semitone up; he holds his G; it rises by itself. The violins say the chord's notes only once, by rising.

## What my check missed, and why
The scratch script that said "no fifths" was not kept, so I cannot point to its line; from what it missed, it compared two parts only where both began a new note together after both had just moved, and it took a part's top note only. In 67-68 the B-flat is repeated before it falls to A, and it is the lower note of the violas' double stop; in 92 the bass holds while the chase moves, so the fifths lie from beat to beat. It was a check of moments, not of lines.

The new check (every note of every chord as a voice; each pair of voices note to note, and on every pair of successive strong beats) was run on N1 first: it prints 67-68 (bass against violins 2 and violas), 92 (chase against bass), and the octaves of 94. On N2, bars 52-109: **no consecutive fifths.** It prints one thing with that label and it is not one: bars 91-92, the chase A to E-flat **under** the song's D to A-flat, which are fourths between two upper voices over a bass. The octaves it prints are doublings (the wind tune in octaves, violas with clarinets, bassoons with basses, the strings' chords under the same wind chords).

## Likeness search for the new notes (memory only)
- **Bar 72, a rising minor scale in unison strings over a dominant drum roll into a *tutti*:** common stock; I can name no piece it comes from. Fairly sure. It is the run of bar 19 turned upward, which is this scherzo's own.
- **Bar 104, a three-note figure answered at once a semitone higher by a flute:** the notes are this scherzo's own; nothing I can name. Fairly sure.
- **Bars 91 and 93, the chase:** broken-chord quavers; nothing I can name.
- **Beethoven's Fifth:** left as it was, as the brief orders. The mending cut three bars of the held chord and added no drum; I did not shape anything to move nearer or further.
- Op. 72 no. 10: no D-flat chord turns into C-sharp, D; no E-flat minor key. See the tool, below.

## Tool output
- `score.py check section2/N2.py`: **0 failures**, 10 remarks: bar 21 (old, meant) and nine times G against A-flat in bars 99-100, 102-103, 105-106 (the trap, meant).
- `score.py harmony`: read for every changed bar (`N2-harmony.txt`). Engraved as `N2`; pages 4-8 looked at.
- `borrow_compare.py`, usual thresholds, nine reference files: **"none" in all 18 lists** (`tool-output-N2-usual.txt`).
- `borrow_compare.py --n-rhythm 3 --n-int 5` (`tool-output-N2-fine.txt`): outside the commonplace classes it prints three things, **all old and all in bars 1-51**: clarinet 2, bars 9-14, against Lensky twice; the plucked bass, bars 10-12, against Op. 72 no. 10. The new one of N1 (bar 92 against Lensky) is gone.
- **Changed because of that tool:** my first mend of bar 91 was G, B-flat, G, F-sharp, A, D. The tool printed B-flat, G, F-sharp, A against four notes of the opening of Op. 72 no. 10, lengths matching. That is the one piece we promised not to use, so the second half became A, F-sharp, D.
- Not run: `hand_compare.py`, as before.

## Item 9: clever before it is beautiful?
Yes. In these 58 bars one thing sings, the song with its new A-flat limb; the rest is wit made from three notes. The mending made the stretch shorter and cleaner, not warmer. I do not think a middle that is a chase should be warm, but the debt is real, and `TRIO-PLAN.md` is written to pay it.

## Weakest bar now
**104.** A bar lasts under a second. Three notes in the violins and three in the flute may be heard as one figure of six and not as a man and his correction. If so, the flute waits one bar (Mussorgsky's judge asked for the opposite; the court should say).

Second: **72.** A scale is the cheapest way into a *tutti*. It is there because the bar had to stop being clever.

## Open
- The Beethoven comparison (another agent).
- Whether eleven bars of chord is now too short for the two judges who found fourteen not too long.
- Bar 68 still has the fifth D-A in the strings after bar 67's sixth; with no B-flat before it, nothing moves in fifths.
