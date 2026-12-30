# A new scherzo, argued bar by bar

![The page of the scherzo: the orchestra plan lit at bar 214, with the conductor at the front](docs/hero.png)

*The newest page of the scherzo at bar 214: every player on the plan lights up while its part has a note. The page to open from this repository is `scherzo/page2/index.html`.*

Tchaikovsky abandoned a symphony in E-flat and said he had destroyed it. This repository holds new music written for the place where its scherzo would stand, whole at 217 bars, and the full record of how it was argued into shape.

The music is new. It is not by Tchaikovsky, it is not a reconstruction, and it uses none of his sketches. No agent is modelled on him, and nobody claims he would have written it this way: he gave that music up.

- **Listen:** [the whole scherzo](scherzo/whole/sound/Scherzo,%20whole,%20draft%201,%20VSCO%20samples,%20top%20notes%20mended.mp3?raw=true), 3 minutes 27 seconds of music (GitHub offers the file as a download)
- **Read:** [the engraved score, page 1 of 15](scherzo/section7/N8-page1.png)
- **See:** [how it was built, on one page](scherzo/whole/diagram/how-it-was-built.png)
- **Open:** clone the repository and open `scherzo/page2/index.html` in a browser. It is one file with score, sound, five cases and the votes inside, and needs no network. It was built before round 9, so it still calls the last four mends unjudged; the vote table below is the later word

## What this is, in numbers

Anybody can ask a model for music. What is different here is in the files.

| Count | What it is |
|---|---|
| 1 composer agent | modelled on Rimsky-Korsakov, after six composer agents wrote twelve themes and the court chose one |
| 9 judge agents | modelled on Balakirev, Borodin, Cui, Mussorgsky, Rimsky-Korsakov, the critic Stasov, Taneyev, Siloti and Modest Tchaikovsky |
| 9 files, 274 quotations | what each judge agent works from: that person's own words in letters, memoirs and articles. A script looks every quotation up in its source: 227 found exactly, 47 closely in rough scans, none missing. Run with the strict scripts on the full set of sources, 28 December 2026; this repository holds only the sources we may pass on, see "Check it yourself" |
| 9 rounds and 1 conference | every verdict, every count, every ruling is a file in `scherzo/court/` |
| 5 voices of 9 | bind the composer to make a change |
| 9 to 0 | the last vote, on paper and unheard: the agents cannot hear. Nine agents of one kind agreeing is weak evidence, and "What went wrong" below says why |
| Our mistakes | on the record: the sections "What went wrong" and "Limits" below, and `DECISIONS.md`. Separate checking agents found many of them |

No model was trained for this. Each agent is a general model given a file built from sources. Each objection has to say whether it rests on a quotation (QUOTED) or on our step from one (INFERRED).

![Five cases, each one objection followed to the notes it changed](docs/cases.png)

## How it was run

The agents are Anthropic Claude models, each started as a separate agent by a builder session that counted the votes and kept the log. There is no orchestration code. The prompts are the briefs: `scherzo/people/BRIEF.md`, `scherzo/themes/BRIEF.md`, `scherzo/minute/BRIEF*.md` and `scherzo/court/JUDGE-BRIEF*.md`. The agents' raw transcripts are not included; what each wrote is.

## The goal

> Tchaikovsky abandoned a symphony and said he had destroyed it. Inspired by Dan Price's AI-composed symphony, we direct AI agents to compose new music in its place. Each agent is modeled on a real historical person: the Mighty Five, prominent Russian composers of the Tchaikovsky era; the music critic Stasov; and three people close to Tchaikovsky: his former student Taneyev, the pianist Siloti, and his brother Modest. They object, argue and vote. Every objection and decision is on the record, as in a court proceeding, and every historical claim is traced to its original source in Russian and French.

That is the aim. Where the record falls short of it, the sections "What went wrong" and "Limits" below say so.

Every agent is *modelled on* a person from that person's own writing. None speaks as the person, and none may invent a quotation.

The record says one thing the goal does not. The composer agent was told to write in Tchaikovsky's manner, from a rule book made of Tchaikovsky's own letters (`scherzo/people/TCHAIKOVSKY.md`). The judges find that manner in the score in places and say so. Whether that serves the goal was an open question in the log. The owner has since ruled that it stays.

## The music

