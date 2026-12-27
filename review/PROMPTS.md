# Review prompts

Rules: TRANSLATOR.md → Translation rules. Names and terms: GLOSSARY.md. The prompts point there; don't copy rules into them. When and how often each runs: CLAUDE.md.

## Running a review
- **Model:** Sonnet for every prompt here; Opus only drafts (TRANSLATOR.md).
- **Chunks:** one agent per ~5 batches for every prompt (a single agent on a whole scenario skims: round 2 of All Shall Burn found 2 things where chunked reads found dozens). The Turkish-only reader reads its own batches closely and the rest of the screens file only for the story around them. Reviewers may run in parallel: they only write their own files.
- **Screens file:** `python3 -I tool.py screens <target> <scratch>/<target>-screens.txt`, rebuilt before each round: every text as the player sees it (⟦…⟧ inserted, ⟦if: …⟧ conditional). Give agents the full path.
- **File:** `review/<target>-r<round>-<kind>-<first batch>[-a|-b].json` (`-a`/`-b` only if two independent reviewers are asked for), a list of `{idx, label, category, en, old, new, why}`. `label` is `mistake`, `polish` or `question` (CLAUDE.md → Review rounds). `old` equals the whole current `out/` text exactly (raw, with `[[…]]` tags), never one sentence of it; `new` is the whole corrected text and keeps every tag (for a `question`, `new` is your pick). `category`: meaning | added | dropped | who | number | grammar | phrase | word | comma | order | consistency.
- **Saving:** the reviewer writes the file after the first batch and again after each further one, and ends by saying which batches it finished. Commit the file before judging it.
- **Every reviewer** reads TRANSLATOR.md → Translation rules and GLOSSARY.md first, judges who/whose (part B: when to add `sen`/`senin`/`o`/`onun` and when to leave them out) on the full screen, reports polish only in rounds 1–2 and only if it clears **The bar for changing existing text** (loop rounds and full reviews: `mistake` and `question` only, no polish), and skips lines in `review/<target>-rejected.txt` and `review/<target>-pending.json`. A wording that is merely not your own is not a finding. A `mistake` must pass **What counts as a mistake** (below).

## What counts as a mistake
For every reviewer and the judge; it decides over the checklists in the prompts below. A line has a `mistake` only if a Turkish player reading it once would **get something wrong** (what happens, who does it, whose it is) or **notice broken Turkish**. `why` must say which. If unsure, leave it out.

