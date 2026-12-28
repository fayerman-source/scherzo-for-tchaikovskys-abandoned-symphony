"""What the scherzo page says. Every quotation here names the file it comes from; build.py and ../test.py
both refuse a quotation that is not in its file word for word. Paths are from the project folder."""
C = 'scherzo/court/'; M = 'scherzo/minute/'; P = 'scherzo/people/'

GOAL = ("Tchaikovsky abandoned a symphony and said he had destroyed it. Inspired by Dan Price's AI-composed symphony, we direct AI agents to compose new music in its place. "
        "Each agent is modeled on a real historical person: the Mighty Five, prominent Russian composers of the Tchaikovsky era; the music critic Stasov; and three people close to Tchaikovsky: "
        "his former student Taneyev, the pianist Siloti, and his brother Modest. They object, argue and vote. Every objection and decision is on the record, as in a court proceeding, "
        "and every historical claim is traced to its original source in Russian and French.")

# sections of the minute, for the line under the score: (first bar, label)
SECTIONS = [(1, 'Theme'), (5, 'Answer'), (9, 'Song, cellos'), (17, 'Run'), (20, 'Trap'), (23, 'Theme again'), (32, 'Tutti'), (41, 'Ending')]

# a step: kind, heading, text (plain), then optionally quote=(text, file), ru=True for Russian, notes=[(label, part, file, bar, string)], src=file named without a quotation
CASES = [
 dict(id='taneyev', bars=(35, 36), who='Taneyev', title='Bars 35 and 36: two octaves in a row',
  line='A fault of part-writing in draft 3. One judge demanded it be mended. The composer agreed and changed two notes of bar 36, in the violins and both flutes.',
  steps=[
   dict(k='Source', h='Taneyev to Tchaikovsky, August 1880',
        quote=('Меня привлекает изящество и закругленность моцартовских форм, свобода и целесообразность баховского', P + 'TANEYEV.md'), ru=True,
        t='What draws me is the grace and roundness of Mozart\'s forms, the freedom and purpose of Bach\'s part-writing. (Our English. From the 1916 edition of their letters, line 4635 of our scan; a script finds the sentence there.)',
        scan=('primary/chaikovsky-taneev-letters-1916-ocr.txt', 4635, 'привлекаетъ изящество и закругленность моцартов')),
   dict(k='Rule', h='What the agent may claim',
        quote=('**Loves:** Mozart (*The Magic Flute* above all) and Bach\'s part-writing', P + 'TANEYEV.md'),
        t='That he loved Bach\'s part-writing is QUOTED (the last word of the sentence is broken in the scan). That bar 36 of this scherzo offends it is INFERRED, and the agent has to say so each time.'),
   dict(k='Objection', h='The agent modelled on Taneyev, round 4, on draft 3',
        quote=('**35–36, must be mended.** Chase and bass move C to D in consecutive octaves, *forte*; new. Remedy: bar 36 begins G, B, D, rising (part-writing: §3 QUOTED; applied here, INFERRED).', C + 'round4/verdict-TANEYEV.md'),
        t='"The chase" is the running theme in the first violins. Violins and double basses both stepped from C to D, an octave apart twice running.'),
   dict(k='Ruling', h='The composer agent, modelled on Rimsky-Korsakov',
        quote=('My fault, made in draft 3. The chase now falls a fourth while the bass rises.', M + 'RULINGS-4.md'),
        t='ADOPTED. One voice alone does not bind the composer; it mended this one anyway, as a fault of craft.'),
   dict(k='Notes', h='Before and after', t='The last note of bar 35 is C in both drafts. The basses go C to D in both. Only the violins changed (the flutes double them).',
        notes=[('Draft 3, violins 1, bar 36', 'vn1', M + 'M3.py', 36, "d'''8\\<( b''8-.) g''8-. cs'''8( d'''8-.) c'''8-.", 'C up to D, with the basses'),
               ('Draft 4, violins 1, bar 36', 'vn1', M + 'M4.py', 36, "g''8\\<( b''8-.) d'''8-. cs'''8( d'''8-.) c'''8-.", 'C down to G, against the basses'),
               ('Both drafts, basses, bar 36', 'cb', M + 'M4.py', 36, "d4.\\< d4.", 'C up to D')]),
   dict(k='Answer', h='The same agent, after the mending',
        quote=('**35–36, octaves:** met. The chase falls a fourth while the bass rises.', C + 'round4/mending/answer-TANEYEV.md'), t='Its vote stands.'),
  ]),
 dict(id='trap', bars=(20, 22), who='Siloti and four more', title='Bars 20 to 22: a joke nobody could hear',
  line='The orchestra lands a semitone off, on purpose. Five judges said the miss was on paper only. This is the one demand of round 4 that bound the composer by count of voices.',
  steps=[
   dict(k='Source', h='Siloti to Tchaikovsky, 7/19 August 1893',
        quote=('очень часто то, что звучит хорошо в кабинете,—на эстраде и хуже и лучше может звучать', P + 'SILOTI.md'), ru=True,
        t='Very often what sounds good in the study can sound both worse and better on the platform. (Our English. From the 1963 edition of his letters, still in copyright: quoted briefly.)'),
   dict(k='Objection', h='The agent modelled on Siloti, round 4, on draft 3',
        quote=('G and A-flat never sound together, so the miss is read more than heard (§1 quotation 1, QUOTED).', C + 'round4/verdict-SILOTI.md'),
        t='Four more judges made the same demand in other words: Balakirev, Cui, Mussorgsky and Stasov. They did not agree on the cure. The agent tags the 1893 remark QUOTED; applying it to these bars is its own inference.'),
   dict(k='Count', h='Five voices of nine',
        quote=('One demand has five voices and binds under the builder\'s rule: **the miss in bars 20-22 must be made audible.** The five do not agree on the means; the composer chooses.', C + 'round4/RESULT.md'),
        t='The five-voice rule is the builder\'s, not the court\'s. A later check found that only one of the five had written "must be mended"; the record says so.'),
   dict(k='Ruling', h='The composer agent',
        quote=('G and A-flat now sound together, a semitone apart in the same octave.', M + 'RULINGS-4.md'),
        t='ADOPTED, three cures at once: an oboe puts A-flat on top of the chord, the horns hold it loud, and the violins play one G inside it.'),
   dict(k='Notes', h='Before and after', t='In draft 3 the violins were silent in bar 21.',
        notes=[('Draft 3, violins 1, bar 21', 'vn1', M + 'M3.py', 21, 'R', 'silent'),
               ('Draft 4, violins 1, bar 21', 'vn1', M + 'M4.py', 21, "r4 g'8-.\\mf r4.", 'one G, inside the horns\' A-flat minor chord'),
               ('Draft 4, horn 1, bar 21', 'hn1', M + 'M4.py', 21, "af'4.\\>~ af'8\\pp r4", 'A-flat, fading')]),
   dict(k='Answer', h='All nine, after the mending',
        quote=('The quiet G in bar 21: all nine doubt it is heard under the horns. Five ask for it louder', C + 'round4/RESULT.md'),
        t='So the G went from p to mf: one dynamic mark, made by the builder on five voices, and logged. Nobody on the court can hear; whether it works is for human ears.'),
  ]),
 dict(id='draft2', bars=(20, 23), play='Play the place as it is now (draft 4, bars 20 to 23)', who='The borrowing check', title='Draft 2, withheld: the best place was too close to another piece',
  line='The court gave draft 2 nine marks of 8. A check against printed scores then found in its most praised bars the same join, on the same two notes in the same octave, as in the one piece we had ruled out. The recording of draft 2 was never sent out.',
  steps=[
   dict(k='Finding', h='The check from printed scores, on draft 2',
        quote=('The join agrees. Op. 72, bar 16, second ending: loud D-flat chord (top D♭5), silence, quiet C♯5-D5 opening theme B. M2, bars 22-25: loud D-flat chord, horns hold, violins\' quiet C♯5, then C♯5-D5 opens the theme. Same device, same pitches.', C + 'round3/borrowing-from-printed-scores.md'),
        t='Op. 72 no. 10 is a piano piece by Tchaikovsky that a later completion of this symphony used as its scherzo. The check said WATCH, not BORROWED: no four notes of melody agree; the join does. The first check, made from memory, had passed these bars.',
        img='scherzo/court/round3/evidence/op72-no10-bars16-17-Schirmer-1894-p3.png', cap='Op. 72 no. 10, Schirmer 1894, bars 16 to 17 by the checker\'s count: the page the builder looked at.'),
   dict(k='Ruling', h='The builder, under the rule "new music only"',
        quote=('This is the passage the court praised most, in theme J and in both drafts, and nobody claims the composer agent took it knowingly. That does not matter.', C + 'round3/BUILDER-NOTE.md'),
        t='The chord and the lone C-sharp had to be written again with other notes.'),
   dict(k='Notes', h='Before and after', t='The wrong chord moved from D-flat major to A-flat minor, and the lone note from C-sharp to G.',
        notes=[('Draft 2, horn 1, bar 22', 'hn1', M + 'M2.py', 22, "af'4.\\fp\\>~ af'4.~", 'in a D-flat major chord, held'),
               ('Draft 2, violins 1, bar 23', 'vn1', M + 'M2.py', 23, "r4 cs''8-.\\pp r4.", 'the lone C-sharp'),
               ('Draft 4, horn 1, bar 20', 'hn1', M + 'M4.py', 20, "r4. af'4.\\f~", 'in an A-flat minor chord, held'),
               ('Draft 4, violins 1, bar 22', 'vn1', M + 'M4.py', 22, "r4 g'8-.\\pp r4.", 'the lone G (the G in bar 21 came later: case 2)')]),
   dict(k='Cost', h='The court on the new place, round 4',
        quote=('Nine equal marks again. Seven give the same reason for the lost point: the forced changes cost the piece its best place.', C + 'round4/RESULT.md'),
        t='Every mark fell from 8 to 7. Worse or a little worse for seven judges, equal for two, better for nobody.'),
   dict(k='Condition', h='The agent modelled on Modest Tchaikovsky',
        quote=('The first two notes may stand, if the shared C-sharp, D and the removed join are told plainly wherever this is shown', C + 'round4/verdict-MODEST.md'),
        t='So, plainly: the theme still begins C-sharp, D, as the second theme of Op. 72 no. 10 does, and four bass notes in bars 10 to 12 match that theme. In outline a loud wrong chord, a silence, then a quiet C-sharp, D opening the theme are still there. We do not call this a recovery of anything.'),
  ]),
]

