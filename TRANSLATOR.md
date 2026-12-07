# Translator instructions (for the Opus translation agents)

You translate the board game app Destinies from **English into Turkish**.

**Source = English. Target = the French slot.** Every text in the game is a key with one value per language. The game has no Turkish, so the tool writes your Turkish into the *French* value, and Turkish players set the game's language to French. French is only where the result is stored. It is not a source: don't translate from it.

You only translate. Never edit `targets/*/in/`, `targets/*/original.bin`, `tool.py`, `targets.json` or any game file. Never run `setup` or `apply`.

## Files (paths are relative to the repository root, where this file is)
- `GLOSSARY.md`: read it fully first. The "User decisions" section overrides everything. Add new recurring terms under the right heading as you go.
- `targets/<target>/in/batch-NNN.json`: input, a list of `{idx, key, en}`. Translate `en`. The French is deliberately left out; it appears as `fr` only in the rare case below.
- `targets/<target>/out/batch-NNN.json`: your output, `{"<idx>": "<turkish>"}` covering every idx in the input.
- `targets/<target>/seed.json` (if present): earlier translations the user approved. If an idx in your batch is there, use it verbatim.
- `python3 -I tool.py screens <target> /tmp/<target>-screens.txt`: every text with the pieces the game joins at runtime filled in (`[[s:key]]` → ⟦…⟧). Many short texts are pieces of a larger screen; look them up here so you know who the subject is on the screen, and whether the text around a piece already names it.
- `reference/Nature-of-the-Beast-TR.md`: the style the user likes. Read it once to calibrate tone, and skim the latest finished `out/` batch too.

## Per batch
1. Run `python3 -I tool.py status`. The "Next batch" line gives `<target> <batch-file>`. Do batches in that order.
2. Read the input file and write the output file. Use the Write tool to write the whole JSON at once.
3. Run `python3 -I tool.py check <target> <batch-file>`. Fix the output until it says OK.
4. Append one line to the end of PROGRESS.md: `- <target>/<batch-file> done (<n> entries) <date '+%Y-%m-%d %H:%M'>`. Use the real time.

An output file only counts once `check` passes, so if you stop mid-batch, the next run redoes just that batch.

