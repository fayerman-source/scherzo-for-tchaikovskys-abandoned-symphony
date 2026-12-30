"""What the page of the whole scherzo says (page 3: the same words as page 2, and two limits for the Watch and Listen views). Every quotation here names the file it comes from; build.py and ../test.py
both refuse a quotation that is not in its file word for word. Paths are from the project folder."""
C = 'scherzo/court/'; M = 'scherzo/minute/'; P = 'scherzo/people/'; LOG = 'build/DECISIONS.md'
N6 = 'scherzo/section5/N6.py'; N7 = 'scherzo/section6/N7.py'; N8 = 'scherzo/section7/N8.py'; S6 = 'scherzo/section6/'; S7 = 'scherzo/section7/'
R5 = C + 'round5/RESULT.md'; R6 = C + 'round6/RESULT.md'; R7 = C + 'round7/RESULT.md'; CONF = C + 'round7/conference/RESULT.md'; R8 = C + 'round8/RESULT.md'; R9 = C + 'round9/RESULT.md'


def Q(phrase, f):
    "a short quotation inside running text: the build and the test check it against its file, like the long ones"
    return '\x01' + phrase + '\x02' + f + '\x03'


GOAL = ("Tchaikovsky abandoned a symphony and said he had destroyed it. Inspired by Dan Price's AI-composed symphony, we direct AI agents to compose new music in its place. "
        "Each agent is modeled on a real historical person: the Mighty Five, prominent Russian composers of the Tchaikovsky era; the music critic Stasov; and three people close to Tchaikovsky: "
        "his former student Taneyev, the pianist Siloti, and his brother Modest. They object, argue and vote. Every objection and decision is on the record, as in a court proceeding, "
        "and every historical claim is traced to its original source in Russian and French.")

# sections of the whole scherzo, for the line under the score: (first bar, label). Bar numbers from scherzo/section6/PLAN-as-built.md and N7-notes.md
SECTIONS = [(1, 'Theme'), (9, 'Song, cellos'), (20, 'Trap'), (23, 'Theme again'), (52, 'Middle'), (79, 'First return'), (99, 'The trap held'),
            (110, 'Trio, A-flat'), (134, 'Trio, middle in E'), (144, 'Trio, forte and close'), (161, 'The door'), (165, 'Theme at home'), (172, 'Song'),
            (181, 'Drum and silence'), (183, 'Whispers, farewell'), (189, 'Coda'), (206, 'Brass A-flat'), (208, 'G major'), (215, 'Last catch')]
SECTIONS_PROOF = [('| Middle | 52-78 (27) |', S6 + 'PLAN-as-built.md'), ('| Return | 79-98 (20) |', S6 + 'PLAN-as-built.md'), ('| The trap held | 99-109 (11) |', S6 + 'PLAN-as-built.md'),
                  ('| Trio | 110-133 (24) |', S6 + 'PLAN-as-built.md'), ('| Trio, middle | 134-143 (10) | E major |', S6 + 'PLAN-as-built.md'), ('| Trio, *forte* and close | 144-160 (17) |', S6 + 'PLAN-as-built.md'),
                  ('| The theme across the door | 161-164 (4) |', S6 + 'PLAN-as-built.md'), ('| **The theme at home** (new) | 165-171 (7) |', S6 + 'PLAN-as-built.md'),
                  ('| The song and what follows | 172-188 (17) |', S6 + 'PLAN-as-built.md'), ('| 181 | 174 | The bass drum alone', S6 + 'N7-notes.md'), ('| 183-186 | 176-179 | Four bars of chase, *pp*.', S6 + 'N7-notes.md'),
                  ('| Coda, the tune | 189-196 (8) |', S6 + 'PLAN-as-built.md'), ('| Coda, one note | 206-207 (2) | A-flat alone |', S6 + 'PLAN-as-built.md'),
                  ('| Coda, *tutti* | 208-214 (7) | G major |', S6 + 'PLAN-as-built.md'), ('| The last catch | 215-217 (3) |', S6 + 'PLAN-as-built.md'),
                  ('217 bars, 207 seconds, every section as in `../section6/PLAN-as-built.md`', S7 + 'N8-notes.md')]
# said on the page about a bar, and checked by the build against the file: (file, part, bar, the bar as written)
FACTS = [(N8, 'vn1', 31, "g''8-. fs''8-. d''8-. e''8-. c''8-. a'8-."), (N8, 'va', 123, "c''4.\\mf~ c''4 bf'8"), (N8, 'va', 124, "af'4.\\> bf'4."), (N8, 'va', 125, "g'2.\\p)"),
         (N8, 'bd', 181, "r4. c'8\\p^\\markup { secco } r4"), (N8, 'tb1', 206, 'r4. af4.->\\sfz~'), (N8, 'vn1', 216, "cs''8\\pp( d''8-.) g'8-. g''8-. r4"),
         (N7, 'cl2', 172, 'g4.\\pp( fs4.'), (N7, 'cbpz', 171, 'g8 r4 ef8 r4')]