A scherzo in G minor ending in G major, 6/8, dotted crotchet = 126, 217 bars, 3 minutes 27 seconds. Piccolo, 2 flutes, 2 oboes, 2 clarinets, 2 bassoons, 4 horns, 2 trumpets, 3 trombones, tuba, timpani, triangle, cymbals, bass drum, strings: 32 parts. A running theme in the first violins (the court calls it "the chase"), a song in the cellos, a loud wrong chord and a silence at bars 20 to 22, a trio, a last return and a coda. The plan was 273 bars; it is whole at 217.

Nine judge agents accepted it on paper, 9 to 0, unheard. The agents cannot hear.

## What is here

| Folder | What it holds |
|---|---|
| `scherzo/people/` | One file for each person: what they wrote about music, each quotation tagged to its source, and each rule marked QUOTED, INFERRED or UNKNOWN |
| `scherzo/themes/` | Twelve themes by six composer agents, written blind to each other |
| `scherzo/court/` | Nine rounds and one conference: every judge's verdict, the counted results, the borrowing checks against printed scores, and the outside checks for drift from the goal |
| `scherzo/minute/` | Drafts 1 to 4 of the first minute as text, the engraved pages, the composer's ruling on every objection, and two recordings of draft 4 |
| `scherzo/section2/` to `section7/` | The piece as it grew, N1 to N8: notes as text, engraved pages, the composer's notes and rulings, the output of the checking scripts |
| `scherzo/section7/N8.py` | **The whole scherzo**, the file everything else is made from |
| `scherzo/whole/` | Two recordings of the whole, three short excerpts, the reports of the player, and a one-page diagram of how it was built |
| `scherzo/page2/index.html` | The whole scherzo as one web page: open the file in a browser. Score, sound, five cases, the votes |
| `scherzo/page/`, `page3/` | The first page (first minute), and the sources of the third (Watch, Listen, Read) |
| `scherzo/tools/` | The score checker, the engraver, the player, the part-writing check, the borrowing comparer, the checks of the recordings |
| `primary/` | Six source texts printed before 1930, which we are free to pass on |
| `DECISIONS.md` | The decisions on the music and the court, in order, with our mistakes. A public edition: its first lines say what is left out |
| `docs/` | Two pictures of the newest page, and the notice for the fonts inside the pages |

Listen: [`Scherzo, whole, draft 1, VSCO samples, top notes mended.mp3`](scherzo/whole/sound/Scherzo,%20whole,%20draft%201,%20VSCO%20samples,%20top%20notes%20mended.mp3?raw=true). Read along: [`scherzo/section7/N8-page1.png`](scherzo/section7/N8-page1.png) to `N8-page15.png`. Or open [`scherzo/page2/index.html`](scherzo/page2/index.html), which has both.

## One objection, followed from the source to the note

**1. The source.** Taneyev to Tchaikovsky, August 1880, in the 1916 edition of their letters:

> «Меня привлекает изящество и закругленность моцартовских форм, свобода и целесообразность баховского»
>
> (What draws me is the grace and roundness of Mozart's forms, the freedom and purpose of Bach's [part-writing].)

It is at line 4635 of `primary/chaikovsky-taneev-letters-1916-ocr.txt`. The scan is rough; a script finds the sentence there and prints the scanned text beside it.

**2. The rule.** `scherzo/people/TANEYEV.md`, section 3, records it as QUOTED: he loves Bach's part-writing. Applying that to a bar of this scherzo is marked INFERRED, by the agent itself, every time.

**3. The objection.** In bars 35 and 36 of draft 3 the first violins and the double basses both stepped from C to D, an octave apart twice running. Strict part-writing forbids that. Round 4, `scherzo/court/round4/verdict-TANEYEV.md`, on draft 3:

> **35–36, must be mended.** Chase and bass move C to D in consecutive octaves, *forte*; new. Remedy: bar 36 begins G, B, D, rising (part-writing: §3 QUOTED; applied here, INFERRED).

**4. The composer's ruling.** `scherzo/minute/RULINGS-4.md`: ADOPTED. "My fault, made in draft 3."

**5. The note.** The last note of bar 35 and the whole of bar 36, from the draft files, with dynamics and ties left out (`c'''` is the C two octaves above middle C; `8` is a quaver):

