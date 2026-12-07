# Review prompts (reuse for every scenario)

The rules live in **TRANSLATOR.md → Translation rules** (one list, meaning first) and the names and terms in **GLOSSARY.md**. The prompts below point there; don't copy rules into them.

## How to run a review
- **Chunks:** one agent per ~6 batches (`targets/<target>/in/batch-NNN.json`), one after another. A single agent on a whole scenario skims.
- **Text to read:** `python3 -I tool.py screens <target> /tmp/<target>-screens.txt` shows every text as the player sees it, with inserted pieces filled in (⟦…⟧, ⟦if: …⟧). Reviewers judge each sentence on its full screen, and each text together with the one that follows it. A chunk agent reads the screens entries for its batches' idx values.
- **Report everything:** every difference in meaning, however small, goes in the report. Claude filters afterwards against GLOSSARY.md, TRANSLATOR.md and the user's earlier decisions, and shows the user only what survives. Reviewers don't hold back.
- **Suggestions must follow the rules themselves** (TRANSLATOR.md, GLOSSARY.md → Avoid). Earlier passes proposed fixes that broke a rule, and the next pass had to undo them. Don't re-raise a user decision recorded in either file.
- **Output:** each agent writes only `review/<target>-<pass>-<first batch>.json`, a list of `{idx, severity, category, en, old, new, why}`. `old` must equal the current `out/` text exactly; `new` keeps every placeholder and tag. The agent checks both with a short script before finishing.
- **Applying:** show the user the counts and the main findings, one by one where judgment is needed. Once approved, write each `new` into `out/` with an exact replacement. Don't apply a suggestion blindly: reviewers' fixes (and your own) can add errors. Then follow CLAUDE.md → **Every change, before committing** (check, lint, `tool.py changes <target>` and reread each changed text on its screen against the English, dry-run, commit and push). Delete the review files once applied.
- **When to stop:** when a meaning pass (1) and a back-translation (2) both find almost nothing. A pass that finds mostly polish is not a stop signal: on Nature of the Beast, a meaning-only pass after a "mostly polish" pass still found 16 real problems.

## 1. Meaning, sentence by sentence (`<target>-meaning-<batch>.json`)
> You are a professional English→Turkish translation reviewer. READ-ONLY: create only your review file. Scenario <title>, target <target>, batches <first>–<last>. Read TRANSLATOR.md → Translation rules (part A and B are your checklist) and GLOSSARY.md. Build the screens file and read the entries for your batches. For EVERY entry, compare the Turkish to the English sentence by sentence and ask: same claim or question, same actor and roles, same number, nothing added, nothing dropped, no word with a false sense here? Report every difference, however small; don't judge style. Categories: meaning | added | dropped | who | number | grammar. Severity: major (misleads the player) | minor.

## 2. Blind back-translation (two agents per chunk)
**2a. Back-translate (no English):**
> READ-ONLY except your output file. You translate Turkish into literal English for a translation check. Read ONLY `targets/<target>/out/` batches <first>–<last>; do not open `targets/<target>/in/`, the screens file, or any English. For every entry, write a literal, word-for-word-faithful English rendering of what the Turkish actually says, including its ambiguities (if a pronoun could refer to two people, say so in brackets). Don't smooth or guess the intended meaning. Write `/tmp/<target>-back-<first>.json` as `{idx: english}`.

**2b. Compare:**
> READ-ONLY except your review file. For batches <first>–<last> of <target>, compare the back-translation `/tmp/<target>-back-<first>.json` with the original English (`targets/<target>/in/`). Wherever they differ in meaning (claim, actor, roles, number, added or dropped content, a word sense), look at the Turkish (`out/`) and decide whether the Turkish is wrong or only the back-translation is loose. Report only Turkish problems, in the review-file format, with `why` saying what the back-translation revealed. Read TRANSLATOR.md → Translation rules first.