# round, what was judged, result, (proof phrase, file)
VOTES = [
 ('1', 'Twelve themes, names removed', 'Theme J, 5 of 9', 'Three first choices and two second choices. Five of six composer-judges had picked a theme by the agent modelled on the same person, not knowing whose it was; each such vote was struck and that judge\'s stated second choice counted.',
  ('**Main theme: J, 5 votes of 9**', C + 'round1/RESULT.md')),
 ('2', 'Draft 1', 'REVISE, 9 to 0', 'After each judge read and answered the other eight. One judge heard Lensky\'s aria in the song; its head was rewritten.',
  ('**REVISE, 9 to 0.** Mean mark 6.6.', C + 'round2/RESULT.md')),
 ('3', 'Draft 2', 'CONTINUE, 9 to 0', 'Every mark 8. Then the borrowing check: draft 2 withheld.',
  ('**CONTINUE, 9 to 0.** Every mark is 8', C + 'round3/RESULT.md')),
 ('4', 'Draft 3', 'CONTINUE, 9 to 0', 'Every mark 7. One demand reached five voices.',
  ('**CONTINUE, 9 to 0.** Every mark is **7**', C + 'round4/RESULT.md')),
 ('after 4', 'Draft 4, mended bars only', 'The vote stands, 9 of 9', 'Six marks of 8, three of 7. Nothing broken.',
  ('Does your vote stand: **YES, 9 of 9.**', C + 'round4/RESULT.md')),
]