```
                   bar 35 ends   bar 36
draft 3  violins 1   c'''8-.     d'''8( b''8-.) g''8-.   cs'''8( d'''8-.) c'''8-.     C up to D
draft 4  violins 1   c'''8-.     g''8( b''8-.) d'''8-.   cs'''8( d'''8-.) c'''8-.     C down to G
both     basses      c4.         d4. d4.                                              C up to D
```

The flutes double the violins and changed with them.

**6. The answer.** `scherzo/court/round4/mending/answer-TANEYEV.md`: "met. The chase falls a fourth while the bass rises."

Every change between draft 3 and draft 4 is listed bar by bar in `scherzo/court/round4/mending/CHANGES-M3-to-M4.txt`.

## The votes

| Round | Judged | Result |
|---|---|---|
| 1 | Twelve themes, names removed | Theme J, 5 of 9: three first choices and two second choices. Five of the six composer-judges chose a theme by the agent modelled on the same person, without being told whose it was; each of these votes was struck and that judge's stated second choice counted |
| 2 | Draft 1 of the first minute | REVISE, 9 to 0, after each judge read and answered the other eight |
| 3 | Draft 2 | CONTINUE, 9 to 0, every mark 8 |
| 4 | Draft 3 | CONTINUE, 9 to 0, every mark 7. The court said the forced changes cost the piece its best place |
| after 4 | Draft 4, mended bars only | The vote stands, 9 of 9 |
| 5 | Bars 52 to 113, and two themes for the trio | CONTINUE, 9 to 0 |
| 6 | The trio | CONTINUE after mending, 9 to 0 |
| 7 | The whole scherzo, then 208 bars | ACCEPT 5, REVISE 4 |
| 7, conference | Bars 161 to 181, each judge reading the other eight | ACCEPT 9, REVISE 0, each on its own cure |
| 8 | The mended scherzo, 217 bars | ACCEPT 9, REVISE 0: on paper, unheard |
| 9 | The four mends made after round 8 | ACCEPT 9, REVISE 0: on paper, unheard |

Theme J is by the agent modelled on Rimsky-Korsakov, which then composed the piece and ruled on every objection. The judge modelled on the same person still votes; without it, rounds 3, 4, 5, 6 and 8 stand at 8 to 0 and round 7 at 4 to 4.

A demand binds the composer when five of the nine make it. That rule is ours, not the court's, and the record says so.

## What went wrong, and what we did

- **Borrowing we missed.** The first borrowing check was made from memory and passed the theme. A later check against printed scores found three places in draft 2 too close to existing music:
  - a join shared with Tchaikovsky's Op. 72 no. 10, the one piece we ruled out from the start (a later completion of this symphony used that piano piece as its scherzo);
  - a figure from Lensky's aria in *Eugene Onegin*;
  - a descent like one in Mozart's Symphony no. 40.

  Draft 2 was withheld. The place the court had praised most was written again with other notes, and the court marked the result lower. See `scherzo/court/round3/borrowing-from-printed-scores.md`.
- **What is still shared.** The theme's first two notes, C-sharp and D, are also the first two notes of the second theme of Op. 72 no. 10. Two notes, a leading note and its resolution, were ruled to stand. Four bass notes in bars 10 to 12 match that same theme. We do not call either a recovery of anything.
- **Blind, but alike.** "Blind" means the agents were not shown each other's work or told whose theme was whose. They are still the same kind of model, with one training behind them all, which is the likeliest reason both for the own-theme votes and for the near-borrowings.
- **Nine equal marks.** Every mark was 8 in round 3, 7 in round 4, 6 in round 6, and 7 for the whole in rounds 8 and 9. The nine agents are built the same way, so we do not count this as nine independent proofs.
- **Briefs that led the judges.** In rounds 3, 4, 6, 7, 8 and 9 the builder's brief or its reasons leaned or told the judges too much. The decision log names each one.
- **Borrowing found late.** Checks against printed scores found three more:
  - four notes of the theme at the same pitches in Beethoven's Fifth (the court let them stand as a common shape);
  - the first four notes of a theme of Tchaikovsky's Sixth in bar 31 (changed);
  - five slow notes of a Mendelssohn scherzo, a tone lower, in the trio (let stand).

  Still not compared: the passagework of Op. 72 no. 10.
