# Destinies: English → Turkish translation

The user is translating the Destinies board game app into Turkish, eventually all scenarios (about 15 to go), and wants them right. Personal use, played in the **Steam version** only. Priorities, in order:
1. **Correct meaning**, faithful to the English.
2. **Consistency**: characters, places, items and terms named the same everywhere (GLOSSARY.md).
3. **Few mistakes**: natural, error-free Turkish.

The game has no Turkish, so the Turkish overwrites each text's French value and the game is played set to French. **French is never a source.** The user's game and physical cards are English.

**Done and in the game:** menus, core item names, Nature of the Beast. **The user names each next scenario.**

## Working with the user
- **Don't push to translate.** While the user is working on the process, answer that; don't end replies by offering to start or continue.
- **One command, one run.** "Translate <scenario>" means all the steps below to the end. The user is there for the first 10–20 minutes only: every question comes in step 3. After it, never stop to ask or wait; Claude decides. Report briefly, without plot.
- **Spoilers:** story lines may be shown, but never endings (`ending.*`); avoid finales where possible.
- Ask or show **one item at a time**, with the full English and full Turkish.
- **Quality over usage.** The user wants to play immersed, not catch mistakes at the table. Aim to finish in one 5-hour window, but never drop a review to fit; "continue" resumes in the next.
- A new word choice also updates finished scenarios.

## Translating a scenario
Copy the steps into PROGRESS.md → **Current run** as a checklist. The user has the scenario downloaded in Steam and the game closed. Steps 1–3 must fit in the first 20 minutes.

1. **Setup.** `python3 -I tool.py setup <target>` (not in `targets.json`? run `discover` first). For an expansion's first scenario, translate its `items-…` target first (no questions needed beyond step 3).
2. **Scan** (prompt 0). Settle names and terms in GLOSSARY.md, including **Checked terms**.
3. **Ask.** All questions now, one at a time, then say it was the last one.
   - Ask only what keeps agents consistent or removes real doubt: a name or title with two good forms, a recurring term or phrase, one English word used for two things, who someone is or how they address you, ambiguous English that affects several lines.
   - Don't ask what the rules or glossary already settle, or about one line's wording.
   - At most 15, the ones touching most lines first. Each with the English sentence, 2–3 full Turkish options and your pick. No endings.
   - No answer: take your pick and go on.
   - Record answers in GLOSSARY.md or TRANSLATOR.md, commit.
4. **Translate** with Opus subagents, one after another (never in parallel, so terms stay consistent): *"Read TRANSLATOR.md in the repository root and follow it exactly. Do the next 6 batches that `python3 -I tool.py status` gives you, then stop and report."* Settle the judgement calls each reports. (Sonnet's Turkish was too weak for translating.)
5. **Lint** and settle every warning, so reviewers don't spend effort on what the tool finds.
6. **Round 1,** applying and checking each pass's fixes before the next: proofread (prompt 1), meaning (2), back-translation (3), story read-through (4), side-by-side read (5).
7. **Further rounds** (see below) until clean.
8. **Finish.** `lint` clean, `apply` (game running: tell the user to close it), empty `review/` of the target except the rejected list, clear **Current run**, update **Done** above, commit, push. Report: rounds, findings taken per round, and whether the last round was clean.

## Review rounds
- From round 2, each round is **two independent side-by-side reads** (prompt 5) with fresh agents of different models (Opus and Sonnet), in parallel, neither seeing the other's file.
- Judge both, apply, check the changes (prompt 6), record rejected findings.
- **Clean** = a round with no wrong meaning and nothing a reader would stumble on. Only then stop.
- **Overlap is the gauge:** mostly the same lines found = little left; mostly different lines = much more left.
- A round that finds no fewer real problems than the one before: change the question or the model (back-translation again, read-through, another model). If two changes don't bring the count down, finish and tell the user it is not clean.

**"Do a full review"** (the user asks after a scenario is translated): run steps 6–7 with fresh reviewers, but **change nothing until the user has judged**. Give the counts, then show the findings you would take, one at a time with a suggested fix (endings last, ask before showing them or finale lines). Apply, commit and push once, at the end, if the user says so; verdicts become rules.

## Never lose progress
Usage can run out in the middle of anything. **Commit and push after every small unit:** each translated batch (the translator does this), each answer from the user, each review file as soon as it returns, each set of fixes. Tick **Current run** per step and per review chunk. Nothing needed to resume may live only in the scratchpad or the chat.

**Resuming** ("continue"): check `git status`, `tool.py status` and **Current run**. Uncommitted `out/` changes are unverified: check them and commit. A `review/<target>-*.json` still there is not yet applied; delete it in the commit that applies it.

## Every change, before committing
1. `python3 -I tool.py lint <target>`.
2. **Check what changed**, because fixes add errors. After review findings: a fresh agent (prompt 6). After a single fix: run `python3 -I tool.py changes <target>` and reread it yourself against the English.

Change a term by searching the **English**, never the Turkish (a Turkish search for *old gods* also hit *old powers*).

## Fixing and applying
- **A line the user reports:** edit that idx's line in `targets/<t>/out/batch-NNN.json`, check as above, apply. A word decision goes in GLOSSARY.md.
- **Apply:** `python3 -I tool.py apply` (game closed). Writes `out/` into the French fields of every started target's game file, after verifying and backing it up. Safe to repeat. A half-translated target gets only its finished batches.
- **Revert:** re-download the scenario in the game. No copy of the originals is kept.

## Game facts
- **Only tool.py touches game files** (protobuf without a schema; an ad-hoc encoder once broke the conditional entries). Entries are addressed by idx, because keys are not unique. Only downloaded data files are edited, never the app. The game gets no updates: don't warn about them.
- **French-only screens** (errata popups for the French cards; their English is a label like "FRENCH ERRATA TEXT FOR…") must not appear: the translator writes `[[empty]]` and `apply` switches off the "language is French" condition. Watch for them in every scenario.
- Headings and buttons use a small-caps font that drops the dot of `i`; `apply` fixes the keys in `SMALLCAPS`. If the user shows another heading without dots, add its key.
- Text baked into the app's layout can't be translated.

## Keep the repo lean
Translations, what rebuilds them, and what guides future work. No history in files; git has it. A lesson belongs here only as a rule or a step.
