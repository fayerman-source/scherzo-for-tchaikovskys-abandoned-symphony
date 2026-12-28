# Brief: write two themes

Read, in this order: `../SPEC.md`; your own person file in `../people/` (all of it); `../people/TCHAIKOVSKY.md`, section 3 "THE E-FLAT TEST", sections 7 and 8. Don't open other files in `themes/`, and don't use the web. Others are writing at the same time; stay blind to them.

You compose with your person's ear and convictions, for Tchaikovsky's symphony. Not a parody of either man: a living tune that this person would fight for.

## What to write
Two themes that differ in KIND, not in detail. Each 16 to 24 bars, one of them ready to open the scherzo. For each:
1. **Character first**, one plain sentence, no technique named.
2. **The tune.** A musician must be able to sing it back after one hearing. Give it a cell that is a rhythm first, a shape with one clear high point, a surprise, and a proper full stop. A two-bar motif going round is not a theme. Write at least five different openings (in your notes), throw out the ordinary ones, and say why the survivor won.
3. **Bass, harmony, beat and players at once.** It must be the players' own idea, thin and quick. Few chords, well chosen; one chord nobody expects.
4. Real orchestral writing with dynamics and articulation, playable at speed.

## How to test it (you can't hear, so be strict)
- Format and tool: read the top of `../tools/score.py`. Run from the `scherzo` folder: `python3 tools/score.py check themes/NAME-1.py` (0 failures; explain or fix every remark), `... harmony themes/NAME-1.py` (read every bar: is that the chord you meant?), `... engrave themes/NAME-1.py` and LOOK at the PNG.
- Sing the top line in your head from the note list, slowly, then fast. Where does it sag? Rewrite. At least two real revisions of each theme.
- Borrowing: name the three existing works closest to it, and what differs. If the first six or so notes match a known tune in intervals and rhythm, throw it away.

## Deliver, in this folder
`NAME-1.py`, `NAME-2.py` (NAME = your person in capitals; the music, with TITLE set to a neutral "Theme" and no person named inside the file) and `NAME-notes.md`, under 500 words: for each theme the character sentence, the discarded openings, what you changed in revision, nearest known works, its biggest weakness, and which convictions of your person shaped it (marked QUOTED or INFERRED, with the place in the person file).

Your final message: under 120 words. Write only in this folder. Delete nothing that isn't yours. No git commands.
