#!/usr/bin/env python3
"""Kypros wild-encounter theming. Swaps species in FireRed tables, keeping levels
and rates. scope: 'all' = every slot of that species, 'rare' = only slots >= 6
(the 5%/4%/1% slots), 'common' = slots < 6. Idempotent."""
import json, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
F = ROOT / "src/data/wild_encounters.json"
L, W, FI = "land_mons", "water_mons", "fishing_mons"
RULES = [
  # LEFKARA hills: sentret scurries among the stone terraces
  ("MAP_ROUTE1", L, "RATTATA", "SENTRET", "rare"),
  # LARNAKA SALT LAKE (Route 22): seabirds & waders instead of Mankey
  ("MAP_ROUTE22", L, "MANKEY", "DODUO", "all"),
  ("MAP_ROUTE22", L, "SPEAROW", "WINGULL", "rare"),
  # MACHAIRAS WOODS: pine forest
  ("MAP_VIRIDIAN_FOREST", L, "METAPOD", "PINECO", "rare"),
  ("MAP_VIRIDIAN_FOREST", L, "KAKUNA", "HOOTHOOT", "rare"),
  # COPPER MINE: Cyprus gave copper its name (Kypros -> cuprum)
  ("MAP_MT_MOON_1F", L, "PARAS", "ARON", "all"),
  ("MAP_MT_MOON_B2F", L, "PARAS", "ARON", "all"),
  ("MAP_MT_MOON_B2F", L, "CLEFAIRY", "NOSEPASS", "rare"),
  # Akrotiri / St. Nicholas of the Cats: cats vs. snakes
  ("MAP_ROUTE11", L, "DROWZEE", "ZANGOOSE", "rare"),
  ("MAP_ROUTE11", L, "EKANS", "SEVIPER", "rare"),
  ("MAP_ROUTE6", L, "ODDISH", "MEOWTH", "rare"),
  # Coastal fishing: Mediterranean reef life
  ("MAP_ROUTE11", FI, "PSYDUCK", "CORSOLA", "all"),
  ("MAP_ROUTE10", FI, "PSYDUCK", "CORSOLA", "all"),
  ("MAP_ROUTE19", FI, "PSYDUCK", "CHINCHOU", "all"),
  # PAFOS coast: Aphrodite's birthplace -> the love fish
  ("MAP_ROUTE12", FI, "PSYDUCK", "LUVDISC", "all"),
  ("MAP_ROUTE13", FI, "PSYDUCK", "LUVDISC", "all"),
  # PENTADAKTYLOS foothills: wild sheep
  ("MAP_ROUTE10", L, "VOLTORB", "MAREEP", "all"),
  # OLYMPOS approach: griffon vultures circle overhead
  ("MAP_ROUTE23", L, "FEAROW", "SKARMORY", "rare"),
  # TOMBS OF KINGS: new restless spirits
  ("MAP_POKEMON_TOWER_3F", L, "GASTLY", "SHUPPET", "rare"),
  ("MAP_POKEMON_TOWER_4F", L, "GASTLY", "SHUPPET", "rare"),
  ("MAP_POKEMON_TOWER_5F", L, "GASTLY", "DUSKULL", "rare"),
  ("MAP_POKEMON_TOWER_6F", L, "GASTLY", "DUSKULL", "rare"),
  # KANTARA CASTLE ruins (Karpasia): wild donkeys wander the ruins
  ("MAP_POKEMON_MANSION_1F", L, "GRIMER", "PONYTA", "all"),
  ("MAP_POKEMON_MANSION_2F", L, "GRIMER", "PONYTA", "all"),
  ("MAP_POKEMON_MANSION_3F", L, "GRIMER", "PONYTA", "all"),
  ("MAP_POKEMON_MANSION_B1F", L, "GRIMER", "RAPIDASH", "all"),
  # AKAMAS PARK: loggerhead & green turtles nest at Lara Bay
  ("MAP_SAFARI_ZONE_CENTER", W, "PSYDUCK", "SQUIRTLE", "rare"),
  ("MAP_SAFARI_ZONE_EAST", W, "PSYDUCK", "SQUIRTLE", "rare"),
  ("MAP_SAFARI_ZONE_NORTH", W, "PSYDUCK", "SQUIRTLE", "rare"),
  ("MAP_SAFARI_ZONE_WEST", W, "PSYDUCK", "SQUIRTLE", "rare"),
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
