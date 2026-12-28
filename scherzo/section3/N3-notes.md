# N3: two forced changes, and the trio (bars 110-170)

By the composer agent modelled on Rimsky-Korsakov; not the person; no words here are his. Composed on paper. **Nobody has heard anything**: every word below about warmth, balance or what the ear will do is a reading of the page.

`N3.py`: 170 bars, about 2 minutes 42 seconds at dotted crotchet = 126. Bars 1-51 are `../minute/M4.py` in every part (script: 0 differences). Bars 52-109 are `../section2/N2.py` except eight part-bars, all listed in the next two tables. The trio is bars 110-170, 61 bars, about 58 seconds. It stops where the way back would begin (bar 171).

## Job 1: the two forced changes
| Bar | N2 | N3 | Why this | What it costs |
|---|---|---|---|---|
| 75 | Bassoon 1: C-sharp3, D3, *p* | **Clarinet 1: C-sharp4, D4, *p*.** Bassoon silent | Another instrument and another octave at once, so neither Beethoven's colour nor his pitch is left. The clarinet already had these two notes in 76 and 77; it is the runner's shadow in the quiet places | The low octave is gone. The figure is now said three times at one pitch in one colour (*p*, *pp*, *pp*); only the flute's and oboe's answers move around it. The climb from the bottom of the orchestra to the violins in 79 is shorter by an octave |
| 77 | Bassoon 1 an octave under clarinet 1 | **Clarinet 1 alone** (its part is unchanged); bassoon silent | The same | The third try no longer thickens; it only has the flute on top of it |
| 104 | Violins 1: C-sharp5, D5, G4, *pp*, over the held A-flat | **Oboe 1, the same three notes at the same pitch, *pp*.** Violins 1 rest in this bar | The bar stays a question and its answer: three notes of the theme, corrected at once a semitone higher by the flute. The pitch is kept so that the line of single Gs is not broken: violins G4 (102), G4 (103), oboe ending on G4 (104), violins holding G4 (105). The bass is not touched. An oboe at *pp* over clarinets and violas is no sound of that page of Beethoven, where only strings and drum play | The runner no longer tries his own theme; a reed says it for him. Question and answer are now two woodwinds, so my old fear is larger: the six notes may be heard as one wind figure. Oboe *pp* and flute *p* an octave and more apart is all that divides them |

Not chosen for 75: a low horn (the horns are the hands in this piece), bowed cellos (the sound of that scherzo's own opening), the bassoon an octave up (still his instrument at his place). Not chosen for 104: second violins at the same octave (a change in name only), second violins an octave lower (C-sharp4 and D4 fall inside the violas' C-flat4 and E-flat4, and the G drops out of the line).

### One more change in 52-109, mine, not forced
| Bar | Parts | N2 | N3 | Why |
|---|---|---|---|---|
| 91 | Clarinets 1, 2 and violas (the chase) | G, B-flat, G, A, F-sharp, D | G, **E-flat**, G, A, F-sharp, D | See "bar 91" below |

Script: bars 52-109 of N3 against N2 differ in exactly these part-bars: clarinet 1 75; bassoon 1 75, 77; oboe 1 104; violins 1 104; clarinet 1, clarinet 2, violas 91.