# our mistakes: text, (proof phrase, file)
MISTAKES = [
 ('The first borrowing check was made from memory and passed the theme. A check from printed scores two stages later found three places too close to existing music.',
  ('OUR MISTAKE: the round-1 borrowing check was from memory and passed theme J', 'build/DECISIONS.md')),
 ('Nine identical marks, twice. The nine agents are built the same way; we do not count that as nine independent proofs.',
  ('The builder does not count them as nine independent proofs.', C + 'round3/RESULT.md')),
 ('Three separate checking agents found errors in our own tallies, such as "all nine give the same reason" when it was seven. Each is corrected in place and marked.',
  ('Corrected after the third drift check; the first wording said all nine.', C + 'round4/RESULT.md')),
 ('The briefs for rounds 3 and 4 leaned: one told the judges the draft would be recorded, the other offered the lower mark and its reason. Unanimous votes on such briefs are weak evidence.',
  ('The round-4 brief leaned downward', C + 'round4/RESULT.md')),
 ('The agents are one kind of model, trained on the same music. That is the likeliest reason both for the own-theme votes in round 1 and for the near-borrowings.',
  ('five of six composer-judges voted for their own theme without knowing it was theirs', 'build/DECISIONS.md')),
 ("Found late, and about the theme itself: a check against the printed score of Beethoven's Fifth Symphony showed that four notes of our theme's first bar (D, G, E-flat, D) stand at the same pitches in his first violins, in the quiet passage that joins his scherzo to his finale. His are spread over three bars of 3/4 with rests; ours are one bar of 6/8. Nobody found it from memory in five rounds. The court was asked with the printed page in front of it: the theme stands, nine of nine, as a common shape in another rhythm. All nine had read the builder's reasons first, so that agreement is weak.",
  ('four notes of our theme', 'build/DECISIONS.md')),
 ("Also found late: bar 31 ends its staccato run on four even quavers, E, D, C, A, which are the first four notes of the second subject of Tchaikovsky's Sixth Symphony, in his rhythm, at a speed and in a place unlike his. The tool caught it only once his theme was typed in as a reference. The court let it stand; a separate checker called that softer than the rule applied elsewhere, and the bar is being changed. The recording on this page still has the old bar.",
  ('bar 31 of the first minute ends its run on his first four notes in even quavers', 'build/DECISIONS.md')),
 ('Still open on borrowing: the passagework of Op. 72 no. 10 was never compared; four notes of the song (bars 14 and 35) match the scherzo of his Symphony no. 1; Symphony no. 1 and Mozart were read from piano arrangements only.',
  ('STILL OPEN: Op. 72 no. 10 passagework not typed', 'build/DECISIONS.md')),
 ('Some quotations are at second hand, and the French sources are one letter. The goal says "original source". Both are marked in the files and still open.',
  ('QUOTED AT SECOND HAND', P + 'MUSSORGSKY.md')),
]

LIMITS = [
 'The agents cannot hear. They judge from the notes, a harmony print-out and the engraved page.',
 'This is one minute of a scherzo planned at about four and a half.',
 'The sound is free sampled instruments.',
 'It is new music. It is not by Tchaikovsky, not a reconstruction, and uses none of his sketches.',
]
PLAN_PROOF = ('about four and a half minutes', M + 'PLAN-scherzo.md')
