# Destinies: English → Turkish translation (stored in the French slot)

The user is translating the Destinies board game app into Turkish, eventually **all scenarios**, done gradually. **Source = English, target = the French slot:** the game has no Turkish, so the Turkish overwrites each text's French value, and the game is played with its language set to French. The user's game and physical cards are English: the goal is the English game, in Turkish. French is never a source, reference or tiebreak.

## What matters to the user
This is for personal use only: the user wants to play in their native language, immersed in the story. Priorities, in order:
1. **Correct meaning**: faithful to the English.
2. **Consistency**: characters, places, items and terms named the same way everywhere (GLOSSARY.md).
3. **As few mistakes as possible**: natural, error-free Turkish.

Credits, legal or marketing text and similar details don't matter; leave them as they are.

## Working with the user
- **The user decides before a scenario is translated** (the scan questions and the taste check, steps 3–5). After that Claude works alone: reviews, deciding which findings to take, fixes, apply, commit, push. Report briefly at the end, without plot.
- **Spoilers:** story lines may be shown, but never endings (`ending.*`); avoid finales where possible.
- **Judging:** one question or line at a time, each with the full English and full Turkish.
- **Don't push to translate.** When the user is working on the process, answer that; don't end replies by offering to start or continue a translation.
- **Quality over usage:** take as many 5-hour windows as a scenario needs. Never drop a review to save usage.
- A new word choice also updates finished scenarios.
- **"Do a full review"** (the user asks for it after a scenario is translated): run steps 7–10 again on the whole scenario with fresh reviewers. This time **change nothing until the user has judged**: give the counts, then show the findings you would take, one at a time (endings last, and ask before showing them). Apply only what the user accepts; verdicts become rules.
- **After the go-ahead, run to the end** without stopping.

## Start here
Run `python3 -I tool.py status` and read `PROGRESS.md`. If the user says "continue" and **Current run** has unticked steps, go on from the first one. Otherwise do what the user asks.

The user plays **only the Steam version**: ignore the App Store copy.

**Done and in the game:** menus, core item names, Nature of the Beast (the user plays it and is happy with it). **The user names each next scenario.**

## Translating a scenario
Copy these steps into PROGRESS.md → **Current run** as a checklist.

**Never lose progress: usage can run out in the middle of anything.** Commit and push after every small unit: each translated batch (the translator does this), each answer from the user, each review file as soon as an agent returns, each chunk of fixes. Tick the checklist in the same commit, per chunk. Everything needed to resume lives in the repo, never only in the scratchpad or in chat.

**Resuming:** run `git status`, `tool.py status` and read **Current run**. Uncommitted `out/` changes are unchecked work: verify them (below) and commit. A `review/<target>-*.json` still present is a review not yet applied; delete it in the same commit that applies it.

1. **Downloaded?** Ask the user to open or download the scenario in the Steam version, then close the game. If `targets.json` doesn't list it: `python3 -I tool.py discover`.
2. **Setup:** `python3 -I tool.py setup <target>`. For an expansion's first scenario, also set up and translate its `items-…` target first (one agent).
3. **Scan** (one agent, prompt 0): reads the whole English, settles names in GLOSSARY.md and lists the questions only the user can answer.
4. **Ask the user** those questions, one at a time. Record each answer in GLOSSARY.md or TRANSLATOR.md.
5. **Taste check:** translate one batch of location texts (`poi.*`), show **20** of them one at a time, and turn the verdicts into rules. **Don't translate further until the user has judged them and agrees to go on.**
6. **Translate:** Opus subagents (`model: opus`; Sonnet's Turkish was too weak), one after another, never in parallel, so terms stay consistent. Prompt: *"Read TRANSLATOR.md in the repository root and follow it exactly. Do the next 6 batches that `python3 -I tool.py status` gives you, one after another without pausing, then stop and report."* After each, run status and settle the judgement calls it reported.
7. **Proofread and flow** (prompt 1), all chunks.
8. **Meaning** against the English (prompt 2), all chunks.
9. **Blind back-translation + compare** (prompt 3), all chunks. It finds much that other passes miss; never skip it.
10. **Story read-through** (prompt 4): Opus, apply its fixes, then Sonnet.
11. **Finish:** `lint` and settle every warning, then `apply`. Delete what is left in `review/` for the target, collapse this run to one log line, update **Done** above, commit, push.

**One round of reviews, each followed by a changed-line check** (below). A second full sweep mostly repeats itself or undoes decisions. Repeat prompt 2 only on chunks where it or prompt 3 found a major error.

## Every change, before committing
For any source of fixes (user, reviewer, yourself):
1. `python3 -I tool.py check <target> <batch>` for each changed batch, and `python3 -I tool.py lint <target>`.
2. `python3 -I tool.py changes <target>`: every text changed since the last commit, on its full screen. Reread **each** against the English and TRANSLATOR.md → Translation rules: same meaning, nothing newly misattached, echoed or doubled? Don't skip "small" fixes: fixes add errors.
3. After applying review findings, one **fresh agent** runs the changed-line check (review/PROMPTS.md prompt 5) before the commit: fixes have added grammar slips and words the English lacks.
4. `python3 -I tool.py apply --dry-run`, commit, push.

Change a term by searching the **English**, never the Turkish (searching the Turkish for *old gods* also hit *old powers*).

## Fixing and applying
- **A line the user reports:** edit `targets/<t>/out/batch-NNN.json` (only the words on that idx's line; keep the formatting), follow the section above, then apply. Record user term decisions in GLOSSARY.md.
- **Apply:** `python3 -I tool.py apply` (the game must be closed; the tool refuses otherwise). It rebuilds every started target from `original.bin` plus `out/`, verifies the structure, backs up each game file as `game-before-apply.steam.bin` and writes the new one. Applying again is always safe.
- **Revert a target:** copy `targets/<t>/original.bin` over the game file (path: `game_path` in tool.py).

## Facts and rules
- **French-only screens:** some screens are shown only when the language is French, because the game's logic checks for it (Nature of the Beast: "French errata // witch / Herbalist", four popups correcting the French printed destiny cards; their English is just the label "FRENCH ERRATA TEXT FOR…", and German, Spanish, Italian and others store `[[empty]]`). Since the user plays in French mode, these would appear; the English game never shows them. `[[empty]]` text alone still opens an empty dialog box, so `apply` also switches off the logic's "language is French" condition (`IF_FR` in tool.py); the text stays `[[empty]]`. Watch for the same in every new scenario (English text that is a label mentioning French, or other languages storing `[[empty]]`). The credits use the English version's credits.
- The game data is protobuf without a schema. **Never patch the game files by hand or with new scripts; always use tool.py** (an ad-hoc encoder once broke the conditional entries). Entries are addressed by position (idx), because keys are not unique.
- Real Turkish letters render fine. Headings and buttons use a small-caps font that drops the dot of `i`; `apply` fixes it for the keys in `SMALLCAPS` (tool.py). If the user shows another heading without dots, add its key there. `FOLD_TR=1` is a fallback only.
- Only the downloaded data files are edited (`GAMES` in tool.py), never the app bundles. The app gets no updates: don't warn about them.
- Text that isn't in these tables (labels baked into the app's layout) can't be translated.

## Keep the repo lean
Keep the translations (`out/`), what rebuilds them (`original.bin`, `in/`, `tool.py`, `targets.json`) and what guides future work (this file, TRANSLATOR.md, GLOSSARY.md, review/PROMPTS.md). No history in files; git has it. A lesson belongs here only as a rule or a step.