## The small things, each answered
- **Mussorgsky's judge: keep the drum taps far from the trap.** No note changed. The last tap is bar 84; the trap closes in 98-99, fourteen bars on. Between them the drum has only rolls (96, and the A-flat roll 99-101), and it is silent under the whole held chord. The print also shows that Beethoven has no drum in that reprise at all. In the trio I kept the drum out of the four quiet bars 150-153 for the same reason.
- **Bar 91: is B-flat to A over E-flat to D a fifth by the strict rule?** Yes. The B-flat stands on the second quaver and the A on the next beat; one quaver between them does not cure fifths, and a strict examiner counts them. `partwriting.py` does not print it because the G intervenes. I agree, so the note is changed: the chase's second note is E-flat. The chord is now the sixth without its fifth, the same cure as bar 67. Cost: the chase touches the cellos' E-flat in unison for one quaver. The borrowing tool prints nothing new for the bar.
- **The two labels.** The checker is right. Item 1 of `RULINGS-5.md` (the treadmill) is **IN PART**: only 72-73 were changed, the three crotchets remain in 66-69 and 73. Item 2 (the held chord) is **IN PART**: bar 108 was kept against three judges. I may not edit that file; this line is the correction.
- **Borodin's judge: "vary its fourth bar".** In the cellos' paragraph both fourth bars keep their rest: two legs, which is this scherzo's own rule. In the violins' paragraph the second fourth bar is varied: bar 133 moves on, F to E-flat, into the long limb with no rest. In the *forte* statement there is no rest at all.
- **Modest's judge, round 1: the same shape three times, each echoed, six hearings in twelve bars; "once, let the friend sing something of their own".** Now: the shape twice; one strict echo (clarinet, 112-113); then the friend's own answer, falling where the tune rose (clarinet 116-117; cellos 132-133); in the third limb the friend stops answering and sings with the tune (violas with cellos 118-125; cellos with violins 134-141). Three hearings of the shape in twelve bars, not six. The friend does not come in sooner, as that judge also asked; it comes in differently.

## The trio, bar by bar
A-flat major, written with accidentals (the tool allows one key signature). One tempo. No bar of three crotchets anywhere in it.

**110-117. The door, and the tune's two legs (cellos).**
- 110: horn 3 and the violas turn C-flat into C; the violas keep E-flat. Basses stay on A-flat. In the same bar the cellos leave the bass and take A-flat an octave higher, *pp* growing: the tune's first note is still part of the chord.
- 111: C, B-flat, F: crotchet, quaver, dotted crotchet, rocking with the bar. 112-113: E-flat, held, then half a bar's rest.
- 112-113: clarinet 1, *pp*, an octave up, echoes C, B-flat, F, E-flat.
- 114-115: second leg, B-flat; D-flat, C, G. The bass goes to E-flat; bassoons add G and B-flat. The held C is now the sixth above the dominant. The tune's D-flat rubs the held C for one crotchet (the checker prints it; meant, it is the seventh passing down onto the door's note).
- 116-117: F, held. The bass does not go home: F, a deceptive close. The clarinet answers with a fall of its own, A-flat, F, E-flat, C, and stops on C.
- Through all eight bars the violas hold C and E-flat without moving; horn 3 holds the C for four bars and horn 4 for the next four, so that nobody plays thirteen bars in one breath.

**118-125. The long limb: the door's note becomes the tune (violas and cellos in unison).**
- 118: the violas' held C is tied over and moves: C, E-flat, D natural. The cellos come in on the same C.
- 119: A-flat, a whole bar (the chord under it is the dominant of the dominant, D in the bass). 120: G, E natural. 121: F. These are L's own seven notes in L's order, in four bars for five, with no rest.
- 122-124: on over the top: F, A-flat, C held, B-flat; A-flat, F. *mf* at the C, the top of this paragraph.
- 125: G, a whole bar, over the dominant: **the half close, sixteenth bar of the trio.**
- Bass, bar by bar: C, D, E-flat then B-flat, A-flat, D-flat, C, B-flat, E-flat. Violins enter for the first time, *pp*, two held lines above the tune; bassoons two lines below.

