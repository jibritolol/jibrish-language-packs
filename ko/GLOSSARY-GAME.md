# 한국어: 게임 본문 용어집 (주문, 아이템, NPC, 퀘스트)

GLOSSARY.md(인터페이스)와 swarm.json(장비 조각, 재료, 보석)을 보충한다. 표에 있는 말은 반드시 그대로 쓴다. `=`는 영문 그대로.
부호는 `. , ? ! : ( ) " ...`만 쓰고(전각 부호 금지), 한글은 폭 2칸으로 센다. 짧게 쓴다. 표준 띄어쓰기를 따른다.

## (a) 말투

한 화자는 한 퀘스트 안에서 (제안, 대기, 거절, 알림까지) 말투를 바꾸지 않는다. 화자의 직책과 종족으로 정한다. 위에서부터 먼저 맞는 줄을 쓴다.

| 화자 | 말투 | 예 |
| --- | --- | --- |
| 오우거, 트롤, 어눌한 괴물 | 조사를 빼고 짧은 반말, 자기를 이름이나 "나"로 부름 | "배? 배 안 온다. Grumgra 밤새 물 본다. 너 뭐 원해?" |
| 다크엘프, 언데드, 악한 교단, 마왕 | 차가운 해라체 (~다, ~해라, ~느냐), "너" | "돌아와라. 쓸모를 증명해라." |
| 귀족, 엘프, 사제, 팔라딘, 에루다이트 학자, 근무 중인 경비병 | 하오체 (~하오, ~시오, ~소), "그대" | "그대를 기다렸소. 이 편지를 전해 주시오." |
| 스승, 길드장, 대장, 하사, 장로, 드워프, 바바리안, 거친 사람 | 하게체와 해체 (~게, ~네, ~지, ~군), "자네" | "잘했네. 레벨 10이 되면 다시 오게." |
| 상인, 장인, 마부, 영혼술사, 주민, 노움, 하플링, 아이, 요정, 화자를 모를 때 | 해요체 (~요, ~세요). 노움은 들뜨고 밝게 | "잘 오셨어요! 톱니바퀴 두 개만 구해 주세요." |

