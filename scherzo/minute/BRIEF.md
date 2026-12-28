# Brief: the first minute

Your theme won round 1 (letter J; result in `../court/round1/RESULT.md`). Now you answer the court and compose the first minute of the scherzo: its own first section, 60 to 66 bars at your tempo, complete enough that a listener could stop there satisfied and want more. The trio is NOT part of this minute.

Read `../court/round1/docket-J.md`: every judge's objections to your theme, word for word. Don't open other files in `../court/` or `../themes/`.

## 1. Rule on every objection: `minute/RULINGS-1.md`
A table: judge, bar, objection in a few words, ruling (ADOPTED / ADOPTED IN PART / REFUSED), your musical reason in one or two sentences, and where in the new score it shows (bar numbers). You may refuse; a refusal needs a musical reason, not politeness. Where judges contradict each other (they do: loud or soft opening, how to end), choose and say why. Obeying everybody makes grey music; the agent modelled on Modest warned of exactly that.

## 2. Answer the main charge in notes
Four judges said it does not yet sing, and six said bars 9-10 fall into scraps (the first draft of this brief wrongly said "seven of nine" for both). The following is the BUILDER's order, not the court's: this minute must contain a real singing phrase of at least eight bars that grows out of your theme's own cells, that a musician could sing back after one hearing, and that the snatch makes room for. Keep what all nine praised: the horns' D-flat that dies away into the lone C-sharp.

## 3. Compose: `minute/M1.py`
- Same format and tools as before (`../tools/score.py` check, harmony, engrave). BARS 60 to 66. TITLE='Scherzo: first minute, draft 1'.
- Work in three passes, and keep the first two in `minute/M1-notes.md`: (a) the plan: sections by bar, keys, who carries the tune, where the loudest and the quietest moments are, how it ends; (b) the whole minute as tune and bass only, sung through at tempo and revised until nothing sags; (c) the full score.
- A first section of a scherzo, not a potpourri: one main theme, one real contrast grown from it, few ingredients. Finish each thought before the harmony wanders. No padding: if four bars can be removed and nobody misses them, remove them.
- The return of the theme is re-scored, never a bare copy. Hide the joins.
- Orchestra as in `../SPEC.md`. Thin is normal, full is an event: one true tutti at most, and heavy brass only where it counts. Every part playable at speed; winds breathe; give strings time between pizzicato and bow.
- Dynamics and articulation on every entry: the player follows them, and they are the balance.
- The engraved score may run to several pages: look at all of them.

Final checks: 0 failures from `check`; explain every remark; read `harmony` bar by bar. Then apply the E-flat Test (rule book, section 3) honestly and write the eight answers at the end of `M1-notes.md`, with the weakest bar named.

Final message: under 120 words. Write only in `minute/`. No git commands. Don't start other agents.
