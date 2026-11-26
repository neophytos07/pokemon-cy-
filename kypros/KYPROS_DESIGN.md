# Pokémon Kypros — region bible (v0.1)

A FireRed hack set on an island region modelled on Cyprus. It is built from source on the
`pret/pokefirered` decompilation, with every change kept as plain text and scripts in `kypros/`.

---

## 1. How to play v0.1

1. Start from your own **Pokémon FireRed (USA) v1.0** ROM (game code BPRE, rev 0).
   SHA-1: `41cb23d8dccc8ebd7c649cd8fbb58eeace6e2fdc`
2. Apply `Kypros_v0.1_FireRed_US_v1.0.xdelta` using [Delta Patcher](https://github.com/marco-calautti/DeltaPatcher) or the [Rom Patcher JS website](https://www.marcrobledo.com/RomPatcher.js/).
3. The output ROM's SHA-1 should be `c789d98a547dc97bfa3373850f996d129d51e625`.

## 2. Status

**Phase 1 (done, v0.1):** Kypros content layered over the existing Kanto maps: names, people, dialogue, encounters, and the intro.
**Phase 2 (next):** a real Cyprus-shaped region with new maps, tilesets, sprites and music. Most of the asset requests in section 9 are for this phase.

---

## 3. Places

| In-game (Kanto slot) | Kypros name | Real-world inspiration |
|---|---|---|
| Pallet Town | **LEFKARA** | Hill village famous for *lefkaritiko* lace and silverwork. Home town. |
| Viridian City | **LARNAKA** | Salt Lake with wintering flamingos; Hala Sultan Tekke; birthplace of Zeno of Kition. |
| Viridian Forest | **MACHAIRAS WOODS** | Pine forests around Machairas monastery. |
| Pewter City | **KOURION** | Greco-Roman theater and mosaics above the cliffs. Museum + ROCK gym. |
| Mt. Moon | **COPPER MINE** | Cyprus was the ancient world's copper source (*Kypros → cuprum*). Skouriotissa mines. |
| Cerulean City | **KERYNEIA** | Horseshoe harbor, castle, and the 2,300-year-old Kyrenia shipwreck. WATER gym. |
| Rock Tunnel | **PENTADAKTYLOS** | The "five-finger" mountain range of the Digenis legend. |
| Lavender Town | **PAFOS** | Aphrodite's birthplace legend. |
| Pokémon Tower | **TOMBS OF KINGS** | Rock-cut Hellenistic necropolis at Kato Pafos. |
| Vermilion City | **LEMESOS** | Main port, wine, the Limassol Carnival. ELECTRIC gym. |
| S.S. Anne | **S.S. KYPRIS** | *Kypris*: Aphrodite's epithet, "the Cyprian". |
| Celadon City | **AGIA NAPA** | Beaches, nightlife, sea lilies on the dunes. GRASS gym + dept. store. |
| Saffron City | **LEFKOSIA** | Walled capital with Venetian bastions. PSYCHIC gym. |
| Fuchsia City | **POLIS** | Polis Chrysochous, gateway to the Akamas. POISON gym. |
| Safari Zone | **AKAMAS PARK** | Wild peninsula, Avakas Gorge, Lara Bay turtle beaches. |
| Seafoam Islands | **GRECO SEA CAVES** | Cape Greco sea caves and arches. |
| Cinnabar Island | **KARPASIA** | Remote peninsula with golden beaches and wild donkeys. FIRE gym. |
| Pokémon Mansion | **KANTARA CASTLE** | Crusader castle on the Kyrenia range. |
| Diglett's Cave | **NEOLITHIC DIG** | Choirokoitia, a UNESCO neolithic settlement. |
| Power Plant | **SOLAR PLANT** | Island sunshine. |
| Cerulean Cave | **AVAKAS GORGE** | Akamas limestone gorge. |
| Victory Road | **OLYMPOS PASS** | Climb toward the Troodos summit. |
| Indigo Plateau | **MT. OLYMPOS** | Highest point (1,952 m), with snow in winter. Pokémon League. |
| Region | **KYPROS** | |

**Open question for you:** the region uses Greek names throughout. If you want Turkish-Cypriot names
alongside them (e.g. Girne / Keryneia), they can go on town signs.

## 4. People

| Role | Name | Concept |
|---|---|---|
| Professor | **PROF. ELIA** | *Elia* = olive. Pokémon professors are named after trees, and Oak becomes Olive. |
| Rival presets | PANIKOS, STAVROS, MIKIS, KOULIS | Classic Cypriot diminutives. |
| Player presets | ANDREAS, NICOS, GIORGOS… / ELENI, MARIA, ANNA, CHRYSO, DESPO… | Includes MEHMET and AYSE for Turkish Cypriots. |
| Gym 1 – Rock | **PETROS** (Kourion) | *Petra* = rock; stones that outlast empires. |
| Gym 2 – Water | **MARINA** (Keryneia) | Harbor diver; the Kyrenia ship. |
| Gym 3 – Electric | **LAMBROS** (Lemesos) | *Lambros* = shining; "re koumbáre!" |
| Gym 4 – Grass | **DAFNI** (Agia Napa) | *Dafni* = laurel; sea lilies of the dunes. |
| Gym 5 – Poison | **AKAMAS** (Polis) | Named for the hero who founded a city after Troy, and the peninsula. |
| Gym 6 – Psychic | **ZENOVIA** (Lefkosia) | A disciple of Stoicism, after Zeno of Kition. |
| Gym 7 – Fire | **HAMBIS** (Karpasia) | Old souvla master; "Kopiáste!" |
| Gym 8 – Ground | GIOVANNI (Larnaka) | Kept for now. |
| Elite Four | **CHIONI** (Ice) | *Chioni* = snow, from Troodos winters. |
| | **DIGENIS** (Fighting) | Digenis Akritas: his grip formed the Pentadaktylos. |
| | **YIAYIA** (Ghost) | The village grandmother: "Have you eaten? You look thin." |
| | **EVAGORAS** (Dragon) | King of ancient Salamis. |

## 5. Language and flavor used in dialogue

| Word | Meaning | Where |
|---|---|---|
| Ela! / éla | Come! / come on | Prof. Elia, Mom |
| Kalós írtes | Welcome (Cypriot dialect) | Prof. Elia, Dafni |
| Kaliméra | Good morning | Petros |
| Kopiáste | Come, join us at the table | Hambis |
| re koumbáre | hey, buddy | Lambros |
| áde | let's go / come on | Prof. Elia |
| koulourákia | Easter/holiday cookies | Mom |
| mezé, souvla, yiayiá | food culture, grandma | various |

The game's charset supports lowercase **á é í ó ú** but no accented capitals, so a capitalised word
appears as "Ela", not "Éla".

## 6. Wild Pokémon themes (v0.1 swaps)

| Area | Change | Why |
|---|---|---|
| Route 1 (Lefkara hills) | Sentret | Terrace critters |
| Route 22 (Larnaka Salt Lake) | Doduo, Wingull | Waders and seabirds at the lake |
| Machairas Woods | Pineco, Hoothoot | Pine forest |
| Copper Mine | Aron, Nosepass | Copper and iron ore |
| Route 11 (Akrotiri) | Zangoose vs Seviper, Meowth on Route 6 | **St. Nicholas of the Cats**: monks' cats fought the snakes |
| Coastal fishing | Corsola, Chinchou | Mediterranean reef |
| Routes 12–13 (Pafos coast) | Luvdisc | Aphrodite's birthplace |
| Route 10 | Mareep | Upland sheep and goats |
| Route 23 (Olympos approach) | Skarmory | Griffon vultures |
| Tombs of Kings | Shuppet, Duskull | Restless spirits of the necropolis |
| Kantara Castle | Ponyta, Rapidash | Wild donkeys of Karpasia |
| Akamas Park (surf) | Squirtle | Loggerhead/green turtles at Lara Bay |

The National Pokédex is switched on when Prof. Elia gives you the Pokédex, so non-Kanto species
appear from the start.

---

## 7. Phase 2: the real island

### Proposed map layout (Cyprus-shaped)

```
            KERYNEIA ─── PENTADAKTYLOS ─── KANTARA ─── KARPASIA (tip)
               │                                   
 POLIS ── AKAMAS          LEFKOSIA (capital, walled)        AMMOCHOSTOS bay
   │                       │        │                         │
 PAFOS ── TROODOS ── MT. OLYMPOS    LEFKARA ── LARNAKA ── AGIA NAPA ── CAPE GRECO
   │      (Kykkos, Omodos)            │
 PETRA TOU ROMIOU ── KOURION ── LEMESOS ── AKROTIRI salt lake
```

### Story hooks
- **Villain team:** replace Team Rocket with a team that sells off the island's heritage,
  e.g. smuggling antiquities from the Tombs and the Kyrenia wreck.
- **Legendaries:** an Aphrodite sea-foam legend at Petra tou Romiou; a copper titan in the mines;
  the Digenis boulder at Pafos.
- **Festivals as events:** *Kataklysmos* (water festival, Pentecost) at Larnaka;
  Limassol Carnival; Easter *lambratzia* bonfires; *Anthestiria* flower festival.
- **Minigames:** *tavli* (backgammon) at a kafeneio in place of the Game Corner; a halloumi or
  commandaria trade quest.

### Regional creatures (fakemon) wishlist
| Concept | Real inspiration |
|---|---|
| Mouflon line (Normal/Rock) | **Cyprus mouflon** (*agrinó*), the national animal |
| Copper golem (Steel/Fire) | Ancient copper ingots shaped like oxhides |
| Sea-foam goddess (Water/Fairy-ish, legendary) | Aphrodite at Petra tou Romiou |
| Whip snake (Dark/Water) | Cyprus whip snake |
| Carob beetle (Bug/Grass) | Carob, "black gold" of Cyprus |
| Flamingo (Flying/Water) | Larnaka Salt Lake |
| Lace moth (Bug/Fairy) | Lefkara lace |

---

## 8. Source layout (in the repository)

```
kypros/
  rename.py        Kanto→Kypros renames, only inside in-game strings (idempotent)
  content.py       Hand-written dialogue, signs, gym/E4 intros, name presets
  encounters.py    Wild encounter theme swaps
  textwidth.py     Measures text lines in real font pixels (catches text-box overflow)
  tools/shot.c     Headless mGBA harness: scripted input → screenshots
```

Build: `make -j4` in the repo root, with agbcc and `arm-none-eabi` binutils installed.

## 9. Assets I need from you

GBA graphics limits: **16 colors per sprite or tile palette** (one is transparent), saved as indexed PNG.

1. **Your local knowledge.** Which villages, foods, sayings, festivals and folk tales matter most to you.
   Check the dialect in section 5 and correct anything that sounds wrong to a Cypriot.
2. **Region map.** A Cyprus-shaped town map: 240×160 px, indexed PNG, up to 16 colors.
   A rough sketch is fine; I'll convert it.
3. **Tileset references, or pixel art if you or a friend can make it:**
   - stone village houses with wooden balconies (Lefkara, Omodos)
   - Byzantine church and monastery domes
   - olive, carob and pine trees
   - Venetian walls (Lefkosia)
   - mosaic floors (Kourion, Pafos)
   - a kafeneio interior
   - Salt Lake shoreline

   Format: 8×8 tiles, 16 colors per palette.
4. **Trainer sprites** (64×64, 16 colors) for the 8 leaders and the Elite Four, at least YIAYIA and DIGENIS.
   Overworld NPCs (16×32): yiayia in black, pappous with tavli, mouflon, cats.
5. **Fakemon art.** For each creature in section 7:
   - front and back, 64×64
   - menu icon, 32×32 (2 frames)
   - 16 colors

   Concept sketches are enough to start; pixel art can come later.
6. **Music.** MIDI files of Cypriot folk tunes (e.g. *tsiattista*, violin and *laouto* dances) for towns and
   battles. Gen-3 music is converted from MIDI. Use public-domain or self-arranged tunes only.
7. **Title screen logo** "KYPROS", if you'd like a custom one.