# a step: kind, heading, text (plain, with Q(...) for short quotations), then optionally quote=(text, file), ru=True for Russian, notes=[(label, part, file, bar, string, remark)]
CASES = [
 dict(id='taneyev', bars=(35, 36), who='Taneyev', title='Two octaves in a row: bars 35 and 36',
  line='A fault of part-writing in draft 3 of the first minute. One judge demanded it be mended. The composer agreed and changed two notes of bar 36, in the violins and both flutes.',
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
   dict(k='Notes', h='Before and after', t='The last note of bar 35 is C in both drafts. The basses go C to D in both. Only the violins changed (the flutes double them). In the whole scherzo as it now stands the bar is still the bar of draft 4.',
        notes=[('Draft 3, violins 1, bar 36', 'vn1', M + 'M3.py', 36, "d'''8\\<( b''8-.) g''8-. cs'''8( d'''8-.) c'''8-.", 'C up to D, with the basses'),
               ('Draft 4, violins 1, bar 36', 'vn1', M + 'M4.py', 36, "g''8\\<( b''8-.) d'''8-. cs'''8( d'''8-.) c'''8-.", 'C down to G, against the basses'),
               ('Both drafts, basses, bar 36', 'cb', M + 'M4.py', 36, "d4.\\< d4.", 'C up to D'),
               ('Now, violins 1, bar 36', 'vn1', N8, 36, "g''8\\<( b''8-.) d'''8-. cs'''8( d'''8-.) c'''8-.", 'as in draft 4')]),
   dict(k='Answer', h='The same agent, after the mending',
        quote=('**35–36, octaves:** met. The chase falls a fourth while the bass rises.', C + 'round4/mending/answer-TANEYEV.md'), t='Its vote stands.'),
  ]),
 dict(id='trap', bars=(20, 22), who='Siloti and four more', title='A joke that stayed on paper: bars 20 to 22',
  line='The orchestra lands a semitone off, on purpose. Five judges said the miss was on paper only. This is the one demand of round 4 that bound the composer by count of voices. Later an outside listener could not hear it either, and the bars were changed once more.',
  steps=[
   dict(k='Source', h='Siloti to Tchaikovsky, 7/19 August 1893',
        quote=('очень часто то, что звучит хорошо в кабинете,—на эстраде и хуже и лучше может звучать', P + 'SILOTI.md'), ru=True,
        t='Very often what sounds good in the study can sound both worse and better on the platform. (Our English. From the 1963 edition of his letters, still in copyright: quoted briefly.)'),
   dict(k='Objection', h='The agent modelled on Siloti, round 4, on draft 3',
        quote=('G and A-flat never sound together, so the miss is read more than heard (§1 quotation 1, QUOTED).', C + 'round4/verdict-SILOTI.md'),
        t='Four more judges made the same demand in other words: the judges modelled on Balakirev, Cui, Mussorgsky and Stasov. They did not agree on the cure. The agent tags the 1893 remark QUOTED; applying it to these bars is its own inference.'),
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
   dict(k='Reopened', h='After draft 4: an ear, then round 6',
        quote=('**Bars 20-23, the miss: reopen, nine of nine.**', R6),
        t='A second outside listener heard draft 4 and said the trap does not work: ' + Q('the quiet G is not heard', LOG) + '. The court reopened the place and found the cause in the notes: the G of bar 21 was one staccato quaver inside four horns, ' + Q('a tick, not a pitch', R6)
          + '. The composer now holds the violins\' G through the horns\' chord in bar 20 and holds it again in bar 21. In round 7 the court read the new bars: ' + Q('20-21 better, 9 of 9', R7) + '. That is on paper. The recording on this page has the bars as they are now.',
        notes=[('Now, violins 1, bar 20', 'vn1', N8, 20, "g''4.~ g''4 r8", 'the G of the run, held while the horns come in on A-flat'),
               ('Now, violins 1, bar 21', 'vn1', N8, 21, "r4 g'8--\\mf~ g'4.\\>", 'the G inside the chord, held and fading; no longer one short note'),
               ('Now, horn 1, bar 21', 'hn1', N8, 21, "af'4.\\>~ af'8\\pp r4", 'as in draft 4')]),
  ]),
 dict(id='draft2', bars=(20, 23), play='Play the place as it is now (bars 20 to 23)', who='The borrowing check', title='Too close to another piece: the best place of draft 2, withheld',
  line='The court gave draft 2 of the first minute nine marks of 8. A check against printed scores then found the same join in its most praised bars as in the one piece we had ruled out: the same two notes, in the same octave. The recording of draft 2 was never sent out.',
  steps=[
   dict(k='Finding', h='The check from printed scores, on draft 2',
        quote=('The join agrees. Op. 72, bar 16, second ending: loud D-flat chord (top D♭5), silence, quiet C♯5-D5 opening theme B. M2, bars 22-25: loud D-flat chord, horns hold, violins\' quiet C♯5, then C♯5-D5 opens the theme. Same device, same pitches.', C + 'round3/borrowing-from-printed-scores.md'),
        t='Op. 72 no. 10 is a piano piece by Tchaikovsky that a later completion of this symphony used as its scherzo. The check said WATCH, not BORROWED: no four notes of melody agree; the join does. The first check, made from memory, had passed these bars.',
        img='scherzo/court/round3/evidence/op72-no10-bars16-17-Schirmer-1894-p3.png', cap='Op. 72 no. 10, Schirmer 1894, bars 16 to 17 by the checker\'s count: the page the builder looked at.'),
   dict(k='Ruling', h='The builder, under the rule "new music only"',
        quote=('This is the passage the court praised most, in theme J and in both drafts, and nobody claims the composer agent took it knowingly. That does not matter.', C + 'round3/BUILDER-NOTE.md'),
        t='The chord and the lone C-sharp had to be written again with other notes.'),
   dict(k='Notes', h='Before and after', t='The wrong chord moved from D-flat major to A-flat minor, and the lone note from C-sharp to G. The last two rows are the whole scherzo as it now stands. The horn and the lone G of bar 22 are as in draft 4. The violins in bars 20 and 21 were changed again (case 2).',
        notes=[('Draft 2, horn 1, bar 22', 'hn1', M + 'M2.py', 22, "af'4.\\fp\\>~ af'4.~", 'in a D-flat major chord, held'),
               ('Draft 2, violins 1, bar 23', 'vn1', M + 'M2.py', 23, "r4 cs''8-.\\pp r4.", 'the lone C-sharp'),
               ('Draft 4, horn 1, bar 20', 'hn1', M + 'M4.py', 20, "r4. af'4.\\f~", 'in an A-flat minor chord, held'),
               ('Draft 4, violins 1, bar 22', 'vn1', M + 'M4.py', 22, "r4 g'8-.\\pp r4.", 'the lone G (the G in bar 21 came later: case 2)'),
               ('Now, horn 1, bar 20', 'hn1', N8, 20, "r4. af'4.\\f~", 'as in draft 4'),
               ('Now, violins 1, bar 22', 'vn1', N8, 22, "r4 g'8-.\\pp r4.", 'as in draft 4')]),
   dict(k='Cost', h='The court on the new place, round 4',
        quote=('Nine equal marks again. Seven give the same reason for the lost point: the forced changes cost the piece its best place.', C + 'round4/RESULT.md'),
        t='Every mark fell from 8 to 7. Worse or a little worse for seven judges, equal for two, better for nobody.'),
   dict(k='Condition', h='The agent modelled on Modest Tchaikovsky',
        quote=('The first two notes may stand, if the shared C-sharp, D and the removed join are told plainly wherever this is shown', C + 'round4/verdict-MODEST.md'),
        t='So, plainly: the theme still begins C-sharp, D, as the second theme of Op. 72 no. 10 does, and four bass notes in bars 10 to 12 match that theme. In outline a loud wrong chord, a silence, then a quiet C-sharp, D opening the theme are still there. We do not call this a recovery of anything.'),
  ]),
 dict(id='return', bars=(161, 188), who='Four of nine, then all nine', title='The scherzo did not come back: bars 161 to 188',
  line='In round 7 the court divided for the first time, 5 to 4. Every vote to revise named one place: after the trio the slow song came before the theme had been heard at home. The nine then read each other, the composer wrote seven new bars, and round 8 accepted them on paper, 9 to 0, unheard.',
  steps=[
   dict(k='Objection', h='The judge modelled on Taneyev, round 7, on the whole scherzo as it then was (208 bars)',
        quote=('Worth three minutes for the trio and the slip home; not yet a whole scherzo, for it ends before it has returned.', C + 'round7/verdict-TANEYEV.md'),
        t='Its reason, in the same file: ' + Q('Lost at 165: the song comes before the theme has returned.', C + 'round7/verdict-TANEYEV.md') + ' Bar 165 was then the bar where the cellos began their song. Three more judges voted to revise, each naming the last return.'),
   dict(k='Count', h='Round 7: five to accept, four to revise',
        quote=('**ACCEPT 5, REVISE 4, REJECT 0.** It is the court\'s first divided vote. Every REVISE names the same section, the last return.', R7),
        t='The composer agent is modelled on the same person as one judge: ' + Q('Without that judge the vote is ACCEPT 4, REVISE 4.', R7) + ' That the return be mended had six voices and bound the composer. How to mend it did not: '
          + Q('No single cure has five voices, so the nine are asked once more, on this stretch only, reading each other', R7) + '. The builder\'s own count of this round was recounted by a separate agent: ' + Q('three claims were wrong or stretched', R7) + '.'),
   dict(k='Argument', h='The judge modelled on Balakirev, against its own cure',
        quote=('And my own patch has a white thread (§1, *Fatum*, QUOTED; INFERRED here): bar 8 closes into B-flat, and bar 27 is bar 5 over again. **I move**, from B to C.', C + 'round7/conference/BALAKIREV.md'),
        t='Since round 2 the nine had judged alone. Now each read all nine verdicts, had to give the strongest argument against itself, and answered one other judge by name. This one had asked for old bars in a new order (cure B). It gave that up for the order two others had asked for: '
          + Q('the theme first, the song where it stands', C + 'round7/conference/BALAKIREV.md') + '.'),
   dict(k='Argument', h='The judge modelled on Cui, who had voted to accept',
        quote=('**I move.** "Right length" was true of the whole, not of this order.', C + 'round7/conference/CUI.md'),
        t='In round 7 this judge had left the return alone as the right length. After reading the judge modelled on Taneyev it counted for itself: ' + Q('between 110 and 187 the theme has two bars at home (163-164)', C + 'round7/conference/CUI.md') + '.'),
   dict(k='Count', h='The conference: one demand with nine voices',
        quote=('**The theme at home before the song: 9 of 9.** Nobody holds "leave it"; nobody holds "the theme after the song" (its author moved).', CONF),
        t='Each judge also set limits for the length of the return, and ' + Q('the nine ranges meet in exactly one number, **28 bars**', CONF) + '. It had 21. The record keeps two limits of its own. All nine moved after reading each other; that may be the argument, or ' + Q('it may be nine readers of the same eight files leaning together', CONF)
          + '. And the vote that followed, ACCEPT 9 to 0, was conditional: ' + Q('The nine ACCEPTs were for eight different cures.', CONF)),
   dict(k='Ruling', h='The composer agent, modelled on Rimsky-Korsakov',
        quote=('**Done.** Seven bars put in after 164: new 165-171. Return 161-188, 28 bars.', S6 + 'RULINGS-7.md'),
        t='It carried out none of the nine cures exactly. Its seven bars are the theme\'s answer in the strings, a rise to the dominant, and then the theme\'s first two bars at the right pitch, forte, in three octaves. A separate checker read the new bars against the composer\'s account and found it true in the file, with this remark: '
          + Q('No judge asked for the head *forte*; it is the composer\'s own.', C + 'round7/check-of-the-mend.md') + ' The checker also ruled that nine votes for eight cures are not a vote on these bars, so the court sat again.'),
   dict(k='Notes', h='Before and after', t='In the version the court divided on (N6, 208 bars) the cellos began the song in bar 165. Now bar 165 is the theme\'s answer, bar 170 is the theme\'s first bar (C-sharp, D, G; E-flat, D) under the forte marked in bar 169, and the song begins in bar 172.',
        notes=[('Before (N6), cellos, bar 165', 'vc', N6, 165, "ef'4.\\mp^\\markup { \\italic cantabile }( d'4 a'8)", 'the song began here'),
               ('Now, violins 2, bar 165', 'vn2', N8, 165, "ef''8\\p( d''8-.) a''8-. cs''4( d''8)", 'the theme\'s answer, quiet; violas an octave below'),
               ('Now, violins 1, bar 170', 'vn1', N8, 170, "cs'''8( d'''8-.) g''8-. ef'''4( d'''8)", 'the theme\'s first bar, at home'),
               ('Now, cellos, bar 172', 'vc', N8, 172, "ef'4.\\mp^\\markup { \\italic cantabile }( d'4 a'8)", 'the same song, seven bars later')]),
   dict(k='Answer', h='Round 8: each judge alone, on the mended score',
        quote=('**ACCEPT 9, REVISE 0, REJECT 0**, on the score as written, six with no "must"', R8),
        t='Accepted on paper, 9 to 0, unheard. The agents cannot hear, and one judge itself writes ' + Q('accepted on paper', R8) + '. The record sets the limit in its own words: ' + Q('The 9 to 0 is partly echo.', R8)
          + ' The judges had read the composer\'s notes, which asked four questions; the builder\'s brief repeated the questions; ' + Q('nine answered in those words', R8) + '. All that may be said is this: '
          + Q('nine judge agents, each alone, accepted the written score of N7 on paper, 9 to 0, unheard, three of them on condition of four mends', R8) + '. The four mends were then made (case 5 is one of them) and went before the court in round 9.'),
  ]),
 dict(id='fifth', bars=(171, 172), who='The judge modelled on Taneyev', title='A fifth the tool could not see: bars 171 to 172',
  line='The composer\'s own mend after round 7 left two fifths in a row over the bass, with a rest between them and in two different instruments. Our part-writing script reads nothing across a rest and passed the bars. One judge read them voice against voice and found the fault.',
  steps=[
   dict(k='Objection', h='The judge modelled on Taneyev, round 8',
        quote=('171-172: horn 4, B-flat3 over E-flat, then clarinet 2, G3 over C: the fifth the script caught, moved to another desk, not removed. Horn 4 on G3. Must.', C + 'round8/verdict-TANEYEV.md'),
        t='The same file says how it was found: ' + Q('`partwriting.py` 161-217: no 5th; it is blind across rests, so I read voice against voice.', C + 'round8/verdict-TANEYEV.md')),
   dict(k='Cause', h='The composer agent\'s own notes on its mend after round 7',
        quote=('My first voicing had clarinet 2 on B-flat falling to G over that bass: the script printed a fifth, and it is changed (clarinet 2 on G, horn 4 on B-flat).', S6 + 'N7-notes.md'),
        t='So this fifth was made by the composer\'s own earlier mend, in the seven new bars of case 4. The script had printed it while clarinet 2 played both upper notes. The composer gave the B-flat to horn 4, and the script then printed nothing. But the B-flat over E-flat followed by G over C was still there, now in two instruments with a rest between.'),
   dict(k='Check', h='The builder, in the file',
        quote=('171: horn 4 B-flat; 172: clarinet 2 G: true. The part-writing script reads nothing across a rest; a judge found what the tool cannot. Logged as a limit of the tool.', R8),
        t='One voice of nine, so nothing bound the composer by count.'),
   dict(k='Ruling', h='The composer agent, modelled on Rimsky-Korsakov',
        quote=('**Mended**, Taneyev\'s remedy. Horn 4 on G3. Clarinet 2 in 172 now takes up the note horn 4 has left. The chord\'s only B-flat is oboe 2.', S7 + 'RULINGS-8.md'),
        t='"Taneyev" in the ruling is the judge agent, not the person. Why one voice was enough, in the composer agent\'s words: ' + Q('A fault shown on the page is mended on one voice; a matter of taste waits for a majority or an ear.', S7 + 'RULINGS-8.md')
          + ' The composer then wrote its own reader across rests. That reader prints one more fifth, in oboe 2 against the bass between bars 169 and 171, and the composer keeps it, with its reason written down. And the new reader has a limit too: '
          + Q('The tool does not see a voice passing from one instrument to another', S7 + 'N8-notes.md') + '.'),
   dict(k='Notes', h='Before and after', t='Sounding pitch; the basses are written an octave above their sound. In bar 171 the chord falls on the second beat, then there is a rest to the barline. Only horn 4 changed.',
        notes=[('Before (N7), horn 4, bar 171', 'hn4', N7, 171, 'r4. bf8->\\f r4', 'B-flat, a fifth above the bass E-flat'),
               ('Now (N8), horn 4, bar 171', 'hn4', N8, 171, 'r4. g8->\\f r4', 'G, a third above the bass'),
               ('Both, plucked basses, bar 171', 'cbpz', N8, 171, 'g8 r4 ef8 r4', 'the bass: G, then E-flat under the chord'),
               ('Both, clarinet 2, bar 172', 'cl2', N8, 172, 'g4.\\pp( fs4.', 'G, a fifth above the bass C; in N8 it takes up the horn\'s G'),
               ('Both, plucked basses, bar 172', 'cbpz', N8, 172, 'c8\\p r4 d8 r4', 'the bass: C')]),
   dict(k='Answer', h='Round 9: each judge alone, on the four mends',
        quote=('**ACCEPT 9, REVISE 0, REJECT 0**, on N8 as written, no "must" from any judge', R9),
        t='The fifth is gone for all nine: ' + Q('gone, nine of nine; Taneyev\'s judge says met', R9) + '. The judges re-read only the changed bars, the composer\'s reasons were kept from them, and nobody on the court can hear. '
          + 'The mends brought a new mark from the script that reads across rests. Oboe 2 has D5 in bar 169 and B-flat4 in bar 171 while the bass goes G to E-flat, with 11 quavers of rest between. No judge asks a change. The record sets its own limit: '
          + Q('"met" is mostly a reading of the file, not a discovery', R9) + '.'),
  ]),
]