- **Silent notes.** A sampler gives no sound, and no error, for a key outside a patch. Twelve notes of the first recording of the whole were silent. They were found by measuring, counted, and mended in a new file; the reports are in `scherzo/whole/sound/`.
- **Miscounts.** Separate checking agents found errors in the builder's tallies in rounds 1 to 4, 7, 8 and 9. Each is corrected in place, with the correction marked.

## Limits

- The agents cannot hear. They judge from the notes, a harmony print-out and the engraved page.
- A person file is about 2,000 words. The script shows that its quotations are real. It does not show that the agent judges as the person would have, and we cannot test that.
- It was accepted on paper, 9 to 0, unheard. No musician outside the project has yet judged the whole.
- The recordings use free sampled instruments, played note by note by our own player. They are not a performance by an orchestra, and the sampled sound is a rough guide to the notes, not a fair hearing of the music.
- Some quotations are at second hand and are marked so in the people files. The French sources amount to one letter.
- Modest Tchaikovsky wrote that no scherzo survived; scholars have since discussed a sketch that may belong to it. This music is not built on that sketch or on Op. 72 no. 10; the notes it still shares with the latter are listed above.

## Check it yourself

```
python3 scherzo/tools/score.py check scherzo/section7/N8.py    # ranges, bar lengths, ties: prints FAILURES 0 and 14 remarks
python3 -I scherzo/people/check-public.py                      # quotations against the sources in primary/ (-I: isolated mode)
python3 scherzo/tools/borrow_compare.py --help                 # compare a draft with reference themes
```

The 14 remarks of the first command are semitone rubs between two parts, which the checker lists for a reader to judge.

`check-public.py` covers all eleven person files (the nine judges, the Tchaikovsky rule book, and one file for Glazunov and Belyayev). It finds 136 of their 357 quotations in the six source texts held here (66 letter for letter, 70 through scan errors). The other 221 rest on texts not held here: editions still in copyright, and modern editions whose editors' notes are not ours to pass on. We quote those briefly and do not redistribute them; the people files name each one. The stricter scripts `check-NAME.py` tie every quotation to its file and line and need all the sources; from this copy they stop at the first missing file. They are the ones that give the 274 above for the nine judges' files. The two kinds of script do not split quotations alike, so their counts for the same file can differ by a few.

**The score format** is plain Python holding LilyPond note text, one string per bar per player; the top of `scherzo/tools/score.py` describes it. The checker needs only Python 3. The player also needs `numpy` and `mido`.

The engraver needs LilyPond. The player needs `sfizz` and the sample libraries, which are not included: VSCO 2 Community Edition and Sonatina Symphonic Orchestra.

## State of the code

The three commands above run from this copy. The code is not tidy. The scripts were written by the builder session for its own use: long lines, short names, few comments beyond the head of each file. Before each release the newest page is put through `scherzo/page3/test.py` (1,524 checks at the run of 29 December 2026). One of them is that every quotation on the page stands word for word in the file named beside it. That test does not run from this copy, for the reason below.

Two things do not run from this copy. The page builders (`scherzo/page*/src/build.py`) and their tests read the private working tree: the unedited decision log and recordings not held here. And the newest page as built (the one in the pictures above) is not included yet. It also holds recordings made with two sample libraries whose terms for publishing we have not settled. Its sources are here to read; `scherzo/page2/index.html` is the page to open.

## Licence

Not yet chosen. Until a licence file is added, all rights are reserved.

## Credit

The idea of AI agents composing as composer and critic comes from Dan Price's AI-composed symphony: [his write-up](https://danprice.ai/blog/opus-symphony). No code or text of his is used here.

The recordings of the whole are played with VSCO 2 Community Edition by Versilian Studios (CC0). Piccolo, triangle, cymbals, bass drum and 11 top notes of the first violins come from the Sonatina Symphonic Orchestra sample library by Mattias Westlund (Creative Commons Sampling Plus 1.0). Of the two recordings of the first minute, one uses Sonatina alone and one uses VSCO. The podium recording uses ear measurements of the KEMAR dummy head (Gardner and Martin, MIT Media Lab, 1994). The player is sfizz (BSD 2-Clause licence) with a small patch of ours, `build/sfizz-1.2.3-our-patch.diff`. The fonts inside the pages are named in `docs/FONTS.md`.
