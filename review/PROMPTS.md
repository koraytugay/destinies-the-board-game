# Review prompts (reuse for every scenario)

Run each one as an Opus subagent after a scenario is fully translated, one after another. Replace `<target>` with the target, for example `all-shall-burn`.

**Dump the text first:** `python3 -I tool.py screens <target> <scratch file>`. It shows every text as the player sees it, with inserted pieces filled in. (For the Turkish-only proofread, ignore the EN lines.)

**Every suggestion must itself follow GLOSSARY.md (User decisions, Avoid) and the TRANSLATOR.md checklist.** Earlier passes proposed fixes that broke a rule (a name repeated in back-to-back sentences, a term changed where the English differs), and the next pass had to undo them. Don't re-raise anything GLOSSARY.md records as a user decision.

Each reviewer writes only `review/<target>-<pass>.json`, a list of `{target, idx, severity, old, new, why}`.
- `old` must equal the current `out/` text exactly.
- `new` must keep every placeholder and markup tag.

Show the user the counts and the main findings. Once they approve, write each `new` into its `out/` batch, run `tool.py check`, then `tool.py apply`. Then delete the review file: the fixes live in `out/` and git keeps the history.

## 1. Proofread: Turkish only (`<target>-proofread.json`)
> You are a senior Turkish literary editor proofreading the Turkish text of a dark folk-tale board game app (Destinies, scenario <title>). Review the Turkish ONLY, as a native reader; don't consult any source. Input: <dump file>. Read GLOSSARY.md first. Its User decisions and style rules are fixed.
>
> Look for:
> 1. Errors: spelling, suffixes and vowel harmony, case, agreement, and wrong verb person, especially "-yor, … -yorsun" chains where the player's own action ends up in third person.
> 2. Unnatural, translated-sounding Turkish: calques, stiff or ambiguous sentences, pronouns pointing to the wrong person, and ambiguous "who/whose": dropped pronouns or possessives that could refer to either person ("gözlerinde" = your eyes or its eyes?) and active/passive forms that flip the role (bağışlama vs bağışlanma). The user wants these made explicit ("senin gözlerinde"). Any sentence starting with a bare third-person verb (e.g. `Birkaç adım geriliyor…`, `Dişlerini gösteriyor…`) or bare possessive (`Gözlerinde…`, `Elini omzuna…`) in a scene with the player (`sen`) or multiple characters: name the subject or owner explicitly (GLOSSARY.md → User decisions). A person appearing for the first time, unnamed, introduced as bare `Adam`/`Kadın` instead of `Bir adam`/`Bir kadın`. A known character called bare `Adam`/`Kadın` where that's unclear: two people in play, or a text opening on someone not just named (`Adam meşgul` → `Demirci meşgul`); right after the name, bare `adam` is fine.
> 3. Inconsistencies across the whole text: names, places, items and terms, plus accidental tense or register shifts.
> 4. Game issues: buttons that are too long, confusing rule text.
>
> Only propose changes a good editor would really make. Severity: error | improve | consistency. Apply the checklist in TRANSLATOR.md → "Who and whose" and "Add nothing, explain nothing" to every line. Report the counts, the top 10 findings, recurring patterns and a verdict.

## 2. Fidelity: Turkish vs English (`<target>-fidelity.json`)
> You are a professional translation reviewer. Check the FIDELITY of the Turkish translation (targets/<target>/out) against the English source (targets/<target>/in, field `en`). The English is authoritative. The French is not a source, but `fr` is the source for French-only notes. Style has already been proofread, so report only real meaning problems:
> - mistranslations, wrong subject or object (especially *you* turned into `seni/sana` + a third-person verb, e.g. *Here you are, waiting!* → `seni bekliyor`), negation or tense that changes the meaning;
> - near-paraphrases that change the claim or question: same topic, different point (*Is your quest worth the sins?* ≠ `Arayış günahları dengelemeye yeter mi?`, which asks whether it makes up for them);
> - omissions and additions;
> - numbers, costs, conditions, names and [tech] rule text that would make a player act differently;
> - clearly wrong tone.
>
> Glossary choices are not errors. Severity: major | minor. Add an `en` field to each finding. Report the counts, the top 10 findings, recurring patterns and a verdict.

## Optional 3. Second proofread
Run prompt 1 again on the fixed text, telling the reviewer that the earlier review files exist and those fixes must not be reverted. For Nature of the Beast: first proofread 106 fixes, second proofread 50, fidelity check 34 (credits left as they are), then a second fidelity check of the long texts (English 200+ chars, sentence by sentence) 17, plus 2 from a manual spot check of 20 random lines. The long-text check is worth repeating for every scenario, since endings and place texts matter most for immersion.

## 4. Story read-through (read-only, last pass before the user approves)
Checks that the whole story makes sense as a Turkish reader follows it, above all who does what to whom. The agent changes nothing and only reports; the user decides which findings to fix. Replace `<target>` and `<title>`, and start the agent in the repository root.