Not mistakes (the user's verdicts):

| Not a mistake | Example |
|---|---|
| A shade of meaning, or a more exact word | « titriyor » for *rumble* |
| A grammatical point nobody would trip on | « leşler kurtların dikkatini çekiyor ve peşini bırakıyorlar » |
| A second reading that the scene rules out | « bir karga leşi gagalıyor » |
| A small word missing or added | *Oh*; « en saf » for *pure* |
| A smoother or more idiomatic phrase | « İşte an geldi » → « İşte o an » |
| Several short sentences for one long English one (TRANSLATOR.md 21a) | never merge them back |

Mistakes (also the user's verdicts):
- « canavar seni serbest bırakmadan » where the monster only stops chasing
- « Bu seni ilgilendirmez » (= none of your business) for *This does not concern you*
- « olabildiğince mesafe koymak » (ungrammatical)
- « Her şey hazır » for *You are ready*

## 0. Scan (one agent, before translating)
> Read GLOSSARY.md, TRANSLATOR.md and all of `targets/<target>/in/`. Do not translate. (1) Settle in GLOSSARY.md, under a heading for <title>, the Turkish for every recurring person, place, item and term, keyed by the English; reuse existing entries and the translated item names in `targets/items*/out/`; note who is who where two could be confused, and add each settled name to **Checked terms**. (2) Write `review/<target>-questions.md` with only the name questions: a name, title or place with more than one good Turkish form, who someone is, how they address the player. Each with the English sentence, 2–3 options and your pick. No questions from `ending.*` texts, and no question may give away an ending. Edit only GLOSSARY.md and that file. Report only the counts.

## 1. Side-by-side (kind `pairs`)
> READ-ONLY except your review file. You check the Turkish of <title> (target <target>), batches <first>–<last>, against the English. Read EVERY entry of `targets/<target>/in/` and `out/` for those batches together, in order; look each up in the screens file for its full screen. Don't sample or skim. For each entry:
> 1. **Same meaning:** same claim or question, same actor and roles, same number, nothing added, nothing dropped (*only*, *decide to*, *as if*, *start to*; *seems*, *perhaps*, *some*, *finally*).
> 2. **Each content word:** what does this Turkish word first mean to a native speaker, and is that what happens here? Check hard the words for honor, sound and movement, people's roles, ownership, and anything chosen to render a figurative or abstract English word.
> 3. **Without the English:** is there anything you read twice, a phrase built like English, or an image that doesn't work in Turkish?
> 4. **Twins:** a sentence, phrase, name or creature met before (grep `out/`): is it worded the same way now?
> 5. **Each `senin` / `onun` the English doesn't have:** could a reader of the whole screen really take the wrong person without it? If not, it only adds stress on *who* (TRANSLATOR.md rule 12): report it, label `mistake` if the stress changes the meaning, else `polish`.

## 2. Turkish only (kind `turkish`)
> READ-ONLY except your review file. You are a senior Turkish literary editor reading the Turkish of the scenario <title> (target <target>) of the board game app Destinies as a novel. Read the TR lines of every entry of your batches <first>–<last> in the screens file, in parts; don't sample. Look at the entries around them only to follow the story. Follow the story: each character's path, each finale, every ending. Look for, in this order: (a) role reversals, who does what to whom; (b) who/whose a reader of the whole screen would get wrong; (c) a line that contradicts the one before or after it, tense slips, a character knowing something too early; (d) names, places and items that change across paths; (e) spelling, suffixes, agreement, commas, word order, old or bookish words, broken or translated-sounding phrases, jarring repeats within a sentence, buttons that are too long. Use the English (`targets/<target>/in/`) only to settle a doubt, and before reporting a meaning problem. Report back only the counts, with no plot.

## 3. Blind back-translation (kind `back`, two agents per chunk)
**3a. Back-translate (no English):**
> READ-ONLY except your output file. You translate Turkish into literal English for a translation check. Read ONLY `targets/<target>/out/` batches <first>–<last>; do not open `targets/<target>/in/`, the screens file, or any English. For every entry, write a literal, word-for-word-faithful English rendering of what the Turkish actually says, including its ambiguities (if a pronoun could refer to two people, say so in brackets). Don't smooth or guess the intended meaning. Write `review/<target>-literal-<first>.json` as `{idx: english}`, saving after each batch.

**3b. Compare:**
> READ-ONLY except your review file. For batches <first>–<last> of <target>, compare the back-translation `review/<target>-literal-<first>.json` with the original English (`targets/<target>/in/`). Wherever they differ in meaning (claim, actor, roles, number, added or dropped content, a word sense), look at the Turkish (`out/`) and decide whether the Turkish is wrong or only the back-translation is loose. The back-translator saw lines without their screens, so an ambiguity it flags counts only if a reader of the whole screen could take the wrong reading. Report only Turkish problems, with `why` saying what the back-translation revealed. Delete the literal file when done.

## 4. Apply the user's answers
> READ-ONLY except your review file `review/<target>-answers.json`. Read `review/<target>-questions.md` (the user's answers), TRANSLATOR.md → Translation rules and GLOSSARY.md. For each answer, find every line it touches by searching the **English** of `targets/<target>/in/` (never the Turkish: a Turkish search for *old gods* also hit *old powers*), and propose the fixed line, with the suffixes changed to fit. Label each `mistake`.

## 5. Changed-line check (after every set of fixes)
> READ-ONLY except your review file. Run `python3 -I tool.py changes <target>`: each text changed since the last commit, with English, old and new Turkish on its full screen. Read TRANSLATOR.md → Translation rules and GLOSSARY.md. For each NEW text only: does it say what the English says, with nothing added or dropped, no grammar slip, nothing newly unclear? Report only problems the change introduced or left unfixed, to `review/<target>-changed.json`.
