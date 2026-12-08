# Destinies: English → Turkish translation

The user is translating the Destinies board game app into Turkish, eventually all scenarios (about 15 to go), and wants them right. Personal use, played in the **Steam version** only. Priorities, in order:
1. **Correct meaning**, faithful to the English.
2. **Consistency**: characters, places, items and terms named the same everywhere (GLOSSARY.md).
3. **Few mistakes**: natural, error-free Turkish.

The game has no Turkish, so the Turkish overwrites each text's French value and the game is played set to French. **French is never a source.** The user's game and physical cards are English.

**Done and in the game:** menus, core item names, Nature of the Beast. **The user names each next scenario.**

## Working with the user
- **Don't push to translate.** While the user is working on the process, answer that; don't end replies by offering to start or continue.
- The user decides **before** a scenario is translated (step 2 and 3 below). After the go-ahead, run to the end without stopping; Claude decides on review findings. Report briefly, without plot.
- **Spoilers:** story lines may be shown, but never endings (`ending.*`); avoid finales where possible.
- Ask or show **one item at a time**, with the full English and full Turkish.
- **Quality over usage:** take as many 5-hour windows as it needs; never drop a review to save usage.
- A new word choice also updates finished scenarios.

## Translating a scenario
Copy the steps into PROGRESS.md → **Current run** as a checklist.

1. **Setup.** The user opens or downloads the scenario in Steam and closes the game. `python3 -I tool.py setup <target>` (not in `targets.json`? run `discover` first). For an expansion's first scenario, translate its `items-…` target first.
2. **Scan and ask** (prompt 0). Settle names, then ask the user the scan's questions. Record answers in GLOSSARY.md or TRANSLATOR.md.
3. **Taste check.** Translate one batch of location texts (`poi.*`), run prompts 1–3 on it, apply the fixes and check them, **then** show **20** lines: the doubtful ones first. Never show the user an unreviewed draft. Turn verdicts into rules. Go on only when the user agrees.
4. **Translate** with Opus subagents, one after another (never in parallel, so terms stay consistent): *"Read TRANSLATOR.md in the repository root and follow it exactly. Do the next 6 batches that `python3 -I tool.py status` gives you, then stop and report."* Settle the judgement calls each reports. (Sonnet's Turkish was too weak.)
5. **Proofread** (prompt 1).
6. **Meaning** (prompt 2).
7. **Back-translation** (prompt 3). It finds what other passes miss; never skip it.
8. **Story read-through** (prompt 4), Opus then Sonnet.
9. **Finish.** `lint` and settle every warning, `apply`, empty `review/` of the target, clear **Current run**, update **Done** above, commit, push.

**Review until only nit picks are left** (steps 5–8, and the taste-check batch). After a round's fixes are checked, review again with fresh reviewers. Stop only when a round brings nothing but nit picks or rewordings that don't improve the meaning or readability. Record rejected findings so they aren't raised again.

**"Do a full review"** (the user asks after a scenario is translated): run steps 5–8 again with fresh reviewers, but **change nothing until the user has judged**. Give the counts, then show the findings you would take (endings last, ask before showing them). Apply what is accepted; verdicts become rules.

## Never lose progress
Usage can run out in the middle of anything. **Commit and push after every small unit:** each translated batch (the translator does this), each answer from the user, each review file as soon as it returns, each set of fixes. Tick **Current run** per step and per review chunk. Nothing needed to resume may live only in the scratchpad or the chat.

**Resuming** ("continue"): check `git status`, `tool.py status` and **Current run**. Uncommitted `out/` changes are unverified: check them and commit. A `review/<target>-*.json` still there is not yet applied; delete it in the commit that applies it.

## Every change, before committing
1. `python3 -I tool.py lint <target>`.
2. **Check what changed**, because fixes add errors. After review findings: a fresh agent (prompt 5). After a single fix: run `python3 -I tool.py changes <target>` and reread it yourself against the English.

Change a term by searching the **English**, never the Turkish (a Turkish search for *old gods* also hit *old powers*).

## Fixing and applying
- **A line the user reports:** edit that idx's line in `targets/<t>/out/batch-NNN.json`, check as above, apply. A word decision goes in GLOSSARY.md.
- **Apply:** `python3 -I tool.py apply` (game closed). Rebuilds every started target from `original.bin` plus `out/`, verifies, backs up and writes. Safe to repeat. A half-translated target gets only its finished batches.
- **Revert:** copy `targets/<t>/original.bin` over the game file (`game_path` in tool.py).

## Game facts
- **Only tool.py touches game files** (protobuf without a schema; an ad-hoc encoder once broke the conditional entries). Entries are addressed by idx, because keys are not unique. Only downloaded data files are edited, never the app. The game gets no updates: don't warn about them.
- **French-only screens** (errata popups for the French cards; their English is a label like "FRENCH ERRATA TEXT FOR…") must not appear: the translator writes `[[empty]]` and `apply` switches off the "language is French" condition. Watch for them in every scenario.
- Headings and buttons use a small-caps font that drops the dot of `i`; `apply` fixes the keys in `SMALLCAPS`. If the user shows another heading without dots, add its key.
- Text baked into the app's layout can't be translated.

## Keep the repo lean
Translations, what rebuilds them, and what guides future work. No history in files; git has it. A lesson belongs here only as a rule or a step.
