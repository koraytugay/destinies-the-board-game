# Glossary

Read this before translating. Add new recurring terms to the right section. Scenario-specific names go under that scenario's heading. Create a heading for a new scenario.

## User decisions (override everything below)
A settled word goes here (and in Avoid if a variant must not appear); a settled rule goes in TRANSLATOR.md.
- *Your conscience weighs heavy* = `Vicdanın sana ağır geliyor` (judged fine; don't re-raise).
- *occult symbols / sigils* = `gizemli simgeler / mühürler` (judged fine; the item *Occult Folio* stays `Gizli İlimler Kitabı`).

## Avoid (checked by `tool.py lint`)
One line per variant that must not appear, as `` - `avoid` → `use` `` (matched case-insensitively, anywhere in the Turkish). Add one whenever the user settles between two wordings.
- `sıçan` → `fare` (*rat*)
- `sadaka kutu` → `bağış kutusu`
- `peşindekiler` → `müritler` (*followers*)
- `Bakire` → `Veba Kadını` (**important, user decision, all scenarios:** never render *maiden* as `bakire`. The name *Plague Maiden* / *the Maiden* = `Veba Kadını`; ordinary *maiden(s)* = `kadın(lar)`)
- `kılıç halka` → `kılıç çemberi` (*ring / circle of swords or blades*: always `çember`)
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

## Checked terms (checked by `tool.py lint`)
One line per English word that always has the same Turkish: `` - `english` → `stem` `` (`a|b` = either is fine; use the shortest stem that survives suffixes). Add each recurring name and term here when it is settled.
- `rat` → `fare`
- `sigil` → `mühür|mühr`
- `Priest` → `Rahip`
- `Bishop` → `Piskopos`
- `Innkeeper` → `Hancı`
- `Fortuneteller` → `Falcı`
- `Plowman` → `Sabancı`
- `Mayor` → `Başkan`
- `Martyr` → `Şehit`
- `One Foretold` → `Kehanetteki`
- `Doomsayer` → `Tellal`
- `Blessed Craftsman` → `Kutsanmış Usta`
- `Merchant of Fates` → `Kader Tüccar`
- `Plague Maiden` → `Veba Kadını`
- `Bride of Blood` → `Kanın Gelin`
- `Bride of Iron` → `Demirin Gelin`
- `Demon of Hunger` → `Açlık İblis`
- `Devouring Swarm` → `Yutan Sürü`
- `Heart of Valor` → `Yiğitlik Yür`
- `Heart of Obedience` → `İtaat Yür`
- `Heart of Compassion` → `Merhamet Yür`
- `Voice of the Holy` → `Kutsalın Ses`
- `Voice of the Mortal` → `Ölümlünün Ses`
- `Voice of the Ancient` → `Kadim Olanın Ses`
- `Herald of Hope` → `Umudun Haberci`
- `Herald of Despair` → `Umutsuzluğun Haberci`
- `Herald of Resolve` → `Kararlılığın Haberci`
- `Cruel One` → `Zalim`
- `Faithless One` → `İnançsız`
- `Cowardly One` → `Korkak`
- `Abaddon` → `Abaddon`
- `City of Lilies` → `Zambaklar Şehri`

## Rule text ([tech]…[/tech])
- Gain X → "Kazan: X" ("[tech]Kazan: [[i:pip_gain]] [[i:pip_pow]].[/tech]", "[tech]Kazan: 1 [[i:exp]].[/tech]")
- Lose X → "Kaybet: X" ("[tech]Kaybet: [[i:pip_int]] [[i:pip_lose]].[/tech]")
- Refresh → yenile ("[tech]1 [[i:effort_die]] yenile.[/tech]", "Bütün [[i:effort_die]] zarlarını yenile.")
- Exhaust → tüket ("[tech]1 [[i:effort_die]] tüket.[/tech]")
- Draw → Çek; Discard → At ("[[itm:X]] eşyasını at.", "[[last-scanned:item]] eşyasını at."); Take → Al; Gain → Kazan
- Starting item: "[tech]Başlangıç eşyası olarak bir [[itm:X]] al.[/tech]"
- Trade stack: "X'in Ticaret destesini şunlarla hazırla:", "…Ticaret destesinden istediğin bir eşyayı al.", "Kâşif'in Ticaret destesini kullan."

## Shared game terms (menus, rules, all scenarios)
- Names and titles are capitalised and take an apostrophe before suffixes (Sabancı'nın, Şehit'in, Kehanetteki Kadın'ı).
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
  - Sabancı (Plowman; not the Farmer, `Çiftçi`)
  - Kâşif / Yaşlı Kâşif (Pathfinder; the English once says *Old Hunter* for him: also `Yaşlı Kâşif`, since `Avcı` is the Huntsman), neşeli keşiş (Jolly Monk), Taş bekçileri (stone keepers), yandaş (follower)
- Places:
  - Konak (Manor), Belediye Başkanı'nın Evi
  - Taş Çemberi / Çember (Stone Circle), Dikili Taşlar / Taşlar (Standing Stones)
  - Kutsal Kaynak / Aziz Simon Kaynağı / Kaynak (Spring)
  - Asılmış Adam'ın Ağacı (Hanged Man's Tree), İn / Kurt İni (Lair)
  - Kral'ın Arabası, Devrilmiş Araba, Kayıp Keşiş, Tehlikedeki At, Tuhaf Sabancı
- Things: kadeh (chalice), tabernakül, aygır / Aygır (stallion), ilmik (noose), yuva (nest), karga (crow), tören (ceremony), ayin (rite), şan şeref (glory), yol tabelası (signpost).

## All Shall Burn (Her Şey Yanacak)
*All shall burn.* = `Her şey yanacak.`
- Player characters (who the player is; `Player.Name` / `AlternativeName`):
  - The Cruel / the Cruel One = `Zalim` (also as address: « Zalim »). Alternative name The Wicked = `Kötü Kalpli`.
  - The Faithless / the Faithless One = `İnançsız` (faith = `inanç`). Alternative name The Profane = `Dinsiz`.
  - The Coward / the Cowardly One = `Korkak` (lowercase *coward* = `korkak`). Alternative name The Disgraced = `Rezil`.
- The three judges (each judges the player; don't mix them up):
  - Martyr = `Şehit`: a revenant in a bishop's robes, many faces and voices (`poi.bishop`). Not the Rahip/Piskopos of other scenarios.
  - Sacrifice = `Kurban`: *the one (they) once called Joan* = `bir zamanlar Joan denen kadın` (keep `Joan`). The name is capitalised; the act of sacrifice is `fedakârlık` / `kurban etmek` / `feda etmek` (buttons *Sacrifice.* = `Feda et.`).
  - One Foretold = `Kehanetteki Kadın` (holds the *chalice of flame* = `alevden kadeh`).
  - knight = `şövalye`; as address, *good knight* = `şövalye efendi`, *kind knight* = `nazik şövalye`.
  - judge(s) = `yargıç(lar)`; judgement = `yargı`; to be judged = `yargılanmak`; *pass judgement* = `yargı / hüküm vermek`; trial = `sınav` (*trials and tribulations* = `sınavlar ve çileler`).
- The Judge (capitalised) = `Yargıç` = Abaddon (keep `Abaddon`) = *the Angel of the Abyss* = `Uçurumun Meleği`. *He / Him* meaning Abaddon = `O / O'nu / O'nunla` (*face Him* = `O'nunla yüzleş`). *he comes / HE COMES* = `geliyor / GELİYOR`; the run-together strings (HECOMESHECOMES…, ECOMESHECOM…) = the same run-together `GELİYORGELİYOR…`, cut at the same relative point. *THE END* = `SON`; *the End* = `Son`; *End of Days* = `Kıyamet Günleri`; *days of Judgement* = `Yargı Günleri`.
- Angel (PoI name *Messenger* = `Ulak`) = `Melek`; *an Angel of the Lord* = `Rab'bin bir meleği`. Herald is a different word (`Haberci`, below).
- Void = `Hiçlik` (*into the Void* = `Hiçliğe`); the Dragon = `Ejderha`; hood / cowl = `kukuleta`; ichor = `kara kan`.
- Other characters:
  - Doomsayer = `Kıyamet Tellalı` (the old storyteller, `poi.beggar`).
  - Blessed Craftsman = `Kutsanmış Usta`, short *the Craftsman* = `Usta` (a heavenly smith; not the village `Demirci`); workshop = `atölye`.
  - Merchant of Fates = `Kader Tüccarı`, short *the Merchant / the Trader* = `Tüccar`.
  - Demon of Hunger = `Açlık İblisi` (*Demon* = `İblis`). *The Devil* = `Şeytan`: the English uses it for the Demon of Hunger (`poi.devil`, the feast, the wine) **and** for the Merchant (*devilish trader*, *valued customer*, the chains); translate *Devil* as `Şeytan` either way, don't swap in the other's name.
  - Plague Maiden and short *the Maiden* = `Veba Kadını`.
  - Beast (PoI, the cursed wolf-man at the Romani camp) = `Canavar`; generic *beast / monster* = `canavar`, *creature* = `yaratık`; *wolf-beast* = `kurt canavarı`.
  - Devouring Swarm = `Yutan Sürü`; swarm = `sürü`; vermin = `haşarat`.
  - Bride of Blood = `Kanın Gelini`; Bride of Iron = `Demirin Gelini`; *the Brides of Blood and Iron* = `Kan ve Demirin Gelinleri` (menu title). *her sisters* = these two and the One Foretold.
  - Buttons *The Righteous / The Humble / The Wise* (which of the three women the One Foretold was) = `Erdemli / Alçakgönüllü / Bilge`. *righteous* elsewhere = `erdemli` (person) / `adil` (judgement).
- The souls of the Destined: *the Destined (Ones)* = `Kaderi Yazılanlar`; *Destined Soul* = `Kaderi Yazılan ruh`. Their titles (*Hearts, Voices, Heralds* = `Yürekler, Sesler, Haberciler`):
  - Heart of Valor = `Yiğitlik Yüreği` (a nobleman's ghost); Heart of Obedience = `İtaat Yüreği` (a hunter's ghost; *his mistress* = `Hanımı`); Heart of Compassion = `Merhamet Yüreği` (a woman on the fiery shore, `poi.witch`).
  - Voice of the Holy = `Kutsalın Sesi` (a nun); Voice of the Mortal = `Ölümlünün Sesi` (a soldier); Voice of the Ancient = `Kadim Olanın Sesi` (a woodsman).
  - Herald of Hope = `Umudun Habercisi`; Herald of Despair = `Umutsuzluğun Habercisi`; Herald of Resolve = `Kararlılığın Habercisi` (the mail-clad guardian; *the guardian* = `muhafız`). *herald* as a verb = `haber vermek` (*I herald his arrival* = `gelişini haber veriyorum`).
- Places: Cathedral = `Katedral`; *the burning spires* = `yanan kuleler`; *the circle of stone / stone circle* = `Taş Çemberi`; *the Romani camp* = `Roman kampı`; battlefield = `savaş alanı`; *the fiery river* = `ateş nehri`; *the fiery shore* = `alevli kıyı`; shipwreck / wreck = `gemi enkazı`; *the Feast* = `Şölen`; *throne of skulls* = `kafataslarından taht`; *the City of Lilies* = `Zambaklar Şehri`, *the Lily-walls* = `Zambak Surları`; hospital = `hastane`; plaza = `meydan`. `[[mt:…]]` tile names are placeholders: copy them unchanged.
- Things and terms:
  - soul = `ruh`; spirit = `ruh`; ghost / spectre / spectral = `hayalet`; revenant = `hortlak`; shade = `gölge`; *lost souls* = `kayıp ruhlar`.
  - relic = `kutsal emanet` (short `emanet`); *holy item / holy object* = `kutsal eşya`; *bound to your soul / soulbound* = `ruhuna bağlı`.
  - seals (that were broken) = `mühürler`; sigils (of blood, on the shore) = `mühürler` too: the context keeps them apart.
  - sin / sinner = `günah / günahkâr`; atonement = `kefaret`; redemption, salvation = `kurtuluş` (*redeem yourself* = `kendini kurtar`); repent = `tövbe et`; damned = `lanetli`; *the gods of old* = `kadim tanrılar`; *ancient powers* = `kadim güçler`.
  - destiny = `kader`; fate = `yazgı` (or `kader` where only one of the two appears); *Destiny's cards* = `kader kartları`.
  - plague = `veba`; miasma = `zehirli buğu`; dirges = `ağıtlar`; hymns = `ilahiler`; flagellants = `kendini kırbaçlayanlar`; procession = `alay`; followers (of a Bride or the Maiden) = `müritler` (her followers = `müritleri`); thrall / prisoner = `tutsak`; scythe = `tırpan`.
  - pyre = `odun yığını`; torch = `meşale`; lamb = `kuzu` (the item is still `Koyun`); wreath = `çelenk` (item `Hasat Çelengi`); knight = `şövalye`.
  - Item names are in `targets/items/out/`; *the Paw* (Corrupted Paw) = `Pençe`. Uppercase classes: *WEAPONS* = `SİLAH`, *SILVER items* = `GÜMÜŞ eşyalar`.
  - Trade stacks: `Falcı'nın / Kutsanmış Usta'nın / Tüccar'ın Ticaret destesi`. Rules: *Adversity Mode* = `Felaket Modu`; *Character Trait Module* = `Karakter Özellikleri modülü`; *Days remaining* = `Kalan gün`; *FINALE* = `FİNAL`; difficulty *Easy / Medium / Hard* = `Kolay / Normal / Zor`.
- Which Destined soul is which (`poi.*`): noble = Heart of Valor; hunter = Heart of Obedience; witch = Heart of Compassion; nun = Voice of the Holy; soldier = Voice of the Mortal; woodsman = Voice of the Ancient; savior (fought the plague) = Herald of Hope; corruptor (thinks himself cursed) = Herald of Despair; guardian = Herald of Resolve. Player-facing mentions use the title, never a made-up name. *his god* (Voice of the Ancient) = `tanrısı`.
- Hell = `Cehennem` (*Demon of Hell* = `Cehennem İblisi`, the same Demon of Hunger: translate each as written; *beasts of Hell and Earth* = `Cehennem ve dünya canavarları`); heaven = `cennet`; God = `Tanrı` (*God's Light* = `Tanrı'nın Işığı`, *By God* = `Tanrım`); the Lord = `Rab`; the Abyss = `Uçurum`; the Earth (world) = `dünya`; oblivion = `yokluk`.
- Compass: north / northeast / west / south = `kuzey / kuzeydoğu / batı / güney`; *the burning spires* and *the circle of stone* are the landmarks the hints use.
- Setup text: *Standard setup* = `Standart kurulum`, *Character bonus* = `Karakter bonusu`, *Take X as your starting item* = `Başlangıç eşyası olarak X al`.
- Items used here (from `targets/items/out/`): Hand Mirror = `El Aynası`, Spade = `Kürek`, Alcohol = `Alkol`, Medicine = `İlaç`, Doctor's Mask = `Doktor Maskesi`, Rosary = `Tespih`, Crucifix = `Haç`, Lantern = `Fener`, Flute = `Flüt`, Lyre = `Lir`, Shield = `Kalkan`, Sword = `Kılıç`, Sacred Banner = `Kutsal Sancak`, Skull / Heart / Ashes of Saint = `Aziz Kafatası / Kalbi / Külleri`, Divine Sword = `İlahi Kılıç`, Corrupted Paw = `Lanetli Pençe`. Lowercase *mirror* = `ayna`, *candle* = `mum`, *spade* = `kürek`.
- Feelings: fear = `korku`; shame = `utanç`; hope = `umut`; solace = `teselli`; innocent(s) = `masum(lar)`; innocence = `masumiyet`; purity = `saflık`.
