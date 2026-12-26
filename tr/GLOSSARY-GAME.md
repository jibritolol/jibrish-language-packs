# Türkçe: oyun metni sözlüğü (çevirmenler için)

GLOSSARY.md (arayüz) ve swarm.json (eşya kelimeleri) ile birlikte geçerlidir; oradaki kelimeler aynen kullanılır. "=" İngilizce kalır.

Listelerde "a / b = x / y" sırayla eşleşir; "a, b = x" ikisi de x demektir.

## 1. Biçim: önce bunu oku

- **Eşya, büyü, yetenek, görev adları ve unvanlı kişi adları** Her Kelimesi Büyük yazılır: "Demir Kılıç", "Küçük İyileştirme", "Tüccar Olkan".
  "ve, ile, için" küçük kalır. İngilizcesi küçük harfli eşya adlarında da Büyük yaz (oyun adları parçalardan kurar, hepsi aynı görünsün).
  Yaratık adı İngilizcede küçükse Türkçede de küçük: "gnoll stalker" gnoll iz sürücüsü.
- Cümle içinde sıradan eşya ve yaratık küçük harfle: "bana iki yılan pulu getir". Büyük harfli özel eşya adı cümlede de büyük kalabilir.
- **i/İ, ı/I:** cümle ve ad başındaki i her zaman İ: "İpek", "İhtiyar". Program ilk harfi büyütürken "i"yi "I" yapar; bu yüzden İngilizce büyük harfle
  başlıyorsa sen de büyük başla. İngilizce özel adlardaki I/i değişmez (Innoruuk, Isle).
- Düzeltme işareti yalnızca: zekâ, yadigâr, rüzgâr, dükkân, kâğıt, kâhin, kâşif, hâlâ, kâr.
- Tırnak "..." ; konuşmada kısa çizgi yok. *Yıldızlı* sahne notları: şimdiki/geniş zaman, 3. kişi: *Elf fısıldar.*
- **Sayı:** sayıdan sonra ad tekil: "iki yılan pulu", "#1 kemik". `#1`, `%d`, `%r` gibi kodlara ek takma ("#1. seviye" değil, "Seviye #1"; "#1 seviyesine"
  yerine "Seviye #1 olunca"). Yüzde işareti metinde başa gelir: `#3%` -> `%#3`. Ondalık nokta ve binlik virgül kopyalandığı gibi kalır.

## 2. Ses

- PNJ'ler oyuncuya **sen** der. Oyuncunun yanıtları da kısa ve doğal: "Yaparım.", "Getiririm.", "Bana işini anlat."
- **Siz** yalnızca açıkça resmî konuşanlarda: saray ve senato görevlileri, soylular (Lord, Lady, senatör, elçi), Highbourne'un kibirli bilginleri isteğe bağlı;
  oyuncu bir krala, kraliçeye ya da başrahibe hitap ederken. Bir görev içinde aynı PNJ sen/siz arasında gidip gelmez. Kuşkudaysan sen.
- Türkçede cinsiyet yoktur, oyuncunun cinsiyeti sorun olmaz; yalnız hitaplara dikkat. Kullan: yolcu, yabancı, dostum, evlat, çocuğum, maceracı, genç savaşçı,
  yoldaş, efendim. Kullanma: oğlum, kızım, delikanlı, beyim, hanımım, koçum, aslanım, adamım, bacım.
- Klasik EverQuest tonu: sade, biraz eski, masalsı ama anlaşılır. "Kadim, kudret, lanet, sefer, and, diyar" uygun; ağır Osmanlıca ve bugünün argosu uygun değil.
- İslami/Hristiyan deyimlerden kaçın (inşallah, maşallah, Allah). "Gods!" Tanrılar aşkına! "Bless you" Tanrılar seni korusun. "Damn" Lanet olsun.
- Cüceler: sert, neşeli, halk ağzına yakın ("Hah! İyi iş çıkardın be!"). Gnomlar: parlak, hızlı, teknik. Elfler: zarif, ölçülü. Kara Elfler: soğuk, alaycı.
  Buçukluklar: sıcak, evcimen. Barbarlar: kısa, onurlu. Korsan ve haydutlar: kaba ama küfürsüz.
