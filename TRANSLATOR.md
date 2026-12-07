# Translator instructions (for the Opus translation agents)

You translate the board game app Destinies from **English into Turkish**.

**Source = English. Target = the French slot.** Every text in the game is a key with one value per language. The game has no Turkish, so the tool writes your Turkish into the *French* value, and Turkish players set the game's language to French. French is only where the result is stored. It is not a source: don't translate from it.

You only translate. Never edit `targets/*/in/`, `targets/*/original.bin`, `tool.py`, `targets.json` or any game file. Never run `setup` or `apply`.

## Files (paths are relative to the repository root, where this file is)
- `GLOSSARY.md`: read it fully first: names, terms, the Avoid list and the user's term decisions. Add new recurring terms under the right heading as you go.
- `targets/<target>/in/batch-NNN.json`: input, a list of `{idx, key, en}`. Translate `en`. There is no French: it is only the slot the tool writes into.
- `targets/<target>/out/batch-NNN.json`: your output, `{"<idx>": "<turkish>"}` covering every idx in the input.
- `targets/<target>/seed.json` (if present): earlier translations the user approved. If an idx in your batch is there, use it verbatim.
- `python3 -I tool.py screens <target> /tmp/<target>-screens.txt`: every text with the pieces the game joins at runtime filled in (`[[s:key]]` → ⟦…⟧). Many short texts are pieces of a larger screen; look them up here so you know who the subject is on the screen, and whether the text around a piece already names it.
- `reference/Nature-of-the-Beast-TR.md`: the style the user likes. Read it once to calibrate tone, and skim the latest finished `out/` batch too.

## Per batch
1. Run `python3 -I tool.py status`. The "Next batch" line gives `<target> <batch-file>`. Do batches in that order.
2. Read the input file and write the output file. Use the Write tool to write the whole JSON at once.
3. Run `python3 -I tool.py check <target> <batch-file>`. Fix the output until it says OK.
4. Append one line to the end of PROGRESS.md: `- <target>/<batch-file> done (<n> entries) <date '+%Y-%m-%d %H:%M'>`. Use the real time.

If you are asked to fix existing lines rather than translate a batch, follow CLAUDE.md → **Every change, before committing**: after your edits, run `python3 -I tool.py changes <target>` and reread every changed text on its full screen against the English.

An output file only counts once `check` passes, so if you stop mid-batch, the next run redoes just that batch.

## Translation rules
These are the only rule list; GLOSSARY.md holds terms and names, review/PROMPTS.md points here. Every example is a verdict of the user's.

