# Glossary

Read this before translating. Add new recurring terms to the right section. Scenario-specific names go under that scenario's heading. Create a heading for a new scenario.

## User decisions (override everything below)
The user's rules for meaning, who/whose and natural Turkish live in **TRANSLATOR.md → Translation rules** (one list, with the user's examples). This file holds names, terms and style basics. When the user settles a new rule, add it there; when they settle a word, add it here (and to Avoid if a variant must not appear).
- Plowman = **Sabancı** (capitalised; suffixes with an apostrophe: Sabancı'nın, Sabancı'ya). The Farmer stays **Çiftçi**, a different character.
- Use natural Turkish words, not literal calques: Çiftçi, not "çift süren adam".
- *Your conscience weighs heavy* = `Vicdanın sana ağır geliyor` (judged fine; don't re-raise).
- *occult symbols / sigils* = `gizemli simgeler / mühürler` (judged fine; the item *Occult Folio* stays `Gizli İlimler Kitabı`).

## Style
- Address the player as "sen" (singular), in menus, narration and NPC lines alike, even where the source is formal. Yes/no system questions may be impersonal ("Ana menüye dönülsün mü?").
- Story text: literary present tense. Endings (`ending.*`): past tense (-di).
- Choices and buttons: short imperatives ("Ona yaklaş.", "Koş.", "Hancı'yı seç.").
- Quotes: always « … » with a space inside, never straight "…" (`tool.py check` rejects straight quotes; only a quoted placeholder like "{0}" in menus is allowed).
- Leave debug or internal labels ("n recruit", "w ritual", ".SOLO MANAGER") as they are, or translate them plainly. They don't show on screen.
- Screens only the French edition shows ("FRENCH ERRATA TEXT…"): `[[empty]]` (the English game never shows them).

## Avoid (checked by `tool.py lint`)
One line per variant that must not appear, as `` - `avoid` → `use` `` (matched case-insensitively, anywhere in the Turkish). Add one whenever the user settles between two wordings.
- `sadaka kutu` → `bağış kutusu`
- `eski tanrı` → `kadim tanrılar` (*the old gods*)
- `pişkin savaşçı` → `savaşta pişmiş savaşçı` (*hardened warriors*; `pişkin` reads as brazen)
- `tefekkür` → `derin düşünce` (*meditate*: `derin düşüncelere dal`)
- `nafile` → `boşuna` (old word)
- `beyhude` → `boş / boşuna` (old word)
- `meşakkat` → `yorucu` (old word)
- `melun` → `lanet / uğursuz` (old word)
- `mükâfat` → `ödül / karşılık` (old word)
- `ıstırap` → `acı` (old word)
- `suret` → `biçim / hâl` (old word)
- `hıyanet` → `ihanet` (old word)
- `tebaa` → `halk` (old word)
- `maiyet` → `yanındakiler` (old word)
- `muzaffer` → `zafer kazanmış` (old word)
- `akıbet` → `son` (old word)
- `tabernakül` → `kutsal dolap` (old word)
- `abanmış` → `tepende yükseliyor` / `tepesine dikilmiş` (*towering over*; `abanmak` = pressing down on)

## Rule text ([tech]…[/tech])
- Gain X → "Kazan: X" ("[tech]Kazan: [[i:pip_gain]] [[i:pip_pow]].[/tech]", "[tech]Kazan: 1 [[i:exp]].[/tech]")
- Lose X → "Kaybet: X" ("[tech]Kaybet: [[i:pip_int]] [[i:pip_lose]].[/tech]")
- Refresh → yenile ("[tech]1 [[i:effort_die]] yenile.[/tech]", "Bütün [[i:effort_die]] zarlarını yenile.")
- Exhaust → tüket ("[tech]1 [[i:effort_die]] tüket.[/tech]")
- Draw → Çek; Discard → At ("[[itm:X]] eşyasını at.", "[[last-scanned:item]] eşyasını at."); Take → Al; Gain → Kazan
- Starting item: "[tech]Başlangıç eşyası olarak bir [[itm:X]] al.[/tech]"
- Trade stack: "X'in Ticaret destesini şunlarla hazırla:", "…Ticaret destesinden istediğin bir eşyayı al.", "Kâşif'in Ticaret destesini kullan."

## Shared game terms (menus, rules, all scenarios)
- *sigil* = `mühür` (never `işaret` or `simge`, which are *sign/symbol*).
- *the old gods* = `kadim tanrılar`.
- Game terms:
  - effort die = Efor zarı
  - tile = karo
  - Action Marker = Eylem işaretçisi
  - Trait card = Özellik kartı
  - Adversity card = Felaket kartı
  - Trade stack = Ticaret destesi
  - purple destiny = mor kader
  - ritual item = ritüel eşyası
- Modes: Normal, Kâşif (Explorer), Meydan Okuyan (Challenger), Kadere Bağlı (Bound by Fate). Difficulty: Kolay / Normal / Zor.
- Expansions: Kum Denizi (Sea of Sand), Mitler ve Efsaneler (Myth and Folklore), Cadıorman (Witchwood), Parıldayan Her Şey (All That Glitters).
- Items: Balta (Hatchet), Maymuncuk (Lockpick), Cin Feneri (Will-o'-Wisp), Gizli İlimler Kitabı / short: Kitap (Occult Folio), Azrail'in Tırpanı (Reaper's Blade), Zincirli Gürz (Flail). Tarot: Deli, Başrahibe, Yargı, Ay, Ölüm, Dünya.
- Player alternative names: Fedai (Henchman), Otacı (Herbalist), Hizmetkâr (Servant).
- Common people:
  - Rahip (Priest), Piskopos (Bishop), Keşiş (Monk)
  - Hancı (Innkeeper), Demirci (Blacksmith), Demirci'nin çırağı (Smith's assistant)
  - Çiftçi / Yoksul Çiftçi (Farmer), Değirmenci (Miller), Doktor, Seyis (Stableman)
  - Falcı (Fortuneteller), Kral (King), Milis / milisler (militia), paralı asker (mercenary)
- Common places: Kilise, Han, Ahır, Belediye Binası (Town Hall), Manastır / Yıkık Manastır (Abbey), Türbe (Mausoleum), Yol Ayrımı (Crossroads), Karanlık Orman (Dark Woods), Roman Kampı (Romani Camp), Çiftlik Evi.

## Nature of the Beast (Canavarın Doğası)
- People:
  - Canavar (the Beast; "monster" → yaratık / canavar), Belediye Başkanı (Mayor)
  - Büyücü Kadın (Sorceress, the Mayor's wife)
  - Cadı (Witch; also how others address the player-Witch), Asil (Noble), Avcı (Huntsman), Hanım (the Huntsman's Mistress)
  - Roman Kralı (Tzigane King), Roman Kız (Romani Girl), Akıllı Kız (Clever Girl)
  - Kâşif / Yaşlı Kâşif (Pathfinder; the English once says *Old Hunter* for him: also `Yaşlı Kâşif`, since `Avcı` is the Huntsman), neşeli keşiş (Jolly Monk), Taş bekçileri (stone keepers), yandaş (follower)
- Places:
  - Konak (Manor), Belediye Başkanı'nın Evi
  - Taş Çemberi / Çember (Stone Circle), Dikili Taşlar / Taşlar (Standing Stones)
  - Kutsal Kaynak / Aziz Simon Kaynağı / Kaynak (Spring)
  - Asılmış Adam'ın Ağacı (Hanged Man's Tree), İn / Kurt İni (Lair)
  - Kral'ın Arabası, Devrilmiş Araba, Kayıp Keşiş, Tehlikedeki At, Tuhaf Sabancı
- Things: kadeh (chalice), tabernakül, aygır / Aygır (stallion), ilmik (noose), yuva (nest), karga (crow), tören (ceremony), ayin (rite), şan şeref (glory), yol tabelası (signpost).
