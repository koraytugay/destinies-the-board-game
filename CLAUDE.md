# Destinies: English → Turkish translation

The user is translating the Destinies board game app into Turkish, eventually all scenarios (about 15 to go), and wants them right. Personal use, played in the **Steam version** only. Priorities, in order:
1. **Correct meaning**, faithful to the English.
2. **Consistency**: characters, places, items and terms named the same everywhere (GLOSSARY.md).
3. **No mistakes**: natural, error-free Turkish. The user wants to play without meeting a single one; play is not a review pass.

The game has no Turkish, so the Turkish overwrites each text's French value and the game is played set to French. **French is never a source.** The user's game and physical cards are English.

**Done and in the game:** menus, core item names, Nature of the Beast, All Shall Burn, Feast of Famine, Such is Her Conquest, The Brides of Blood and Iron.

**The user names each next scenario.**

## Working with the user
- **Don't push to translate.** While the user is working on the process, answer that; don't end replies by offering to start or continue.
- **One command, one run.** "Translate <scenario>" runs all the steps below to the end. The user is needed only for the names (step 1, about 5 minutes) and the questions (step 5); the run waits for those and for nothing else: otherwise Claude decides. Report briefly, without plot.
- **Where are we.** "Where are we with <scenario>": read `targets/<target>/PROGRESS.md` and answer in a few lines: the current step and round, mistakes and polish per round so far, whether it waits for the user, what comes next. The user may stop at any time. "Continue <scenario>" resumes at its first unticked line; plain "continue" resumes the scenario worked on last.
- **Spoilers:** story lines may be shown, but never endings (`ending.*`); avoid finales where possible.
- In chat, ask or show **one item at a time**, with the full English and full Turkish.
- Doubtful review findings go on the **review page**, not into chat (below).
- **Quality first, waste never.** Don't cut what finds mistakes; cut what doesn't (below: one reviewer per loop chunk, mistakes only in loop rounds, stop at the first clean round). A run takes as many sessions as it needs, and a fresh session per round is fine: all state is in git and PROGRESS.md.
- A new word choice also updates finished scenarios.

## Translating a scenario
After setup, write the steps below as a checklist into `targets/<target>/PROGRESS.md`. Tick each line when it is done, with its counts, and add a line per loop round. The user has the scenario downloaded in Steam and the game closed.