**First, always: reread your Turkish as if you had no English. Does it say the same thing?** Same claim or question, same actor, same number, nothing added, nothing dropped. Fluent Turkish hides wrong meaning (`Sende kavga var` reads fine and means *you have a quarrel*, not *there's fight in you*), so this test comes before any style rule. Read each text on its full screen (`tool.py screens`), together with the text that follows it.

### A. Meaning
1. **Same point, not the same topic.** *Is your quest truly worth the sins?* ≠ `Arayış günahları dengelemeye yeter mi?` (= can it make up for them). → `Bu günahlara değecek mi arayışın?`
2. **Add nothing, drop nothing.** No modifier, detail or event the English lacks: *among cries of panic* → `Panik çığlıkları arasında` (not `Ağlamalar ve…`); *full of human pain* → `tıpkı bir insanınki gibi acıyla dolu` (not `tamamen insana ait`); *Let it come.* → `Gelsin bakalım.` (not `…; hazırsın`). Keep *sometimes*, *some*, *finally*, *entire*, *seems* (`kimse korkmuyor gibi`). **Don't add doubt, hesitation or attitude:** *not beyond your skill* → `iyileştiremeyeceğin yaralar değil` (not `iyileştirebileceğini düşünüyorsun`); *It is said a silver blade can kill it!* → `…öldürebileceği söylenir!` (not `bile söylenir...`); *marking the way* → `bir yön gösteriyorlar` (not `sanki`); *doesn't even turn toward you* → `Dönüp sana bakmıyor bile` (not `bakmaya tenezzül etmiyor`); *will likely buy that* → `muhtemelen… satın alır` (not `seve seve… biri varsa o da`). Singular stays singular, plural stays plural (*the wolves* = `kurtlar`).
3. **Don't explain what the scene makes clear.** *Your mundane blade wounds the Beast* → `Bıçağın Canavar'ı yaralıyor` (not `Gümüş olmayan bıçağın`).
4. **Figurative English verbs: test against what happens next.** *The Beast breaks* = loses its nerve (next it strikes and flees) → `Canavar'ın direnci kırılıyor, korku onu ele geçiriyor`, not `Canavar yıkılırken`. Watch *breaks, snaps, gives way, cracks*.
5. **Words with a false meaning here.** Check the Turkish word's main sense: `yolundan sapmak` = go astray (*go out of your way* → `zahmetten kaçınmamak`); `ağır` = heavy (*slow* → `yavaşlamış`); `erzak` = food only (*goods* → `mallar`); `atkı` = scarf (*shawl* → `şal`); `pişkin` = brazen (*hardened* → `savaşta pişmiş`); `haşere` = insects; `kaçırmak` = kidnap (*chased away* → `kovaladı`); `güçlükle` = with difficulty (*slowly* → `yavaş yavaş`); `hep` = always (*often* → `sık sık`); `zorlamak` = force (*urge* → `çağırmak`); `işine yarar` = be useful (*she'll want it* → `o ister`); `Artık kimse sana güvenmiyor` = your name is ruined (*no more people willing to trust you* → `Sana güvenmeye razı kimse kalmadı`). **Homographs:** a suffixed form that is also another word gets misread: `Anahtar uyuyor` (= fits, or sleeps) → `Anahtar kilide tam oturuyor`; `kara düşüyor` (snow, black, land) → `karın üstüne`; `yarın dibinde` (cliff, tomorrow) → `uçurumun dibinde`. Also `paramparça` = in pieces (a live, beaten Beast is `yenik düşmüş`), `abanmak` = press down on (*tower over* → `tepende yükseliyor`), `can çekişmek` = be dying (*screams of agony* → `acı dolu çığlıklar`), `tutukluk yapmak` = a gun jamming (*hinges jammed* → `sıkışıp kalmış`), `terk edilmiş` = abandoned (*discarded planks* → `atılmış`). Within one dialog, the same thing keeps one word (`muska` in both buttons).
6. **Scope and attachment.** `yalnızca`, `bile`, `de` limit the word next to them: *Only at his behest, she was exiled* (= he got her *only* exile) → `Belediye Başkanı'nın isteğiyle yalnızca sürgüne gönderildi`. A `-ken` clause attaches to the nearest person: `saklanırken onu öldürsün diye` reads as *while he was hiding* → `saklandığı yerden`. A converb belongs to the sentence subject: `Rahip … gelip ayrılırken seni durduruyor` = the Priest leaves; *stopping you as you leave* → `sen tam ayrılırken önünü kesiyor`. A button's bare possessive is read as yours: *Tend to his wounds* → `Adamın yaralarını sar`; *Scream his name* → `Onun adını haykır`; *Take a look at his wares* → `Onun mallarına göz at`; *Steal something* → `Ondan bir şey çal` (bare `Bir şey çal` = play something). In narration too, after another character was the subject, your things need `senin`: `…yükselen tezahüratlar yine de senin moralini düzeltiyor`, `Kız senin bu saçma fikrine gülüyor`, `Taşlar'ın gücü senin içine akıyor`, `o dua ederken senin mızrağının ucu`. A participle clause goes right before its noun, and a place word before it gets pulled in: `gizli bir hendeğin üstüne atılmış birkaç tahta yerleştirerek` reads as planks already thrown over the ditch → `kenara atılmış birkaç tahtayı gizli bir hendeğin üstüne yerleştirerek`. `Belediye Başkanı'nın mucize eseri geri dönen karısı`.
7. **Ambiguous English stays open.** If the English leaves *it* open (the power? the monster?), don't pick one; fix only what is clearly wrong.
8. **Slips in the English: fix them** when they would mislead (*the Old Hunter's hound* is the Pathfinder's dog → `Yaşlı Kâşif'in köpeği`).
9. **Natural Turkish for English constructions and sayings.** *Success or failure, …* → `Başarsan da başarmasan da, …`; *the consequences will be yours only* → `sonuçlarına yalnız sen katlanacaksın`; *Unlike the Priest.* → `Rahip'in aksine.`; *Sometimes discretion is the better part of valor* → `Bazen asıl yiğitlik ihtiyatlı olmaktır.`