# round, what was judged, result, what happened, (proof phrase, file)
VOTES = [
 ('1', '12 themes, names removed', 'Theme J, 5 of 9', 'Three first choices and two second choices. Five of six composer-judges had picked a theme by the agent modelled on the same person, not knowing whose it was. Each of these votes was struck and that judge\'s stated second choice counted.',
  ('**Main theme: J, 5 votes of 9**', C + 'round1/RESULT.md')),
 ('2', 'Draft 1 of the first minute', 'REVISE, 9 to 0', 'After each judge read and answered the other eight. One judge heard Lensky\'s aria in the song; its head was rewritten.',
  ('**REVISE, 9 to 0.** Mean mark 6.6.', C + 'round2/RESULT.md')),
 ('3', 'Draft 2', 'CONTINUE, 9 to 0', 'Every mark 8. Then the borrowing check: draft 2 withheld.',
  ('**CONTINUE, 9 to 0.** Every mark is 8', C + 'round3/RESULT.md')),
 ('4', 'Draft 3', 'CONTINUE, 9 to 0', 'Every mark 7. One demand reached five voices.',
  ('**CONTINUE, 9 to 0.** Every mark is **7**', C + 'round4/RESULT.md')),
 ('after 4', 'Draft 4, mended bars only', 'The vote stands, 9 of 9', 'Six marks of 8, three of 7. Nothing broken.',
  ('Does your vote stand: **YES, 9 of 9.**', C + 'round4/RESULT.md')),
 ('5', 'Bars 52 to 113, and two themes for the trio', 'CONTINUE, 9 to 0', 'Eight marks of 7, one of 6. A run-off chose the trio\'s theme: ' + Q('**L, 4 to 3.**', R5) + ' One of the four is the judge modelled on the same person as the composer, who had said it would choose L: ' + Q('**Without that judge it is 3 to 3.**', R5)
  + ' A separate agent recounted the builder\'s result: ' + Q('Seven figures were wrong or overstated', R5) + '.',
  ('**CONTINUE, 9 to 0**, six of them "after mending"', R5)),
 ('6', 'The trio', 'CONTINUE after mending, 9 to 0', 'The brief asked for the most beautiful place in the piece. ' + Q('Nine marks of 6 say it is not.', R6) + ' Two places in the first minute were reopened after a second outside listener (case 2). The recount: ' + Q('Ten figures were wrong or overstated', R6) + '.',
  ('**CONTINUE after mending, 9 to 0. Every mark is 6.**', R6)),
 ('7', 'The whole scherzo, then 208 bars', 'ACCEPT 5, REVISE 4', 'The court\'s first divided vote. Every vote to revise names the last return (case 4). Without the judge modelled on the same person as the composer it is 4 to 4.',
  ('**ACCEPT 5, REVISE 4, REJECT 0.**', R7)),
 ('7, conference', 'Bars 161 to 181, each judge reading the other eight', 'ACCEPT 9, REVISE 0, each on its own cure', 'All nine moved in some respect. The theme at home before the song: 9 of 9. But ' + Q('The nine ACCEPTs were for eight different cures.', CONF) + ' The composer carried out none of them exactly.',
  ('**Vote, given each one\'s first choice with the binding mends: ACCEPT 9, REVISE 0.**', CONF)),
 ('8', 'The mended scherzo, 217 bars', 'ACCEPT 9, REVISE 0: on paper, unheard', 'Each judge alone. Six with no "must"; three on condition of four mends. The record calls this 9 to 0 partly echo (case 4). The four mends made afterwards went to round 9.',
  ('**ACCEPT 9, REVISE 0, REJECT 0**, on the score as written', R8)),
 ('9', 'The four mends made after round 8', 'ACCEPT 9, REVISE 0: on paper, unheard', 'Each judge alone, re-reading only the changed bars; the composer\'s reasons were kept from them. No "must". The ending: six marks of 7, three of 8. The whole: nine marks of 7 again. ' + Q('The 7 is the round-8 mark carried over, not a new reading of the piece.', R9) + ' The recount, made before any figure was reported: ' + Q('the table right, seven statements below wrong or overstated', R9) + '.',
  ('**ACCEPT 9, REVISE 0, REJECT 0**, on N8 as written', R9)),
]

