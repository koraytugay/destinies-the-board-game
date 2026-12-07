# Destinies: English → Turkish translation (stored in the French slot)

The user is translating the Destinies board game app into Turkish. There are two copies on this Mac: the App Store version (`/Applications/Destinies.app`) and the Steam version. Both store identical text files under different folders (`GAMES` in tool.py). `apply` writes to every copy that has the file and backs up each one as `game-before-apply.<copy>.bin`. `discover` and `setup` read from either copy. **Source = English, target = the French slot.** The game has no Turkish, so the Turkish is written into each text's French value, and the game is played with its language set to French. French is never the translation source. The goal is eventually **all scenarios**, done gradually.

## What matters to the user
This is for personal use only: the user wants to play in their native language, immersed in the story. Priorities, in order:
1. **Correct meaning**: faithful to the English.
2. **Consistency**: characters, places, items and terms named the same way everywhere (GLOSSARY.md).
3. **As few mistakes as possible**: natural, error-free Turkish.

Credits, legal or marketing text and similar details don't matter; leave them as they are.

**Quality process per scenario:** translate (Opus) → meaning check against the English, ~6 batches per agent (prompt 1) → blind back-translation + compare (prompt 2) → Turkish-only proofread and flow (prompt 3) → story read-through, twice, read-only (prompt 4) → apply. Reviewers report every difference; Claude filters against the rules and the user's decisions. The review prompts are in `review/PROMPTS.md`; all translation rules are in TRANSLATOR.md (meaning first).

## Where we left off (2026-12-06)
**Done and in both games (App Store + Steam):** menus, core item names and **Nature of the Beast**. The user plays it and is happy with it.
- Translated by Opus (from the French, before the English-source decision), then 5 review passes (proofread, second proofread, fidelity vs English, long-text fidelity, spot check). The last passes found only small slips, so it has reached diminishing returns. Fix anything the user reports from play directly in `out/`, then apply.
- **Pending, when the user asks:** "run the flow pass on Nature of the Beast": prompt 3 with Opus (rules 21–23: old words, commas, word order), filter, fix, apply. Estimated ~15% of the 5-hour limit.

**Next, when the user returns:** translate the next scenario, from the English, using the full process (see **Quality process per scenario**). Suggested order: smallest first.

| Scenario | English words | Est. usage* | Est. time |
|---|---|---|---|
| All Shall Burn (core) | 23k | ~11% | ~17 min |
| Something Wicked (Witchwood) | 23k | ~11% | ~17 min |
| Such is Her Conquest (core) | 27k | ~12% | ~19 min |
| The City of Secrets (Sea of Sand) | 28k | ~13% | ~21 min |
| The Siege of Mahdia (Sea of Sand) | 29k | ~14% | ~21 min |
| Feast of Famine (core) | 31k | ~14% | ~22 min |
| To Catch the Flame (Witchwood) | 31k | ~15% | ~23 min |
| The Fate of the Sahara (Sea of Sand) | 31k | ~15% | ~23 min |
| The Brides of Blood and Iron (core) | 33k | ~15% | ~23 min |
| Midsummer Rites (Witchwood) | 33k | ~16% | ~24 min |

\*Estimated usage is the share of the user's 5-hour limit spent on translation alone. The reviews add roughly 10–15% more per scenario: proofread about 5%, fidelity about 5%, long-text check about 2%. Each expansion's item names (~70 words) go with its first scenario.

**Before applying a new scenario:** ask the user to open or download it in **both** apps (App Store and Steam), so `apply` can write to both. Steam only has Nature of the Beast so far.

**Not yet downloaded:** Hut-That-Walks (Witchwood), All That Glitters, and the three Myths & Folklore scenarios (The Lost Cathedral, The Enemy Within, The Passion of Thorns). Their item names are already registered. Use `discover` once the user downloads them.

