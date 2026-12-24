# Glossary

Read this before translating. Add new recurring terms to the right section. Scenario-specific names go under that scenario's heading. Create a heading for a new scenario.

Each scenario is distinct (user): a word another scenario uses for something else is no reason against it here. Consistency holds within a scenario and for shared terms (items, menus, game terms).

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
- `Priest` → `Rahip|Rahib`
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
- `silver blade` → `gümüş bıça|gümüş bir bıça`
- `Warden` → `Bekçi`
- `Gardener` → `Bahçıvan`
- `Orphan` → `Yetim`
- `Widow` → `Dul`
- `Healer` → `Şifacı`
- `Carpenter` → `Marangoz`
- `Storyteller` → `Hikâyeci`
- `Rat King` → `Fare Kral`
- `Nun` → `Rahibe`
- `Woodsman` → `Oduncu`
- `Trapper` → `Tuzakçı`
- `Feast of Famine` → `Kıtlık Şöleni`
- `Sceau` → `Sceau`
- `Abbess` → `Rahibe Ana`
- `Alchemist` → `Simyacı`
- `Councilman` → `Meclis Üye`
- `Knight` → `Şövalye`
- `Monk` → `Keşiş`
- `Repentant` → `Tövbekâr`
- `Gatekeeper` → `Kapı Bekçi`
- `Sergeant` → `Çavuş`
- `Captain` → `Kaptan`
- `Courier` → `Ula`
- `Clerk` → `Kâti`
- `Burglar` → `Ev Hırsız`
- `Master Thief` → `Usta Hırsız`
- `Grave Robber` → `Mezar Soyguncu`
- `Bandit Leader` → `Haydut Elebaşı`
- `Smuggler` → `Kaçakçı`
- `Shady Trader` → `Üçkâğıtçı Tüccar`
- `Smith` → `Demirci`
- `Flagellant` → `Kendini Kırbaçlayan`
- `Refugee` → `Sığınmacı`
- `Guardhouse` → `Muhafız Karakol`
- `Barbican` → `Sur Kapı`
- `Cathedral` → `Katedral`
- `Academy` → `Akademi`
- `Brotherhood` → `Kardeşli`
- `Cowardly Knight` → `Korkak Şövalye`
- `Cruel Knight` → `Zalim Şövalye`
- `Faithless Knight` → `İnançsız Şövalye`
- `Old Knight` → `Yaşlı Şövalye`
- `Foreign Knight` → `Yabancı Şövalye`
- `Deacon` → `Papaz Yardımcısı`
- `Sapper` → `İstihkâmcı`
- `Exotic Trader` → `Egzotik Tüccar`
- `Hermit` → `Münzevi`
- `Quartermaster` → `Levazımcı`
- `Chaplain` → `Ordu Rahib`
- `Inquisitor` → `Engizisyoncu`
- `War Maiden` → `Savaş Kadın`
- `Pilgrim` → `Hacı`
- `Fishermen` → `Balıkçı`
- `Woodcutters` → `Oduncu`
- `Sacred Spring` → `Kutsal Kaynak|Kutsal Kaynağ`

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
  - Skill Marker = Beceri işaretçisi (*Place a new X at 8* = `8'e yeni bir X yerleştir.`)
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
  - noble Manor → soyluların Konağı (user; not "soylu Konak")
  - Taş Çemberi / Çember (Stone Circle), Dikili Taşlar / Taşlar (Standing Stones)
  - Kutsal Kaynak / Aziz Simon Kaynağı / Kaynak (Spring)
  - Asılmış Adam'ın Ağacı (Hanged Man's Tree), İn / Kurt İni (Lair)
  - Kral'ın Arabası, Devrilmiş Araba, Kayıp Keşiş, Tehlikedeki At, Tuhaf Sabancı
- Things: kadeh (chalice), tabernakül, aygır / Aygır (stallion), ilmik (noose), yuva (nest), karga (crow), tören (ceremony), ayin (rite), şan şeref (glory), yol tabelası (signpost).

