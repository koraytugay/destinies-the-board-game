# Glossary

Read this before translating. Add new recurring terms to the right section. Scenario-specific names go under that scenario's heading. Create a heading for a new scenario.

## User decisions (override everything below)
- Plowman / laboureur = **Sabancı** (capitalised; suffixes with an apostrophe: Sabancı'nın, Sabancı'ya). The Farmer / fermier stays **Çiftçi**, a different character.
- Proverbs and idioms: use the established Turkish saying, or a faithful rendering. Don't add words. "Discretion is the better part of valour" = "İhtiyat, yiğitliğin en iyi parçasıdır." (no "Bazen").
- Use natural Turkish words, not literal calques: Çiftçi, not "çift süren adam".
- **Explicit third-person subjects and possessives (user decision).** Almost never drop a third-person subject in Turkish. Whenever English starts a sentence or clause with *he*, *she*, *it* or *they*, or whenever the actor changes, name the character or creature explicitly (`Canavar`, `Demirci`, `Kız`) instead of starting with a bare verb (`Birkaç adım geriliyor` → `Canavar birkaç adım geriliyor`; `Dişlerini gösteriyor` → `Canavar dişlerini gösteriyor`). Only the player (`sen`) may use a dropped subject, and even then, if two people or creatures are in the scene (even across adjacent sentences), make every possessive and object explicit (`Gözlerinde` → `Demirci'nin gözlerinde`; `Elini omzuna` → `Elini onun omzuna`).
- **First appearance: `bir adam`, not `Adam` (user decision).** When someone appears for the first time and is not yet named (English *he/she* at the start of a scene, *a man*, *a woman*), introduce them with `bir`: `Bir adam sabanını itiyor…`, `Bir kadın koşuyor.` Bare `Adam`/`Kadın` means a man or woman the reader already knows, so use it only once the person has been introduced (`Adam kekeliyor` after *the man* was chosen). Don't use the character's name early to fill the gap if the English holds the name back for effect.
- **Known characters: name or `adam`/`kadın`? (user decision, judged case by case).** Bare `Adam`/`Kadın` is natural when the person was just named (the sentence or screen before) and is the only one in focus: repeating the name sounds stiff (`…yaralı bir paralı asker oturuyor.` → `Adam tarifsiz bir dehşet içinde.`; `Yoksul Çiftçi ile karısının kavgası… diye bağırıyor kadın`; `…suçlu, karısı Büyücü Kadın'dı… Kadın çok geçmeden… bulundu`). Use the name or role instead when two people are in play and *the man / the woman* alone doesn't tell them apart (`Kadın sessizce hıçkırıyor, adamın gözleri…` → `Çiftçi'nin karısı sessizce hıçkırıyor, Çiftçi ise…`), or when a text opens on a character it hasn't just named (`Adam meşgul… Adamın gözlerinde` → `Demirci meşgul… Demirci'nin gözlerinde`). When unsure, show the user both versions instead of changing it.

## Style
- **Make "whose" and "who" explicit (user decision).** Turkish often drops pronouns, and possessive suffixes can be ambiguous: "gözlerinde" can mean "in your eyes" or "in its eyes". When a sentence has two people or creatures, add the pronoun ("senin gözlerinde", "onun eli") or name them, so it is always clear who does what to whom and whose thing it is. Also watch active vs passive pairs that flip the role: bağışlamak (to forgive) vs bağışlanmak (to be forgiven).
  The goal is a text the player never has to reread: the clearer it is, the more pleasant the game. Patterns found in review:
  - "onu/ona" right after another noun gets read as that noun: "canavarı yendiklerinde onu kurtarmak" (the monster or the Witch?) → "Cadı'yı kurtarmak".
  - A possessive next to someone else's name: "Kâşif'in sırtına yığdığı" (his back or yours?) → "Kâşif'in senin sırtına yığdığı".
  - A participle clause must sit right before the noun it describes: "mucize eseri geri dönen Belediye Başkanı'nın karısı" (who returned?) → "Belediye Başkanı'nın mucize eseri geri dönen karısı".
  - A new sentence with a new subject should name it, especially after a "sen" sentence: "…üstüne gidiyorsun. Adam olayların dizginlerini eline alıyor."
  - Passive vs active meaning: "the sacrifice you were expected to make" = "senden beklenen kurban", not "beklediğin".
- Address the player as "sen" (singular), in menus, narration and NPC lines alike, even where the source is formal. Yes/no system questions may be impersonal ("Ana menüye dönülsün mü?").
- Story text: literary present tense. Endings (`ending.*`): past tense (-di).
- Choices and buttons: short imperatives ("Ona yaklaş.", "Koş.", "Hancı'yı seç.").
- Quotes: always « … » with a space inside, never straight "…" (`tool.py check` rejects straight quotes; only a quoted placeholder like "{0}" in menus is allowed).
- Leave debug or internal labels ("n recruit", "w ritual", ".SOLO MANAGER") as they are, or translate them plainly. They don't show on screen.
- Errata notes ("FRENCH ERRATA TEXT…"): translate faithfully.

## Rule text ([tech]…[/tech])
- Gagnez X → "Kazan: X" ("[tech]Kazan: [[i:pip_gain]] [[i:pip_pow]].[/tech]", "[tech]Kazan: 1 [[i:exp]].[/tech]")
- Perdez X → "Kaybet: X" ("[tech]Kaybet: [[i:pip_int]] [[i:pip_lose]].[/tech]")
- Régénérez → yenile ("[tech]1 [[i:effort_die]] yenile.[/tech]", "Bütün [[i:effort_die]] zarlarını yenile.")
- Épuisez → tüket ("[tech]1 [[i:effort_die]] tüket.[/tech]")
- Piochez → Çek; Défaussez → At ("[[itm:X]] eşyasını at.", "[[last-scanned:item]] eşyasını at."); Prenez / Obtenez → Al / Kazan
- Starting item: "[tech]Başlangıç eşyası olarak bir [[itm:X]] al.[/tech]"
- Trade stack: "X'in Ticaret destesini şunlarla hazırla:", "…Ticaret destesinden istediğin bir eşyayı al.", "Kâşif'in Ticaret destesini kullan."

## Shared game terms (menus, rules, all scenarios)
- Game terms:
  - effort die = Efor zarı
  - tile (tuile) = karo
  - Action Marker = Eylem işaretçisi
  - Trait card = Özellik kartı
  - Adversity card = Felaket kartı
  - Trade stack (pile Commerce) = Ticaret destesi
  - purple destiny = mor kader
  - ritual item = ritüel eşyası (errata: RİTÜEL eşyası)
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
  - Yaşlı Avcı (Old Hunter), Kâşif / Yaşlı Kâşif (Pathfinder), neşeli keşiş (Jolly Monk), Taş bekçileri (stone keepers), yandaş (follower)
- Places:
  - Konak (Manor), Belediye Başkanı'nın Evi
  - Taş Çemberi / Çember (Stone Circle), Dikili Taşlar / Taşlar (Standing Stones)
  - Kutsal Kaynak / Aziz Simon Kaynağı / Kaynak (Spring)
  - Asılmış Adam'ın Ağacı (Hanged Man's Tree), İn / Kurt İni (Lair)
  - Kral'ın Arabası, Devrilmiş Araba, Kayıp Keşiş, Tehlikedeki At, Tuhaf Sabancı
- Things: kadeh (chalice), tabernakül, aygır / Aygır (stallion), ilmik (noose), yuva (nest), karga (crow), tören (ceremony), ayin (rite), şan şeref (glory), yol tabelası (signpost).