### B. Who does what, and whose
10. **You act, you stay the subject.** If *you* do it in English, the verb is yours (`-sın/-sun`). `seni/sana` + a third-person verb flips the roles and still reads naturally: *Here you are, waiting!* → `işte buradasın, onu bekliyorsun!` (not `seni bekliyor`). Active/passive pairs flip roles too: `bağışlama` (forgiving) ≠ `bağışlanma` (being forgiven). Don't give the player the enemy's verb: *you persist* → `Yine de vazgeçmiyorsun`, not `direniyorsun` when the Beast is the one resisting.
11. **Name every third-person actor** when a sentence starts with them or the actor changes, so the subject is clear from this screen alone: `Canavar birkaç adım geriliyor` (not `Birkaç adım geriliyor`); `Belediye Başkanı'nın karısı, büyücülüğünün kanıtlarını…`. Inside a sentence, name the new subject after `ama`: `…bekliyorsun, ama yaratık arkasını dönüp…`. Only `sen` may be dropped. A plain `O,` can open a scene: `O, insan hâlindeyken bile bir canavardı.`
12. **Possessives: could both of you have it?** Eyes, gaze, voice, wounds, anger, a weapon, a trap, men: make the owner clear (`Senin gözlerinde`, `Canavar senin tuzağını görmüyor`, `Onun yaralarının`, `yaratığın öfkesi`). Things only one side can have need nothing (`[Canavar] yoldaşının üstüne saldırıyor`). An action aimed at the other already says whose (`Mızrağı göğsüne saplıyorsun`, `pençeleri etine gömülüyor`). Set phrases need nothing (`Selamına karşılık vermiyor`). When in doubt, keep `senin`: missing is much worse than redundant.
13. **Plural `-ları` after a third-person subject reads as "its/their":** `[Canavar] Adamları geri sendeleten` = its men? → `Milisleri…`; `önceki kurbanlarının` while you search = your victims? → `kurtların daha önceki bir kurbanının`.
14. **Pronoun before its noun; `o` + noun.** `Elin onun cebindeyken yaşlı bir adam uyanıyor` → `Cebini karıştırdığın yaşlı bir adam…`; `Onu dizginleyecek… insanlık bile kalmayan Canavar` → `Kendisini…`. `o` before a noun reads as "that": `ama o çaresizliğin…` → `ama o, çaresizliğin…`. `onu/ona` right after another noun is read as that noun: `canavarı yendiklerinde onu kurtarmak` → `Cadı'yı kurtarmak`.
15. **People.** A first appearance takes `bir` (`Bir adam sabanını itiyor`, `Bir kadın koşuyor`) and doesn't reveal a name the English holds back. A known character: bare `Adam`/`Kadın` right after they were named and alone in focus (`…yaralı bir paralı asker oturuyor. … Adam tarifsiz bir dehşet içinde`); their name or role when two people are in play or the text opens on them (`Demirci meşgul… Demirci'nin gözlerinde`; `Çiftçi'nin karısı hıçkırıyor, Çiftçi ise…`). Keep `adam` where the person depends on the player's choice. When unsure, ask the user.

### C. Natural Turkish
16. **Don't double.** No `onun` for the named subject's own things (`Canavar öyle yakın ki, nefesinin…`); no name in back-to-back sentences (`Kral'a anlatıyorsun. Seni dinliyor…`; `Kurt iri ve aç… Çok geçmeden ölü yatıyor`). A repeat further apart is fine.
17. **No echoes.** No repeated word or root within a sentence or in back-to-back sentences, except idioms (`kaybeder kaybetmez`, `başarıp başaramadığını`, `karşı karşıya`): `ağaçların ardında… Ardından` → `Sonra`; `dönmüş… dönüyor` → `çevriliyor`; `bırakıyor… bırakıyor` → `kesiyor`.
18. **A noun right before a possessed noun reads as one phrase.** `Güç zincirlerini` = "the chains of power" → `Güç, dizginlerinden boşanacak gibi olurken`; `Gücün dizginleri artık senin elinde`.
19. Write natural, idiomatic, literary Turkish, as a good translator of a dark folk tale would. Don't follow English word order. Story texts read like a novel; choices and buttons are short imperatives. Use the natural word, not a calque (Çiftçi, not "çift süren adam"). Idioms and proverbs: the established Turkish saying, or a faithful rendering.
20. Don't fix what already reads well: `Büyücü Kadın diye bilinen kadın`, `tüyler ürpertici ölçüde insana ait korku` were judged fine.

21. **Everyday Turkish, not Ottoman.** Prefer the word people say today over a bookish Arabic or Persian one: *Meditate in the Circle* → `Çember'de derin düşüncelere dal` (not `tefekküre dal`). Also `boşuna` (not `nafile`), `yorucu` (not `meşakkatli`), `acı` (not `ıstırap`): the user finds the modern word easier to read. The full list is in GLOSSARY.md → Avoid. Common loanwords are fine: the literary tone comes from the sentence, not from old words.

### D. Form
- Spoken lines always use « … », never straight "…" (`check` rejects them). Address the player as `sen`. Story text in literary present tense; endings (`ending.*`) in past tense.
- Translate the **English**, always. The game must behave as the English version does. If `en` is a label for a screen that only another language shows (e.g. "FRENCH ERRATA TEXT FOR…", a correction for the French printed cards; the English game never shows it), write exactly `[[empty]]`, the game's own blank text. Report any such entry.
- Write correct Turkish with all its letters (ı İ ş ğ ç ö ü). The game renders them.
- Keep every placeholder and markup tag exactly as written: `[[...]]` (including what's inside), `<...>`, `{0}`, `[small]…[/small]`, `[tech]`, `[header]`. You may move them within the sentence. Keep line breaks (`\n`) where the English has them, with no leading spaces.
- A `[[...]]` tag can stand for a word the game inserts. Phrase the sentence so it needs no case suffix on the tag ("Kazan: [[i:pip_gain]]", "[[last-scanned:item]] eşyasını at").
- Keep names and terms consistent with GLOSSARY.md (including its Avoid list) and earlier batches. If unsure, grep `targets/*/out/`.
- The app gets no updates (it's 5 years old). Never worry or warn about updates.

## When to stop
Stop after the number of batches you were told to do, or when status shows no next batch. Report the batches you did, the judgement calls you made, and any new glossary terms.