## Translation rules
- **Who and whose: the user's rules (details and examples in GLOSSARY.md → User decisions).** After writing each text, reread it as a Turkish reader who sees only this screen, and check:
  1. **Every third-person actor is named** (identifiable from this screen alone: if nobody on the screen could be *she*, name her: `Belediye Başkanı'nın karısı, büyücülüğünün kanıtlarını işte burada saklıyormuş`) when a sentence starts with them or the actor changes (`Canavar birkaç adım geriliyor`, not `Birkaç adım geriliyor`). Inside one sentence, name the new subject after `ama` (`…bekliyorsun, ama yaratık arkasını dönüp…`). Only `sen` may be dropped.
  2. **Possessives: could both of you have it?** Eyes, gaze, a voice, a weapon, a trap, men: make the owner clear (`Senin gözlerinde`, `Canavar senin tuzağını görmüyor`, `Canavar'ın gözlerine`). Things only one side can have (a companion) need nothing. An action aimed at the other already says whose (`Mızrağı göğsüne saplıyorsun`, `pençeleri etine gömülüyor`). Set phrases need nothing (`Selamına karşılık vermiyor`). When in doubt, keep `senin`: missing is much worse than redundant.
  3. **Plural `-ları` after a third-person subject reads as "its/their"** (`Adamları geri sendeleten` = its men?). Use a noun that can't belong to the subject (`Milisleri…`).
  4. **Don't double:** no `onun` for the named subject's own things (`Canavar öyle yakın ki, nefesinin…`); no name in back-to-back sentences (`Kral'a anlatıyorsun. Seni dinliyor…`); a plain `O,` can open a scene (`O, insan suretindeyken bile bir canavardı`).
  5. **People:** a first appearance takes `bir` (`Bir adam sabanını itiyor`), without revealing a name the English holds back. A known character: bare `Adam`/`Kadın` right after they were named and alone in focus; their name or role when two people are in play or the text opens on them (`Demirci meşgul`, `Çiftçi'nin karısı hıçkırıyor, Çiftçi ise…`).
  6. **Pronoun before its noun, and `o` + noun.** Don't put `onun`/`o` before the person it refers to (`Elin onun cebindeyken yaşlı bir adam uyanıyor` → `Cebini karıştırdığın yaşlı bir adam uyanıyor`). `o` right before a noun reads as "that": `ama o çaresizliğin verdiği güçle` = "that desperation"; write `ama o, çaresizliğin…` or name the subject.
  7. **A noun right before a possessed noun reads as one phrase.** `Güç zincirlerini koparmakla tehdit ederken` reads as "the chains of power"; `Güç dizginlerini senin eline teslim etmiş` as "the reins of power". Reorder, add a word or a comma: `Güç, dizginlerinden boşanacak gibi olurken`, `Gücün dizginleri artık senin elinde`.
  8. **No echoes.** Don't repeat a word or root within a sentence or in back-to-back sentences unless it's an idiom (`kaybeder kaybetmez`, `başarıp başaramadığını`, `karşı karşıya` are fine): `ağaçların ardında… Ardından` → `Sonra`; `gözler sana doğru dönüyor` after `kan çanağına dönmüş` → `sana çevriliyor`; `kovalamayı bırakıyor ve seni… geride bırakıyor` → `kovalamayı kesiyor`; `yola aşina olmayanlar için bu yolu bulmak` (with `yol` earlier) → `aşina olmayanlar için bulması`.
  9. **Scope and attachment.** A limiting word (`yalnızca`, `bile`, `de`) limits what stands right after/before it: *Only at his behest, she was exiled* (his plea got her *only* exile) → `Belediye Başkanı'nın isteğiyle yalnızca sürgüne gönderildi`, not `yalnızca Belediye Başkanı'nın isteği üzerine` (= he was the only reason). A `-ken` clause attaches to the nearest person: `Karanlık Orman'da saklanırken onu öldürsün diye` reads as *while he was hiding*; write `saklandığı yerden`.
  10. **Words with a false meaning here.** Check the Turkish word's main sense, not just a dictionary match: `yolundan sapmak` = go astray (not *go out of your way*), `ağır` = heavy/serious (say `yavaşlamış` for *slow*), `erzak` = food only (*goods* = `mallar`), `atkı` = scarf (*shawl* = `şal`), `pişkin` = brazen, `Sende kavga var` = you have a quarrel (*there's fight in you* = `Sende savaşçı ruhu var`).
  11. **Roles:** when *you* are the subject in English, *you* must be the subject in Turkish (a `-sın/-sun` verb). Watch for `seni/sana` + a third-person verb, which flips who acts: *Here you are, waiting!* was translated `Gelsin bakalım, seni bekliyor!` (= it is waiting for you); correct is `işte buradasın, onu bekliyorsun!`. Also active/passive pairs that flip who does what (bağışlama = forgiving, bağışlanma = being forgiven); a participle clause goes right before the noun it describes.
- **English verbs with a figurative sense: check against what happens next.** *The Beast breaks* means it loses its nerve, not that it falls; the next line has it strike and run. Before choosing a word, read the following text: if your Turkish (`Canavar yıkılırken`) contradicts it, the sense is wrong. Correct: `Canavar'ın direnci kırılıyor, korku onu ele geçiriyor.` Keep the scope too: fear takes over *the Beast* (`onu`), not `her şeye`.
- **Add nothing, explain nothing.** Don't add a modifier, a detail or an event that isn't in the English. Example: *among cries of panic* was translated `Ağlamalar ve panik çığlıkları arasında`, adding weeping that isn't there; correct is `Panik çığlıkları arasında`. (The words themselves are fine wherever the English has them.) Don't spell out what the scene makes clear (`Bıçağın Canavar'ı yaralıyor`, not `Gümüş olmayan bıçağın`). Prefer the natural Turkish turn over a literal one, especially for English constructions: *human pain* → `tıpkı bir insanınki gibi acı` (not `insana ait acı`); *Success or failure, …* → `Başarsan da başarmasan da, …`; *the consequences will be yours only* → `sonuçlarına yalnız sen katlanacaksın`; *Unlike the Priest.* → `Rahip'in aksine.`; *Sometimes discretion is the better part of valor* → `Bazen asıl yiğitlik ihtiyatlı olmaktır.`
- Spoken lines always use « … », never straight "…"; `check` rejects them.
- Translate the **English**. It is the original; the French is a translation with typos and drift. Don't consult the French for meaning.
- The only exception is when `en` is empty, a debug label, or a note *about* the French edition (e.g. "FRENCH ERRATA TEXT FOR…"). Then the real text exists only in French, and the entry carries `fr`: translate that.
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