- **Ogre ve trol bozuk konuşur:** kısa cümle, ek düşer, fiil mastar ya da emir, kendine adıyla ya da "ben" der. "Me go now." Ben şimdi gitmek.
  "Ship no come. Grumgra watch water all night." Gemi gelmemek. Grumgra bütün gece suya bakmak. "You do dis?" Sen bunu yapmak?
  "Bring me sword." Sen bana kılıç getir. Harf bozma (dis, dat) gösterilmez, bozukluk dilbilgisindedir. Her cümlede en az bir bozuk yer yeter; anlaşılır kalsın.
  Gölge şövalyesi, büyücü gibi okumuş troller İngilizcesi düzgünse düzgün konuşur.
- Kertenkele adam, froglok: İngilizcesi bozuksa bozuk; "sss" uzatmaları korunur ("Sssen").

## 3. İngilizce kalanlar ve ekleri

- Kalır: kişi, yer, tanrı, lonca, kabile, halk ve gemi adları (Freeport, Qeynos, Innoruuk, Tunare, Rallos Zek, Deathfist, Pickclaw, Freezeblood, Takish,
  Rallosian, Teir'Dal, Kerran, Khal, Ankexfen, Combine, Stoneguard, Ebon Mask, Dark Ones, Da Bashers), Sir, Lord, Lady.
- Ek **kesme işaretiyle** ayrılır ve **İngilizce okunuşa** uyar: Freeport'a, Freeport'ta, Freeport'un; Qeynos'a, Qeynos'ta, Qeynos'un; Guk'a, Guk'ta, Guk'un;
  Grobb'a, Grobb'da, Grobb'un; Neriak'a, Neriak'ta, Neriak'ın; Oggok'a, Oggok'ta, Oggok'un; Halas'a, Halas'ta, Halas'ın; Fayspires'a, Fayspires'ta, Fayspires'ın;
  Tethelin'e, Tethelin'de, Tethelin'in; Highbourne'a, Highbourne'da, Highbourne'un; Moradhim'e, Moradhim'de, Moradhim'in; Rivervale'e, Rivervale'de, Rivervale'in;
  Klick'Anon'a, Klick'Anon'da, Klick'Anon'un; Tunare'ye, Tunare'nin; Marr'a, Marr'ın; Innoruuk'a, Innoruuk'un; Cazic Thule'a, Cazic Thule'un; Zek'e, Zek'in.
- Ünlüyle biten ada y/n kaynaştırması gelir: Tunaria'ya, Tunaria'nın. Kesmeli adda ikinci kesme sorun değil: S`Tai'ye, D`Eleth'e.
- Okunuşu belirsizse eki ada takma, yanına cins ad koy: "Hazinak köyünde", "Tüccar Kulesh ile konuş", "Lord Solthe adına". Çok işe yarar.
- `{}` oyuncunun adıdır: **asla ek alma.** Hitap olarak kullan ("Hoş geldin, {}.") ya da yalın özne yap. "{}'nin" yok.
- Yön ve yer cins adı çevrilir: the Temple of Marr = Marr Tapınağı, Lake Nerius = Nerius Gölü, River Saren = Saren Nehri, X Inn / Tavern = X Hanı / Meyhanesi,
  X Manor = X Malikânesi, Academy of Arcane Science = Gizem İlimleri Akademisi, Militia = Milis, the Library = Kütüphane, Commonlands gibi bölge adları =.
  Diren's Hold, Paragon Keep, Nightkeep, Surefall Glade, Misty Thicket, Moggok's Gate gibi haritada yazan özel yer adları =.
- X's Y (kişi): X'in Y'si, okunuşa uygun ekle: Teka's Belt = Teka'nın Kemeri, Darkhart's Medallion = Darkhart'ın Madalyonu.

## 4. Eşya adları

- **Bütün ad (w):** Türkçe tamlama serbestçe kullanılır. Niteleyen önce: Cracked Rat Claw = Çatlak Fare Pençesi; Ring of Honor = Onur Yüzüğü;
  Blade of the Wolf = Kurdun Kılıcı / Kurt Kılıcı; Wolf Fang Pendant = Kurt Dişi Kolye; Rusty Iron Sword = Paslı Demir Kılıç (madde eksiz).
  Tekil yaz: Boots = Çizme, Gloves = Eldiven.
- **Takım kelimesi (m) ve "of" (o):** ardından parça EKSİZ gelir ("... Çizme", "... Yüzük"). Yani tamlayan ad YAZMA ("Onur Çizme", "Kaptan Çizme" yanlış);
  parçayı **sıfat gibi** niteleyen biçim yaz. Tek biçim, `|` yok, Büyük harfle:
  1. sıfat ya da ortaç: Sturdy Sağlam, Majestic Görkemli, Ancient Kadim, Woven Dokuma, Oppressive Ezici, Tempered Su Verilmiş, Spellbreaker Büyü Bozan.
  2. madde yalın: Woolen Yün, Obsidian Obsidiyen, Wolf Hide Kurt Derisi, Whale Hide Balina Derisi, Worm Silk Solucan İpeği, Bone Kemik.
  3. -li/-lı/-lu/-lü: of Honor Onurlu, of Might Kudretli, of Fire Alevli, of Wisdom Bilgelik Yüklü, Shadowscale Gölge Pullu, Moss Covered Yosun Kaplı,
     Ruby Studded Yakut Kakmalı, of Stone Taş Gibi, of the Whistling Wind Islık Çalan Rüzgârlı.
  4. sahibi olan bir kişi, unvan, tanrı, topluluk: **X Armalı**: Captain's Kaptan Armalı, Defender's Savunucu Armalı, Grug's Grug Armalı, Templar's Tapınakçı Armalı,
     of the Archer Okçu Armalı, of the Prophet Kâhin Armalı, of the Silent Fist Silent Fist Armalı. Başka bir yol arama; hep bu.
  5. yapan halk: Elven Elf İşi, Dwarven Cüce İşi, Froglok Froglok İşi, Gnomish Gnom İşi. Özel halk adı yalın: Takish, Rallosian, Thulian.
- "Pattern" Şablonu (Tunik Şablonu), "Mold" Kalıbı, "Mix/Mixture" Karışımı, "Potion" İksiri, "Kit" Takımı: bunlar w içinde ek alır.
- Uzunluk: İngilizcenin en çok iki katı.

ear (body) = kulak · fang = diş · tooth = diş · tusk = uzun diş · claw, talon = pençe · paw = pati · pelt, fur = post, kürk · hide = deri · scale = pul
bone / skull = kemik / kafatası · leg = bacak · wing = kanat · tail = kuyruk · feather = tüy · eye / heart = göz / yürek · shell = kabuk · carapace = sırt kabuğu
chitin = kitin · stinger = iğne · sac / gland = kese / bez · fin / horn = yüzgeç / boynuz · beak / mandible = gaga / çene · blood / slime = kan / balçık · meat = et
dust / pile, heap, mound = toz / yığın · pinch = tutam · shard = kırık (parça) · fragment, piece = parça · gem / crystal = değerli taş / kristal
stone / ore = taş / cevher · bar / block = külçe / blok · coil / wire = bobin / tel · thread / cord = iplik / ip · cloth / swatch = kumaş / kumaş parçası
mold / pattern = kalıp / şablon · band (ring) / hoop = halka / çember · bangle = bilezik · charm, talisman = tılsım · trinket, bauble = biblo
stud = küpe (takı); çivi (zırh) · orb / rod = küre / çubuk · crook = çoban asası · scepter = kraliyet asası · maul = balyoz · cleaver = satır
sickle, kama (weapon) = orak · scythe = tırpan · harpoon = zıpkın · edge (silah adı) = kılıç · point = uç · chestguard = göğüs siperi · legplates = bacak zırhı
wraps / collar = sargı / yaka (zırh), tasma (hayvan) · scarf = atkı · shroud = kefen · garb, raiment = kıyafet · habit = keşiş cüppesi · uniform = üniforma
mail / armor = örme zırh / zırh · sleeves / shoulder = kolluk / omuzluk · drum / lute / flute = davul / lavta / flüt · quiver / arrow = sadak / ok
potion / elixir = iksir / eliksir · draught, tonic = şerbet, tonik · mixture, mix / salve = karışım / merhem · vial, flask / jar = şişe / kavanoz
tome / book = cilt / kitap · scroll / page = parşömen / sayfa · note / letter = not / mektup · journal, diary = günlük · key / token = anahtar / jeton
insignia, emblem = nişan / arma · symbol / sigil = sembol / mühür · rune / glyph = rün / glif · bag / sack / chest = torba / çuval / sandık · recipe = tarif
bread / pie / ale = ekmek / turta / bira · rations = kumanya · leaf / root = yaprak / kök · bark / branch = ağaç kabuğu / dal · essence / soul = öz / ruh
plushie = peluş

Nitelikler: Frayed Saçaklanmış; Sturdy Sağlam; Ornate Süslü; Pristine El Değmemiş; Flawless Kusursuz; Intact Bütün; Fine Kaliteli; Superior Üstün;
Cracked Çatlak; Chipped Kırık Uçlu; Broken Kırık; Worn Yıpranmış; Rusty Paslı; Corroded Aşınmış; Tattered / Torn Yırtık; Ruined Harap; Shriveled Buruşuk; Tarnished Kararmış;
Polished Cilalı; Sharp Keskin; Spiked Dikenli; Crude Kaba; Etched İşlemeli; Engraved Oymalı; Runed / Runic Rünlü; Glowing Parlayan; Heroic Kahraman (Heroic X = Kahraman X);
Primal İlkel; Ancient Kadim; Old Eski; Twisted Çarpık; Stained Lekeli; Rotting Çürüyen; Frozen Donmuş; Enchanted Efsunlu; Magical Büyülü.
Erdemler: Might Kudret; Wit Zekâ; Insight Sezgi; Grace Zarafet; Faith İnanç; Malice Garez; Harmony Ahenk; Radiance Işıltı; Brilliance Parlaklık; Valor Yiğitlik; Virtue Erdem;
Fury Hiddet; Fortitude Metanet; Purity Saflık; Clarity Berraklık; Honor Onur; Vigor Dinçlik; Strife Kavga; Dismay Dehşet; Havoc Yıkım; Endurance Sebat; Protection Koruma.

## 5. Büyü ve yetenek adları (s)

Kısa, doğal tamlama ya da ad; Her Kelime Büyük. "X of Y" = Y X'i: Touch of Death Ölüm Dokunuşu. Fiil adları mastar değil ad: Endure Fire Ateşe Dayanma, Resist Poison Zehre Direnç,
Summon X X Çağırma, Cure X X Tedavisi, Drain X X Emme. `+`, sayılar, I-V, (34), "(C)" aynen. Deneme adları (Air Nuke Level 21, ENC Heal Level 45) da çevrilir: "Hava Nuke Seviye 21".

Minor / Lesser = Küçük / Alt · Greater / Superior = Büyük / Üstün · Major = Ulu · Ascended X / Mythic X = Yücelmiş X / Efsanevi X
Group X = Grup X'i (Grup İyileştirmesi) · Ancient X = Kadim X · Ward / Warding = Koruma · Aura = Aura · Shield / Barrier = Kalkan / Bariyer
Shell / Bulwark = Kabuk / Siper · Aegis / Guard = Egis / Muhafaza · Veil / Cloak = Tül / Pelerin · Skin (Stoneskin) = Deri (Taş Deri) · Armor / Coat = Zırh / Kaplama
Strike / Blow = Vuruş / Darbe · Bolt / Arrow = Ok (Ateş Oku) · Blast / Burst = Patlama / İnfilak · Shock / Nova = Şok / Nova · Slash / Cleave = Kesiş / Yarma
Bash / Crush = Çarpma / Ezme · Kick / Punch = Tekme / Yumruk · Backstab = Sırttan Bıçaklama · Assault / Clash = Saldırı / Çarpışma · Flurry / Barrage = Sağanak / Yaylım
Shot / Spray = Atış / Püskürtme · Taunt / Ridicule = Kışkırtma / Alay · Stance / Form = Duruş / Biçim · Root / Snare = Kökleme / Yavaşlatma · Mend, Mending = Onarım
Heal, Healing = İyileştirme · Aid / Boon = Yardım / Lütuf · Blessing / Covenant = Kutsama / Ahit · Chant / Hymn = Ezgi / İlahi · Anthem / Song = Marş / Şarkı
Ballad / Verse = Balat / Dize · Dirge / Lull = Ağıt / Ninni · Curse / Hex = Lanet / Uğursuzluk · Bane (Undead Bane) = Belası (Ölümsüz Belası)
Affliction / Ailment = Istırap / Rahatsızlık · Malady / Disease = İllet / Hastalık · Poison / Venom = Zehir / Ağu · Plague / Blight = Veba / Kıran
Decay / Doom = Çürüme / Kıyamet · Death / Undead = Ölüm / Ölümsüz · Drain / Siphon / Tap = Emme / Sömürme / Emiş · Life Tap = Can Emişi
Touch / Grasp = Dokunuş / Kavrayış · Hand / Fingers = El / Parmaklar · Embrace / Kiss = Kucak / Öpücük · Bite / Breath = Isırık / Nefes · Gaze / Visage = Bakış / Çehre
Scream = Çığlık · Storm / Tempest = Fırtına / Bora · Wave / Tide = Dalga / Gelgit · Frost / Ice, Icy = Ayaz / Buz · Chill / Freezing = Ürperti / Dondurucu
Fire / Flame / Inferno = Ateş / Alev / Cehennem · Burning / Searing = Yakıcı / Kavurucu · Lightning / Static = Yıldırım / Statik · Mist / Wind = Sis / Rüzgâr
Mark / Brand = İşaret / Damga · Rune / Glyph = Rün / Glif · Pulse / Infusion = Nabız / Aşılama · Pact / Bond = Pakt / Bağ
Gate / Portal / Return to X = Geçit / Portal / X Dönüşü · Passage / Circle = Geçiş / Çember · Escape / Evac = Kaçış · Charm = Cezbetme
Mesmerize / Fear = Büyüleme / Korku · Illusion: X / Glamour: X = İllüzyon: X / Görüntü: X · Summon: X = Çağır: X · Elemental / Elementalkin = Elemental / Elemental Soyu
Familiar / Companion = Büyü Dostu / Yoldaş · Totem / Pillar = Totem / Sütun · Contraption / Knack = Aygıt / Marifet · Mastery / Defense = Ustalık / Savunma
Fury / Vengeance = Hiddet / İntikam · Might / Strength = Kudret / Kuvvet · Swarming X = X Sürüsü · Cocktail / Mix = Kokteyl / Karışım

## 6. Sınıf, ırk, stat, hasar

- Sınıf, ırk, stat: GLOSSARY.md. Cümlede küçük harf: "bir kolcu", "kara elf". Sınıf kısaltmaları (WAR, NEC, ENC, (WIZ)) =. Priest (PNJ) da rahip; mage büyücü; sorcerer sihirbaz;
  warlock kara büyücü; witch cadı; assassin suikastçı; knight şövalye. Erudite çoğulu Erudite'lar; insan, elf, trol, ogre çoğulu sıradan ekle (ogreler).
- blunt ezici, pierce delici, slash kesici, fire ateş, cold soğuk, lightning yıldırım, arcane gizem, poison zehir, disease hastalık. BÜYÜK yazılmışsa büyük: EZİCİ, DELİCİ, KESİCİ, GİZEM.
- HP, AC, XP, DoT, HoT, PoT, AoE, SoW, proc, buff, debuff, nuke, pet =. "Power" her zaman güç, "Strength" her zaman kuvvet, "Might" kudret.
- hit points HP; power güç; per tic her tikte; damage hasar; damage shield hasar kalkanı; hate nefret; resist direnç; range menzil; cast büyü süresi; recast bekleme; self kendin;
  target hedef; single target tek hedef; group grup; duration süre; NO TRADE takas edilemez; No Rent geçici; bind point dönüş noktası; caster büyüyü yapan; undead ölümsüz.

## 7. Yaratıklar ve PNJ unvanları (c)

- Yaratık: niteleyen önce, küçük harf: rabid black bat = kuduz kara yarasa; Freezeblood hoarder = Freezeblood istifçisi; orc marauder = ork yağmacısı; fire giant mage = ateş devi büyücü.
  Türün görevlisi tamlamayla (ork + yağmacı = ork yağmacısı), sıfat yalın (yaşlı ork).
- Unvan + ad: unvan önce, adın kendisi kalır: Guard Lyson = Muhafız Lyson; Captain X = Kaptan X. X the Wise = Bilge X. "Lord X, Sir X, Lady X" =.
- Cinsiyet eki yok; bir unvan iki cins için de aynı. Yalnız şunlar ayrı: king/queen kral/kraliçe, prince/princess prens/prenses, priest/priestess rahip/rahibe, brother/sister birader/bacı (yalnız unvan),
  sorceress, witch büyücü kadın, cadı; huntress avcı; waitress garson; duke/duchess dük/düşes; father/mother peder/ana.
- Oyuna adın ilk 24 baytı gider, ç ğ ı ö ş ü iki bayttır: unvanı kısa tut, kişinin adı kesilmesin.

Guard / Guardian = Muhafız / Koruyucu · Merchant / Grocer = Tüccar / Bakkal · Smithy, Smith, Blacksmith = Demirci · Armorer, Armorsmith = Zırhçı · Weaponsmith = Silahçı
Shieldsmith, Shieldmaker = Kalkancı · Bowyer = Yaycı · Tailor, Seamster, Seamstress = Terzi · Jeweler / Banker = Kuyumcu / Bankacı · Spiritmaster = Ruh Ustası
Coachman, Coachwoman = Arabacı · Waysender = Yol Açan · Fisherman / Tacklemaster = Balıkçı / Olta Ustası · Pole Merchant = Olta Tüccarı
Bouncer / Barkeep = Fedai / Meyhaneci · Innkeep, Innkeeper = Hancı · Deputy / Sheriff = Vekil / Şerif · Elder = İhtiyar
Captain / Commander = Kaptan (muhafız ve gemi, hep) / Komutan · Lieutenant / Sergeant = Teğmen / Çavuş · Colonel / General / Corporal = Albay / General / Onbaşı
Soldier / Footman = Asker / Piyade · Watchman, Sentinel, Sentry = Nöbetçi · Watcher, Lookout = Gözcü · Keeper / Gatekeeper = Bekçi / Kapı Bekçisi
Warden, Warder = Gardiyan · Scout / Hunter, Huntsman = İzci / Avcı · Archer / Crossbowman = Okçu / Arbaletçi · Knight / Squire = Şövalye / Silahtar
Crusader / Dragoon = Haçlı / Süvari · Champion / Defender = Şampiyon / Savunucu · Protector / Slayer = Hami / Kıyıcı · Master / Guildmaster = Usta / Lonca Lideri
Apprentice, Trainee = Çırak · Initiate / Acolyte = Mürit / Rahip Çömezi · Adept / Paragon = Üstat / Timsal · Bishop / Archon = Piskopos / Arkon
Prophet, Oracle, Seer = Kâhin · Mystic / Hierophant = Mistik / Hiyerofant · Sage / Scholar = Bilge / Bilgin · Healer / Witchdoctor = Şifacı / Büyücü Hekim
Chemist / Engineer = Kimyager / Mühendis · Farmer / Miner = Çiftçi / Madenci · Carpenter / Stonemason = Marangoz / Taşçı · Servant / Assistant = Hizmetkâr / Yardımcı
Overseer, Foreman = Ustabaşı · Dockmaster / Stablemaster = İskele Amiri / Ahırcı · Quartermaster / Provisioner = Levazımcı / Erzakçı
Advisor, Councilor / Senator = Danışman / Senatör · Ambassador / Agent = Elçi / Ajan · Warlord / Chief = Savaş Lordu / Şef · Scribe / Historian = Kâtip / Tarihçi
Professor / Student = Profesör / Öğrenci · Trainer / Weaver = Eğitmen / Dokumacı · Thug / Bandit / Thief = Kabadayı / Haydut / Hırsız
Raider / Marauder / Reaver = Akıncı / Yağmacı / Talancı · Assassin / Minion = Suikastçı / Uşak · Brute / Basher = Zorba / Ezici
goblin, hobgoblin, gnoll, aviak, froglok, kobold, treant, kappa, wyrm, golem = aynen · centaur / minotaur / harpy = sentor / minotor / harpi
orc / troll / ogre / giant = ork / trol / ogre / dev · dragon / drake = ejderha / ejder · griffon / unicorn = grifon / tekboynuz
skeleton / zombie / mummy = iskelet / zombi / mumya · ghoul / wraith = gulyabani / tayf · ghost, phantom / specter = hayalet / hortlak
shade / revenant = gölge / hortlamış · wisp / gargoyle / cyclops = hayalet ışık / gargoyl / tepegöz
lizardman / ratman / fungusman = kertenkele adam / fare adam / mantar adam · worg / wolf / bear = worg / kurt / ayı
boar / badger / cub, pup = yaban domuzu / porsuk / yavru · gator / basilisk / cobra = timsah / basilisk / kobra · beetle / ant / wasp = böcek / karınca / yaban arısı
spider / widow / scorpion = örümcek / karadul / akrep · eel / crab / shark = yılan balığı / yengeç / köpekbalığı · rat / bat / raven = fare / yarasa / kuzgun
grub / hatchling / spiderling = kurtçuk / yavru / yavru örümcek · clockwork (creature) = kurmalı makine (kurmalı fare) · construct / dummy = yapı / kukla
stalker / prowler = iz sürücü / sinsi · faerie / pixie = peri

Sıfatlar: rabid kuduz, diseased hastalıklı, plagued vebalı, decaying çürüyen, enraged öfkeli, young genç, elite seçkin, high yüksek (High Priest başrahip), arch- baş, lost kayıp,
undead ölümsüz, cursed lanetli, wandering gezgin, fungal mantarlı, corroded aşınmış, spectral hayalet.

## 8. Hazır cümleler: eşya açıklamaları

- A merchant will pay for it. = Bir tüccar buna para verir. (them: bunlara)
- This scroll will allow you to learn / scribe X. = Bu parşömen sana X büyüsünü öğretir. | This allows you to scribe X into your spell book. = Bununla X büyüsünü büyü kitabına yazabilirsin.
  (X yalın kalır, ek "büyüsünü"ye gelir. Büyü değilse "yeteneğini".)
- It holds / carries a greater X enchantment. = Üzerinde büyük bir X efsunu var. | An X enchantment has been laid upon it. = Üzerine bir X efsunu yapılmış.
  Dereceler: minor küçük, lesser zayıf, (yok) bir, greater büyük, potent kuvvetli: "Üzerinde zayıf bir çeviklik efsunu var."
- Procs #1-#2 fire damage, a #3% chance each hit. = Proc: #1-#2 ateş hasarı, her vuruşta %#3 ihtimal.
- Procs a #1-#2 point poison DoT = Proc: #1-#2 puanlık zehir DoT'u. | Procs a Lifetap. = Proc: can emişi.
- Raid gear of the X instance, as strong as Y. = X baskın alanından ekipman; Y kadar güçlü. | Heroic X's version of Y, as strong as level #1 raid gear. = Y, Kahraman X sürümü; seviye #1 baskın ekipmanı kadar güçlü.
- Resisted by AR = AR ile direnilir | Level #1 - Single target X = Seviye #1 - Tek hedefe X | Range: = Menzil: | NEC Pet Summon = NEC pet çağırma
- A magical ring = Büyülü bir yüzük | A pair of boots of heavy chain links. = Ağır zincir halkalarından bir çift çizme. | A chain boots of master craftsmanship, of the X armor a bard wears. = Ozanların giydiği X zırhından, usta işi zincir çizme.
- forged of X = X'ten dövülmüş | sewn of X = X'ten dikilmiş | stitched from tanned leather = tabaklanmış deriden dikilmiş | crafted = yapılmış, işlenmiş | plate levha, chain zincir, scale pullu, banded şeritli.
- They are said to have been taken from X. = X'ten alındığı söylenir. | Once the property of X. = Bir zamanlar X'e aitti. (X'in eki belirsizse: "Eski sahibi: X.") | They bear the mark of X. = X damgasını taşır.
- A master craftsman's pattern for a X = X için usta zanaatkâr şablonu | a master craftsman's modifier: = Usta zanaatkâr düzenleyicisi:
- Tekil kullan: "They hold..." çizme için de "Üzerinde ... var."

## 9. Görev rehberi, günlük, etiketler

Emir kipi, sen; nokta korunur. Yer önce, fiil sonda. Kişiye ek takmak yerine unvanı öne al ve edat kullan.
- Speak with X. = X ile konuş. | Go to X / See X. = X ile görüş. | Return to X. = X yanına dön. | Find X in Y. = Y içinde X adlı kişiyi bul (yer doğalsa Y'de).
- Collect / Get / Take A from B (kişi). = B adlı kişiden A al. (yaratık) = B'lerden A topla: "Çürüyen farelerden çürüyen fare kemiği topla."
- Bring / Take A to X. = X için A götür. Konuşan kendisi istiyorsa: Bana A getir. | Give A to X. = A'yı ver: X. Kısa ve doğal olanı seç: "Bakkal Olkan'a ... götür" okunuş belliyse en iyisidir.
- Show A to X. = X'e A göster. | Buy A from X. = X'ten A satın al. | Kill / Slay X. = X öldür (belirli: X'i öldür). | Return to me at level 10. = Seviye 10 olunca bana dön.
- "#1 XP, eşya, eşya": XP ve sıra aynen, eşyalar oyundaki adıyla. "..." ile kesilen satır "..." ile kesik kalır.
- north kuzey, south güney, east doğu, west batı, north-west kuzeybatı, south-west güneybatı: "Grobb'un kuzeybatısında".
- Harita etiketleri ad olarak, noktasız: camp Kamp, raid Baskın, ruins Harabe, bridge Köprü, tower Kule, cave Mağara, mine Maden, dock İskele, stable Ahır, inn Han, graveyard Mezarlık,
  "Lizardmen (Moggok's Gate)" Kertenkele Adamlar (Moggok's Gate), East X = Doğu X.
- Görev adı: kısa ad öbeği, Her Kelime Büyük: The Trials = Sınavlar; Gifts for Freeport = Freeport'a Hediyeler.
- Hizip: özel ad =; düz kelimeler çevrilir: Ring of Blades = Kılıçlar Çemberi, Red Ants = Kızıl Karıncalar.
- Hizmet sözleri: Welcome = Hoş geldin; Farewell = Yolun açık olsun; Well done = Aferin / İyi iş; Safe travels = Yolun açık olsun; coach araba; tunar =; trade road ticaret yolu; reward ödül.