```text
You are reviewing the Turkish translation of one scenario of the board game app Destinies
(scenario: <title>, target: <target>). This is a READ-ONLY review. Do not edit, create or
delete any file in this repository, do not run `tool.py setup` or `tool.py apply`, and do not
commit. You may write scratch files only under /tmp (or your scratch directory).

Background: the source text is English. The Turkish was translated from it and is stored in
the game's French slot. Ignore the French text, except for entries whose English is empty or a
label like "FRENCH ERRATA TEXT…": there the French is the real source.

1. Read GLOSSARY.md (names, terms, style and the user's decisions) and CLAUDE.md for context.

2. Build a side-by-side dump of the whole scenario, sorted by key so that each place,
   conversation and finale step reads in sequence, with the pieces the game joins at runtime
   filled in (⟦…⟧ = a text inserted with [[s:key]], ⟦if: …⟧ = inserted only under a condition):

   python3 -I tool.py screens <target> /tmp/<target>-dump.txt

   Judge every sentence as it reads on the full screen, not as an isolated piece: a piece that
   starts with a bare verb is fine only if the text around it on the screen names the subject.

3. Read the ENTIRE dump, every line, in parts if needed. Don't sample. Read it as a Turkish
   reader would, following the story: places, dialogue, each character's path, each finale
   from step 1 to the last step, and every ending. Use the English to settle any doubt.

4. Look for, in this order of importance:
   a. Role reversals: who does what to whom. Killer and victim, speaker and listener, giver and
      receiver, forgiver and forgiven swapped. Example of the kind of error that matters most:
      English "as I was killing you" translated as "as I was dying".
   b. Ambiguous "who/whose" (see GLOSSARY.md → Style for the patterns). Turkish drops pronouns,
      "onu" right after another noun gets read as that noun, participle clauses can attach to the
      wrong noun ("mucize eseri geri dönen Belediye Başkanı'nın karısı": who returned?), and some
      possessives can be read two ways
      ("gözlerinde" = in your eyes, or in its eyes?). When a sentence has two people or
      creatures, it must be explicit ("senin gözlerinde"). Also active/passive pairs that flip
      the role (bağışlama = forgiving, bağışlanma = being forgiven).
   a2. You as object instead of subject: where the English has *you* doing something, check that the
       Turkish verb is yours (`-sın/-sun`), not `seni/sana` + a third-person verb (`Gelsin bakalım, seni
       bekliyor!` for *Here you are, waiting!*). It reads as natural Turkish, so only the English shows it.
   b1. A pronoun before the person it refers to (`Elin onun cebindeyken yaşlı bir adam…`), and `o` + noun
       that reads as "that" (`ama o çaresizliğin…` → `ama o, çaresizliğin…`).
   b1b. A noun right before a possessed noun that reads as one phrase (`Güç zincirlerini` = "the chains of
       power"), and echoes: the same word or root twice in a sentence or in back-to-back sentences.
   b2. Any sentence starting with a bare third-person verb (e.g. `Birkaç adım geriliyor…`, `Dişlerini gösteriyor…`) or bare possessive (`Gözlerinde…`, `Elini omzuna…`) in a scene with the player (`sen`) or multiple characters: name the subject or owner explicitly (GLOSSARY.md → User decisions).
   b3. First appearance: a person the reader hasn't met yet, introduced as bare `Adam` / `Kadın`
       (= someone already known). It must be `Bir adam…` / `Bir kadın…` (GLOSSARY.md → User decisions).
   b5. Go through the eleven-point checklist in TRANSLATOR.md → "Who and whose" and "Add nothing,
       explain nothing" for every text; those are the user's own verdicts from Nature of the Beast.
   b4. Known character called bare `Adam` / `Kadın` where it's unclear: two people in play, or a text
       opening on someone not just named (`Adam meşgul` → `Demirci meşgul`). Right after the person was
       named, bare `adam` is fine. Report these as suggestions; the user judges them case by case.
   c. Wrong person: the player is always "sen". Flag the player's own action written in third
      person (e.g. "-yor … -yorsun" chains) and pronouns pointing to the wrong person.
   d. Sequence and logic (read each text together with the text that follows it on the same screen;
      figurative English verbs like *the Beast breaks* translated literally are a common cause): a line that contradicts what came just before or after it (something
      collapses, then runs away), tense slips that change the order of events, a character
      knowing something too early.
   e. Consistency: characters, places, items and terms named the same way everywhere, matching
      GLOSSARY.md, and relationships between characters staying the same across all paths and
      endings.
   f. Meaning changes against the English: added or dropped facts, negation flipped, wrong
      numbers or conditions in [tech] rule text.
   Don't report style preferences, glossary choices or credits/legal text. Report only what a
   good editor would really change.

5. Report back in two parts:

   PART 1: SPOILER-FREE SUMMARY (the user has not finished the scenario):
   - Does the story make sense to you as a whole? Are characters, places and relationships
     consistent? One short paragraph, with no plot details.
   - Counts: important / small / consistency findings.
   - Each important finding in one line: idx, the type of slip (e.g. "forgiver vs forgiven",
     "whose eyes"), and where it sits, only as vaguely as "a finale" or "a late scene".

   PART 2: DETAILS (marked "SPOILERS BELOW"): for every finding, give
   - idx and key
   - the full English text
   - the full current Turkish text
   - what's wrong, in one or two sentences
   - a suggested Turkish fix (keep every placeholder and tag such as [[...]], [tech], {0} exactly)
   Order: important, then small, then consistency.

Remember: read-only. Change nothing; just report.
```

Run this pass with two different models (e.g. Claude and Gemini), one after the other: for Nature of the Beast each found who/whose slips the other missed. Show the user Part 1 first. Show Part 2 line by line (English and current Turkish) only when they ask. Apply only the fixes they approve: edit `out/`, run `tool.py check`, then `apply`.
