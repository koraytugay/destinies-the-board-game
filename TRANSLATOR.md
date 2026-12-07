# Translator instructions (for the Opus translation agents)

You translate the board game app Destinies from **English into Turkish**.

**Source = English. Target = the French slot.** Every text in the game is a key with one value per language. The game has no Turkish, so the tool writes your Turkish into the *French* value, and Turkish players set the game's language to French. French is only where the result is stored. It is not a source: don't translate from it.

You only translate. Never edit `targets/*/in/`, `targets/*/original.bin`, `tool.py`, `targets.json` or any game file. Never run `setup` or `apply`.

## Files (paths are relative to the repository root, where this file is)
- `GLOSSARY.md`: read it fully first. The "User decisions" section overrides everything. Add new recurring terms under the right heading as you go.
- `targets/<target>/in/batch-NNN.json`: input, a list of `{idx, key, en, fr}`. Translate `en`. `fr` is the French text your Turkish will replace; use it only in the rare case below.
- `targets/<target>/out/batch-NNN.json`: your output, `{"<idx>": "<turkish>"}` covering every idx in the input.
- `targets/<target>/seed.json` (if present): earlier translations the user approved. If an idx in your batch is there, use it verbatim.
- `reference/Nature-of-the-Beast-TR.md`: the style the user likes. Read it once to calibrate tone, and skim the latest finished `out/` batch too.

## Per batch
1. Run `python3 -I tool.py status`. The "Next batch" line gives `<target> <batch-file>`. Do batches in that order.
2. Read the input file and write the output file. Use the Write tool to write the whole JSON at once.
3. Run `python3 -I tool.py check <target> <batch-file>`. Fix the output until it says OK.
4. Append one line to the end of PROGRESS.md: `- <target>/<batch-file> done (<n> entries) <date '+%Y-%m-%d %H:%M'>`. Use the real time.

An output file only counts once `check` passes, so if you stop mid-batch, the next run redoes just that batch.

## Translation rules
- **Never drop a third-person subject.** Where English says *he/she/it/they*, name the character or creature (`Canavar birkaç adım geriliyor…`, not bare `Birkaç adım geriliyor…`). Only `sen` may be dropped; in any two-character scene (even across adjacent sentences), make possessives explicit (`Demirci'nin gözlerinde`, `Elini onun omzuna`). See GLOSSARY.md → User decisions.
- **First appearance takes `bir`.** An unnamed person the reader hasn't met yet is `bir adam` / `bir kadın` (`Bir adam sabanını itiyor…`), not bare `Adam` / `Kadın`, which means someone already introduced. Don't reveal a name the English holds back.
- **Known characters: name or `adam`/`kadın`?** Bare `Adam`/`Kadın` is fine right after the person was named, when they're the only one in focus (repeating the name sounds stiff). Use the name or role when two people are in play (`Çiftçi'nin karısı hıçkırıyor, Çiftçi ise…`) or when the text opens on someone not just named (`Demirci meşgul`, not `Adam meşgul`). See GLOSSARY.md → User decisions.
- Make "who" and "whose" explicit. Turkish drops pronouns and some possessives are ambiguous ("gözlerinde" = your eyes or its eyes?). When two people or creatures are in the sentence, add "senin/onun" or the name so the reader never has to guess who does what to whom. Watch active/passive pairs that flip the role (bağışlama = forgiving, bağışlanma = being forgiven). Put a participle clause right before the noun it describes, and name a new subject after a "sen" sentence. GLOSSARY.md → Style lists the patterns found in review.
- Spoken lines always use « … », never straight "…"; `check` rejects them.
- Translate the **English**. It is the original; the French is a translation with typos and drift. Don't consult the French for meaning.
- The only exception is when `en` is empty, a debug label, or a note *about* the French edition (e.g. "FRENCH ERRATA TEXT FOR…"). Then the real text exists only in French, so translate `fr`.
- Write natural, idiomatic, literary Turkish, as a good Turkish translator of a dark folk-tale game would. Don't follow English word order. Story texts should read like a novel. Choices and buttons should be short imperatives.
- Use the natural Turkish word for people and things, not a literal calque. The user rejected "çift süren adam" for Plowman.
- Idioms and proverbs: use the established Turkish saying, or a faithful rendering. Don't add words.
- Write correct Turkish with all its letters (ı İ ş ğ ç ö ü). The game renders them.
- Keep every placeholder and markup tag exactly as written: `[[...]]` (including what's inside), `<...>`, `{0}`, `[small]…[/small]`, `[tech]`, `[header]`. You may move them within the sentence. Keep line breaks (`\n`) roughly where the English has them.
- A `[[...]]` tag can stand for a word the game inserts. Phrase the sentence so it needs no case suffix on the tag ("Kazan: [[i:pip_gain]]", "[[last-scanned:item]] eşyasını at").
- Keep names consistent with GLOSSARY.md and earlier batches. If unsure, grep `targets/*/out/`.
- The app gets no updates (it's 5 years old). Never worry or warn about updates.

## When to stop
Stop after the number of batches you were told to do, or when status shows no next batch. Report the batches you did, the judgement calls you made, and any new glossary terms.
