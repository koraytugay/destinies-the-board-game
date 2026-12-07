# Destinies: English → Turkish translation (stored in the French slot)

The user is translating the Destinies board game app into Turkish, eventually **all scenarios**, done gradually. **Source = English, target = the French slot:** the game has no Turkish, so the Turkish overwrites each text's French value, and the game is played with its language set to French. The user's game and physical cards are English: the goal is the English game, in Turkish. French is never a source, reference or tiebreak.

## What matters to the user
This is for personal use only: the user wants to play in their native language, immersed in the story. Priorities, in order:
1. **Correct meaning**: faithful to the English.
2. **Consistency**: characters, places, items and terms named the same way everywhere (GLOSSARY.md).
3. **As few mistakes as possible**: natural, error-free Turkish.

Credits, legal or marketing text and similar details don't matter; leave them as they are.

**Quality process per scenario:** translate (Opus) → meaning check against the English, ~6 batches per agent (prompt 1) → blind back-translation + compare (prompt 2) → Turkish-only proofread and flow (prompt 3) → story read-through, twice, read-only (prompt 4) → apply. Reviewers report every difference; Claude filters against the rules and the user's decisions. The review prompts are in `review/PROMPTS.md`; all translation rules are in TRANSLATOR.md (meaning first).

## Fully automated
The user wants the whole process to run without them (they will play the story, so **no spoilers**). Don't show lines to judge, don't ask for approval, don't stop between steps: translate, review, filter and fix with your own judgment, apply, commit, push. Report briefly at the end, without plot. Interrupt only for what only the user can do: download a scenario, close the game.

## Start here
Run `python3 -I tool.py status` and read `PROGRESS.md`. If **Current run** has unticked steps, continue from the first one ("continue"). Otherwise do what the user asks, usually "translate the next scenario".

**Done and in both games:** menus, core item names, Nature of the Beast (the user plays it and is happy with it). **Next:** All Shall Burn unless the user names another, then the order in `targets.json`.

## Translating a scenario
Copy these steps into PROGRESS.md → **Current run** as a checklist. Tick each step (for a review, note each chunk) and **commit and push after every step and every review chunk**: the user may run out of usage at any time, and `changes` compares with the last commit.

1. **Downloaded?** Ask the user to open or download the scenario in **both** apps (App Store and Steam), then close the game. If `targets.json` doesn't list it: `python3 -I tool.py discover`.
2. **Setup:** `python3 -I tool.py setup <target>`. For an expansion's first scenario, also set up and translate its `items-…` target first (one agent).
3. **Names:** one agent, review/PROMPTS.md prompt 0.
4. **Translate:** Opus subagents (`model: opus`; Sonnet's Turkish was too weak), one after another, never in parallel, so terms stay consistent. Prompt: *"Read TRANSLATOR.md in the repository root and follow it exactly. Do the next 6 batches that `python3 -I tool.py status` gives you, one after another without pausing, then stop and report."* After each, run status and settle the judgement calls it reported.
5. **Proofread and flow** (prompt 1), all chunks.
6. **Meaning** against the English (prompt 2), all chunks.
7. **Blind back-translation + compare** (prompt 3), all chunks. It finds much that other passes miss; never skip it.
8. **Story read-through** (prompt 4): Opus, apply its fixes, then Sonnet.
9. **Finish:** `lint` and settle every warning, then `apply`. Delete the review files, collapse this run to one log line, update **Done / Next** above, commit, push.

**One round of reviews.** Repeat prompt 2 only on chunks where it or prompt 3 found a major error. A pass that finds mostly polish still counts as a normal pass.

**Usage:** not measured for this process. A scenario (23k–33k English words) may well need more than one 5-hour window, hence the checklist. After the first full run, write here what it took.

## Every change, before committing
For any source of fixes (user, reviewer, yourself):
1. `python3 -I tool.py check <target> <batch>` for each changed batch, and `python3 -I tool.py lint <target>`.
2. `python3 -I tool.py changes <target>`: every text changed since the last commit, on its full screen. Reread **each** against the English and TRANSLATOR.md → Translation rules: same meaning, nothing newly misattached, echoed or doubled? Don't skip "small" fixes: fixes add errors.
3. `python3 -I tool.py apply --dry-run`, commit, push.

Change a term by searching the **English**, never the Turkish (searching the Turkish for *old gods* also hit *old powers*).

## Fixing and applying
- **A line the user reports:** edit `targets/<t>/out/batch-NNN.json` (only the words on that idx's line; keep the formatting), follow the section above, then apply. Record user term decisions in GLOSSARY.md.
- **Apply:** `python3 -I tool.py apply` (the game must be closed; the tool refuses otherwise). It rebuilds every started target from `original.bin` plus `out/`, verifies the structure, backs up each game file as `game-before-apply.<copy>.bin` and writes to every copy that has the file. Applying again is always safe. If a scenario is missing in one copy, ask the user to download it there and re-apply.
- **Revert a target:** copy `targets/<t>/original.bin` over the game file (path: `game_path` in tool.py).

## Facts and rules
- **French-only screens:** some screens are shown only when the language is French, because the game's logic checks for it (Nature of the Beast: "French errata // witch / Herbalist", four popups correcting the French printed destiny cards; their English is just the label "FRENCH ERRATA TEXT FOR…", and German, Spanish, Italian and others store `[[empty]]`). Since the user plays in French mode, these would appear; the English game never shows them. `[[empty]]` text alone still opens an empty dialog box, so `apply` also switches off the logic's "language is French" condition (`IF_FR` in tool.py); the text stays `[[empty]]`. Watch for the same in every new scenario (English text that is a label mentioning French, or other languages storing `[[empty]]`). The credits use the English version's credits.
- The game data is protobuf without a schema. **Never patch the game files by hand or with new scripts; always use tool.py** (an ad-hoc encoder once broke the conditional entries). Entries are addressed by position (idx), because keys are not unique.
- Real Turkish letters render fine. Headings and buttons use a small-caps font that drops the dot of `i`; `apply` fixes it for the keys in `SMALLCAPS` (tool.py). If the user shows another heading without dots, add its key there. `FOLD_TR=1` is a fallback only.
- Only the downloaded data files are edited (`GAMES` in tool.py), never the app bundles. The app gets no updates: don't warn about them.
- Text that isn't in these tables (labels baked into the app's layout) can't be translated. Credits use the English version's credits.

## Keep the repo lean
Keep the translations (`out/`), what rebuilds them (`original.bin`, `in/`, `tool.py`, `targets.json`) and what guides future work (this file, TRANSLATOR.md, GLOSSARY.md, review/PROMPTS.md). No history in files; git has it. A lesson belongs here only as a rule or a step.
