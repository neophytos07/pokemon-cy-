#!/usr/bin/env python3
"""Kypros wild-encounter theming. Swaps species in FireRed tables, keeping levels
and rates. scope: 'all' = every slot of that species, 'rare' = only slots >= 6
(the 5%/4%/1% slots), 'common' = slots < 6. Idempotent."""
import json, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
F = ROOT / "src/data/wild_encounters.json"
L, W, FI = "land_mons", "water_mons", "fishing_mons"
RULES = [
  # KOUKLIA -> PAFOS farmland (Route 1): sentret among the carob terraces
  ("MAP_ROUTE1", L, "RATTATA", "SENTRET", "rare"),
  # PAFOS coast toward Troodos (Route 22): seabirds
  ("MAP_ROUTE22", L, "SPEAROW", "WINGULL", "rare"),
  # PAFOS FOREST: pine forest
  ("MAP_VIRIDIAN_FOREST", L, "METAPOD", "PINECO", "rare"),
  ("MAP_VIRIDIAN_FOREST", L, "KAKUNA", "HOOTHOOT", "rare"),
  # COPPER MINE (Skouriotissa): Kypros -> cuprum
  ("MAP_MT_MOON_1F", L, "PARAS", "ARON", "all"),
  ("MAP_MT_MOON_B2F", L, "PARAS", "ARON", "all"),
  ("MAP_MT_MOON_B2F", L, "CLEFAIRY", "NOSEPASS", "rare"),
  # Akrotiri, next to LEMESOS: St. Nicholas of the Cats -- cats vs snakes
  ("MAP_ROUTE11", L, "DROWZEE", "ZANGOOSE", "rare"),
  ("MAP_ROUTE11", L, "EKANS", "SEVIPER", "rare"),
  ("MAP_ROUTE6", L, "ODDISH", "MEOWTH", "rare"),
  # Mediterranean reef life
  ("MAP_ROUTE11", FI, "PSYDUCK", "CORSOLA", "all"),
  ("MAP_ROUTE12", FI, "PSYDUCK", "CORSOLA", "all"),
  ("MAP_ROUTE19", FI, "PSYDUCK", "CHINCHOU", "all"),
  # Petra tou Romiou, Aphrodite's birthplace (sea off KOUKLIA, Route 21): love fish & turtles
  ("MAP_ROUTE21_NORTH", FI, "PSYDUCK", "LUVDISC", "all"),
  ("MAP_ROUTE21_SOUTH", FI, "PSYDUCK", "LUVDISC", "all"),
  ("MAP_ROUTE21_NORTH", W, "TENTACOOL", "SQUIRTLE", "rare"),
  ("MAP_ROUTE21_SOUTH", W, "TENTACOOL", "SQUIRTLE", "rare"),
  # PENTADAKTYLOS & toward the Karpas: sheep and wild donkeys
  ("MAP_ROUTE10", L, "VOLTORB", "MAREEP", "all"),
  ("MAP_ROUTE9", L, "SPEAROW", "PONYTA", "rare"),
  # OLYMPOS approach: griffon vultures
  ("MAP_ROUTE23", L, "FEAROW", "SKARMORY", "rare"),
  # SALAMIS TOMBS
  ("MAP_POKEMON_TOWER_3F", L, "GASTLY", "SHUPPET", "rare"),
  ("MAP_POKEMON_TOWER_4F", L, "GASTLY", "SHUPPET", "rare"),
  ("MAP_POKEMON_TOWER_5F", L, "GASTLY", "DUSKULL", "rare"),
  ("MAP_POKEMON_TOWER_6F", L, "GASTLY", "DUSKULL", "rare"),
  # LARNAKA SALT LAKE: waders in the reeds, no freshwater ducks
  ("MAP_SAFARI_ZONE_CENTER", L, "VENONAT", "DODUO", "all"),
  ("MAP_SAFARI_ZONE_NORTH", L, "PARAS", "DODUO", "all"),
  ("MAP_SAFARI_ZONE_CENTER", W, "PSYDUCK", "WINGULL", "all"),
  ("MAP_SAFARI_ZONE_EAST", W, "PSYDUCK", "WINGULL", "all"),
  ("MAP_SAFARI_ZONE_NORTH", W, "PSYDUCK", "WINGULL", "all"),
  ("MAP_SAFARI_ZONE_WEST", W, "PSYDUCK", "WINGULL", "all"),
]
d = json.loads(F.read_text(encoding="utf-8"))
enc = {e["map"]: e for g in d["wild_encounter_groups"] for e in g["encounters"]
       if e["base_label"].endswith("_FireRed")}
hits = 0
for m, table, a, b, scope in RULES:
    mons = enc[m][table]["mons"]; n = 0
    for i, x in enumerate(mons):
        cut = 6 if len(mons) == 12 else 2
        ok = scope == "all" or (scope == "rare" and i >= cut) or (scope == "common" and i < cut)
        if ok and x["species"] == "SPECIES_" + a:
            x["species"] = "SPECIES_" + b; n += 1
    if n == 0 and not any(x["species"] == "SPECIES_" + b for x in mons):
        print(f"WARN no slot matched: {m} {table} {a}->{b} ({scope})")
    hits += n
F.write_text(json.dumps(d, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
print("slots changed:", hits)
