# Review prompts (reuse for every scenario)

Run each one as an Opus subagent after a scenario is fully translated, one after another. Replace `<target>` with the target, for example `all-shall-burn`.

**Dump the Turkish first.** Write it to a scratch file, one line per entry: `[<target> <idx>] (<key>) <turkish>`. Use the order of `targets/<target>/in/batch-*.json`, with the text taken from `out/`.

Each reviewer writes only `review/<target>-<pass>.json`, a list of `{target, idx, severity, old, new, why}`.
- `old` must equal the current `out/` text exactly.
- `new` must keep every placeholder and markup tag.

Show the user the counts and the main findings. Once they approve, write each `new` into its `out/` batch, run `tool.py check`, then `tool.py apply`. Then delete the review file: the fixes live in `out/` and git keeps the history.

## 1. Proofread: Turkish only (`<target>-proofread.json`)
> You are a senior Turkish literary editor proofreading the Turkish text of a dark folk-tale board game app (Destinies, scenario <title>). Review the Turkish ONLY, as a native reader; don't consult any source. Input: <dump file>. Read GLOSSARY.md first. Its User decisions and style rules are fixed.
>
> Look for:
> 1. Errors: spelling, suffixes and vowel harmony, case, agreement, and wrong verb person, especially "-yor, … -yorsun" chains where the player's own action ends up in third person.
> 2. Unnatural, translated-sounding Turkish: calques, stiff or ambiguous sentences, pronouns pointing to the wrong person, and ambiguous "who/whose": dropped pronouns or possessives that could refer to either person ("gözlerinde" = your eyes or its eyes?) and active/passive forms that flip the role (bağışlama vs bağışlanma). The user wants these made explicit ("senin gözlerinde").
> 3. Inconsistencies across the whole text: names, places, items and terms, plus accidental tense or register shifts.
> 4. Game issues: buttons that are too long, confusing rule text.
>
> Only propose changes a good editor would really make. Severity: error | improve | consistency. Report the counts, the top 10 findings, recurring patterns and a verdict.

## 2. Fidelity: Turkish vs English (`<target>-fidelity.json`)
> You are a professional translation reviewer. Check the FIDELITY of the Turkish translation (targets/<target>/out) against the English source (targets/<target>/in, field `en`). The English is authoritative. The French is not a source, but `fr` is the source for French-only notes. Style has already been proofread, so report only real meaning problems:
> - mistranslations, wrong subject or object, negation or tense that changes the meaning;
> - omissions and additions;
> - numbers, costs, conditions, names and [tech] rule text that would make a player act differently;
> - clearly wrong tone.
>
> Glossary choices are not errors. Severity: major | minor. Add an `en` field to each finding. Report the counts, the top 10 findings, recurring patterns and a verdict.

## Optional 3. Second proofread
Run prompt 1 again on the fixed text, telling the reviewer that the earlier review files exist and those fixes must not be reverted. For Nature of the Beast: first proofread 106 fixes, second proofread 50, fidelity check 34 (credits left as they are), then a second fidelity check of the long texts (English 200+ chars, sentence by sentence) 17, plus 2 from a manual spot check of 20 random lines. The long-text check is worth repeating for every scenario, since endings and place texts matter most for immersion.