## All Shall Burn (Her Şey Yanacak)
*All shall burn.* = `Her şey yanacak.` The button *Burn.* = `Yan.` (you burn; user decision)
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
- Visions = `Görüler` (user decision).
- Void = `Hiçlik`, a proper name with an apostrophe (*into the Void* = `Hiçlik'e`, `Hiçlik'te`, `Hiçlik'in`; user decision); lowercase *void* = `hiçlik`; the Dragon = `Ejderha`; hood / cowl = `kukuleta`; ichor = `kara kan`.
- Other characters:
  - Doomsayer = `Kıyamet Tellalı` (the old storyteller, `poi.beggar`).
  - Blessed Craftsman = `Kutsanmış Usta`, short *the Craftsman* = `Usta` (a heavenly smith; not the village `Demirci`); workshop = `atölye`.
  - Merchant of Fates = `Kader Tüccarı`, short *the Merchant / the Trader* = `Tüccar`.
  - Demon of Hunger = `Açlık İblisi` (*Demon* = `İblis`). The Demon of Hunger has one Turkish name, `İblis`, even where the English calls it *the Devil* or *a devil* (`poi.devil`, its hunger, gifts and sacrifice; *it* lines that need a name; user decision). *Devil* meaning the Merchant (*valued customer*, the chains, the captor, *he may look human*) stays `Şeytan`; *devilish* = `şeytani`.
  - Plague Maiden and short *the Maiden* = `Veba Kadını`.
  - Beast (PoI, the cursed wolf-man at the Romani camp) = `Canavar`; generic *beast / monster* = `canavar`, *creature* = `yaratık`; *wolf-beast* = `kurt canavarı`.
  - Devouring Swarm = `Yutan Sürü`; swarm = `sürü`; vermin = `haşarat`.
  - Bride of Blood = `Kanın Gelini`; Bride of Iron = `Demirin Gelini`; *the Brides of Blood and Iron* = `Kan ve Demirin Gelinleri` (menu title). *her sisters* = these two and the One Foretold.
  - Buttons *The Righteous / The Humble / The Wise* (which of the three women the One Foretold was) = `Erdemli / Alçakgönüllü / Bilge`. *righteous* elsewhere = `erdemli` (person) / `adil` (judgement).
- The souls of the Destined: *the Destined (Ones)* = `Kaderi Yazılanlar`; *Destined Soul* = `Kaderi Yazılan ruh`. *wandering spirits / souls* = `başıboş dolaşan ruhlar` (user decision). Their titles (*Hearts, Voices, Heralds* = `Yürekler, Sesler, Haberciler`):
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

