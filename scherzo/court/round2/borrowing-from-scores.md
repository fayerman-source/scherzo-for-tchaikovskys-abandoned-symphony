# Borrowing check from MIDI files, draft 1 (M1: scherzo, first minute)

(Title changed by the builder after the second drift check, so that nobody reads this as a check of draft 2 or of printed scores.)

26 Dec 2026. Tool: `scherzo/tools/borrow_compare.py` (usage at its top). Downloads are kept outside the project, in `scratch/scratchpad/borrow/files/`.

**Method.** Every part of M1 (top note of chords) plus a tutti top line, against every track of each file (top line, lowest line, uncovered top line). Any transposition. Reported: shared runs of 5+ intervals with the same length ratios, and of 7+ intervals with rhythm ignored.
**Control.** The Till horn theme, typed in as a piece, is found in the Till file (25 intervals). The tool does find a real likeness.

## Verdicts

| Work | What was compared | Verdict |
|---|---|---|
| Tchaikovsky, Op. 72 no. 10 | No score file found. Only a machine transcription of a live recording | **NOT CHECKED** |
| Tchaikovsky, Symphony no. 1, scherzo | No file found | **NOT CHECKED** |
| Strauss, Till Eulenspiegel | Abridged orchestral MIDI + 3 notated themes | **CLEAR** for that material |
| Mendelssohn, MND Scherzo | Full-score MIDI | **CLEAR**, one shared cell noted |

## The files

- **Till.** MIDI sequenced by R. C. Goodyear, 1996, from the Lakh MIDI Dataset (CC BY 4.0), file `8a859c9eca9e2739220cfe35ad60c25b.mid` in http://hog.ee.columbia.edu/craffel/lmd/lmd_full.tar.gz. F major; opens A–F–B–C–C♯–F in the violins, then the horn theme: it is the work. But it lasts 6:08 (IMSLP recordings: 13–16 min), about 254 bars, ending with the epilogue: an abridgement. The episodes it leaves out were not checked. Also three themes in LilyPond from the English Wikipedia article (revision 1382751308, CC BY-SA).
- **Mendelssohn.** MIDI by J.-F. Lucarelli, 2001, https://huggingface.co/datasets/drengskapur/midi-classical-music (dataset labelled MIT). G minor, 3/8, 22 tracks, 4:46, flutes open D–C–B♭–C–A–B♭–G: the full score.
- **Op. 72 (proxy).** GiantMIDI-Piano (CC BY 4.0), row 6900 of https://huggingface.co/datasets/roszcz/giant-midi-base-v2: Pletnev, Lucerne 2002, all 18 pieces, 70 min, transcribed from audio by a model. The tenth piece runs 37:27–43:49; key estimate E-flat minor with a D-flat major middle. Position and key fit; the notes could not be checked against a score. It is a performance: wrong and missing notes, played time instead of written rhythm.

Both MIDI files carry their sequencer's copyright line; they were only analysed.

## Hits

**Till: no likeness.** Nothing outside the commonplace classes, in the MIDI or in the three themes.
- Repeated notes: timpani D, bars 35–39, against Till's timpani rolls.
- Descending scale in eighths, clarinets and violin 1, bars 37–38 (B♭–A–G–F♯–E–D), against flutes at file bars 105–110.
- Closest thing below the thresholds: violin 1, bars 35–36, G♯–A–D–C–B♭–A = horns and violins at 2:57 of the file. Six notes, same pitches, different rhythm; a neighbour note and a scale, not a theme.

**Mendelssohn: no theme shared.**
- One cell, semitone up then a fourth down, three times running: cl1, cl2, vn2, bars 39–41 (F♯–G–D), against flutes at file bars 87–94 (B–C–G, then C♯–D–A) and clarinets at 302–312. 7 intervals with rhythm ignored; the rhythm matches only if M1's rests are left out. In Mendelssohn it is running wind accompaniment starting on the upbeat; in M1 it starts on the downbeat with half-bar rests between. A repeated three-note cadence cell: commonplace. It is worth knowing, because this cell is M1's own main motif.
- Viola, bars 21–22, F F E♭ E♭ D D G G, against double basses at 203–207: paired repeated notes in an inner part. Commonplace.
- The same scale of bars 37–38, repeated notes, viola pairs: commonplace.

**Op. 72 no. 10 (proxy only): nothing found, and that proves little.**
- Line comparison: repeated notes only.
- Search for M1's figures inside the full piano texture (any key, any tempo): of 238 nine-note figures, 1 found (pizzicato bass, bars 6–10); scrambled figures score 7 of 707. Chance level.
- Six-note figures: 47% found, scrambled 38%. No information.
- The search finds again only 16–35% of the transcription's own figures. It would miss most real likenesses.

## Blocked or not obtained

- 8notes, midishow, bitmidi, free-scores: Cloudflare check. Not worked around.
- MuseScore, Classical Archives: need an account. Not tried.
- No Op. 72 no. 10 and no Symphony 1 scherzo in: IMSLP (PDF and MP3 only), Kunstderfuge, PDMX, Lakh, YCAC, MAESTRO, ATEPP, classicalmidi.co.uk, midiworld, Classical MIDI Connection (finale only), Wikipedia score blocks.

**To close the two open works:** one MIDI or MusicXML of each, then rerun the tool on it.