**Lessons learned:**
- Sonnet's Turkish was too weak, so use Opus.
- Translating via the French imported its errors: about 25 of the 34 fidelity errors came from it. So translate from the English; since 2026-12-07 the translators never see the French at all. Some French drift is a near-paraphrase that still survived the fidelity passes: *Is your quest truly worth the sins?* went through the French *contrebalancer* (counterbalance) to `günahı dengelemeye yeter mi`. Fidelity reviewers must ask "is this the same question/claim?", not "is it roughly the same topic?".
- An ad-hoc encoder once broke the conditional entries. Only tool.py touches game files.
- Typical leftover errors: the player's own action written in third person ("-yor, … -yorsun" chains); pronouns pointing to the wrong person; added or dropped modifiers.
- **Applying a review can add errors.** Each pass looks through its own lens, and its fixes are not re-checked: one pass added a second `kurt` in back-to-back sentences, another (mine) changed *old gods* to `kadim tanrılar` by searching the Turkish, which also hit *old **powers***. Even my own careful fix added one (#604: `gizli bir hendeğin üstüne atılmış birkaç tahta` = planks already lying over the ditch). So: change a term by searching the **English**, never the Turkish; and see **Every change, before committing** under Workflow.
- **When to stop reviewing:** when a meaning pass and a back-translation both find almost nothing. "Mostly polish" is not a stop signal: after a Sonnet pass that found mostly polish, a meaning-only pass still found 16 real problems in Nature of the Beast.
- Fluent Turkish hides wrong meaning (`Sende kavga var`, `yolundan sapmak`, `ağır` for *slow*): reviewers reading with the English in mind see what it should say. Hence the blind back-translation.
- **Blind back-translation works.** On Nature of the Beast, after six review passes, it still found 62 real problems (1 major): mostly a missing `senin`/`onun` after another character was the subject, buttons whose bare possessive reads as yours, added hedges (`sanki`, `bile`, `düşünüyorsun`) and wrong word senses. Run it on every scenario.
- Batches follow the key order (since 2026-12-07), so a scene reaches the translator together.
- Ambiguous who/whose survives proofreading and fidelity checks; only reading the story through catches it (review pass 4). Two read-throughs by different models each found slips the other missed, so run pass 4 twice.

## Fully automated
The user wants the whole process to run without them (they will play the story, so no spoilers). Don't show lines to judge, don't ask for approval, don't stop between steps: translate, review, filter and fix with your own judgment, apply, commit, push. Report briefly at the end, without plot. Interrupt only for what only the user can do: download a scenario, close the game.

## Start here
1. Run `python3 -I tool.py status`. It shows each target (menus, items, each scenario), its batches done/total, and the next batch. It also rewrites the status block in PROGRESS.md.
2. Read the end of `PROGRESS.md` to see what happened last.
3. Then do what the user asks. The usual case is "continue" or "translate the next scenario".

## Scenarios
The app has 16 scenarios (the titles are in the menu text):
- Core box: Nature of the Beast, All Shall Burn, Feast of Famine, Such is Her Conquest, The Brides of Blood and Iron.
- Myths & Folklore: The Lost Cathedral, The Enemy Within, The Passion of Thorns.
- Sea of Sand: The Fate of the Sahara, The Siege of Mahdia, The City of Secrets.
- Witchwood: Something Wicked, Midsummer Rites, To Catch the Flame, Hut-That-Walks.
- All That Glitters: All That Glitters.

Only downloaded content can be translated. Downloaded as of 2026-12-06: the core box; Witchwood (Something Wicked, Midsummer Rites, To Catch the Flame; Hut-That-Walks not yet) and Sea of Sand (all 3), registered but not started; Myths & Folklore item names only (its scenarios not downloaded). "items-witchwood" is inferred from the item Hagstone. When the core box is done, or the user asks for an expansion scenario: ask the user to open or download that expansion in the app (with the game closed afterwards), then run `python3 -I tool.py discover`. It adds the new scenario and item files to targets.json. An expansion's item names are a separate target, so translate them too.

## Workflow
- **Start a scenario:** `python3 -I tool.py setup <target>`, where `<target>` is from `targets.json`. Work through them in the order listed there unless the user says otherwise. Setup saves the untouched game file as `targets/<target>/original.bin` and splits the text into batches of about 7,000 characters.
- **Translate:** use **Opus** subagents (`model: opus`). The user judged Sonnet too weak. Spawn them one after another, never in parallel, so terms stay consistent. Give each one 6 batches with this prompt: *"Read TRANSLATOR.md in the repository root and follow it exactly. Do the next 6 batches that `python3 -I tool.py status` gives you, one after another without pausing, then stop and report."* After each agent, run status and settle any judgement calls the agent reported. One agent costs roughly 3% of the user's session limit and takes about 5 minutes.
- **Apply:** the game must be closed; the tool checks this and refuses otherwise. Run `python3 -I tool.py apply`. It rebuilds every started target from `original.bin` plus `out/`, verifies the structure, saves the current game file as `targets/<t>/game-before-apply.bin` and writes the new one. `--dry-run` builds and compares without writing. Applying again is always safe.
- **Fix a line:** edit `targets/<t>/out/batch-NNN.json` (replace only the exact words on that idx's line; keep the file's formatting), run `tool.py check`, then apply.
- **Every change, before committing (any agent, any source of fixes: user, reviewer, yourself):**
  1. `python3 -I tool.py check <target> <batch>` for each changed batch, and `python3 -I tool.py lint <target>`.
  2. `python3 -I tool.py changes <target>`: every text changed since the last commit, with the English, the old Turkish and the new Turkish on its full screen. Reread **each** one against the English and TRANSLATOR.md → Translation rules: does the new sentence say the same thing as the English, with nothing newly misattached, echoed or doubled? Don't skip this for "small" fixes: that is where #604 broke.
  3. `python3 -I tool.py apply --dry-run`, then commit and push (the user may run out of session at any time).
- **Before applying a scenario:** run `python3 -I tool.py lint <target>` (same English worded differently; words GLOSSARY.md → Avoid lists) and settle every warning. Record user term decisions in GLOSSARY.md → "User decisions".
- **Revert a target:** copy `targets/<t>/original.bin` over the game file. The game file path is built from the hash in targets.json; see `game_path` in tool.py.

## Facts and rules
- **French is only the slot we write into.** The game has no Turkish, so the Turkish overwrites each text's French value, and the user plays with the language set to French. The user's game and physical cards are **English**: the goal is the English game, in Turkish. French is never a source, reference or tiebreak, and `in/` holds no French at all. `tool.py` reads the French field only to overwrite it (and to check a fresh file has no Turkish yet). Glossary entries are keyed by the English.
- **French-only screens:** some screens are shown only when the language is French, because the game's logic checks for it (Nature of the Beast: "French errata // witch / Herbalist", four popups correcting the French printed destiny cards; their English is just the label "FRENCH ERRATA TEXT FOR…", and German, Spanish, Italian and others store `[[empty]]`). Since the user plays in French mode, these would appear; the English game never shows them. `[[empty]]` text alone still opens an empty dialog box, so `apply` also switches off the logic's "language is French" condition (`IF_FR` in tool.py); the text stays `[[empty]]`. Watch for the same in every new scenario (English text that is a label mentioning French, or other languages storing `[[empty]]`). The credits use the English version's credits.
- The game data is protobuf without a schema. **Never patch the game files by hand or with new scripts; always use tool.py.** An earlier ad-hoc encoder broke the "conditional" entries (field 3), which caused errors like `CONDITIONAL STRING_NOT_FOUND`. Entries are addressed by position (idx), because keys are not unique.
- Translate from the English (the original), never from the French. `in/` files carry no French (`tool.py setup` leaves it out). This was decided by the user on 2026-12-06. Nature of the Beast, the menus and the items were translated from the French before that; they have since been fidelity-checked against the English.
- Real Turkish letters (ı İ ş ğ) render fine in the game; this was tested. `FOLD_TR=1` exists only as a fallback. Exception: headings and buttons use a small-caps font that drops the dot of `i`; `apply` fixes it for the keys in `SMALLCAPS` (tool.py). If the user shows another heading without dots, add its key there.
- The app is about 5 years old and gets no updates. Don't worry or warn about updates overwriting files.
- Don't modify the app bundles. Only the downloaded data files are edited: App Store: `~/Library/Containers/4D9171DC-…/Data/Documents/cas/cache/data/`; Steam: `~/Library/Application Support/com.luckyduckgames.destinies.steam/cas/cache/data/`. The Steam copy only has the scenarios downloaded in it, so if a scenario is missing there, ask the user to download it in the Steam version too and then re-run apply.
- Text that isn't in any of these tables (labels baked into the app's layout) can't be translated.

## Keep only the final product
The user wants the repo lean: the translations (`out/`), what is needed to rebuild and apply them (`original.bin`, `in/`, `tool.py`, `targets.json`), and what guides future work (GLOSSARY, TRANSLATOR, review/PROMPTS). Don't keep history in files; git has it.
- Delete a review's `review/<target>-*.json` once its fixes are written into `out/` and applied.
- Don't commit `game-before-apply.*.bin` (gitignored) or a finished scenario's `seed.json`.
- When a target is finished, collapse its lines in the PROGRESS.md log to one summary line.
- Keep this file to the current state and lessons learned, not counts of past fixes.

## Layout
- `tool.py`: all binary work (status / setup / check / apply), plus `screens <target> [file]`: every text with its runtime-inserted pieces filled in, for translators and reviewers.
- `targets.json`: translatable game files: name, title, hash, layout.
- `targets/<name>/`: `original.bin`, `in/`, `out/`, optional `seed.json`; `game-before-apply.<copy>.bin` (made by apply, not committed).
- `TRANSLATOR.md`: instructions for the translation agents.
- `GLOSSARY.md`: terms, style and user decisions.
- `PROGRESS.md`: status block plus a short log (one summary line per finished target).