- 플레이어의 말과 선택지: 해요체, 짧게. "제가 가져올게요." "무슨 뜻이에요?" "Solthe님이 보내서 왔어요." 거절: "지금은 안 되겠어요."
- 일지, 퀘스트 안내: "~하세요." 설명문, 표지판, 상자, 아이템 설명: 습니다체. 이름표, 기술 이름, 지도, 세력: 명사로 끝내고 마침표 없음.
- 격식의 예외: 왕, 여왕, 신은 상대가 누구든 해라체("~하라", "~노라"). 하인과 전령이 윗사람을 말할 때는 "~님".
- 사투리(ye, an', dat)는 한국 지방 사투리로 옮기지 않는다. 거친 해체와 짧은 문장으로 살린다.
- 성별을 모르는 플레이어: "형제, 아가씨, 청년, 그녀"를 쓰지 않는다. 주어를 생략하거나 "모험가, 여행자, 친구, 젊은이, 그대, 자네"를 쓴다. lad/lass = 젊은이, child = 아이야.
- he/she/they는 되도록 이름이나 직책을 되풀이하거나 생략한다. "당신"은 되도록 생략한다.
- `{}`(플레이어 이름) 뒤에는 "님"이나 쉼표만 온다: 해요체와 하오체는 "{}님,", 반말과 하게체는 "{},". 조사는 "{}님이, {}님을"처럼 "님" 뒤에만 붙인다.
- 영어의 `--`나 `*동작*`은 부호를 그대로 두고 속만 옮긴다.
- 숫자: 영문이 아라비아 숫자면 숫자로, 영문이 낱말(two, fourteen)이면 반드시 한글로 쓴다(두 개, 열네 해). 숫자를 새로 만들거나 없애지 않는다. 물건 "개", 동물 "마리", 사람 "명", 털가죽 "장".
- 1.5k처럼 단위가 붙은 숫자, %, XP, HP, AC, DoT, HoT, AoE는 그대로 둔다. tunar(돈)는 Tunar로 쓴다: "#1 Tunar".

## (b) 영문 그대로 두는 것과 조사

- 사람, 장소, 신, 길드, 부족, 고유 종족(Teir'Dal, Takish, Rallosian, Kerra, Kerran, Khal, Tae Ew, Jal'Raeth) 이름은 영문. 음역하지 않는다.
- 조사는 띄지 않고 바로 붙인다. 되도록 받침과 무관한 조사(에게, 에서, 에, 의, 도, 만, 까지)를 쓰거나 뒤에 한글 명사를 둔다: "Freeport 성문을", "상인 Olkan에게".
- 은/는, 이/가, 을/를, 과/와, 으로/로는 한국어로 읽은 소리에 맞춘다. "을(를)"처럼 둘 다 적지 않는다. "~이다"도 같다.
  - l, m, n, ng로 끝나면 받침 있음(은, 이, 을, 과). l 뒤에는 "로", m n ng 뒤에는 "으로".
  - 짧은 모음 뒤의 k, ck, p, b, t, g는 받침 있음(Guk이, Grobb은, Neriak으로). 모음, r, s, d, th, 겹자음 끝은 받침 없음(Marr가, Qeynos는, Halas로, Freeport를).
- 이름과 칭호의 순서: 직책이 앞("상인 Lythel", "경비병 Lyson"). 다음은 뒤로 간다: Sir X = X 경, King X = X 왕, Queen X = X 여왕, Duke X = X 공작, Father X = X 신부, Brother X = X 형제, Sister X = X 자매, Professor / Prof. X = X 교수.
  Lord X = X 경(귀족인 사람), 군주 X(괴물, 신). Lady X = 레이디 X. Dame X = 여기사 X. Madam X = 마담 X.
- X the Y = Y가 앞: "Nivoel the Lyrist" = 음유시인 Nivoel, "X the Wise" = 현명한 X. X of Y = Y의 X. Spirit of X = X의 영혼.
- 부족이나 장소 + 괴물: "Freezeblood goblin" = Freezeblood 고블린, "Pickclaw brawler" = Pickclaw 싸움꾼.
- 한 마디로 된 지어낸 이름(Gulpjaw, Bedlam)은 영문. 뜻이 분명한 말로만 된 웅장한 이름(Avatar of Hate, Mummified Guardian)은 옮긴다: 증오의 화신, 미라가 된 수호자.
- 옮기는 기관 이름: Academy of Arcane Science 비전 학술원, College of High Magic 고위 마법 대학, Mechanamagical College 기계마법 대학, Militia (House) 민병대 (본부), Merchant House Slaerin Slaerin 상단, Alchemist's Guild 연금술사 길드,
  Temple of X X 신전, Church of Below 지하 교회, School of Arms 무예 학교, Lodge of the Dead 망자의 회관, Cauldron of Hate 증오의 가마솥, the Watch 파수대, X Inn X 여관, X Tavern X 선술집, House X X 가문, Clan X X 부족, Citizens of X X 시민, Followers of X X 추종자, Order of X X 교단.
- 옮기지 않는 이름: 길드와 단체(Dark Ones, Da Bashers, Stoneguard, Craknek, Ebon Mask, Silent Fist, Gate Callers, Songweavers, Deep Pockets), 지역과 마을, 지도에 영문으로 나오는 곳(Misty Thicket, Rathe Mountains, Fort Alliance).

## (c) 주문 이름

어순은 꾸미는 말 + 핵심 명사, 띄어 쓰고, 문장으로 만들지 않는다. "X of Y" = Y의 X. `+`, 숫자, I-V는 끝에 그대로. 사람 이름은 영문 + 의: "Ozmo's ..." = Ozmo의 ....
내부 시험 이름(Air Nuke Level 11, ENC Heal ..., AOE ...처럼 클래스 약자나 Level이 든 것)은 전체를 영문 그대로 둔다.

| 영문 | 한국어 | 영문 | 한국어 | 영문 | 한국어 | 영문 | 한국어 | 영문 | 한국어 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Minor | 최하급 | Lesser | 하급 | Greater | 상급 | Major | 일급 | Superior | 최상급 |
| Potent | 강력한 | Ascended X | X (승천) | Mythic X | 신화의 X | Heroic X | 영웅의 X | Group X | 파티 X |
| Enduring | 지속되는 | Improved | 향상된 | Perfect | 완벽한 | Critical | 치명적 | Divine | 신성한 |
| Ward | 수호 | Aura | 오라 | Barrier | 방벽 | Shield (주문) | 보호막 | Shell | 외피 |
| Bulwark | 보루 | Bastion | 요새 | Aegis | 아이기스 | Guard | 방호 | Veil | 장막 |
| Coat | 덮개 | Skin | 피부 | Armor | 갑옷 | Cloak | 망토 | Defense | 방어 |
| Bolt | 볼트 | Blast | 작렬 | Burst | 폭발 | Shock | 충격 | Nova | 노바 |
| Wave / Tide | 파동 / 물결 | Spray | 분사 | Storm | 폭풍 | Tempest | 대폭풍 | Maelstrom | 소용돌이 |
| Inferno | 지옥불 | Pillar | 기둥 | Strike | 일격 | Blow | 강타 | Smite | 응징 |
| Slash | 베기 | Cleave | 가르기 | Crush | 분쇄 | Clash | 격돌 | Bash | 후려치기 |
| Kick | 발차기 | Punch | 주먹질 | Backstab | 기습 | Shot | 사격 | Assault | 맹공 |
| Flurry | 연타 | Barrage | 탄막 | Taunt | 도발 | Ridicule | 조롱 | Goading | 부추김 |
| Stance | 태세 | Fury | 격노 | Rage | 분노 | Hatred / Hate | 증오 | Slayer | 학살자 |
| Feral / Wild | 야생의 | Fire / Flame | 화염 / 불꽃 | Fiery | 불타는 | Burning | 타오르는 | Searing | 그을리는 |
| Lava | 용암 | Frost | 서리 | Ice / Icy | 얼음 | Chill | 한기 | Freezing | 빙결의 |
| Lightning | 번개 | Thunder | 천둥 | Static | 정전기 | Acid(ic) | 산성 | Earth / Air | 대지 / 바람 |
| Water | 물 | Wind / Sky | 바람 / 하늘 | Light | 빛 | Shadow | 그림자 | Arcane | 비전 |
| Holy | 성스러운 | Spiritual | 영적 | Poison | 독 | Venom(ous) | 맹독 | Virulent | 악성 |
| Disease | 질병 | Plague | 역병 | Pestilence | 괴질 | Blight | 마름병 | Malady | 병마 |
| Ailment | 병환 | Affliction | 고통 | Torment | 고뇌 | Decay | 부패 | Curse(d) | 저주(받은) |
| Hex | 사술 | Doom | 종말 | Bane | 파멸 | Harm | 위해 | Wound | 상처 |
| Tap / Life Tap | 흡수 / 생명력 흡수 | Drain | 고갈 | Siphon | 착취 | Root | 속박 | Snare | 감속 |
| Stun | 기절 | Slow | 둔화 | Haste | 가속 | Mesmerize | 최면 | Charm (주문) | 현혹 |
| Glamour | 매혹 | Entrancing | 넋을 빼는 | Fear | 공포 | Blind | 실명 | Silence | 침묵 |
| Heal(ing) | 치유 | Mend(ing) | 회복 | Cure / Curative | 치료 | Renewal | 소생 | Regeneration | 재생 |
| Revive, Resurrect | 부활 | Antidote | 해독제 | Purity | 순수 | Absolve | 사면 | Blessing / Blessed | 축복 / 축복받은 |
| Boon | 가호 | Grace | 은총 | Endure X | X 인내 | Resist X | X 저항 | Fortitude | 불굴 |
| Might | 위력 | Strength | 힘 | Vigor | 활력 | Power (능력치) | 파워 | Power (이름 속) | 권능 |
| Health | 생명력 | Mastery | 숙련 | Knack | 요령 | Focus | 집중 | Instinct | 본능 |
| Accuracy | 명중 | Precision | 정밀 | Pact | 계약 | Covenant | 서약 | Bond | 유대 |
| Mark | 징표 | Brand | 낙인 | Rune / Glyph | 룬 / 문양 | Touch | 손길 | Grasp | 손아귀 |
| Hold | 붙들기 | Embrace | 포옹 | Kiss | 입맞춤 | Fingers | 손가락 | Gaze | 시선 |
| Visage | 얼굴 | Breath | 숨결 | Bite | 이빨 | Scream | 비명 | Shout | 외침 |
| Form | 형상 | Illusion: X | 환영: X | Phase | 위상 | Invisibility | 투명 | Gate | 귀환 |
| Portal / Port | 차원문 | Circle | 마법진 | Passage | 통로 | Return | 복귀 | Escape | 탈출 |
| Evacuate | 대피 | Call | 부름 | Summon | 소환 | Familiar | 사역마 | Swarm(ing) | 떼 |
| Elemental | 정령 | Elementalkin | 정령족 | Elementaling | 새끼 정령 | Contraption | 기계장치 | Clockwork | 태엽 |
| Animation | 움직이는 형체 | Spirit | 영혼 | Soul | 혼 | Undead | 언데드 | Life / Death | 생명 / 죽음 |
| Blood | 피 | Bone(s) | 뼈 | Mixture / Mix | 혼합물 / 배합 | Cocktail | 칵테일 | Distillation | 증류액 |
| Refinement | 정제 | Infusion | 주입 | Pulse | 맥동 | Anthem | 찬가 | Hymn | 성가 |
| Chant | 영창 | Dirge | 장송곡 | Ballad | 발라드 | Verse / Song | 시구 / 노래 | March | 행진곡 |
| Lullaby | 자장가 | Accelerando | 아첼레란도 |  |  |  |  |  |  |

## (d) 클래스, 종족, 피해, 효과

- 클래스와 종족은 GLOSSARY.md. 괴물 이름 속의 warrior만 "전사"(고블린 전사), mage는 "마법사". 나머지는 클래스 이름 그대로: 고블린 샤먼, 레인저 X, 네크로맨서 X.
- 능력치: strength 힘, stamina 체력, agility 민첩, dexterity 손재주, wisdom 지혜, intelligence 지능, charisma 매력, health 생명력, power 파워, armor 방어구(물건) / 방어력(수치).
- 피해: fire 화염, cold 냉기, lightning 번개, arcane 비전, poison 독, disease 질병. SLASH 베기, PIERCE 찌르기, BLUNT 타격. "fire damage" 화염 피해.
- hate 증오(이름) / 위협(수치), aggro 어그로, proc 발동, chance 확률, damage shield 피해 보호막, per tic 틱당, over time 지속, target 대상, group 파티, self 자신, caster 시전자, mob 몹, range 사거리.
- cast 시전, recast 재사용, duration 지속 시간, melee 근접, ranged 원거리, bind point 바인드 지점, path 길("Epic X path" = 에픽 X의 길), reagent 시약, charges 충전.

## (e) 아이템 낱말

이름: 꾸미는 말 + 재료나 생물 + 부위나 물건. "Cracked Rat Claw" = 금이 간 쥐 발톱. "X of (the) Y" = Y의 X. "X's Y" = X의 Y. 클래스의 옷은 클래스 이름: Warrior's Tunic 워리어의 튜닉.
한 벌의 낱말(m)과 "of X"(o)는 명사 앞에 오는 한 가지 꼴: Woolen 양모, Defender's 수비자의, Bright 빛나는 / of Honor 명예의, of the Harpies 하피의, of Thedros Thedros의.

| 영문 | 한국어 | 영문 | 한국어 | 영문 | 한국어 | 영문 | 한국어 | 영문 | 한국어 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ear | 귀 | fang | 송곳니 | tooth | 이빨 | claw / talon | 발톱 / 갈고리발톱 | paw | 발 |
| leg | 다리 | pelt / fur | 털가죽 / 털 | hide / skin | 가죽 | scale | 비늘 | bone / skull | 뼈 / 두개골 |
| horn / tusk | 뿔 / 엄니 | tail | 꼬리 | wing | 날개 | feather | 깃털 | fin | 지느러미 |
| eye | 눈 | heart | 심장 | gland / sac | 분비샘 / 주머니 | shell | 껍데기 | carapace | 등딱지 |
| chitin | 키틴질 | stinger | 독침 | slime | 점액 | blood | 피 | meat | 고기 |
| bread / rations | 빵 / 식량 | essence | 정수 | dust / powder | 가루 | shard | 조각 | crystal | 수정 |
| gem | 보석 | stone / rock | 돌 / 바위 | ore | 광석 | bar / ingot | 주괴 | alloy | 합금 |
| mold | 거푸집 | cloth | 천 | thread / cord | 실 / 끈 | rope | 밧줄 | pattern / plans | 도안 / 설계도 |
| kit | 도구 세트 | stud | 징 | leaf | 잎 | root | 뿌리 | bark | 나무껍질 |
| branch / stick | 가지 / 막대기 | pinch / pile / heap | 한 줌 / 더미 / 무더기 | mound | 무더기 | band / hoop | 고리 | bangle | 뱅글 |
| charm | 부적 | talisman | 호부 | trinket / bauble | 장신구 / 노리개 | insignia / symbol | 휘장 / 상징 | orb | 보주 |
| rod / scepter | 막대 / 홀 | crook | 갈고리 지팡이 | maul | 큰망치 | cleaver | 식칼 | beheader | 참수도 |
| sickle / scythe | 낫 / 큰낫 | kama | 카마 | fishing pole | 낚싯대 | chestguard | 가슴보호구 | legplates | 다리갑옷 |
| wraps | 감싸개 | collar | 목띠 | scarf / shroud | 목도리 / 수의 | garb / habit | 의복 / 수도복 | coat / mail | 외투 / 쇠사슬갑옷 |
| uniform | 제복 | booties | 작은 장화 | potion / draught | 물약 / 음료 | tonic | 강장제 | vial / jar | 약병 / 단지 |
| scroll / tome | 두루마리 / 고서 | book / journal | 책 / 일지 | page / note / letter | 쪽 / 쪽지 / 편지 | key | 열쇠 | token / mark | 증표 / 징표 |
| bag / chest | 자루 / 상자 | lantern | 등불 | drum / horn | 북 / 뿔피리 | arrow / quiver | 화살 / 화살통 |  |  |

품질: Pristine 온전한, Intact 손상 없는, Flawless 흠 없는, Fine 고급, Ornate 화려한, Sturdy 튼튼한, Polished 광낸, Chipped 이 빠진, Cracked 금이 간, Broken 부서진, Torn 찢어진, Tattered 누더기, Frayed 해진, Worn 낡은,
Ruined 망가진, Shriveled 쪼그라든, Rusty / Rusted 녹슨, Corroded 부식된, Tarnished 변색된, Crude 조잡한, Weak 약한, Sharp 날카로운, Hardened 단단한, Runed / Runic 룬, Etched 새긴, Inlaid 상감, Encrusted 박힌,
Glowing 빛나는, Shimmering 일렁이는, Ancient 고대, Old 오래된, Primal 원시, Enchanted 마법 걸린, Imperial 제국, Astral 성계, Twisted 뒤틀린, Rotting 썩어 가는, Frozen 얼어붙은, Bloodstained 피 묻은.
덕목: Might 위력, Wit 재치, Insight 통찰, Grace 은총, Faith 신앙, Honor 명예, Valor 용맹, Malice 악의, Harmony 조화, Radiance 광휘, Brilliance 총명, Clarity 명료, Wrath 진노.

## (f) 생물과 직책

이름표: 관사 없이. 꾸미는 말이 앞: "rabid black bat" = 광견병 걸린 검은 박쥐, "large piranha" = 큰 피라냐.

| 영문 | 한국어 | 영문 | 한국어 | 영문 | 한국어 | 영문 | 한국어 | 영문 | 한국어 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| goblin / hobgoblin | 고블린 / 홉고블린 | gnoll | 놀 | orc | 오크 | froglok | 프로그록 | aviak | 아비악 |
| kobold | 코볼트 | lizardman / ratman | 리자드맨 / 쥐인간 | fungusman | 버섯인간 | centaur / satyr | 켄타우로스 / 사티로스 | treant / dryad | 트린트 / 드라이어드 |
| faerie, fairy / pixie | 요정 / 픽시 | brownie / bixie | 브라우니 / 빅시 | merfolk / kappa | 인어 / 캇파 | giant / cyclops | 거인 / 키클롭스 | minotaur / gargoyle | 미노타우로스 / 가고일 |
| dragon / wyrm / drake | 용 / 고룡 / 비룡 | griffon | 그리폰 | basilisk | 바실리스크 | skeleton / skeletal | 해골 / 해골 | zombie | 좀비 |
| mummy | 미라 | ghoul | 구울 | ghost | 유령 | spectre | 망령 | wraith | 원령 |
| revenant | 망자 | shade / phantom | 음영 / 허깨비 | wisp | 도깨비불 | golem / construct | 골렘 / 구조체 | clockwork rat | 태엽 쥐 |
| wolf / worg | 늑대 / 워그 | bear / boar | 곰 / 멧돼지 | badger / lion | 오소리 / 사자 | spider / widow | 거미 / 과부거미 | spiderling / hatchling | 새끼 거미 / 새끼 |
| beetle / ant | 딱정벌레 / 개미 | wasp / firefly | 말벌 / 반딧불이 | millipede / worm | 노래기 / 벌레 | grub / larva | 굼벵이 / 유충 | snake / serpent | 뱀 / 큰뱀 |
| viper / cobra | 독사 / 코브라 | alligator, gator | 악어 | crab / eel | 게 / 뱀장어 | shark / fish | 상어 / 물고기 | cub / young | 새끼 / 어린 |
| raider / bandit | 약탈자 / 산적 | reaver | 파괴자 | thug / brawler | 불량배 / 싸움꾼 | thief / assassin | 도둑 / 암살자 | stalker / slayer | 추적자 / 학살자 |
| brute / basher | 난폭꾼 / 강타꾼 | scavenger / hoarder | 청소꾼 / 수집꾼 | champion / protector | 용사 / 보호자 | minion / servant | 졸개 / 하인 |  |  |

| 직책 | 한국어 | 직책 | 한국어 | 직책 | 한국어 |
| --- | --- | --- | --- | --- | --- |
| Guard | 경비병 | Captain / Guard captain | 대장 / 경비대장 | Deputy | 부관 |
| Merchant / Pole Merchant | 상인 / 낚싯대 상인 | Grocer / Provisioner | 식료품상 / 보급상 | Banker | 은행원 |
| Smith(y), Blacksmith | 대장장이 | Armorer, Armorsmith | 방어구 장인 | Weaponsmith | 무기 장인 |
| Shieldsmith | 방패 장인 | Bowyer | 활 장인 | Tailor, Seamster, Seamstress | 재봉사 |
| Jeweler | 세공사 | Chemist | 약제사 | Carpenter / Weaver | 목수 / 직조공 |
| Potter / Stonemason | 도공 / 석공 | Brewer / Chef | 양조사 / 요리사 | Engineer / Miner | 기술자 / 광부 |
| Spiritmaster | 영혼술사 | Waysender | 길잡이 | Coachman, Coachwoman | 마부 |
| Bouncer | 경호원 | Gatekeeper | 문지기 | Keeper / Groundskeeper | 관리인 / 정원지기 |
| Elder | 장로 | Master, Mistress / Trainer | 스승 / 교관 | Guildmaster | 길드장 |
| Guardian | 수호자 | Sentinel / Sentry | 파수꾼 / 보초 | Watchman / Watcher | 야경꾼 / 감시자 |
| Warden / Warder | 감시관 / 수비관 | Commander / General | 지휘관 / 장군 | Lieutenant / Colonel | 부대장 / 대령 |
| Sergeant / Corporal | 하사 / 상병 | Soldier / Footman | 병사 / 보병 | Recruit / Trainee | 신병 / 훈련생 |
| Scout / Archer | 정찰병 / 궁수 | Crossbowman / Grenadier | 석궁병 / 척탄병 | Dragoon / Knight | 용기병 / 기사 |
| Crusader / Paragon | 성전사 / 파라곤 | Squire / Apprentice | 종자 / 견습생 | Initiate / Acolyte | 입문자 / 시종 |
| Warlord / Chief(tain) | 전쟁군주 / 족장 | Overseer / Foreman | 감독관 / 현장감독 | Quartermaster | 병참관 |
| Praetor / Archon | 법무관 / 집정관 | Senator / Councilor | 의원 / 평의원 | Advisor / Ambassador | 고문 / 대사 |
| Priest / Priestess | 사제 / 여사제 | Bishop / High Priest | 주교 / 대사제 | Hierophant / Chaplain | 신관 / 군종 사제 |
| Justicar / Inquisitor | 심판관 / 이단심문관 | Inspector / Investigator | 검사관 / 수사관 | Agent / Informant | 요원 / 정보원 |
| Prophet / Seer | 선지자 / 예언자 | Oracle / Mystic | 신탁자 / 신비술사 | Healer / Witchdoctor | 치유사 / 주술사 |
| Sage / Scholar | 현자 / 학자 | Scribe / Archivist | 서기 / 기록관 | Historian / Storyteller | 역사가 / 이야기꾼 |
| Researcher / Student | 연구원 / 학생 | Sorcerer / Sorceress | 마법사 / 여마법사 | Courier / Pilgrim | 전령 / 순례자 |
| Fisherman / Tacklemaster | 어부 / 낚시 명인 | Hunter, Huntsman / Huntress | 사냥꾼 / 여사냥꾼 | Trapper / Huntmaster | 덫사냥꾼 / 사냥대장 |
| Dockmaster / Harbormaster | 부두 관리인 / 항만장 | Stablemaster / Farmer | 마구간지기 / 농부 | Innkeep(er) / Barkeep | 여관주인 / 술집주인 |
| Waitress / Assistant | 종업원 / 조수 | Mayor / Sheriff / Marshall | 시장 / 보안관 / 사령관 | Underlord / Retainer | 지하군주 / 가신 |

그 밖의 직책은 성별과 무관한 한 낱말로 쓰고, 위 표처럼 영문이 여성형일 때만 "여-"를 붙인다. Training Dummy = 훈련용 허수아비, Citizen = 시민.

## (g) 고정 문장

설명 (주어 "그것은, 그것들은"은 쓰지 않는다. it과 they는 똑같이 옮긴다. X 자리에는 (d)의 능력치 이름)

- A merchant will pay for it. = 상인이 값을 쳐 줄 것입니다.
- It / They hold a (greater) X enchantment. = (상급) X 강화 마법이 깃들어 있습니다.
- It / They carry a (greater) enchantment of X. = (상급) X 강화 마법을 품고 있습니다.
- A (greater) X enchantment has been laid upon it / them. = (상급) X 강화 마법이 걸려 있습니다. (등급: 최하급, 하급, 상급, 강력한)
- A magical ring. = 마법 반지입니다. / It is cold (warm) to the touch. = 만지면 차갑습니다 (따뜻합니다).
- Procs #1-#2 fire damage, a #3% chance each hit. = 발동: 화염 피해 #1-#2, 적중마다 #3% 확률.
- Procs a #1-#2 point poison DoT, a #3% chance each hit. = 발동: 독 DoT #1-#2, 적중마다 #3% 확률. / Procs a #1 point lifetap. = 발동: 생명력 흡수 #1.
- Resisted by AR = AR로 저항 / Range: #1 = 사거리: #1 / Level #1 - Single target X = 레벨 #1 - 단일 대상 X / Illusion only = 환영 전용
- This scroll will allow you to learn (scribe) X. = 이 두루마리로 배울 수 있습니다: X / This allows you to scribe X into your spell book. = 주문 책에 적을 수 있습니다: X / NEC Pet Summon = NEC 펫 소환
- Raid gear of the X instance, as strong as Y. = X 인스턴스의 공격대 장비로, Y 수준의 위력을 지녔습니다.
- A pair of X = X 한 켤레(신발, 장갑) / 한 쌍. forged of X = X(으)로 벼린(조사는 하나만 골라 적음), sewn of X = X(으)로 지은(같음), crafted 공들여 만든, dropped by X = 획득처: X, reward 보상.
- A master craftsman's pattern for X = 명장의 도안: X / a master craftsman's modifier: = 명장의 개조 재료: / Master craft: a bard's level 30 boots. = 명장 제작: 바드 레벨 30 장화
- A chain boots of master craftsmanship, of the X armor a bard wears. = 명장의 솜씨로 만든 사슬 장화로, 바드가 입는 X 방어구의 한 벌입니다.
- A hearty meal that will increase health regeneration. = 생명력 재생을 높여 주는 든든한 식사입니다.

퀘스트 안내와 일지 (모두 "~하세요.")

- Speak with X. = X에게 말을 거세요. / Return to X. = X에게 돌아가세요. / Go to X. = X(으)로 가세요(조사는 하나만).
- Bring (Take) Y to X. = Y를 X에게 가져가세요. / Take Y from X. = X에게서 Y를 얻으세요. / Get Y from X. = X에게서 Y를 받으세요. / Collect Y from X. = X에게서 Y를 모으세요.
- Bring me Y. = NPC의 말: 말투표에 따라 "Y를 가져와 주세요 / 가져오게 / 가져와라".
- Show Y to X. = X에게 Y를 보여 주세요. / Give = 주세요 / Buy = 사세요 / Kill, Slay = 처치하세요 / Find = 찾으세요 / Report to X = X에게 보고하세요.
- Have Spiritmaster X bind your spirit. = 영혼술사 X에게 영혼을 바인드해 달라고 하세요.
- 사물 이름의 조사는 받침에 맞춘다. 물건이 여럿이면 "A, B, C"로 잇고 마지막에만 조사를 붙인다.
- "#1 XP, 아이템" = XP와 쉼표 그대로. "..."로 끊긴 줄은 비슷한 길이에서 "..."로 끊는다.
- 방위: north 북쪽, south-east 남동쪽, west 서쪽. 지도 "(이름, east)" = (이름, 동쪽), camp 야영지, raid 공격대, cave 동굴, tower 탑, ruins 유적, docks 부두, road 길, tunnel 굴, gate 성문.
- 세력: "Mossmouth Goblins" = Mossmouth 고블린, "The Qeynos Guard" = Qeynos 경비대. 숙련(mastery): Brawn 완력, Vigor 활력, Insight 통찰, Wit 재치, Balance 균형, Nimbleness 날렵함, Beauty 아름다움, 뒤의 숫자는 그대로.
- 자주 나오는 인사: Welcome 어서 오세요(오게, 오시오), Farewell 살펴 가세요, Well done 잘하셨어요(잘했네), when you are ready 준비되면, at no charge / costs you nothing 무료로.

## (h) 마무리 편집에서 통일한 말

- the Spurned 추방자, Enclave of the Spurned 추방자 구역, Peacekeepers 평화 수호자, Doomseeker 종말 추적자, Spellsmith 주문 대장장이, Animator 생기술사, Akessan Collective Akessan 집합체, Stealing Tree 훔치는 나무, Plane of X X의 차원.
- mindwhipper 정신채찍꾼, shalebone wolf 혈암뼈 늑대, forger wolf 위조꾼 늑대, murkwood 어둑나무, glade 숲속 빈터 (Surefall 쪽은 빈터도 됨), masterwork 명장의.
- 영문 그대로: Shining Shield, Spiteful Shield, Craft Keepers, Stormreapers, Hidden, Indigo Brotherhood, Anagogical Order, Scornblade, Homelands, Hatebone, Frostjaw, Akessan, 그리고 지도에 나오는 곳(Qeynos Prison, Diren's Hold, Tomb of Kings, Solusek's Eye, Isle of Dread, Blue Flame Forge, Blind Fish Tavern, Salt Mines).
