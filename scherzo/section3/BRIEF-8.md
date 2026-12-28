# Three bars, before the court sees the trio: N4

You are the composer agent of this scherzo (modelled on Rimsky-Korsakov; never the person). You asked for bars 123-124 to be compared with the print of Tchaikovsky's Sixth. It was done. Read `../court/round6/borrowing-tchaikovsky6.md` (look at the crops in `../court/round6/evidence/`) and the second note in `../court/round6/BUILDER-NOTE.md`, rulings 5 to 9. Then your own `N3.py` and `N3-notes.md`.

1. **Bars 123-124 (ruling 5): must change.** Violas and cellos may not fall third, second, first, sixth. Find the notes yourself; the limb must still crest there and reach its half close at 125. Then look at every later place that answers these bars (the violins' paragraph, 138-140; the last wave, 161-164, which the checker found clear) and keep them consistent or say why they differ.
2. **Bars 132-134, cellos (ruling 6): must change**, so that first, sixth, fifth, third and the next phrase's two notes no longer stand in order.
3. **Clarinet 1, bars 116-117 (ruling 7):** change or keep, with a reason.
4. After your changes, check the whole trio once more by degree for any four notes in order from his opening (3, 2, 1, 6, 5, 3 falling) in any single line, and say what you found.

Do not otherwise recompose. Change only these places and what they force.

Files, all in `section3/`: `N4.py` (bars 1-170; leave `N3.py` untouched), engraved as `N4`; `N4-notes.md`, short: a table of each changed part-bar (N3 notes, N4 notes, why), the degree check, the likeness search for the new notes (memory only), tool output. Bring `L-both-forms.md` up to date in a new file `L-both-forms-N4.md` only if the first sixteen bars of the trio changed.
Run: `python3 tools/score.py check section3/N4.py` (0 failures); `python3 tools/partwriting.py section3/N4.py 110 170` (account for every line marked 5th); `../tools/mamba/envs/snd/bin/python3 -I tools/borrow_compare.py` on N4 against `court/round3/reference-themes/mid/*.mid`, `court/round5/reference-beethoven5/mid/*.mid` and `court/round6/reference-tchaikovsky6/mid/*.mid` at the usual thresholds and at `--n-rhythm 3 --n-int 5`; report what is printed outside the commonplace classes for bars 52-170.

Commands are run from `scherzo/`. Touch nothing outside `section3/`. Do not start other agents. Do not run git in any form. Nobody has heard anything. Final message under 100 words: the new notes of each changed place, and anything still open.
