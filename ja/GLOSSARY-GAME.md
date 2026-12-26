# 日本語 用語集：呪文・アイテム・クエスト・NPC

Adds to GLOSSARY.md (the interface's words, which stand). Gear nouns, gems, metals, materials: `swarm.json`, exactly those. One English word = one Japanese word.

## Form

- Digits, `%`, `+`, `()`, `/`, `#1`, `{}` are half-width. Japanese punctuation is full-width: 。、：！？「」. No space between Japanese and Latin letters or digits: `Qeynosの衛兵`, `Lv50`. `...` stays three dots only at the end of a cut line; elsewhere `……`.
- Width counts double: an NPC or journal line has room for 217 = about 108 Japanese characters; a player's answer 62 = 31 characters. Aim at half the English character count. Drop subjects and pronouns; do not pad.
- Everyday kanji only (常用漢字 and those used below). No furigana, no emoji, no half-width kana, no 〜 or ♪.
- Never write エロ- for Ero-: Erollisi stays in Latin letters, Erollite is イロライト.

## (a) Voice

- Narration, signs, long help, item descriptions: です/ます. Terse descriptions may end in a noun (`魔法の指輪。`). Labels, names, titles, masteries, map labels: a noun, no 。.
- Journal and quest guide lines: dictionary-form verb (`商人Ohaalと話す。`, titles translated), with 。 where the English has a full stop.
- What the player says, picks, asks: short です/ます or a plain noun, no 私/俺/僕, no わ/ぜ/ぞ: `引き受けます。` `お断りします。` `赤い点の薬` `どういう意味ですか？`

| Speaker | Manner | "you" (better left out) |
| --- | --- | --- |
| ordinary townsfolk, guards, merchants, trainers | です/ます, plain and direct | あなた |
| friendly trainer or veteran, halfling, gnome | だよ/だね/さ; gnomes bright and quick | 君、あんた |
| dwarf, barbarian, gruff soldier, thug | だ/ぞ/な, short; no invented dialect | お前、あんた |
| noble, elf of rank, high priest, paladin | courtly です/ます or である: 〜してほしい、感謝する | そなた、貴殿 |
| dark elf, necromancer, shadowknight, villain | cold だ/である, scornful | お前、貴様 (enemies only) |
| old sage, elder | じゃ/のう sparingly, only for the plainly old | お主 |
| dragon, god, spirit | solemn である/〜せよ | 汝 |

- Formal exceptions that always use です/ます or honorifics: bankers, coachmen, scribes, letters (`拝啓` is too much; use です/ます), town criers.
- Ogres and trolls: drop particles, short sentences, commas, plain verbs; the speaker names itself or says オレ (male only): `船？ 船、来ない。Grumgra、ずっと水、見てた。` Kanji stay ordinary; no all-katakana lines. A player's broken line has no pronoun: `道、わからない。`
- The player's sex and race are unknown: no 彼/彼女, 兄ちゃん, お嬢さん, 坊や, 〜君. Use あなた, 旅の方, 冒険者, 若き者 (child), 友よ (friend), or nothing. Do not translate he/she of an NPC as 彼/彼女 if the name or あの人/奴 will do.
- `{}`: bare before a comma (`{}、よく来た。`); {}さん from shopkeepers, {}殿 from knights and nobles. Never {}様, {}君, {}ちゃん. A particle may follow it directly.
- Welcome ようこそ / farewell 気をつけて / well done よくやった、お見事です / at no charge 無料で / when you are ready 準備ができたら / training 訓練 / token 証 / the path 道.
- No coarse words. `*He laughs.*` asterisks stay, inside: plain verb (`*笑う*`).

## (b) What stays in English letters

- Names of people, places, gods, guilds, houses, tribes, clans, and the peoples named after them: Freeport, Qeynos, Tunare, Marr, Rallos Zek, Rallosian, Takish, Nasehir, Taksehir, Kerran, Khal, Teir'Dal, Freezeblood, Deathfist, Pickclaw, Hatebone, Frosteye, Snowfist, Darkpaw, Craknek, Akessan, Voxite, Welahi-Nai, Craft Keepers, Gate Callers, Dark Ones, Da Bashers, Shining Shield, Ebon Mask, Stoneguard, Silent Fist, Wolves of the North, Junk Mongers.
- Particles follow with no space; 's becomes の: `Zargulの硬貨`, `Freeportへ`, `Tunareの印`. X of Y: `Yの X` without a space. Plural -s of a people is dropped: Kerrans Kerran族. A tribe before a creature: `Freezebloodゴブリン`, before a role: `Deathfistの偵察兵`.
- A type noun joined to a name is translated: Grobb Village Grobb村, River Saren Saren川, Lake Nerius Nerius湖, Mount X X山, X Inn 宿屋X, X Tavern 酒場X, X Manor X邸, X Prison X監獄, Temple of X X神殿, Church of X X教会, Tomb of Kings and other zones of plain words: English (Dead Hills, Plane of Sky, Kings' Rest, Unkempt Glade, Burial Mounds, Isle of Dread).
- Institutions of plain words are translated: Academy of Arcane Science 秘術学院, College of High Magic 高等魔術院, Alchemist's Guild 錬金術師ギルド, Militia (House) 民兵団(本部), the Watch 警備隊, School of Arms 武術学校, Lodge of the Dead 死者の館, Court of X Xの宮廷, the Library 図書館, the Arena 闘技場, Trade Road 交易路.
- Factions of plain words are translated (Ring of Blades 刃の輪, Citizens of X X市民, Undead of X Xのアンデッド, Goblins of X Xゴブリン); one with a proper or coined name stays.
- Invented one-word names stay (Gulpjaw, Bedlam). Spell or item names after a person: `Yalgimaの炎`. EverQuest, Norrath, tunar (Tunar), XP, AC, HP, CM, DoT, HoT, PoT, AoE, `(C)`, F3 stay. Combine (the old empire) is コンバイン in item names alone; Combine Steel 合成鋼.

## (c) Spell and ability names

Build: 〔の-word or kanji〕＋noun, few katakana in a row: Fire Strike 炎のストライク, Acid Blast 酸のブラスト, Arctic Aura 極寒のオーラ. `+` and I-V are copied. `Level 36` in a name is `Lv36`. Test codes (ENC, ALC, GA, GM) stay. No 。 in names. In a sentence a spell name stands in 「」.

| English | 日本語 | English | 日本語 |
| --- | --- | --- | --- |
| Minor / Lesser / Greater | マイナー / レッサー / グレーター | Superior / Major / Grand | スーペリア / メジャー / グランド |
| Ascended X | 覚醒：X | Mythic X / Group X | 神話：X / グループX |
| Summon: / Illusion: / Glamour: | 召喚： / 幻影： / 幻惑： | Return to X / Passage to X | X帰還 / Xへの道 |
| X Gate / X Portal, Port | Xゲート / Xポータル | Ring / Circle of X | Xの環 / Xの円陣 |
| Evacuation / Escape / Succor | 緊急退避 / 脱出 / 救難 | Ward, Warding | 守り |
| Barrier / Bulwark / Bastion | 障壁 / 防塁 / 砦 | Aegis / Guard / Defense | イージス / 防御 / 防衛 |
| Shield / Shell / Armor | 盾 / 殻 / 鎧 | -skin / -coat / Mantle | 〜の肌 / 〜の衣 / マント |
| Veil / Cloak / Shroud | ヴェール / 外套 / 帳 | Aura / Field | オーラ / 力場 |
| Totem / Pillar / Tower | トーテム / 柱 / 塔 | Mark / Brand / Seal | 印 / 烙印 / 封印 |
| Rune / Glyph / Sigil | ルーン / グリフ / 紋章 | Pact / Covenant / Bond | 契約 / 盟約 / 絆 |
| Strike / Blow / Clash | ストライク / 打撃 / 激突 | Bolt / Blast / Burst | ボルト / ブラスト / バースト |
| Shock / Nuke / Nova | ショック / ニューク / ノヴァ | Slash / Cleave / Crush | スラッシュ / 両断 / 粉砕 |
| Kick / Punch / Bash | キック / パンチ / バッシュ | Backstab / Shot / Arrow | バックスタブ / ショット / 矢 |
| Assault / Flurry / Barrage | 強襲 / 連撃 / 乱打 | Taunt / Goading / Ridicule | 挑発 / 煽り / 嘲笑 |
| Shout / Scream / Howl / Roar | 叫び / 悲鳴 / 遠吠え / 咆哮 | Stance / Form / Visage | 構え / 形態 / 面影 |
| Fury / Rage / Wrath / Frenzy | 猛怒 / 激怒 / 憤怒 / 狂乱 | Storm / Tempest / Maelstrom | 嵐 / 暴風雨 / 大渦 |
| Wind / Gale / Vortex | 風 / 疾風 / 渦 | Fire / Flame / Inferno | 炎 / 火炎 / 業火 |
| Burning / Blazing / Searing | 燃える / 燃え盛る / 焼けつく | Fiery / Lava / Ember | 灼熱の / 溶岩 / 残り火 |
| Ice, Icy / Frost / Chill | 氷の / 霜 / 冷え | Freezing / Frozen / Glacial | 凍てつく / 凍った / 氷河の |
| Lightning / Thunder / Static | 雷 / 雷鳴 / 静電気 | Earth / Air / Water | 大地 / 大気 / 水 |
| Arcane / Divine / Holy, Sacred | 秘術 / 神聖な / 聖なる | Spirit / Spiritual / Soul | 精霊 / 霊的な / 魂 |
| Death / Doom / Bane | 死 / 破滅 / 天敵 | Life / Health / Vital | 生命 / 健康 / 活力 |
| Heal, Healing / Mend, Mending | ヒール / 治癒 | Renewal / Recovery / Regeneration | 再生 / 回復 / 自然回復 |
| Salve / Antidote / Cure | 軟膏 / 解毒剤 / 治療 | Purity / Purify / Cleanse | 清浄 / 浄化 / 清め |
| Tap / Drain / Siphon | タップ / ドレイン / 吸引 | Absorb / Consume / Endure / Resist | 吸収 / 消費 / 耐える力 / 抵抗 |
| Poison / Venom / Toxic, -ity | 毒 / 猛毒 / 毒性 | Disease / Plague / Blight | 病気 / 疫病 / 枯死 |
| Affliction / Ailment / Malady | 苦患 / 不調 / 病 | Curse, Cursed / Hex | 呪い、呪われた / 呪詛 |
| Decay / Rot / Virulent | 腐朽 / 腐敗 / 悪性の | Pain / Agony / Torment | 痛み / 苦悶 / 責め苦 |
| Acid / Acidic / Corrosive / Caustic | 酸 / 酸性 / 腐食 / 苛性 | Mixture / Mix Potion / Cocktail | 混合液 / 混合薬 / カクテル |
| Potion / Draught / Distillation | ポーション / 飲み薬 / 蒸留 | Snare / Root(s) / Hold | スネア / 根縛り / 束縛 |
| Grasp / Clutch / Embrace | 握り / 鷲づかみ / 抱擁 | Touch / Kiss / Hand / Fingers | タッチ / 口づけ / 手 / 指 |
| Breath / Bite / Gaze / Glare | 吐息 / 噛みつき / 凝視 / 睨み | Mind / Mental / Thought | 精神 / 精神の / 思考 |
| Charm / Entrancing / Mesmerize | 魅了 / 陶酔の / 催眠 | Focus / Intent / Clarity | 集中 / 意志 / 明晰 |
| Blessing / Boon / Gift / Favor | 祝福 / 恩恵 / 贈り物 / 加護 | Grace / Faith / Valor / Hope | 気品 / 信仰 / 武勇 / 希望 |
| Might / Strength / Power / Force | 剛力 / 力 / パワー / 力 | Quick / Nimble / Haste | 素早い / 軽快な / ヘイスト |
| Anthem / Hymn / Chant / Song | 頌歌 / 賛歌 / 詠唱歌 / 歌 | Ballad / Verse(s) / Dirge / Jig | バラード / 詩 / 挽歌 / ジグ |
| Swarm, Swarming / Familiar / Pet | 群れ、群がる / 使い魔 / ペット | Elemental / -ing / -kin | エレメンタル / エレメンタルの子 / エレメンタル族 |
| Contraption / Animation / Construct | からくり / 動く像 / 構造体 | Mastery / Knack / Skill | マスタリー / コツ / スキル |
| Enduring / Perfect / Critical | 持続する / 完全な / クリティカル | Epic / Heroic / Primal | エピック / 英雄の / 原初の |
| Pulse / Wave / Tide / Surge | 脈動 / 波 / 潮 / うねり | Shadow / Umbral / Dark | 影 / 本影の / 闇 |

## (d) Classes, races, stats, damage

Classes, races and stats: GLOSSARY.md, also in titles (Warrior Fergi ウォリアーFergi). Totemcaller トーテムコーラー. fae/fairy/faerie フェアリー, Minotaur ミノタウロス, Satyr サテュロス, Ratman ラットマン, Lizardman リザードマン, Fungusman キノコ人, Wisp ウィスプ, Centaur ケンタウロス.
fire 炎, cold 冷気, lightning 雷, arcane 秘術, poison 毒, disease 病気; slashing 斬撃, piercing 刺突, blunt/crushing 打撃. armor (stat) 防御力 (AC stays AC). health: HP before regeneration (HPの自然回復), 体力 as an enchantment. power パワー. resist 耐性, regeneration 自然回復, haste ヘイスト, damage shield ダメージシールド, proc 発動 (verb) / Proc (label), hate ヘイト, per tic ティックごとに, lifetap ライフタップ, bind point バインド地点, instance インスタンス, faction 派閥 (standing 評価).

## (e) Items beyond swarm.json

Order: owner の, quality, material の, creature の, thing: Cracked Rat Claw ひび割れたネズミの爪; ruined bat wing 傷んだコウモリの翼.
**`m` words (a set, before any piece)** must let a kanji noun or a katakana one follow, so end them in の, な, or a verb form (た, る): Woolen 羊毛の, Captain's 隊長の, Banded バンデッドの, Cracked ひび割れた, Etheric エーテルの, Batwing コウモリの翼の. **`o` words** the same: of Honor 名誉の, of the Archer 射手の, of Wailing Winds 嘆きの風の.
Ascended / Heirloom / -Legacy in running text or recipes: after the name, `(覚醒)` / `(家宝)` / `(旧版)`: Ascended soldier's tunic (60) = 兵士のチュニック(覚醒) (60).

| English | 日本語 | English | 日本語 |
| --- | --- | --- | --- |
| ear / eye / tooth / fang / tusk | 耳 / 目 / 歯 / 牙 / 大牙 | claw / talon / paw / hoof | 爪 / 鉤爪 / 足 / 蹄 |
| pelt / hide / fur / skin | 毛皮 / 皮 / 毛 / 皮膚 (gear: 皮) | scale / shell / carapace / chitin | 鱗 / 殻 / 甲殻 / キチン |
| bone / skull / horn / heart | 骨 / 頭骨 / 角 / 心臓 | leg / wing (bat, bird) / wing (insect) | 脚 / 翼 / 羽 |
| feather / tail / fin / beak | 羽根 / 尾 / ひれ / くちばし | stinger / mandible / tentacle | 毒針 / 大顎 / 触手 |
| sac / gland / slime / ichor | 袋 / 腺 / 粘液 / 体液 | blood / meat / egg / silk | 血 / 肉 / 卵 / 絹糸 |
| dust / shard / fragment / piece | 粉 / 破片 / かけら / 一部 | gem / stone / crystal / ore | 宝石 / 石 / 水晶 / 鉱石 |
| bar / block / alloy / flakes | 延べ棒 / 塊 / 合金 / 薄片 | thread / cloth / swatch / cord | 糸 / 布 / 端切れ / 紐 |
| mold / pattern / plans / recipe | 鋳型 / 型紙 / 設計図 / 製法 | stud (armor) / stud (jewel) / gear | 鋲 / スタッド / 歯車 |
| leaf / root / bark / branch / sap | 葉 / 根 / 樹皮 / 枝 / 樹液 | herb / wood / stick / pole | 薬草 / 木材 / 棒 / 竿 |
| band / hoop / bangle / wristband | リング / フープ / バングル / リストバンド | charm / talisman / idol / icon | お守り / 護符 / 偶像 / 聖像 |
| trinket / bauble / token / insignia | 小物 / 玉飾り / 証 / 記章 | brooch / signet / seal / writ | ブローチ / 印章指輪 / 印章 / 令状 |
| orb / rod / scepter / crook / baton | オーブ / ロッド / 王笏 / 牧杖 / バトン | maul / cleaver / beheader / crusher | 大槌 / 肉切り刀 / 首切り刀 / クラッシャー |
| sickle / scythe / kama / lance | 小鎌 / 大鎌 / 鎌 / ランス | kris / shamshir / glaive / ranseur | クリス / シャムシール / グレイヴ / ランスール |
| broadsword / shortsword / warblade | ブロードソード / ショートソード / ウォーブレード | chestguard / legplates / armguard | 胸当て / 腿当て / 腕当て |
| mail / coat / garb / habit | メイル / コート / 装束 / 修道服 | shroud (burial) / shroud / wraps | 死装束 / シュラウド / 巻き布 |
| collar / scarf / uniform / costume | 首輪 / スカーフ / 制服 / 衣装 | scroll / tome / book / tablet | 巻物 / 秘本 / 本 / 石板 |
| note / letter / journal / log / orders | メモ / 手紙 / 日誌 / 記録 / 命令書 | key / map / lantern / spyglass | 鍵 / 地図 / ランタン / 望遠鏡 |
| box / bag / pouch / purse / kit | 箱 / 袋 / 小袋 / 財布 / キット | potion / draught / tonic / salve | ポーション / 飲み薬 / 強壮剤 / 軟膏 |
| bread / pie / rations / ale | パン / パイ / 携帯食 / エール | plushie / costume / mask | ぬいぐるみ / 衣装 / 仮面 |
| Frayed / Tattered / Torn | ほつれた / ぼろぼろの / 破れた | Worn / Rusty / Tarnished | 使い古した / 錆びた / 曇った |
| Cracked / Chipped / Broken | ひび割れた / 欠けた / 壊れた | Ruined / Damaged / Shriveled | 傷んだ / 傷ついた / しなびた |
| Sturdy / Crude / Fine / Simple | 頑丈な / 粗末な / 上質な / 簡素な | Ornate / Polished / Engraved | 華麗な / 磨かれた / 彫刻入りの |
| Pristine / Flawless / Pure | 新品同様の / 無傷の / 純粋な | Ancient / Elder / Primal | 古代の / 長老の / 原初の |
| Shimmering / Glowing / Radiant | きらめく / 光る / 輝く | Enchanted / Magical / Exquisite | 魔力を帯びた / 魔法の / 見事な |
| of Might / of Wit / of Grace / of Faith | 剛力の / 機知の / 気品の / 信仰の | of Insight / Malice / Harmony | 洞察の / 悪意の / 調和の |
| of Honor / Valor / Power / Fury | 名誉の / 武勇の / 力の / 猛怒の | of Radiance / Brilliance / Chaos | 光輝の / 才気の / 混沌の |

## (f) Creatures and NPC titles

Creature: colour or size の/い, tribe, creature, then role: large piranha 大型ピラニア, rabid black bat 狂犬病の黒コウモリ, gnoll stalker ノールの追跡者, goblin novice ゴブリンの新米, skeletal knight 骸骨騎士. "young / large / great / giant X": 若い〜 / 大型の〜 / 大〜 / 巨大〜. Beasts in katakana or everyday kanji.

| English | 日本語 | English | 日本語 |
| --- | --- | --- | --- |
| goblin / hobgoblin / kobold | ゴブリン / ホブゴブリン / コボルド | gnoll / orc / ogre / troll | ノール / オーク / オーガ / トロル |
| froglok / aviak / bixie / brownie | フロッグロック / アヴィアク / ビクシー / ブラウニー | drachnid / kappa / dryad / siren | ドラクニッド / 河童 / ドライアド / セイレーン |
| giant / cyclops / golem / gargoyle | 巨人 / サイクロプス / ゴーレム / ガーゴイル | treant / griffon / hydra / djinn / efreet | トレント / グリフォン / ヒドラ / ジン / イフリート |
| dragon / drake / wyrm / wyvern | ドラゴン / ドレイク / ワーム / ワイバーン | worm / slug / leech / larva, grub | 長虫 / ナメクジ / ヒル / 幼虫 |
| skeleton / zombie / mummy / ghoul | スケルトン / ゾンビ / ミイラ / グール | ghost / phantom / wraith / spectre | 幽霊 / 亡霊 / レイス / 怨霊 |
| revenant / shade / lich / vampire | レヴナント / 影霊 / リッチ / 吸血鬼 | spirit / wisp / elemental / construct | 精霊 / ウィスプ / エレメンタル / 構造体 |
| wolf / worg / bear / badger / boar | 狼 / ワーグ / 熊 / アナグマ / 猪 | lion / panther / cat / cub / rhinoceros | ライオン / ヒョウ / ネコ / 〜の子 / サイ |
| rat / bat / raven / eagle / vulture | ネズミ / コウモリ / ワタリガラス / ワシ / ハゲワシ | snake, serpent / viper / cobra / python | ヘビ / クサリヘビ / コブラ / ニシキヘビ |
| basilisk / gator / crab / shark / eel | バシリスク / ワニ / カニ / サメ / ウナギ | spider / widow / tarantula / hatchling | クモ / ゴケグモ / タランチュラ / 〜の幼体 |
| ant / wasp / beetle / scorpion | アリ / スズメバチ / 甲虫 / サソリ | millipede / centipede / roach / mosquito | ヤスデ / ムカデ / ゴキブリ / 蚊 |
| clockwork X / slith tar / chest | ぜんまい仕掛けのX / slith tar / 宝箱 | training dummy / avatar / minion | 訓練用の人形 / 化身 / 手下 |
| raider / reaver / slayer / stalker | 襲撃者 / 略奪者 / 殺戮者 / 追跡者 | brawler / basher / brute / thug | 乱暴者 / 殴り屋 / 荒くれ者 / ならず者 |
| bandit / brigand / thief / pirate | 盗賊 / 山賊 / 泥棒 / 海賊 | assassin / poacher / cultist / fanatic | 暗殺者 / 密猟者 / 教団員 / 狂信者 |
| rabid / diseased / decaying / plagued | 狂犬病の / 病んだ / 朽ちた / 疫病の | enraged / crazed / corrupted / cursed | 激昂した / 狂った / 堕落した / 呪われた |
| elite / champion / warlord / chief | 精鋭 / 闘士 / 将軍 / 族長 | hoarder / forager / scavenger / worker | 溜め込み屋 / 採集者 / あさり屋 / 働き手 |

**Titles**: straight before the name, no space, no の, same for both sexes unless two are given: Merchant Ohaal 商人Ohaal. "X the Wise" 賢者X; "X the Mad" 狂えるX: the epithet goes first. A role alone or with a town is a noun: Freeport guard captain Freeport衛兵隊長. A full personal name with no title is `=`.

Guard 衛兵, Sentry 番兵, Sentinel 歩哨, Watchman 見回り, Watcher 監視者, Lookout 見張り, Gatekeeper 門番, Guardian 守護者, Protector 保護者, Defender 防衛者, Warden/Warder 監守, Deputy 保安官補, Sheriff 保安官, Bouncer 用心棒, Captain 隊長 (ship 船長), Commander 司令官, General 大将, Colonel 大佐, Lieutenant 副隊長, Sergeant 軍曹, Corporal 伍長, Marshall 元帥, Soldier 兵士, Footman 歩兵, Archer 射手, Crossbowman 弩兵, Grenadier 擲弾兵, Dragoon 竜騎兵, Scout 偵察兵, Recruit 新兵, Trainee 訓練生, Squire 従騎士, Knight 騎士, Crusader 聖戦士, Templar テンプラー, Paragon 模範騎士, Justicar 審判官, Tactician 戦術家, Warleader 戦士長
Merchant 商人 (both sexes), Pole Merchant 釣り竿商, Grocer 食料商, Provisioner 補給係, Quartermaster 補給官, Armorer 防具商, Armorsmith 防具職人, Weaponsmith 武器職人, Shieldsmith/Shieldmaker 盾職人, Smith/Smithy/Blacksmith 鍛冶屋, Tailor/Seamster/Seamstress 裁縫師, Weaver 織り手, Jeweler 宝飾職人, Bowyer 弓職人, Carpenter 木工職人, Stonemason 石工, Potter 陶工, Brewer 醸造家, Chef 料理長, Teamaster 茶師, Barkeep 酒場の主人, Innkeep(er) 宿屋の主人, Waitress 給仕, Banker 銀行員, Coachman/Coachwoman 御者, Stablemaster 厩舎長, Waysender 転送士, Spiritmaster 精霊師, Tacklemaster 釣具屋, Fisherman 漁師, Dockmaster 桟橋長, Harbormaster 港長, Miner 鉱夫, Foreman 現場監督, Overseer 監督官, Farmer 農夫 (f 農婦), Hunter/Huntsman/Huntress 狩人, Huntmaster 狩猟長, Trapper 罠師, Craftsman 職人, Engineer 技師, Chemist 薬師, Courier 使者, Servant 召使い, Groundskeeper 庭番
Guildmaster ギルドマスター, Master マスター, Mistress 女主人, Trainer 指導者, Apprentice/Assistant 見習い / 助手, Initiate 入門者, Acolyte 侍祭, Adept 熟達者, Keeper 守り手, Priest 司祭, Priestess 女司祭, Bishop 司教, Arch Bishop 大司教, Chaplain 従軍司祭, Father 神父, Brother 修道士, Sister 修道女, Inquisitor 異端審問官, Theologist 神学者, Hierophant 秘儀司祭, Prophet 預言者, Oracle 神託者, Seer 予見者, Mystic 神秘家, Sage 賢者, Elder 長老, Witchdoctor 呪術医, Healer 癒し手, Sorceress 女魔術師, Mage 魔術師, Magus 魔導師, Elementalist 元素使い, Necrologist 死霊学者, Archon アルコン, Praetor 法務官, Senator 元老院議員, Mayor 町長, Ambassador 大使, Delegate 代表, Advisor/Councilor 顧問 / 評議員, Agent 密使, Informant 情報屋, Inspector/Investigator 検査官 / 調査官, Researcher 研究者, Historian 歴史家, Scholar 学者, Geographer 地理学者, Archivist 記録係, Scribe 書記, Professor/Prof. 教授, Student 学生, Storyteller 語り部, Pilgrim 巡礼者, Explorer 探検家, Denouncer 糾弾者, Scornblade 嘲りの刃, Underlord 冥将, Overlord 大君主, Enforcer 執行者
King 王, Queen 女王, Prince 王子, Princess 王女, Duke 公爵, before the name (`女王X`). Sir サー・, Lord ロード・, Lady/Dame レディ・, Madam マダム・ before the name: Sir Arastor Lythilar サー・Arastor Lythilar. Lord of Fear 恐怖の主, Prince of Hate 憎悪の王子, Plague King 疫病王, the Prankster いたずら者.

## (g) Fixed sentences

Enchantments: X = 筋力 持久力 敏捷性 器用さ 賢さ 知性 魅力 体力 パワー 防御力 (Strength ... Charisma, Health, Power, Armor). minor わずかな, lesser 弱い, (none) nothing, greater 強い, potent 強力な.

| English | 日本語 |
| --- | --- |
| A merchant will pay for it (them). | 商人が買い取ってくれます。 |
| It holds / carries a greater X enchantment (an enchantment of X). They too. | 強いXの魔力が宿っています。 |
| A lesser X enchantment has been laid upon it (them). | 弱いXの魔法がかけられています。 |
| It holds no X. | Xは宿っていません。 |
| Procs #1-#2 fire damage, a #3% chance each hit. | Proc：炎ダメージ#1-#2、命中ごとに#3%で発動。 |
| Procs a #1-#2 point poison DoT, a #3% chance each hit. | Proc：毒DoT #1-#2、命中ごとに#3%で発動。 |
| Procs #1 damage. / Procs a #2 point lifetap. | Proc：ダメージ#1。 / Proc：ライフタップ#2。 |
| Resisted by AR / Range: #1 / Illusion only | ARで抵抗 / 射程：#1 / 幻影のみ |
| Level #1 - Single target X spell. | レベル#1 - 単体対象の呪文：X。 |
| This scroll will allow you to learn X. | この巻物で「X」を習得できます。 |
| This allows you to scribe X into your spell book. | 「X」を呪文書に書き写せます。 |
| Raid gear of the A instance, as strong as N. | Aインスタンスのレイド装備。Nと同等の強さです。 |
| A magical ring. / An exquisite ring. | 魔法の指輪。 / 見事な指輪。 |
| It is warm (cold) to the touch. | 触れると温かみ（冷たさ）を感じます。 |
| It hums with the presence of the spirits. | 精霊の気配に満ちて、かすかに鳴っています。 |
| It shimmers faintly with an etheric light. | エーテルの光でかすかにきらめいています。 |
| It wards its wearer (wielder) against X. | 身につけた者（持ち主）をXから守ります。 |
| A hearty meal that will increase X regeneration. | Xの自然回復を高める、食べごたえのある食事。 |
| forged / sewn / carved / crafted of X | Xで鍛えた / Xで縫った / Xを彫った / Xで作った |
| A chain boots of master craftsmanship, of the X armor a bard wears. | 匠の技によるチェインブーツ。バードが着るX防具の一つです。 |
| A master craftsman's pattern for (a) X / modifier: | 匠の型紙：X / 匠の改良材： |
| Master craft: a monk's level 50 helm. | 匠の製作：モンクのLv50ヘルム。 |
| Spent faction is not given back. / Level 55. | 使った評価は戻りません。 / レベル55。 |
| For show alone, no stats. / Five uses. | 見た目だけで、能力値はありません。 / 5回使えます。 |

Journal and guide: things take 個, coins and sheets 枚, creatures 体, people 人, books 冊; number after the noun and を.

| English | 日本語 |
| --- | --- |
| Collect #1 X from Y. | YからXを#1個集める。 |
| Bring X to Y. / Bring X, Z and W to Y. | XをYに届ける。 / XとZとWをYに届ける。 |
| Speak with X. / Talk to X. / Return to X. | Xと話す。 / Xと話す。 / Xのもとに戻る。 |
| Show X to Y. / Give X to Y. | XをYに見せる。 / XをYに渡す。 |
| Kill / Slay #1 X. | Xを#1体倒す。 |
| Buy X from Y. / Take X from Y. | YからXを買う。 / YからXを手に入れる。 |
| Take X to Y. / Get / Find / Search | XをYに持っていく。 / 手に入れる / 見つける / 調べる |
| Go to X. / Report to X. | Xへ行く。 / Xに報告する。 |
| in, at, near, outside X | Xの / Xにいる / X近くの / X郊外の |
| north-west of X, east of X | Xの北西 / Xの東 |
| #1 XP, item, item | #1 XP, アイテム, アイテム (comma and space stay) |
| X (Zone, south) / camp / lair / hive | X (Zone南) / 野営地 / 巣 / 巣 |
| X's lair / boss / raid | Xの巣 / ボス / レイド |
| I will do it. / Not now. / Farewell. | やります。 / 今はやめておきます。 / 失礼します。 |

## (h) Settled by the finishing editor (December 26, 2026)

Gypsy 流浪の民 (never ジプシー), were-hunter 獣人狩り, wolfwere 狼人, werewolf 人狼, murkwood 暗森, mindwhipper 心鞭使い, drift rat 漂うネズミ, rotwood 朽木, fungus cockroach 菌ゴキブリ, sand skipper 砂アメンボ, evocation 喚起, paladin always パラディン, Christmas クリスマス, Heroic Guk 英雄版Guk, Gede Gede.
Places with a type noun are translated (Saren川, Seriak砦, Hagley砦, Paragon砦, Alliance砦, Lightwolf城, Crethley邸, Lavastorm山脈, 青き炎の鍛冶場, 塩の鉱山, 物乞い地区); those with 's, "Gate" or plain words stay (Zentar's Keep, Muniel's Tea Garden, Moggok's Gate, Tomb of Kings, Bear Cave, Solusek's Eye), and Kerra Isle.
Levels in dialogue, journal and guide: Lv7. No space after ！ or ？. A set's word in a description or recipe is the `m` word of its item names. "N health" is HP.