**126-141. The same paragraph, violins 1 and 2 in unison, *mf*; ends with a full close.**
- 126-129: first leg. Violas begin a soft off-beat pulse; basses pluck once a bar; bassoons hold. Cellos, the friend: a line under the tune (E-flat, D-flat), then the strict echo of the moving bar (128-129).
- 130-133: second leg. Under the held F the harmony is the subdominant this time, not the deceptive F minor. Cellos give the friend's own falling answer (132-133). Bar 133 does not rest: F, E-flat.
- 134-141: the limb, violins with cellos an octave below; horns 1 and 2 hold the harmony. C, E-flat, D; A-flat; G, E natural; F; then F, A-flat, **D-flat** held (one step higher than the cellos' C, *f*), C; B-flat, G; A-flat.
- 139-141: B-flat minor, the dominant seventh, the tonic: **the full close, thirty-second bar of the trio.**

**142-153. The middle: the winds' own strain; the runner passes twice; the way to the forte.**
- 142-145: over the cellos' held E-flat, oboe 1, *p*: B-flat, C, D, E-flat, up to A-flat, G held, F, E-flat. Clarinets and bassoon 1 hold the chord. The leap to A-flat falling to G is the limb's A-flat and G of 119-120.
- **145, second half: first pass.** Flute 1, *pp*, far up: D, E-flat, A-flat, the three notes at the trio's pitch, the very notes and octave with which it corrected the oboe in 104. They fit the chord. Nobody reaches.
- 146-149: clarinet 1 answers with the same strain a fifth lower, E-flat, F, G, A-flat, up to D-flat, C held, B-flat, A-flat, still over the E-flat in the bass. So its last A-flat is not at rest; bassoons under it.
- 150: everything stops but E-flat: cellos, basses, horn 3. A bare held note.
- **151: second pass, at home pitch.** Clarinet 1, *pp*: C-sharp, D. No G. On the quaver where the G belongs, second violins and violas pluck E-flat, B-flat, D-flat: the dominant seventh of A-flat with its G left out. He passes at his own pitch and the one note he needs does not exist here. The two notes stand over a bare E-flat, never over a D-flat chord.
- 152-153: violins and violas in octaves take the oboe's first two bars as a lead-in, B-flat, C, D, E-flat, G, growing from *p*; bassoons fill the chord and horn 4 adds the seventh. No drum.

**154-165. The tune *forte*: L's own closing statement, then one more wave.**
- 154-159: violins in octaves. A-flat; C, B-flat, **F** (the top of the trio, F6, over the subdominant); E-flat held; E-flat, D-flat; C; D-flat, C, G. This is the author's bars 17-22 with the two moving bars recast.
- 156-160: the friend, two bars late as the author wrote it: cellos, horn 1 and bassoon 1, *mf*: A-flat; C, B-flat, F; E-flat; E-flat, D-flat; C.
- Under it: clarinets and violas keep a syncopated pulse on one note, A-flat (B-flat under the dominant); horns 3 and 4 hold two lines; basses and bassoon 2 carry the bass, bowed.
- 160: where the author closes, the bass goes to F: a deceptive close, *mf*.
- 161-164: so the tune gets one more wave, with the flutes: F, A-flat, C held (*ff*, the broadest bar), B-flat; A-flat leaning on G; A-flat. The friend sings under it. Kettledrum roll on E-flat in 162-163, one A-flat in 164. **Second full close.** This is the cellos' rise of 122-125, which ended on G; here the G goes home.
- 165: the A-flat let go.

**166-170. The close.**
- 166-169: flute 1 and clarinet 1 in octaves, *p* to *pp*, give the clarinet's strain of 146-149 once more, now over A-flat in the bass, so that the phrase left hanging in the middle comes to rest.
- 166-170: under it the first sound of the trio returns: violas on C and E-flat, horn 3 on C, basses and cellos on A-flat. Bar 170 is that chord alone, *ppp*.

## What binds, and where it is met
| Demand | Where |
|---|---|
| The bar of three crotchets dealt with | Recast in 111, 115, 127, 131, 155, 157, 159 and in every echo. No three crotchets in bars 110-170 |
| No three climbs in one rhythm | The rhythm long, moving, long, rest comes twice in each paragraph; the third climb (118-121, 134-137) is half as long, without rest, and runs on |
| The trio must sing | The claim rests on 118-125, 134-141 and 161-164. On paper only |
| Half close at the 16th bar, full close at the 32nd | Bars 125 and 141. A second full close at 164 |
| The runner twice, far off, *pp*; nobody reaches | 145 and 151. No grab, no accent, no chord of the hands in the trio |
| Not *pp* in first violins over a held A-flat | The first violins never have the scherzo's theme in the trio |
| C-sharp, D never over a D-flat chord | Bar 151 stands over E-flat alone |
| The door's note held, then sung | Held 110-117, tied into the tune at 118; back as the last chord, 166-170 |
| The home pitch from inside, without the G | Bar 151 |
| Trombones and tuba silent | Silent. Trumpets and piccolo are silent too, kept for the coda |

## Where I left the plan
1. **61 bars, not 72.** As the plan warned. The way back would begin at 171 and the whole scherzo comes to about 262 bars.
2. **"The note G."** G minor, any chord on G and G as a place to arrive are kept out. But G is A-flat's leading note and stands in L itself (bar 6 of the theme). It is held once, bar 125, and rises to A-flat in the next bar, as it did at the door (105-106). The runner's own G is the one that is missing (151). I decided this; the brief allows it if I say why: a theme without its leading note would not be the theme the court chose.
3. **"Over the top (F)."** The cellos' paragraph tops at C, the violins' at D-flat, and F comes only in the *forte* statement (155), where the author put it.
4. **A strain for the winds in the middle (142-149), which comes back to close (166-169).** The plan had only the two passes there. A middle that only waited for the runner was eight bars of nothing. This is one more ingredient; it is made from the limb's A-flat and G and from the rhythm of bar 123. The court may call it too much.
5. **Both passes are in the middle**, between phrases, not over the tune as in the trial.
6. **The pluck in 151** is three notes, the dominant seventh without G; the plan said only "a pluck".
7. **The *forte* statement is twelve bars, not the author's eight**: the deceptive close at 160 and four bars more.
8. **The horn's C is shared** between horns 3 and 4.
9. **Bar 91 changed** though job 1 did not ask it.

## Orchestra
- **Kettledrums: A-flat, D, E-flat, as they stand since bar 99. No change of tuning in the trio.** It uses A-flat and E-flat only (154, 158-159, 162-164); the D drum is not touched and waits for the return.
- **No triangle.** Nothing in this trio glitters; one stroke would turn the passes into an effect, and the pluck already does that work.
- Flute 1 plays ten bars in sixty-one, oboe 1 four, oboe 2 none. The strings sing; the winds answer, hold, and have the middle to themselves.

## Likeness search (memory only; I can open no score)
A broad tune in A-flat major in a symphonic trio is a crowded field, so I went through what I could call up: the slow movement of Beethoven's Fifth and the third movement of Brahms's First (both A-flat), the motto of Elgar's First, Schubert's A-flat impromptus, the trios of Tchaikovsky's own scherzos and the waltz of his Fifth, Borodin's Second, Dvořák's Seventh and Eighth.
- **The head as it now stands** (A-flat long; C, B-flat, F in crotchet, quaver, dotted crotchet; E-flat long): nothing I can name. Fairly sure.
- **Bars 123-124 and 162-163: C, B-flat, A-flat, F falling.** Four notes of the falling five-note figure that opens the second subject of the first movement of Tchaikovsky's Sixth Symphony (there, in my memory, third, second, first, sixth, fifth degree). Ours has another rhythm, and turns up to G where his goes down to the fifth; and I weighed ending bar 125 on E-flat, which would have made all five, and did not write it. **WATCH: somebody should compare it with the print.** Moderately sure of my memory of his notes.
- **The head against the same theme:** third, second, sixth, fifth is in both, but ours leaps up a fifth to the sixth where his steps down. Faint.
- **The limb** (C, E-flat, D, A-flat, G, E, F): nothing I can name. These are the author's notes.
- **The winds' strain** (fifth, sixth, seventh, first degree, a leap to the fourth, down by step): a common cadence shape; I can name no piece. Less sure than for the head, because the shape is so plain.
- **The pulse on one note under a string tune (154-165):** Tchaikovsky's general manner (rule book, section 7, GENERAL), a habit and not a theme.
- **Bars 150-153, one held bass note, a scrap *pp*, a crescendo into a loud major tune:** the plan of the join in Beethoven's Fifth again, in four bars for his fifty, without drum, and the scrap is a clarinet's two notes. I say it because the court has been here before. Common stock, I think; the court should say.
- Op. 72 no. 10: no D-flat chord turns into C-sharp, D; no E-flat minor.

## Tool output
- `score.py check section3/N3.py`: **0 failures**, 14 remarks (`tool-output-N3-check.txt`). Ten are old (bar 21, and G against A-flat in the trap). New: bar 115, D-flat in the cellos against the held C of violas and horn 4 (meant, above); bar 152, the lead-in's D passing under horn 3's held E-flat (a quaver, the leading note under its own goal).
- `score.py harmony`: read for every new bar (`N3-harmony.txt`). Engraved as `N3`; pages 6 to 11 looked at (every page with a changed or new bar).
- `partwriting.py section3/N3.py 52 170`: **no line marked 5th** (`tool-output-N3-partwriting.txt`). My first draft of the trio had four, and the tool found them: bassoon 1 against the bass into 116; bassoon 1 against violins 1 into 119; the two bassoons into 126 and into 132. All four are rewritten. The same run showed consecutive octaves that were not doublings (bassoon 2 with the tune into 116, bassoons with the violins in 119-121, a horn with the tune's leading note into 141, the wind chords of my first *forte* against tune, friend and bass in turn); they are gone too, and the *forte* now has a pulse on one note for that reason. Octave lines still printed for the trio are doublings: violins with cellos 134-141; violins with violas 152-153; cellos, horn 1 and bassoon 1; basses and bassoon 2; flutes with violins; flute with clarinet; clarinets with violas; the drum on the bass's A-flat. One is not a doubling and I let it stand: into 166 the flute and the top of the violas both go from A-flat to E-flat, each after a rest, at the start of a new phrase.
- `borrow_compare.py`, usual thresholds, fifteen reference files (nine from round 3, six of Beethoven's Fifth): 23 lists say "none"; the other seven show **only the classes "repeated notes" and "oscillation"**: the clarinets' pulse on A-flat, 154-165, against the repeated notes of the Beethoven drum and held-note files, and the old bar 17. Nothing outside the commonplace classes (`tool-output-N3-usual.txt`).
- `borrow_compare.py --n-rhythm 3 --n-int 5` (`tool-output-N3-fine.txt`): outside the commonplace classes it prints three things, **all old, all in bars 1-51**: clarinet 2, bars 9-14, against Lensky twice; the plucked bass, bars 10-12, against Op. 72 no. 10. Nothing in bars 52-170. The Beethoven files give only commonplace classes at both settings, so the two WATCH places of job 1 no longer show in the tool; whether they are CLEAR is for whoever compares by hand.
- Not run: `hand_compare.py`.

## Weakest bars
**152-153.** A rising line into a *forte*, the second time this scherzo enters a loud place by a scale (bar 72). It is made from the oboe's notes, but it is still the cheapest way in.

Second: **146-149.** The clarinet's answer is the oboe's phrase a fifth lower, note for note in shape; the ear will know it before it comes. Third: **110-113**, four bars on one chord, which will be either the stillness I mean or simply nothing; only sound can tell.

## What I would ask the court
1. With `L-both-forms.md` in front of you: is this still the theme you chose?
2. Does the winds' strain (142-149, 166-169) belong, or is it a third theme by the back door?
3. Bar 104 in the oboe: does the flute still answer somebody?
4. Bars 75-77 without the low octave: is the place poorer than the borrowing was dangerous?
5. Is one bar of held G (125) within the plan's promise or against it?
6. Is the *forte* (twelve bars in sixty-one) enough repayment, or does the song come too quietly for too long?
7. Sixty-one bars against fifty-eight for the middle and return: is the trio long enough to be another country?