1. **Setup and names** (with the user). `python3 -I tool.py setup <target>` (not in `targets.json`? run `discover` first; for an expansion's first scenario, translate its `items-…` target first). Scan (prompt 0) settles the names, titles, places and recurring terms in GLOSSARY.md, **Checked terms** included. Then ask only about names: a name, title or place with two good Turkish forms, who someone is, how they address the player. Names come first because a later rename changes the suffixes in every line that uses it. One at a time, each with the English, 2–3 full Turkish options and your pick; record each answer in GLOSSARY.md and commit.
2. **Draft** with Opus agents, one after another (never in parallel, so terms stay consistent): *"Read TRANSLATOR.md in the repository root and follow it exactly. Do the next 6 batches of <target>, then stop and report."* Settle the judgement calls each reports. Then `lint` and settle every warning, so reviewers don't spend effort on what the tool finds.
3. **Round 1: side-by-side** (prompt 1), one reviewer per chunk. Judge, apply, check (below).
4. **Round 2: Turkish only** (prompt 2), one reviewer. Judge, apply, check.
5. **Questions.** Gather the doubts in `review/<target>-notes.md` and the `question` findings of rounds 1–2 into `review/<target>-questions.md`, then ask them one at a time. Write each answer into that file and commit it at once, so the user can stop and go on another day. **The run waits here** until every question is answered; then say it was the last one.
   - Ask only what keeps agents consistent or removes real doubt: a recurring term or phrase, one English word used for two things, who someone is or how they address you, ambiguous English that affects several lines.
   - Don't ask what the rules or glossary already settle, or about one line's wording.
   - At most 15, the ones touching most lines first. Each with the English sentence, 2–3 full Turkish options and your pick. No endings.
   - Record each answer in GLOSSARY.md (a word) or TRANSLATOR.md (a rule).
6. **Apply the answers** to every line they touch (prompt 4). Judge, apply (`fix --user`), check.
7. **Loop rounds** (below) until clean or a safety stop.
8. **Finish.** `lint` clean, `apply` (game running: tell the user to close it), empty `review/` of the target except the rejected list, the pending file and the locks, delete `targets/<target>/PROGRESS.md`, update **Done** above, commit, push. Report: mistakes per round, and whether it ended clean or at a safety stop.

## Review rounds
- **Kinds of read:** side-by-side (prompt 1), Turkish only (2), blind back-translation (3). The loop rotates through them, each round a different kind from the round before, **starting with back-translation** (it found the most mistakes). Reviewers share blind spots; a new kind of read finds what they all missed.
- **Reviewers:** Sonnet (its fixes were taken far more often than Opus's or Fable's). Rounds 1–2: one per chunk. Loop rounds: **one reviewer** per chunk, **mistakes and questions only** (no polish: it is never shown and costs the most output).
- **Labels:** each finding is a `mistake` (only what passes `review/PROMPTS.md` → What counts as a mistake), `polish` (correct and readable, but could be better) or `question` (a doubt only the user can settle). Good polish is applied too, but **only mistakes count**: polish never runs out, mistakes do.
- **Judge** (Claude, main session): take, edit or reject each finding against TRANSLATOR.md, relabelling where needed. Take a `mistake` only if it passes that same test; if it is defensible, keep it and record it, even when the proposal also reads well (user: don't swap one fine wording for another). `python3 -I tool.py fix <target> review/<files> --skip <rejected idx>`, then **Every change, before committing** below. Rejected findings go to `review/<target>-rejected.txt` as `#idx: reason`. A finding you cannot confidently take or reject, or a `question` in a loop round that no rule decides, goes on the review page; it never holds up the run.
- **No looping** (enforced by `fix` and `ask`, state in `review/<target>-locks.json`, kept for good): a review changes a line once; a further change, or a return to an earlier wording, goes to the review page; a line the user has decided is never proposed again. Correcting a not-yet-committed change is part of that change. `--user` is only for findings that carry out the user's own answers (step 6).
- **Record** in PROGRESS.md, counts after judging: `round N: <kind>, M mistakes, P polish`. 
- **Clean:** one loop round with no mistake taken. Then stop.
- **Hand-off to the user:** when a loop round's findings (all labels, before judging) are **20 or fewer**, stop the loop. Don't judge or apply them: put them all on the review page, then finish (step 8) without waiting.
- **Safety stops:** two rounds in a row without fewer mistakes than the round before them, or 6 loop rounds. Then stop, tell the user the last count, and let them decide whether to go on.

**"Review <scenario>"** (finished scenarios, whenever the user has usage to spare): loop rounds with fresh reviewers, as many as the user says (one if they don't). **Change no text:** the user decides every line. Judge strictly (`review/PROMPTS.md` → What counts as a mistake), record rejections, and put every finding that passes on the review page (`ask`), its note naming what a player would get wrong. Then delete the review files, commit, push. Name the kind in the commit message, so the next round picks a different one (`git log`). Report only the counts.

## Read-aloud style ("Fix the style of <scenario>")
The user and their wife read the texts aloud. The style was settled with the user, line by line, on Such is Her Conquest (the model: `targets/such-is-her-conquest/out/`); the rules are TRANSLATOR.md 21a–21e and the paragraph exception in part D. Scenarios translated before the rules get one pass each, when the user names one.
**Still to do:** Nature of the Beast, Feast of Famine, The Brides of Blood and Iron, All Shall Burn. Their long sentences are already split, but often with the verb too early and something hanging after it. Quotes are still broken up as in English.

1. Read every text of the scenario beside its English and change only what breaks 21a–21e: leftovers after the verb, broken quotes, speaker after the quote, tongue twisters, a *she* that is a clue, payment questions, very long openings and endings. Leave good lines alone, and don't change a wording the user chose (`review/<target>-locks.json`, GLOSSARY.md, `git log`) without asking.
2. `lint`, then one fresh agent with prompt 5 on the changed texts. Take its valid findings, delete its file, commit, push.
3. **Before `apply`:** show the user the lines you are least sure about, about eight, one at a time: English, A before, B now, your pick and its weak point. No `Finale.*` or ending lines.
4. If an ending line changed, update "Oyundaki metin" on the scenario's page. `apply` (game closed), take the scenario off the list above, commit, push. When the list is empty, delete this section.

## Review page
The user settles doubtful findings, and all findings on finished scenarios, there without Claude (`review.command` in the root, saved to `review/<target>-pending.json`).
- **Add:** `python3 -I tool.py ask <target> review/<files> "idx=why it is in doubt" …`, before the review files are deleted. Skip these idx in `fix` (`--skip`). The note is one plain sentence the user can decide from, without plot beyond the line.
- **"Process my answers":** commit the pending file. `python3 -I tool.py answers <target>` lists the choices (`status` shows which targets have any). Read each own text against the English and TRANSLATOR.md; if you see a slip, ask before changing it (edit `text` in the pending file). A chosen text for a line that has since changed: merge it with the user's agreement. Then `answers <target> --apply`, the change check, `apply`, commit, push. A choice that sets a word or rule goes in GLOSSARY.md / TRANSLATOR.md and updates its other lines. Unanswered items stay on the page.

## Never lose progress
Usage can run out in the middle of anything. **Commit and push after every small unit:** each translated batch (the translator does this), each answer from the user, each review file as soon as it returns, each set of fixes, each ticked line of PROGRESS.md. Nothing needed to resume may live only in the scratchpad or the chat.

**Resuming:** check `git status`, `python3 -I tool.py status <target>` and `targets/<target>/PROGRESS.md`. Uncommitted `out/` changes are unverified: check them and commit. A `review/<target>-r*.json` still there is not yet applied; delete it in the commit that applies it.

## Every change, before committing
1. `python3 -I tool.py lint <target>`.
2. **Check what changed**, because fixes add errors. After review findings: a fresh agent (prompt 5). After a single fix: run `python3 -I tool.py changes <target>` and reread it yourself against the English.

Change a term by searching the **English**, never the Turkish (a Turkish search for *old gods* also hit *old powers*).

## Fixing and applying
- **A line the user reports:** edit that idx's line in `targets/<t>/out/batch-NNN.json`, check as above, apply. A word decision goes in GLOSSARY.md.
- **Apply:** `python3 -I tool.py apply` (game closed). Writes `out/` into the French fields of every started target's game file, after verifying and backing it up. Safe to repeat. A half-translated target gets only its finished batches.
- **Revert:** re-download the scenario in the game. No copy of the originals is kept.

## Game facts
- **Only tool.py touches game files** (protobuf without a schema; an ad-hoc encoder once broke the conditional entries). Entries are addressed by idx, because keys are not unique. Only downloaded data files are edited, never the app.
- **A game update can replace a data file** (new hash, entries reordered; it happened to every file in December 2026; hashes in `targets.json` of scenarios not yet downloaded are from before that, so take the new hash when `setup` says "not downloaded"). Sign: the game shows French while `apply --dry-run` says "same as game file", because the old file stays on disk unused. Find the new file in `cas/cache/data` (newest; its hash is in `versions/current/*.datamanifest`) and match its entries to `in/` by key + English. Renumber idx in `in/`, `out/` and `review/<target>-*`, put the new hash in `targets.json`, then `lint`, `apply`, commit. Texts whose English changed or is new need translating. Don't warn about updates beforehand.
- **French-only screens** (errata popups for the French cards; their English is a label like "FRENCH ERRATA TEXT FOR…") must not appear: the translator writes `[[empty]]` and `apply` switches off the "language is French" condition. Watch for them in every scenario.
- Headings and buttons use a small-caps font that drops the dot of `i`; `apply` fixes the keys in `SMALLCAPS`. If the user shows another heading without dots, add its key.
- Text baked into the app's layout can't be translated.

## Website
GitHub Pages, https://koraytugay.github.io/destinies-the-board-game. Plain static HTML, one `style.css`, one script (`kesfet.js`), **Turkish only** (scenario names too; English only in file names and under mini and character names), public: no long game texts except the endings (below). The only game images are the mini pictures (user's decision).
- `index.html`: the scenarios in story order, and the page with the core box minis.
- `<target>.html`: the story in Turkish (below), and the physical pieces a scenario needs: location tiles and items as numbers without names (spoilers), minis as pictures with their number and who it is in that scenario, a person or creature and **never a place** (user): Turkish as in `out/`, English under it. The map point's name (`PoI.Name_N`, `Action.SetPoIName`) is often a place; then take the person standing there from the texts (Church → `Rahip / Priest`). No name there, or it would spoil: the figure's own name. Players: `Player.Name_N`. `minis.html` shows the figures' own names from the mini table, with our own Turkish where the translations have none; personal names stay as they are. Pictures: `minis/NN.jpg`; the physical minis have no numbers. `minis.html` shows all 31 of the core box (30 + Abaddon), for sorting it; expansion minis are not on it. Player minis: only the three `Player.Name_N`; `Player.AlternativeName_N` are the second characters of the 2 vs 2 expansion Bound by Fate, which the user does not have and will not buy. To add one, copy an existing page and link it in `index.html`. The lists must be complete (what matters most to the user).
- "Keşfettiklerimiz" (on every scenario page; a new page gets it too): during play the user types a place or character they met and taps it, and its card stays on that phone. The cards are the JSON in `#cards` of the page: `tr`, `en`; `who`, `whoEn` (the person of that place, same card; both names find it, the title is `Han (Hancı)`; English is only for searching, never shown); `mini`, `at` (where), `text` (two to four sentences), `wants` (what the person asks for and promises), `here` (what the menu lets you do). The user opens a card **after** having had the conversation, so it holds what the first conversation tells (user: a mere description of the place is useless): who, their trouble, what they want, whom they are tied to, trade and prices. Never what happens later, which item or choice works; and nobody's secret on the card of someone they pretend to be. Read the conversations of the place in the game file, not only its description. Every name auto-completes, also those that come late in the story (user). Names as in `out/`; every place and character of the scenario is found by a card.
- Story on each scenario page, in our own words: "Başlamadan önce" at the top (setting and character names; no spoilers, and no destinies, which players keep secret), and at the bottom "Oynadıktan sonra": summary and every ending (each character winning and losing, solo defeat, link to the next scenario), each in its own closed `<details>` whose title gives nothing away. Under each summary a closed "Oyundaki metin" (`details.metin`) holds the exact closing text of the game (user), copied from `out/` (`ending.*`, `end.*`, `finale.end.*`, `solo.ending.*`), never retyped; when one of those lines changes, change it on the page too. Check every claim against `out/`; names as in GLOSSARY.md.

Read the lists from the scenario's game file:
- Tiles = field 3 of each top-level field 300.
- Items = found items + trade stack items + starting items. Found items = every `[[s:gain.<item>]]` in the English, also when reached through a conditional entry (`[[cs:…]]`); trade stacks = the "Set up the … Trade Stack" texts (stacks are not shown on the page); starting items = `Player.SetupText_N` only (`Player.AlternativeSetupText_N` belongs to Bound by Fate; an item only it uses is not listed). Printed item numbers are field 6 of each entry in the game's item table (the small file in `cas/cache/data` with `joa_i01`…), never the number in `DB.Item.InGameName_N`.
- Minis = every mini id anywhere in the fields 200 (players: `Player.Name`), 250 and 301 (map points), except in the points whose field 8 is "Ask about" or "Solo Manager". The mini table (a small file in `cas/cache/data`, listed in `CoreBox_Minis.lldb.datamanifest`) gives each id its name (field 2) and number (field 5). The number is the picture's file name. All 31 core box minis have a picture; for another box, render the models (glTF) with their normal and AO textures (KTX2, V flipped) from `cas/cache/data`. The files in the manifest's `LDG_NMAP` list are in the order of their ids, which links them to the names.

## Keep the repo lean
Translations, what rebuilds them, and what guides future work. No history in files; git has it. A lesson belongs here only as a rule or a step.
