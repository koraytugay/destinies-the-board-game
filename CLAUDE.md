# Destinies: English → Turkish translation (stored in the French slot)

The user is translating the Destinies board game app into Turkish. There are two copies on this Mac: the App Store version (`/Applications/Destinies.app`) and the Steam version. Both store identical text files under different folders (`GAMES` in tool.py). `apply` writes to every copy that has the file and backs up each one as `game-before-apply.<copy>.bin`. `discover` and `setup` read from either copy. **Source = English, target = the French slot.** The game has no Turkish, so the Turkish is written into each text's French value, and the game is played with its language set to French. French is never the translation source. The goal is eventually **all scenarios**, done gradually.

## What matters to the user
This is for personal use only: the user wants to play in their native language, immersed in the story. Priorities, in order:
1. **Correct meaning**: faithful to the English.
2. **Consistency**: characters, places, items and terms named the same way everywhere (GLOSSARY.md).
3. **As few mistakes as possible**: natural, error-free Turkish.

Credits, legal or marketing text and similar details don't matter; leave them as they are.

**Quality process per scenario:** translate (Opus) → proofread the Turkish only (Opus) → fidelity check against the English (Opus) → user approves → apply. The review prompts are in `review/PROMPTS.md`; the outputs for Nature of the Beast are in `review/`.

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
- **Start a scenario:** `python3 -I tool.py setup <target>`, where `<target>` is from `targets.json`. Work through them in the order listed there unless the user says otherwise. Setup saves the untouched French game file as `targets/<target>/original.bin` and splits the text into batches of about 7,000 characters.
- **Translate:** use **Opus** subagents (`model: opus`). The user judged Sonnet too weak. Spawn them one after another, never in parallel, so terms stay consistent. Give each one 6 batches with this prompt: *"Read /Users/kt/github/koraytugay/destinies/TRANSLATOR.md and follow it exactly. Do the next 6 batches that `python3 -I tool.py status` gives you, one after another without pausing, then stop and report."* After each agent, run status, show the user 2–3 sample lines (French → Turkish), and pass on any judgement calls the agent made. One agent costs roughly 3% of the user's session limit and takes about 5 minutes.
- **Apply:** the game must be closed; the tool checks this and refuses otherwise. Run `python3 -I tool.py apply`. It rebuilds every started target from `original.bin` plus `out/`, verifies the structure, saves the current game file as `targets/<t>/game-before-apply.bin` and writes the new one. `--dry-run` builds and compares without writing. Applying again is always safe.
- **Fix a line:** edit `targets/<t>/out/batch-NNN.json`, run `tool.py check`, then apply. Record user term decisions in GLOSSARY.md → "User decisions".
- **Revert a target:** copy `targets/<t>/original.bin` over the game file. The game file path is built from the hash in targets.json; see `game_path` in tool.py.

## Facts and rules
- The game data is protobuf without a schema. **Never patch the game files by hand or with new scripts; always use tool.py.** An earlier ad-hoc encoder broke the "conditional" entries (field 3), which caused errors like `CONDITIONAL STRING_NOT_FOUND`. Entries are addressed by position (idx), because keys are not unique.
- Translate from the English (the original), never from the French. This was decided by the user on 2026-12-06. Nature of the Beast, the menus and the items were translated from the French before that; their fidelity check against the English is in `review/`.
- Real Turkish letters (ı İ ş ğ) render fine in the game; this was tested. `FOLD_TR=1` exists only as a fallback.
- The app is about 5 years old and gets no updates. Don't worry or warn about updates overwriting files.
- Don't modify the app bundles. Only the downloaded data files are edited: App Store: `~/Library/Containers/4D9171DC-…/Data/Documents/cas/cache/data/`; Steam: `~/Library/Application Support/com.luckyduckgames.destinies.steam/cas/cache/data/`. The Steam copy only has the scenarios downloaded in it, so if a scenario is missing there, ask the user to download it in the Steam version too and then re-run apply.
- Text that isn't in any of these tables (labels baked into the app's layout) can't be translated.

## Layout
- `tool.py`: all binary work (status / setup / check / apply).
- `targets.json`: translatable game files: name, title, hash, layout.
- `targets/<name>/`: `original.bin`, `in/`, `out/`, optional `seed.json`, `game-before-apply.<copy>.bin`.
- `TRANSLATOR.md`: instructions for the translation agents.
- `GLOSSARY.md`: terms, style and user decisions.
- `PROGRESS.md`: status block plus an append-only log.
- `reference/`: the style reference the user liked (`Nature-of-the-Beast-TR.md`, from the first Opus test).