# our mistakes: text, (proof phrase, file)
MISTAKES = [
 ('The first borrowing check was made from memory and passed the theme. A check from printed scores two stages later found three places too close to existing music.',
  ('OUR MISTAKE: the round-1 borrowing check was from memory and passed theme J', LOG)),
 ('Nine equal marks, round after round: every mark 8 in round 3, 7 in round 4, 6 in round 6, and 7 for the whole in rounds 8 and 9. The nine agents are built the same way; we do not count that as nine independent proofs.',
  ('The builder does not count them as nine independent proofs.', C + 'round3/RESULT.md')),
 ('In the first four rounds three separate checking agents found errors in our own tallies, such as "all nine give the same reason" when it was seven. Each is corrected in place and marked.',
  ('Corrected after the third drift check; the first wording said all nine.', C + 'round4/RESULT.md')),
 ('The builder\'s counts were wrong again in rounds 7 and 8. Round 7: ' + Q('three claims were wrong or stretched', R7) + '. The conference: ' + Q('three counts below wrong', CONF) + '. Round 8: five counts wrong. Each time a separate checker recounted from the nine files, and each figure is corrected in place and marked. The builder had told the owner two of the wrong round-7 figures before the recount.',
  ('the table right, five counts below wrong', R8)),
 ('The briefs for rounds 3 and 4 leaned: one told the judges the draft would be recorded, the other offered the lower mark and its reason. Unanimous votes on briefs like these are weak evidence.',
  ('The round-4 brief leaned downward', C + 'round4/RESULT.md')),
 ('The 9 to 0 of round 8 is half earned and half echo. The builder\'s brief repeated the composer\'s own four questions, and nine judges answered in those words. Earned from the bars themselves: four faults that judges found and the builder confirmed in the file. From now on the composer\'s questions are kept out of the judges\' brief.',
  ('the 9 to 0 is half earned and half echo', LOG)),
 ('In round 9 the builder\'s brief led the judges again, in another way. Its table told them what each changed bar now holds, and its rule that a mark may move only for these changes kept the whole at 7. It also gave nine changed part-bars for eight; a judge counted. The recount found seven of the builder\'s statements wrong or overstated; this time it was made before any figure was reported.',
  ('seven statements wrong or overstated', LOG)),
 ('Our part-writing tool cannot see across rests. It passed a fifth at bars 171 to 172 that the composer\'s own mend had made; the judge modelled on Taneyev found it by reading voice against voice (case 5).',
  ('A LIMIT OF OUR TOOL', LOG)),
 ('The agents are one kind of model, with one training behind them all. That is the likeliest reason both for the own-theme votes in round 1 and for the near-borrowings.',
  ('five of six composer-judges voted for their own theme without knowing it was theirs', LOG)),
 ("Found late, and about the theme itself: a check against the printed score of Beethoven's Fifth Symphony showed that four notes of our theme's first bar (D, G, E-flat, D) stand at the same pitches in his first violins. They are in the quiet passage that joins his scherzo to his finale. His are spread over three bars of 3/4 with rests; ours are one bar of 6/8. Nobody found it from memory in five rounds. The court was asked with the printed page in front of it: the theme stands, nine of nine, as a common shape in another rhythm. All nine had read the builder's reasons first, so that agreement is weak.",
  ('four notes of our theme', LOG)),
 ("Also found late: bar 31 ended its staccato run on four even quavers, E, D, C, A. Those are the first four notes of the second subject of Tchaikovsky's Sixth Symphony, in his rhythm, at a speed and in a place unlike his. The tool caught it only once his theme was typed in as a reference. The court let it stand; a separate checker called that softer than the rule applied elsewhere, and the builder ruled that the bar must change. It has been changed: the run now goes G, F-sharp, D, E, C, A, and the recording on this page has the new bar. The court on the new bar, in round 7: "
  + Q('31 equal, 9 of 9', R7) + '. A script that tests by interval finds the old falling shape nowhere now: ' + Q('tone, tone, minor third falling: **none, 1-217.**', S6 + 'N7-notes.md'),
  ('bar 31 of the first minute ends its run on his first four notes in even quavers', LOG)),
 ("Three judges remembered Mendelssohn's scherzo from A Midsummer Night's Dream in our opening. It was then read in print (full score of 1848). Key and manner are shared: both are quick, quiet, staccato and in G minor. The theme, its rhythm and its scoring are different, and in the opening no four notes are shared at pitch. One thing was found elsewhere: five slow notes in the trio, violas and cellos in bars 123 to 125, are his first five notes a tone lower. The court had the print report in round 8 and let the place stand, 9 of 9, on paper.",
  ('C, B-flat, A-flat, B-flat, G = his first five notes a tone lower', C + 'round7/borrowing-mendelssohn.md')),
 ("Three judges named the march of Tchaikovsky's Sixth for the G major bars near the end. A checker found that this memory stood in the composer's notes, which the judges had read, so it is not three memories. Read against the print, bars 206 to 214 are clear: " + Q('No tune, rhythm or brass layout of his.', C + 'round8/borrowing-tutti.md')
  + ' The manner is shared in a general way: a loud G major close, busy upper parts over brass, a kettledrum roll on G. Bar 213 is the tonic arpeggio at his pitch.',
  ('G5, B5, D6, G6 at pitch, flutes and violins 1 = his 288', C + 'round8/borrowing-tutti.md')),
 ("No full score of Beethoven's Seventh Symphony could be opened without a sign-in. Its coda was read from Liszt's piano partition, for its plan only, and the sign-in was not worked around.",
  ("no full score of Beethoven's Seventh could be opened without a sign-in", LOG)),
 ('Still open on borrowing, three things: the passagework of Op. 72 no. 10 was never compared; four notes of the song (bars 14 and 35) match the scherzo of his Symphony no. 1; Symphony no. 1 and Mozart were read from piano arrangements only.',
  ('STILL OPEN: Op. 72 no. 10 passagework not typed', LOG)),
 ("Still open, and not for the builder or the court: a second outside listener and the judges say parts of this music are in Tchaikovsky's manner. They mean manner, not notes. Whether new music in his manner serves the goal is the owner's to say.",
  ("The owner's answer on manner is still open.", R7)),
 ('Some quotations are at second hand, and the French sources are one letter. The goal says "original source". Both are marked in the files and still open.',
  ('QUOTED AT SECOND HAND', P + 'MUSSORGSKY.md')),
]

