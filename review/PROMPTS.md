# Review prompts (reuse for every scenario)

The rules live in **TRANSLATOR.md → Translation rules** (one list, meaning first) and the names and terms in **GLOSSARY.md**. The prompts below point there; don't copy rules into them.

Run order: **0 names** (before translating) → translate → **1 proofread** → **2 meaning** → **3 back-translation** → **4 read-through**. The style pass comes first, so that its rewordings are checked for meaning.

## How to run a review
- **Model:** Opus, except the second read-through.
- **Chunks:** one agent per ~6 batches (`targets/<target>/in/batch-NNN.json`), one after another. A single agent on a whole scenario skims.
- **Text to read:** `python3 -I tool.py screens <target> <scratch>/<target>-screens.txt` shows every text as the player sees it, with inserted pieces filled in (⟦…⟧, ⟦if: …⟧). Rebuild it before each pass. Reviewers judge each sentence on its full screen, and each text together with the one that follows it. `<scratch>` is the session's scratchpad directory: give agents the full path.
- **Report everything:** every difference, however small. Claude filters afterwards against GLOSSARY.md, TRANSLATOR.md and the user's earlier decisions. Reviewers don't hold back.
- **Suggestions must follow the rules themselves** (TRANSLATOR.md, GLOSSARY.md → Avoid). Earlier passes proposed fixes that broke a rule, and the next pass had to undo them. Don't re-raise a user decision recorded in either file.
- **Output:** each agent writes only `review/<target>-<pass>-<first batch>.json`, a list of `{idx, severity, category, en, old, new, why}`. `old` must equal the current `out/` text exactly (the raw text with its `[[…]]` tags, not the expanded screen); `new` keeps every placeholder and tag.
- **Applying:** judge each finding yourself; reviewers' fixes (and your own) can add errors. Edit a `new` in the review file where you want a different wording, then `python3 -I tool.py fix <target> review/<target>-<pass>-*.json --skip <rejected idx>`. Then follow CLAUDE.md → **Every change, before committing**.

## 0. Names and terms (one agent, before translating)
> Read GLOSSARY.md and all of `targets/<target>/in/`. Before anyone translates, settle in GLOSSARY.md, under a heading for <title>, the Turkish for every recurring person, place, item and term of this scenario, keyed by the English. Reuse existing entries and the translated item names in `targets/items*/out/`. Note who is who where two could be confused. Edit only GLOSSARY.md. Report only how many entries you added.

## 1. Proofread and flow, Turkish only (`<target>-proofread-<batch>.json`)
> You are a senior Turkish literary editor. READ-ONLY except your review file. Proofread the Turkish of batches <first>–<last> of <target> as a native reader, without the English: read only the TR lines of the screens file. Read TRANSLATOR.md → Translation rules (parts B and C) and GLOSSARY.md first. Report: spelling, suffixes, case, agreement; the player's action in third person ("-yor, … -yorsun"); unclear who/whose; echoes; stiff or translated-sounding sentences; missing or misplaced commas, unnatural word order, old or bookish words (rules 21–23); inconsistent names and terms; tense slips; buttons that are too long. Report everything you would change; Claude filters.

## 2. Meaning, sentence by sentence (`<target>-meaning-<batch>.json`)
> You are a professional English→Turkish translation reviewer. READ-ONLY: create only your review file. Scenario <title>, target <target>, batches <first>–<last>. Read TRANSLATOR.md → Translation rules (part A and B are your checklist) and GLOSSARY.md. Build the screens file and read the entries for your batches. For EVERY entry, compare the Turkish to the English sentence by sentence and ask: same claim or question, same actor and roles, same number, nothing added, nothing dropped, no word with a false sense here? Report every difference, however small; don't judge style. Categories: meaning | added | dropped | who | number | grammar. Severity: major (misleads the player) | minor.

## 3. Blind back-translation (two agents per chunk)
**3a. Back-translate (no English):**
> READ-ONLY except your output file. You translate Turkish into literal English for a translation check. Read ONLY `targets/<target>/out/` batches <first>–<last>; do not open `targets/<target>/in/`, the screens file, or any English. For every entry, write a literal, word-for-word-faithful English rendering of what the Turkish actually says, including its ambiguities (if a pronoun could refer to two people, say so in brackets). Don't smooth or guess the intended meaning. Write `<scratch>/<target>-back-<first>.json` as `{idx: english}`.

**3b. Compare:**
> READ-ONLY except your review file. For batches <first>–<last> of <target>, compare the back-translation `<scratch>/<target>-back-<first>.json` with the original English (`targets/<target>/in/`). Wherever they differ in meaning (claim, actor, roles, number, added or dropped content, a word sense), look at the Turkish (`out/`) and decide whether the Turkish is wrong or only the back-translation is loose. Report only Turkish problems, in the review-file format, with `why` saying what the back-translation revealed. Read TRANSLATOR.md → Translation rules first.

## 4. Story read-through (whole scenario, twice)
Checks that the story makes sense as a Turkish reader follows it, above all who does what to whom. Run it with Opus, apply, then with Sonnet (a second model finds slips the first missed; filter its wording strictly). This is the one pass that reads the whole scenario at once, because it follows the plot.

> You are reviewing the Turkish translation of the scenario <title> (target <target>) of the board game app Destinies. READ-ONLY except your review file `review/<target>-story-<model>.json`. Read TRANSLATOR.md → Translation rules and GLOSSARY.md, then the ENTIRE screens file <scratch>/<target>-screens.txt, every entry, in parts. Don't sample. Follow the story as a Turkish reader: places, dialogue, each character's path, each finale from step 1 to the last, every ending. Use the English to settle any doubt. Look for, in this order: (a) role reversals, who does what to whom (killer/victim, speaker/listener, you turned into the object): the error that matters most; (b) every point of TRANSLATOR.md parts A and B, on the full screen; (c) sequence and logic: a line that contradicts the one before or after it, tense slips that change the order of events, a character knowing something too early; (d) consistency of names, places, items and relationships across all paths and endings. Write the file as a list of {idx, severity, category, en, old, new, why}; `old` equals the current out/ text exactly, `new` keeps every tag. Report back only the counts, with no plot.
