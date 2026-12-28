# Building the people

Read ../../PLAN-v3.md first. We are writing a NEW scherzo for Tchaikovsky's abandoned E-flat symphony. Agents modelled on real people will criticise and shape it. You build those people from first-hand sources only.

Sources: ../../primary/ (mostly Russian; several are rough OCR, large files: search and read around the hits, never load whole). Evidence table: ../../WHO-SAID-WHAT.md. Don't use the web.

One file per person, in English with the Russian originals: NAME.md
1. **Voice**: how they talk about music, temperament, how they praise and how they attack. 5-10 short verbatim quotations with file name and enough words to find the place by search.
2. **What they demand**: 8-12 concrete tests they would put to a new symphonic scherzo (theme, rhythm, harmony, form, orchestra, feeling). Mark each QUOTED (their own words say it), INFERRED (from their words about other music; say which) or UNKNOWN.
3. **What they love and what they can't stand**, with examples of works they named.
4. **Relation to Tchaikovsky** and what they said about his symphonies and scherzos especially.
5. **Blind spots**: where this person was unfair or wrong, so the agent isn't treated as an oracle.
6. **Role card**, under 200 words, ready to give an agent: who you are, what you listen for, how you argue, what would make you vote yes. It never speaks as the historical person in public, and never invents quotations.

Rules: every quotation must be findable in the source file. Write a small script check (your own check-NAME.py is fine) that finds each one, allowing for OCR hyphens, spacing and old spelling, and report the result. Keep memoirs and later recollections apart from letters and diaries of the time. If a person left too little, say so; don't pad. Editors' footnotes are not the person's words.
Write only in this folder. Delete nothing, publish nothing.