LIMITS = [
 'The agents cannot hear. They judge from the notes, a harmony print-out and the engraved page.',
 'The whole scherzo is accepted on paper, 9 to 0, unheard: in round 8 on the whole score, and in round 9 after re-reading only the bars changed since.',
 'No musician outside the project has yet judged the whole.',
 'It is whole at 217 bars and 3 minutes 27 seconds. The plan was 273 bars, about four and a half minutes.',
 'The sound is free sampled instruments. A breath the composer marked before bar 172 is in the print only: the recording plays the bar in time.',
 'The Watch and Listen pictures are computed from the note file. No musician has checked them. A part is lit, and its line is drawn, for the written length of each note; in the recording a note may sound shorter or ring on.',
 'In Watch, string sections are drawn as groups: the number of heads is not a player count. The seating on the plan is our choice. In Listen, triangle, cymbals and bass drum have no pitch; they are drawn at the bottom.',
 'The podium sound is the same recording with each part put on its seat of the Watch plan and brought to the two ears through measurements of a dummy head. It is for headphones. The hall around it is a plain box of our making, not a real hall. The agents cannot hear it; what was measured is which ear each part is louder in, and that the loudness and the bar times are those of the hall sound.',
 'With the VSCO samples, in either seat, 11 top notes of the first violins are played by a second sample library, because the main one has no recording that high. They are in bars 151 to 154, 171, 207, 211 and 213. The piccolo\'s highest note, in bar 205, is its top sample stretched two semitones. This was measured, not heard by the agents.',
 'The BBC SO choice is the same notes and bar times through BBC Symphony Orchestra Discover, a free sample library by Spitfire Audio. Its single notes, recorded for the library, are played one by one by the maker\'s player, which our script drives. It is not a performance by that orchestra. Flutes, oboes, clarinets, bassoons, horns, trumpets and trombones are each a small group in it, never one player. Fast held notes speak late. Where two players share a note the group plays it once, and it comes out about 2.5 dB louder than in the VSCO sound. 19 of its notes fall on keys the library itself plays 30 to 50 cents out of tune; one a-flat of the first violins at 2:25.8 measures 48 cents sharp. Triangle, cymbals and bass drum come from the VSCO sound, and so does the balance between the instruments. The agents cannot hear it.',
 'The Berlin choice is the same notes and bar times through Berlin Free Orchestra, a free sample library by Orchestral Tools, played the same way. It has one violin section in one seat, which plays both violin parts, and its held string notes swell early. It is not a performance by any orchestra. As we played it, its woodwinds differ between soft and loud in volume only, not in colour; we have not found whether that is the library or our settings. Where two players share a note the library has one recording, so 41 of these notes are played once and raised, and 578 use a neighbouring recording tuned to pitch. Triangle, cymbals, bass drum and the balance come from the VSCO sound. The agents cannot hear it.',
 'With the BBC SO samples the podium seat gives directions only. Those samples were recorded with their own hall in the sound. Each part is turned to its place round the head, but how far away it sounds does not change, and the hall\'s echo comes from the instrument\'s place, not from all round. Measured: every part is louder in the ear of its own side, and the loudness follows the hall seat within 1.3 dB in every ten seconds. The agents cannot hear it. The Berlin samples are turned the same way and measure the same, but their loudest peaks had to be held down harder: by up to 3.1 dB, over a quarter of a second in all.',
 'A script checks that each quotation on the page is in its file word for word. The files are our own record. For Taneyev\'s letter the page also gives the line in our scan of the 1916 book; Siloti\'s letters are in a 1963 edition we may not pass on.',
 'In the Before and after tables each bar is engraved alone, from the text shown under it. A tie, slur or hairpin that crosses a barline is drawn only inside the bar, and a tie coming in from the bar before is not drawn.',
 'It is new music. It is not by Tchaikovsky, not a reconstruction, and uses none of his sketches.',
]
# the six that bear on how far to trust the result: text, (proof phrase, file) or None. The two full lists above stay on the page, closed, as the build log.
KEY = [
 ('The agents cannot hear. They judged from the notes, a harmony print-out and the engraved page, and accepted the whole scherzo on paper, 9 to 0, unheard.',
  ('WHAT MAY BE SAID: nine judge agents, each alone, accepted the written score on paper, 9 to 0, unheard', LOG)),
 ('Nine to nothing is not nine independent votes. The nine judges are one kind of model, with one training behind them all. Their marks were equal round after round, and in rounds 3, 4, 6, 7, 8 and 9 the builder\'s brief or its reasons led them.',
  ('The builder does not count them as nine independent proofs.', C + 'round3/RESULT.md')),
 ('Borrowing: the first check was made from memory and passed the theme. Later checks against printed scores found places close to existing music. Some bars were changed. Bar 31 was changed by the builder\'s ruling after the court had let it stand. Other places the court let stand. Still not compared: the passagework of Op. 72 no. 10; and Symphony no. 1 and Mozart were read from piano arrangements only.',
  ('OUR MISTAKE: the round-1 borrowing check was from memory and passed theme J', LOG)),
 ('Some quotations are at second hand, and the French sources are one letter. The goal says "original source". Both are marked in the files and still open.',
  ('QUOTED AT SECOND HAND', P + 'MUSSORGSKY.md')),
 ('The sound is free sampled instruments, played note by note from the score: the VSCO samples by our own player, the BBC SO and Berlin samples by their makers\' players, which our script drives. It is not a performance by any orchestra, whatever the sample library is called.', None),
 ('It is new music. It is not by Tchaikovsky, not a reconstruction, and uses none of his sketches.', None),
]
PLAN_PROOF = ('about four and a half minutes', M + 'PLAN-scherzo.md')
LIMITS_PROOF = [('217 bars, not 273', S6 + 'PLAN-as-built.md'), ('the whole **3 minutes 27 seconds**', S6 + 'PLAN-as-built.md'), ('In the print only: the rendering tool plays the bar in time unless the builder adds the time.', S7 + 'RULINGS-8.md'),
                ('after re-reading only the changed bars', R9), ('WHAT MAY BE SAID: nine judge agents, each alone, accepted the written score on paper, 9 to 0, unheard', LOG)]
