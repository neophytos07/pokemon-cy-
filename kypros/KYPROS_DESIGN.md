# Pokémon Kypros: region design (v0.4)

A FireRed hack set on an island region modelled on Cyprus, treated as one unified island and using
**Greek place names only**. It is built from source on the `pret/pokefirered` decompilation. Every change
lives as plain text and scripts in `kypros/`, and `kypros/build_all.sh` rebuilds the whole hack from vanilla.

---

## 1. How to play

1. Start from your own **Pokémon FireRed (USA) v1.0** ROM (BPRE rev 0, SHA-1 `41cb23d8dccc8ebd7c649cd8fbb58eeace6e2fdc`).
2. Apply `Kypros_v0.4_FireRed_US_v1.0.xdelta` with [Rom Patcher JS](https://www.marcrobledo.com/RomPatcher.js/) or Delta Patcher.

## 2. What changed in v0.2

- **The places now follow the real island.** Every FireRed story slot was re-assigned to the Cypriot
  place that sits in the same position on the island (table below).
- **New Town Map**, generated from real elevation (SRTM) and the Natural Earth coastline. It shows:
  - the Troodos range and the Mt. Olympos summit
  - the Pentadaktylos (Kyrenia) ridge
  - the Mesaoria flatlands around Lefkosia
  - the Akrotiri peninsula and its salt lake / marsh
  - the Larnaka salt lake
  - the Karpas and Akamas peninsulas

  The cursor grid places each town and route at its real coordinates (10 km per cell).
- **Greek names only:** Turkish-name presets removed; the island is presented as a whole.
- **Cypriot slang** across townsfolk, leaders and Mom (glossary in section 5).
- Wild encounters re-themed for the new geography.
- **Overworld blueprint** for the next phase: a walkable-scale terrain plan of the island,
  557×346 tiles at 400 m per tile (`kypros/overworld/blueprint.png`).

**Still Kanto-shaped:** the maps you walk on (towns and routes) are still FireRed's layouts.
Rebuilding them on the real island is phase 3.

## 3. Places

| FireRed slot | KYPROS | Where it really is | Why it fits that slot |
|---|---|---|---|
| Pallet Town | **KOUKLIA** | SW coast; Aphrodite's sanctuary (Palaipafos) | Quiet home village; Pafos is next door |
| Viridian City | **PAFOS** | SW coast | Final gym city; mosaics and kings |
| Viridian Forest | **PAFOS FOREST** | Pine forest between Pafos and Polis | Forest between the 1st and 2nd towns |
| Pewter City | **POLIS** | NW, Chrysochous bay | Museum + ROCK gym; the Akamas cliffs |
| Mt. Moon | **COPPER MINE** | Skouriotissa, Morfou bay | Cyprus gave copper its name |
| Cerulean City | **KERYNEIA** | North coast harbor | WATER gym; ancient shipwreck |
| Cerulean Cave | **AGIOS ILARION** | Castle above Keryneia | Post-game dungeon |
| Route 24–25 | Lapithos → **Cape Kormakitis** | NW coast | The PC developer's lighthouse cottage |
| Saffron City | **LEFKOSIA** | Centre of the Mesaoria | Walled capital at the island's centre |
| Celadon City | **MORFOU** | West of Lefkosia | GRASS gym in the orange groves |
| Lavender Town | **AMMOCHOSTOS** | East coast | Next to ancient Salamis |
| Pokémon Tower | **SALAMIS TOMBS** | Royal tombs of Salamis | The haunted tower |
| Rock Tunnel | **PENTADAKTYLOS** | Range east of Keryneia | Between Keryneia and Ammochostos |
| Vermilion City | **LEMESOS** | South coast port | Port, ship, ELECTRIC gym |
| S.S. Anne | **S.S. KYPRIS** | Lemesos harbor | *Kypris*: Aphrodite's epithet |
| Diglett's Cave | **NEOLITHIC DIG** | Choirokoitia ↔ Lempa | Long tunnel across the south |
| Fuchsia City | **LARNAKA** | SE coast | POISON gym; Safari Zone |
| Safari Zone | **SALT LAKE** | Larnaka salt lake | Flamingos, waders, reeds |
| Route 12–15 | Agia Napa / Cape Greco coast | SE | Coast road into Larnaka |
| Route 16–18 | Morfou → Troodos foothills → Larnaka | | The long downhill ride |
| Cinnabar Island | **KOURION** | Cliffs west of Lemesos | FIRE gym; lab; reached by sea |
| Pokémon Mansion | **ROMAN VILLA** | Villa of Eustolios, Kourion | |
| Seafoam Islands | **AKROTIRI CAVES** | Cape Gata, Akrotiri | Sea route between Kourion and Larnaka |
| Victory Road | **OLYMPOS PASS** | Troodos | |
| Indigo Plateau | **MT. OLYMPOS** | 1,952 m summit | The Pokémon League |

The Karpas peninsula, Lefkara, Kykkos, Omodos and Agia Napa are drawn on the maps. They become
real locations in phase 3, when the overworld is rebuilt.

## 4. People

| Role | Name | City | Concept |
|---|---|---|---|
| Professor | **PROF. ELIA** | Kouklia | *Elia* = olive (Oak → Olive) |
| Gym 1 Rock | **PETROS** | Polis | *Petra* = rock; sea cliffs of the Akamas |
| Gym 2 Water | **MARINA** | Keryneia | Harbor diver |
| Gym 3 Electric | **LAMBROS** | Lemesos | "Ela re! … re koumbáre!" |
| Gym 4 Grass | **DAFNI** | Morfou | Laurel; orange blossom |
| Gym 5 Poison | **FIDIAS** | Larnaka | *Fídi* = snake |
| Gym 6 Psychic | **ZENOVIA** | Lefkosia | Stoic, after Zeno of Kition |
| Gym 7 Fire | **HAMBIS** | Kourion | Souvla master: "Kopiáste!" |
| Gym 8 Ground | GIOVANNI | Pafos | Kept for now |
| Elite Four | **CHIONI**, **DIGENIS**, **YIAYIA**, **EVAGORAS** | Mt. Olympos | Snow; Digenis legend; grandma; king of Salamis |

Player name presets: ANDREAS, NICOS, GIORGOS, MARIOS… / ELENI, MARIA, ANNA, CHRYSO, DESPO…
Rival presets: PANIKOS, STAVROS, MIKIS, KOULIS.

## 5. Cypriot slang used in dialogue

The game font has lowercase á é í ó ú but no accented capitals, so a capitalised word is written "Ela", not "Éla".

| In game | Meaning |
|---|---|
| Ela! / Ela re! | Come on! / Hey, man! |
| Kalós írtes | Welcome |
| re koumbáre | buddy, mate |
| Inda pou kámneis? | How's it going? / What are you up to? |
| Étsi en! | That's how it is! |
| Aman! | Oh my! / Ugh! |
| Pellára! | Madness! |
| En tzai pellós | He's a bit crazy |
| oúllos o kósmos | everybody |
| kaftó | boiling hot |
| Kopiáste! | Come, join us at the table! |
| kafés, kafenío, távli | coffee, coffee house, backgammon |
| pappoú / yiayiá | grandpa / grandma |
| koulourákia | holiday cookies |
| áde | come on / let's go |

## 6. Wild Pokémon themes

| Where | What | Why |
|---|---|---|
| Kouklia ↔ Pafos | Sentret | Farm terraces |
| Pafos Forest | Pineco, Hoothoot | Pine forest |
| Copper Mine | Aron, Nosepass | Copper and iron ore |
| Route 11 (Akrotiri side of Lemesos) | Zangoose vs Seviper | St. Nicholas of the Cats |
| Route 6 | Meowth | The island's cats |
| Sea off Kouklia (Route 21) | Luvdisc, Squirtle | Aphrodite's birthplace; sea turtles |
| Coasts | Corsola, Chinchou | Mediterranean reef |
| Pentadaktylos | Mareep, Ponyta | Hill sheep; wild donkeys toward the Karpas |
| Olympos approach | Skarmory | Griffon vultures |
| Salamis Tombs | Shuppet, Duskull | Restless spirits |
| Salt Lake | Doduo, Wingull | Waders and seabirds |

The National Pokédex is on from the start.

---

## 7. Phase 3: rebuilding the overworld on the real island

### Done: ROUTE 1, KOUKLIA → PAFOS (v0.3)

Route 1 is rebuilt from real terrain: 62×28 tiles at 300 m per tile (`kypros/overworld/route1.py`).
- **Orientation:** KOUKLIA attaches at the south-east corner and PAFOS (Ktima, the upper town) at the north-west,
  exactly as they sit on the island.
- **Coast:** the real coastline runs diagonally, with the sea and beaches to the south-west.
- **Road:** follows the old coast road across the plain, about 1 km inland, passing through Geroskipou.
- **Ledges:** appear where the real ground drops toward the sea.
- **Inland:** fields of tall grass on the farmland, and the forested Pafos foothills in the north-east.
- **Tiles:** chosen by `autotile.py`, which learned 19,208 tile patterns from FireRed's own maps,
  so shorelines, forest edges and path edges use the same tiles Game Freak used.
- **Tested:** in an emulator, the player walks the whole road from Kouklia's exit into Pafos.

### Done: KOUKLIA and PAFOS at real-life scale (v0.4)

Both towns keep FireRed's original town core at the same coordinates, so every story scene, door,
respawn point and the credits camera still work. They grow outward from that core (`kypros/overworld/towns.py`).

**KOUKLIA** is a small historic hill village (~700 people), 34×20 tiles, still the smallest place on the map.
- It grows east, along a lane through the old tree wall, to the **Sanctuary of Aphrodite at Palaipafos**:
  a fenced excavation with a sand floor and standing stones.
- New: one more stone village house, an archaeologist who points you to Petra tou Romiou, and the village yiayia.

**PAFOS** is a city, 48×58 tiles, nearly three times Kouklia's area.
- FireRed's town is now **Ktima**, the upper town, with its rock cliffs as the escarpment.
- A new district, **Kato Pafos**, is generated below it from the real coastline (~90 m per tile):
  - the promontory with the **House of Dionysos mosaics park** and the **lighthouse**
  - the **harbour quay** and **Pafos Castle**
  - the avenue down from Ktima, streets of houses, and beaches
  - the road east toward Geroskipou, where **Route 1** now joins
- New NPCs: a fisherman on the quay, a tourist at the mosaics, and a yiayia, all speaking Cypriot.

**Tested in the emulator:**
- Walked Route 1 into Kato Pafos, along the quay, and talked to the fisherman.
- In Kouklia, read the sanctuary sign and talked to the yiayia.

**Not yet changed:** Route 22 still leaves Pafos on the west. It gets re-pointed east toward Troodos when Route 22 is rebuilt.

### Method for the remaining routes

`kypros/overworld/blueprint.png` covers the island at 1 tile = 400 m. Each pixel is one metatile,
coloured by terrain class: sea, beach, plain, lowland, hills, forest, mountain, peak, salt lake.

The plan:
1. Cut the blueprint into map-sized rectangles and assign each one to an existing town or route map,
   so building interiors, gyms, warps and story scripts keep working.
2. Generate each map's metatiles from the terrain classes:
   - water, sand, grass and tall grass
   - trees and forest
   - mountain cliffs
   - roads along the real road corridors
3. Stamp the existing town blocks (buildings and warps) at the real town positions, and re-place NPCs,
   trainers and story triggers along the new routes.
4. Add new places such as Karpas, Lefkara, Kykkos and Omodos as their own maps.

This is the largest step. It is all scripted, but it needs playtesting route by route.

## 8. Source layout

```
kypros/
  build_all.sh         one-command rebuild from vanilla (usage: kypros/build_all.sh <vanilla-commit>)
  rename.py            Kanto → Kypros names, only inside in-game strings
  fixups.py            text-box overflow rewording, symbol remaps, National Dex
  content.py           hand-written dialogue, signs, leaders, slang NPCs, name presets
  encounters.py        wild encounter theme swaps
  textwidth.py         measures text in real font pixels (catches text-box overflow)
  geo/                 SRTM + Natural Earth → cyprus_grid.npz (10″ grid; fetch.sh, make_grid.py)
  regionmap/build.py   town map art, palette and cursor grid from the real terrain
  overworld/           walkable-scale terrain blueprint for phase 3
  tools/shot.c         headless mGBA runner: scripted input → screenshots
```

Data sources: NASA SRTM elevation (via AWS Terrain Tiles) and Natural Earth (public domain).

## 9. Assets that would help (optional: none are blocking)

- **Local knowledge:** corrections to the slang in section 5; the sayings, foods, festivals and legends you'd like in the game.
- **Tileset art** (8×8 tiles, 16 colours) for Cypriot buildings:
  - stone village houses with balconies
  - church domes
  - olive, carob and pine trees
  - the Venetian walls of Lefkosia
  - mosaics
- **Trainer sprites** (64×64, 16 colours) for the leaders and Elite Four.
- **Fakemon art**, starting with a Cyprus mouflon line.
- **Music:** MIDI files of Cypriot folk tunes (public domain or your own arrangements).