## Feast of Famine (Kıtlık Şöleni)
Open name questions are in `review/feast-of-famine-questions.md`; the picks below hold until the user answers.
- Title: *Feast of Famine* / *The Feast of Famine* (scenario and PoI name) = `Kıtlık Şöleni` (user); famine = `kıtlık`; *the feast* = `şölen`; *the fated feast* = `o talihsiz şölen` (user; *the fateful sheep* stays `o uğursuz koyun`); revelers = `şölen halkı` / `eğlenenler`. The town = `Sceau` (user; said "So": `Sceau'da`, `Sceau'nun`, `Sceau'ya`); townsfolk = `kasaba halkı`; the valley = `vadi`.
- Player characters (`Player.Name` / `AlternativeName`): Nun = `Rahibe` (alt. Pilgrim = `Hacı`, user); Soldier = `Asker` (alt. Mercenary = `Paralı Asker`); Woodsman = `Oduncu` (alt. Trapper = `Tuzakçı`). The three paths (N / S / W): the Nun's faith (`iman`, the faithful = `inananlar`, the flock = `cemaat`, never `sürü`, which is the rat swarm), the Soldier's plan (followers = `yandaşlar`), the Woodsman's old rite (the sleeping one = `Uyuyan`, he).
- People (each addresses the player as `sen`; *friend* = `dostum`, *my child* = `evladım`):
  - Innkeeper = `Hancı`; Farmer = `Çiftçi` (greedy, owns sheep); Blacksmith = `Demirci` (his sick son); Carpenter = `Marangoz` (owes the Innkeeper); Merchant = `Tüccar` (the traveling merchant; not the *Merchant of Fates*; *Destitute Merchant* = `Züğürt Tüccar`); Baker = `Fırıncı`.
  - Healer = `Şifacı` (a man; herbs and tinctures); Witch = `Cadı` (an old woman; he and she quarrel; also *old hag* = `yaşlı cadı`). Two different people: `Şifacı` is never the `Cadı`.
  - Bishop = `Piskopos` (in the convent chapel; novices = `çömezler`); Gardener = `Bahçıvan` (a woman of the convent; *Convent Garden* = `Manastır Bahçesi`); Old Widow / the Widow = `Yaşlı Dul` / `Dul` (near the Inn, keeps a pagan shrine); Storyteller (old, in the orchard) = `Hikâyeci` (*Ask the Storyteller for a story* = `Hikâyeciden bir hikâye iste`).
  - Orphan Girl / the Orphan = `Yetim Kız` / `Yetim` (the thief of the outskirts; also `poi.Thief`; the same person as the Farmer's *thieving wench*); *Thieves' Camp* = `Hırsızların Kampı`.
  - Road Warden / the Warden = `Yol Bekçisi` / `Bekçi` (user; likes his drink and music; he lives to the west; not the Gardener or the Innkeeper).
  - Rat King = `Fare Kral` (the hellish beast of the mansion (`konak`); *the demon* = `iblis`; speaks in rhyme in the English: in Turkish plain, exact prose, no rhyme (user), line breaks as in the English; *the King* = `Kral`; *Light-Bringer* in its rhyme = `Işık Getiren`); rat = `fare`, Rat Swarm = `Fare Sürüsü`, *vermin* = `haşarat`.
  - devil / imp (the small horned rat-like creatures; *devilish* = `şeytani`) = `şeytan` / `küçük şeytan` (user); *beast of hell* = `Cehennem canavarı`; hell = `cehennem`.
  - the Lord's angel = `Rab'bin meleği` (*Angel* = `Melek`); the figure crowned with antlers = `boynuzlu` (*crowned with antlers* = `geyik boynuzlarıyla taçlanmış`); ghostly warrior of old = `eski çağlardan kalma bir savaşçı hayaleti`.
- Places: Convent = `Rahibe Manastırı` (user); Mystic Pond = `Gizemli Gölet`; Bakery = `Fırın`; Blacksmith's Workshop = `Demirci Atölyesi`; Carpenter's Workshop = `Marangoz Atölyesi`; Abandoned Orchard = `Terk Edilmiş Meyve Bahçesi` (*orchard* = `meyve bahçesi`); Blooming Grove = `Çiçek Açmış Koru`; Healer's Hut = `Şifacı'nın Kulübesi`; Witch's hut = `Cadı'nın Kulübesi`; Watchtower = `Gözetleme Kulesi`; Infested Barn = `Fare Basmış Ahır`; Infested Cart = `Fare Basmış Araba`; Barn = `Ahır` (the large barn of the field); Inn = `Han`; Bell Tower = `Çan Kulesi`; Chapel = `Şapel` (Kilise is the church of other scenarios); Farmhouse = `Çiftlik Evi`; Sacred Tree = `Kutsal Ağaç`; Lone Tree (`poi.LoneTree`, the tall dead tree) = `Tek Ağaç`; Ruined Palace = `Yıkık Konak`; Rat Palace = `Fare Konağı` (user: `konak` everywhere, *palace* and *mansion* alike; *estate* = `malikâne`); Broken Bridge = `Yıkık Köprü`; Stone Circle = `Taş Çemberi`; Water Wheel = `Su Çarkı`; Shrine to the Fallen = `Düşenler Anıtı` (user); Shorn Field = `Biçilmiş Tarla`; *place of power* (the pond) = `kudret yeri`; *charm* (the Talisman item) = `tılsım`; Finale = `Final`.
- Land and tiles: the Overlook = `Seyir Tepesi`; Wildwood(s) = `Yaban Ormanı`; Witchwood = `Cadıorman`; the Outskirts = `varoşlar`; Town Square = `Meydan`; South Town = `Güney Mahallesi`; Eastern / Western Fields = `Doğu / Batı Tarlaları`; Estate = `Malikâne`; Crossing = `Geçit`; Orchards = `Meyve Bahçeleri`. `[[mt:…]]` tile names are placeholders: copy them unchanged.
- Things and terms: Stone Idol = `Taş Put` (idol = `put`); Ritual item = `Ritüel eşyası` (the user's term; *ritual artifact* = `ritüel eşyası`); pagan = `putperest`; relic = `kalıntı` (pagan relic = `putperest kalıntı`, not `emanet`); shrine (small pagan shrine of the Widow, the Healer, the orchard) = `küçük tapınak` (user); altar = `sunak`; Christian = `Hristiyan`; the faithful = `inananlar`; devout = `dindar`; saint = `aziz`; harvest rite = `hasat ayini`; offering = `adak` / `sunu`; ceremony = `tören`; days remaining = `Kalan gün`; *Adversity Mode* = `Felaket Modu`; *Trait* = `Özellik`; *Trade Stack* = `Ticaret destesi` (`Marangoz'un / Şifacı'nın / Demirci'nin / Tüccar'ın Ticaret destesi`).
- Item names: use `targets/items*/out/` (Sword = `Kılıç`, Rosary = `Tespih`, Hatchet = `Balta`, Herbs = `Şifalı Otlar`, Alcohol = `Alkol`, Rope = `İp`, Toolbox = `Alet Çantası`, Trap = `Tuzak`, Torch = `Meşale`, Medicine = `İlaç`, Lockpick = `Maymuncuk`, Crucifix = `Haç`, Magic Flower = `Büyülü Çiçek`, Copper Sickle = `Bakır Orak`).

## Such is Her Conquest (İşte Onun Fethi)
Name questions answered (user, `review/such-is-her-conquest-questions.md`). A plague-struck walled city under a proud Lord; the Plague Maiden (`Veba Kadını`, as in All Shall Burn) walks it, and her "conquest" (`fetih`; *conqueror* = `fatih`) is the plot. Three paths by player (`G` / `D` / `P` keys): the Guardian defends the castle, the Corruptor leads the plague's mob, the Savior (a priest) breaks the Saint's Ward.
- Title (user): *Such is Her Conquest* = `İşte Onun Fethi` (the whispers: *Such is her glory… Such is her conquest!* = `İşte onun ihtişamı… İşte onun fethi!`); *Hers is the conquest.* = `Fetih onun.`; *the Plague* (personified, capitalised) = `Veba`; *plague* = `veba`; *pestilence* = `salgın` / `veba`.
- Player characters (`Player.Name` / `AlternativeName`; the item you start with tells them apart): Guardian = `Koruyucu` (alt. Sentinel = `Nöbetçi`, user; Legal Document / Sword); Corruptor = `Yozlaştırıcı` (alt. Afflictor = `Bela Getiren`, user; Doctor's Mask / Herbs); Savior = `Kurtarıcı` (alt. Shepherd = `Çoban`, user; Rosary; a priest: *man of God* = `din adamı`, user). Which alternative belongs to which is by the starting items; check against the batch order. *guard* (city guard) = `muhafız`, so the Guardian is never `Muhafız`.
- The Lord (user) = `Lord` (the noble ruling the city from the castle; *your Lord* = `Lord'un`; *Lords and Ladies* = `Lordlar ve Leydiler`; not `Rab`, which is God); nobles = `soylular`; God = `Tanrı` (*God's Wrath* = `Tanrı'nın Gazabı`); Sodom = `Sodom`; Lot = `Lut`; apostate = `dinden dönmüş`.
- Saints and the Ward: Saint Andrew = `Aziz Andreas`; the Saint = `Aziz`; the Saint's Ward (user) = `Aziz'in Koruma Mührü` (short `Mühür`; carved sigil over the gate; *break the Ward* = `mührü boz`; *the seal has been broken* = `mühür bozuldu`; sigil = `mühür` as in Checked terms); *a ward against the plague* (a charm you offer) = `vebaya karşı muska`; *holy symbol* = `kutsal simge`; the Saint's Cavern / the cave = `Aziz'in Mağarası` / `mağara`; Saint's Statue = `Aziz Heykeli`; relic = `kutsal emanet`; reliquary = `emanet kutusu`; *the Saint's prayer* = `Aziz'in duası`.
- The Plague Maiden = `Veba Kadını` (*the Maiden* = `Veba Kadını`; she carries a rusty scythe = `tırpan`, miasma = `zehirli buğu`; her followers = `müritleri`, the procession = `alay`, the plague horde = `güruh`, the riot crowd = `kalabalık`); the Angel = `Melek` (a heavenly being of light; pronoun *it* = `o`; the poor beggar woman who is the Angel at the Saint's Statue).
- People (everyone addresses the player as `sen`; *friend* = `dostum`; the player is a man):
  - Bishop = `Piskopos` (old, sick, robbed; dies; his faithful = `inananlar` / `yandaşlar`); Abbess (user) = `Rahibe Ana` (runs the sick church with her nuns = `rahibeler`; not the Bishop, and not the tarot `Başrahibe` / Popess); Monk / Mysterious Monk = `Keşiş` / `Gizemli Keşiş` (in the garden chapel, Brotherhood member); Repentant / Mad Repentant (user) = `Tövbekâr` / `Deli Tövbekâr` (in the Redemption Church; flail; ex-criminal, Brotherhood past).
  - Councilman (user) = `Meclis Üyesi` (rich, corrupt, guarded house; also flees to a hideout); Clerk = `Kâtip` (Town Hall; the pardon); Knight = `Şövalye` (duels you; his retinue = `yanındakiler`); Gatekeeper / Chief Gatekeeper = `Kapı Bekçisi` / `Baş Kapı Bekçisi` (afraid of the plague, at the Castle Gate; not the `Bekçi` of other scenarios); Guard Captain / the Captain = `Muhafız Kaptanı` / `Kaptan`; Sergeant = `Çavuş` (at the Barbican; not the Captain); the drunk guard of the Watchtower = `muhafız`.
  - Alchemist = `Simyacı` (in the Academy; Brotherhood); Old Sage / Sage = `Yaşlı Bilge` / `Bilge` (old man by the pyre; wizard that was burned = `büyücü`; the Sage is not the Alchemist); Arcane Brotherhood (user) = `Gizli İlimler Kardeşliği`, the Brotherhood = `Kardeşlik`; tarot card = `tarot kartı` (the Brotherhood's token of an unrepaid favor = `iade edilmemiş iyiliğin işareti`); arcane = `gizemli` (*arcane knowledge* = `gizli ilimler`, *the arcane* = `gizli ilimler`; Occult Folio = `Gizli İlimler Kitabı`).
  - Smith (the Blacksmith of the main square; sells silver-hungry wares; his assistant = `çırağı`) = `Demirci`; Merchant (rich, locks himself in his Old Quarter house) = `Tüccar`; Shady Trader (fence, needs legal documents, in the south) = `Üçkâğıtçı Tüccar` (user; always in full, since `Tüccar` alone is the Merchant); Smuggler / Trader (Marketplace stall, the Western Market; the refugees' quarrel) = `Kaçakçı` / `Satıcı`. Four different people: Smith, Merchant, Shady Trader, Smuggler.
  - Master Thief / the Thief (a woman in the poor houses, wants a pardon) = `Usta Hırsız` / `Hırsız`; Burglar (user; jailed in the Guardhouse; a man) = `Ev Hırsızı`; Bandit Leader (a woman, in the ruins) = `Haydut Elebaşı`; Grave Robber (at the pyres) = `Mezar Soyguncusu`; Courier (by the well; shady) = `Ulak`. Thief, Burglar, Bandit Leader, Grave Robber are four different people; *crooks / criminals* = `suçlular`, thieves = `hırsızlar`.
  - Refugees = `Sığınmacılar` (their leader a woman; craftsmen = `zanaatkârlar`); Flagellant (the giant with a flail) = `Kendini Kırbaçlayan`; doctor = `doktor` (plague doctor = `veba doktoru`; Doctor's Mask = `Doktor Maskesi`); nuns = `rahibeler`; beggar = `dilenci`; faithful = `inananlar`; followers (of a leader or the player) = `yandaşlar`, of the Plague Maiden = `müritler`; flock = `cemaat`.
- *It is done.* (user) = `Tamamlandı.` (*It is done, the debt is paid* = `Tamamlandı, borç ödendi`).
- Funeral pyres (user) = `cenaze ateşleri` (PoI *Funeral Pyres* = `Cenaze Ateşleri`; bare *pyre(s)* = `cenaze ateşi / ateşleri`; not `odun yığını` here).
- Places: the City = `Şehir`; the Castle / High Castle = `Kale` / `Yüksek Kale` (Castle Gate = `Kale Kapısı`; courtyard = `avlu`; chapel = `şapel`; castle guard = `kale muhafızı`); Gatehouse = `Kapı Kulesi`; Barbican (user) = `Sur Kapısı`; main gate = `ana kapı`; Watchtower = `Gözetleme Kulesi`; Guardhouse = `Muhafız Karakolu`; Gallows Square = `İdam Meydanı`; Town Hall = `Belediye Binası`; Academy = `Akademi`; Garden of Learning = `İlim Bahçesi` (the monastery garden; Monastery grounds = `Manastır`); Cathedral = `Katedral`; Redemption Church / Church of Redemption = `Kurtuluş Kilisesi`; Cemetery = `Mezarlık`; Funeral Pyres = `Cenaze Odun Yığınları` (pyre = `odun yığını`, as in All Shall Burn); Plague Houses = `Veba Evleri`; Plague Hospital / Hospital = `Veba Hastanesi` / `Hastane`; Councilman's House = `Meclis Üyesi'nin Evi`; Merchant's House = `Tüccar'ın Evi`; Knight's Estate = `Şövalye'nin Malikânesi` (house = `ev`; manor = `konak`); Smith's Workshop = `Demirci Atölyesi`; Marketplace = `Pazar Yeri`; Western Market = `Batı Pazarı`; Gatehouse Markets = `Kapı Pazarları`; Old Quarter = `Eski Mahalle`; Dead Quarter = `Ölüler Mahallesi`; Old Ruins = `Eski Harabeler` (the Roman ruins = `Roma harabeleri`; the criminals' den = `ini` / `sığınak`); Hideout = `Sığınak`; Refugee Camp = `Sığınmacı Kampı`; Well = `Kuyu`; Poor Houses = `Yoksul Evleri`; slums = `yoksul mahalle`. `[[mt:…]]` tile names are placeholders: copy them unchanged.
- Things and terms: Days remaining = `Kalan gün`; *Adversity Mode* = `Felaket Modu`; *Character Trait Module* = `Karakter Özellikleri modülü`; FINALE = `FİNAL`; destiny hints (*Ask about DESTINY* = `KADER hakkında sor`, *Ask about an ITEM* = `Bir EŞYA hakkında sor`); *favor* = `iyilik`; pardon = `af`; legal documents = `resmî belgeler` (item Legal Document = `Resmî Belge`); loaded dice = `hileli zarlar`; silver (the Smith buys it) = `gümüş`; holy water = `kutsal su`; censer = `buhurdan`; crucifix = `haç`; signet ring = `mühür yüzüğü`; ornamental key = `süslü anahtar`; Ashes of Saint = `Aziz Külleri`; sacrifice (ritual) = `adak` / `kurban`; *the End of Days* = `Kıyamet Günleri`; doomsayers = `kıyamet tellalları`; flagellant = `kendini kırbaçlayan`; apocalypse = `kıyamet`.
- Item names: use `targets/items*/out/` (Sword = `Kılıç`, Rosary = `Tespih`, Herbs = `Şifalı Otlar`, Alcohol = `Alkol`, Doctor's Mask = `Doktor Maskesi`, Rope = `İp`, Dice = `Zarlar`, Garotte = `Boğma Teli`, Spade = `Kürek`, Flail = `Zincirli Gürz`, Lantern = `Fener`, Ladder = `Merdiven`, Food = `Yiyecek`, Toolbox = `Alet Çantası`, Torch = `Meşale`, Medicine = `İlaç`, Holy Water = `Kutsal Su`, Chalice = `Kadeh`, Chainmail = `Zincir Zırh`, Crucifix = `Haç`, Censer = `Buhurdan`, Silver Dagger = `Gümüş Hançer`, Signet Ring = `Mühür Yüzüğü`, Ornamented Key = `Süslü Anahtar`, Ashes of Saint = `Aziz Külleri`, Occult Folio = `Gizli İlimler Kitabı`, Lockpick = `Maymuncuk`). Trade stacks: `Simyacı'nın / Demirci'nin / Kaçakçı'nın / Üçkâğıtçı Tüccar'ın / Sığınmacılar'ın Ticaret destesi` (the Smith's stack `Demirci'nin`, set up with *x2* as written).

## The Brides of Blood and Iron (Kan ve Demirin Gelinleri)
A besieged city, Joan's army on one shore, foreign besiegers on the other. Three women, each a miracle worker who may be the One Foretold. Paths by key: `R` = the Righteous, `H` = the Humble, `W` = the Wise. Name questions answered (user, `review/brides-of-blood-and-iron-questions.md`).
- Title = `Kan ve Demirin Gelinleri` (as in the menu); *blood and iron* = `kan ve demir`; *Iron* (Joan's sign) = `Demir`.
- Player characters, all women: the Righteous = `Erdemli` (noble-born; alt. the Highborn = `Soylu`); the Humble = `Alçakgönüllü` (a commoner; alt. the Meek = `Uysal`, user); the Wise = `Bilge` (called a witch; alt. the Sage = `Arif`, user). First three as in All Shall Burn. The player is a woman: `kadın`, `Azize`, never `adam` or `Aziz`.
- The prophecy: the One Foretold = `Kehanetteki Kadın` (as in All Shall Burn); the bare *the One* = `Kehanetteki Kadın` too (user); Chosen One = `Seçilmiş Kişi`; Destined One (Joan's greeting) = `Kaderi Yazılan`; prophecy = `kehanet`; prophet = `peygamber`, False Prophet = `Sahte Peygamber`; saint (the player) = `azize`, False Saint = `Sahte Azize`; saint (a relic's, unnamed) = `aziz`; miracle worker = `mucize yaratan`; the End of Days = `Kıyamet Günleri`; Judgement = `Yargı`; *All shall burn* = `Her şey yanacak`.
- **Purity here is moral** (your powers grow with good deeds, sink with sin): *pure of heart* = `yüreği temiz`, purity = `temizlik` / `saflık`, virtue = `erdem`, virtuous = `erdemli`. Never `iffet`, `namus` or `bakire`.
- Joan (war leader and prophetess) keeps `Joan`, and the PoI name *Joan of Arc* stays `Joan of Arc` (user); the War Maiden, the Maiden of War and the Maid = `Savaş Kadını` (user). Banner = `sancak` (item Sacred Banner = `Kutsal Sancak`; War Banner = `Savaş Sancağı`).
- Knights: Cruel / Cowardly / Faithless Knight = `Zalim / Korkak / İnançsız Şövalye` (the Faithless Knight is a **woman**, in the Watchtower; the Cruel Knight, a man, is in the castle; the Cowardly Knight, a man, by the Cathedral); Old Knight = `Yaşlı Şövalye` (guards the Bridge); Foreign Knight = `Yabancı Şövalye` (enemy camp).
- Clergy, all different people: Bishop = `Piskopos` (hates Joan; retinue = `yanındakiler`, aide / head attendant = `yardımcı` / `başyardımcı`); Deacon = `Papaz Yardımcısı` (user, not `Diyakoz`; Cathedral); Inquisitor = `Engizisyoncu` (user; his men = `adamları`, his goons = `zorbaları`); Chaplain = `Ordu Rahibi` (user; foreign, enemy camp); Hermit = `Münzevi` (user; a priest living alone by the Spring); Monk = `Keşiş` (teaches in the village); Nuns = `Rahibeler` (*Stranded Nuns* = `Mahsur Kalan Rahibeler`); priest = `rahip`.
- Common folk: Townsmen = `Şehir Halkı`; Fishermen = `Balıkçılar`; Woodcutters = `Oduncular` (the gruff one is the pagan = `putperest`); Village Elder(s) = `Köyün Yaşlısı` / `Köyün Yaşlıları`; villagers = `köylüler`; peasant = `köylü`; Soldiers = `Askerler`; Quartermaster = `Levazımcı` (user); Sappers = `İstihkâmcılar` (user); commoners / common men = `halk` / `sıradan insanlar`; nobles = `soylular`; the meek = `ezilenler`; retinue = `yanındakiler`; the invaders / attackers = `istilacılar` / `saldıranlar`, defenders = `savunanlar`.
- Pilgrim = `Hacı`, Traveling Pilgrim = `Gezgin Hacı`; Angel = `Melek`; the Exotic Trader = `Egzotik Tüccar` (user; short *the Trader* = `Tüccar`); Devil = `Şeytan` (one person here); *devil, devilish beast* = `şeytan`, `şeytani canavar`; familiar (your Dog or Crow) = `yardımcı ruh` (as in All Shall Burn); bandit = `haydut`; apparition / ghost = `hayalet` (PoI `Hayalet`; a woman with the *chalice of flame* = `alevden kadeh`); wraith / revenant = `hortlak`; specter = `hayalet`.
- Address: everyone says `sen`; *my child / child* = `evladım`; *poor girl* = `zavallı kızım`; *kind lady* = `iyi yürekli hanımım`; *Noble One / Humble One / Wise One* (and *Wise Lady*) = `Soylu Kadın / Alçakgönüllü Kadın / Bilge Kadın` (user).
- Places: the Bridge = `Köprü`; the Battlefield = `Savaş Alanı`; the other / far / western shore = `karşı / uzak / batı kıyı`; Cathedral = `Katedral`; Watchtower = `Gözetleme Kulesi`; castle / keep = `kale`; Ruined Fort = `Yıkık Hisar`, River Fort = `Nehir Hisarı` (fort = `hisar`, so it is not the castle); Sacred Spring / Spring = `Kutsal Kaynak` / `Kaynak`; Village = `Köy`; Woodcutters' Camp = `Oduncuların Kampı`; Fishing Boats = `Balıkçı Tekneleri`; Overgrown Path = `Ot Bürümüş Patika`; Dark Tree = `Karanlık Ağaç`; besiegers' / defenders' camp = `kuşatmacıların / savunanların kampı`; field chapel = `sahra şapeli`; well = `kuyu`; siege = `kuşatma`. `[[mt:…]]` tile names are placeholders: copy them unchanged.
- Things: relic = `kutsal emanet`; holy object / item = `kutsal eşya`; destiny = `kader`; fate = `yazgı` (or `kader` where only one of the two appears); the restless dead = `huzursuz ölüler`; crest = `arma`; shrine (small, on the Battlefield) = `küçük tapınak`, temple = `tapınak`; holy symbol = `kutsal simge`; pagan = `putperest`; blessing = `kutsama`; contract (the Trader's) = `sözleşme`; trial = `sınav`; power (yours) = `güç`; item Will-o'-Wisp = `Cin Feneri`, *the Wisp* = `Cin Feneri` too (`Fener` is the Lantern); Crosier = `Piskopos Asası`; Trade stacks: `İnançsız Şövalye'nin / Şehir Halkının / Köylülerin / Oduncuların Ticaret destesi`.
- Also: your followers = `müritler` (user); holy focus = `gücünü topladığın kutsal eşya`; flaming chalice / cup = `alevden kadeh`; amulet = `muska`; revenant (Battlefield) = `hortlak`; *Command X to crumble* = `X'e yıkılmasını buyur`; *As was foretold* = `Kehanette bildirildiği gibi`; *X awaits* = `X seni bekliyor`.
- Also: the deserter (the broken soldier near the Fishermen) = `asker kaçağı`; vision (shown by your power) = `görü`; aura = `aura`; goons, brutes (the Inquisitor's, the Cathedral's) = `zorbalar`; the mocking crowd = `alaycı kalabalık`; one of noble birth = `soylu doğmuş biri`; Saracen = `Arap` (user); *Lords* (of the armies) = `lordlar`.
- Finale terms: champions (your best fighters) = `en seçkin savaşçılar`; zeal, fervor = `coşku` (*holy fervor* = `kutsal coşku`); morale = `moral` (not `maneviyat`); barricades = `barikatlar`; positions = `mevziler`; *fire and brimstone* = `ateş ve kükürt`; the living = `yaşayanlar`; *the veil(s) of time* = `zamanın perdesi`; halo = `hale`; *in awe, awestruck* = `huşu içinde`; *steps forth* = `öne çıkıyor`; *intones the X* = `diyor X ağırbaşlı bir sesle`; *your flock* (the player's) = `topluluğun`; the horned Devil on the river is `Şeytan`, *the beast* = `canavar`; *Blood flows.* = `Kan akıyor.`
- *follow* (a crowd, the dead, you behind someone) = `peşinden gelmek / gitmek`, *others follow* (do the same) = `aynısını yapmak`, *Blood and iron follow you* = `Kan ve demir peşinden geliyor` (user). `izlemek` first reads as watching: only for watching, shadowing someone, or a path.
- `finale.H.4.peace.fail` has a slip in the English (*deaf years* = deaf ears); translate the meaning.