## 3. Proofread, Turkish only (`<target>-proofread-<batch>.json`)
> You are a senior Turkish literary editor. READ-ONLY except your review file. Proofread the Turkish of batches <first>–<last> of <target> as a native reader, without the English: read only the TR lines of the screens file. Read TRANSLATOR.md → Translation rules (parts B and C) and GLOSSARY.md first. Report: spelling, suffixes, case, agreement; the player's action in third person ("-yor, … -yorsun"); unclear who/whose; echoes; stiff or translated-sounding sentences; inconsistent names and terms; tense slips; buttons that are too long. Report everything you would change; Claude filters.

## 4. Story read-through (whole scenario, read-only, before the user approves)
Checks that the story makes sense as a Turkish reader follows it, above all who does what to whom. Run it with two different models, one after the other: on Nature of the Beast each found slips the other missed. This is the one pass that reads the whole scenario at once, because it follows the plot.

```text
You are reviewing the Turkish translation of one scenario of the board game app Destinies
(scenario: <title>, target: <target>). READ-ONLY: do not edit, create or delete any file in
this repository, do not run `tool.py setup` or `tool.py apply`, do not commit. Scratch files
go under /tmp.

1. Read TRANSLATOR.md → Translation rules and GLOSSARY.md.
2. Run: python3 -I tool.py screens <target> /tmp/<target>-screens.txt
3. Read the ENTIRE file, every entry, in parts. Don't sample. Follow the story as a Turkish
   reader: places, dialogue, each character's path, each finale from step 1 to the last, every
   ending. Use the English to settle any doubt.
4. Look for, in this order:
   a. Role reversals: who does what to whom (killer/victim, speaker/listener, forgiver/forgiven,
      you turned into the object). The error that matters most: "as I was killing you" rendered
      as "as I was dying".
   b. Every point of TRANSLATOR.md parts A and B, on the full screen.
   c. Sequence and logic: a line that contradicts the one before or after it, tense slips that
      change the order of events, a character knowing something too early.
   d. Consistency: names, places, items, relationships across all paths and endings.
   Report every problem you find; Claude filters against the user's decisions.
5. Report in two parts.
   PART 1, SPOILER-FREE: does the story make sense as a whole (one short paragraph, no plot);
   counts; each important finding in one line (idx, type of slip, "a finale"/"a late scene").
   PART 2, marked "SPOILERS BELOW": for every finding, idx and key, full English, full current
   Turkish, what's wrong, a suggested fix (keep every tag exactly). Important first.
```

Show the user Part 1 first, Part 2 one finding at a time when they ask.

## 5. Flow: commas and word order (`<target>-flow-<batch>.json`)
Run order: after pass 3, before pass 4. Readability only; the meaning must not move.
> You are a senior Turkish literary editor. READ-ONLY except your review file. Batches <first>–<last> of <target>. Read TRANSLATOR.md → Translation rules and GLOSSARY.md. Build the screens file and read the entries for your batches. The translation is already correct; improve only how it reads: commas that help the reader (after a long subject or adverbial clause), word order a native writer would choose, stiff or English-shaped sentences, unnatural punctuation, and old or bookish Arabic/Persian words (rule 21). Keep the claim, actors, number and every detail exactly; check each suggestion against the English. Don't change what already reads well. Category: flow. Severity: minor.

Examples from Nature of the Beast (not yet applied):
- #678 `Büyücü Kadın cesur sözlerine rağmen korkuyor.` → `Büyücü Kadın, cesur sözlerine rağmen korkuyor.`
- #587 `bana lazım olan kargam.` → `bana kargam lazım.`
- #686 `Kim kimi avlıyor, diye düşünüyorsun…` → `« Kim kimi avlıyor? » diye düşünüyorsun…`
- #723 `Etrafı saran kargaşaya, kimsenin, hatta senin bile senden beklemeyeceğin … çeki düzen veriyorsun.` → `Kimsenin, hatta senin bile kendinden beklemeyeceğin …, etrafı saran kargaşaya çeki düzen veriyorsun.`
- #680 `Hiçbir zaman uzakta olmadığını` (who?) → `Canavar'ın aslında hiç uzaklaşmadığını`
