#!/usr/bin/env python3
"""Kypros rename pass: rewrites Kanto names -> Cypriot names, ONLY inside
in-game string literals (.string "..." in .inc, _("...") in C). Idempotent."""
import re, json, pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent

# Order matters: longer phrases first.
RENAMES = [
    ("PALLET TOWN", "LEFKARA"), ("VIRIDIAN CITY", "LARNAKA"), ("PEWTER CITY", "KOURION"),
    ("CERULEAN CITY", "KERYNEIA"), ("LAVENDER TOWN", "PAFOS"), ("VERMILION CITY", "LEMESOS"),
    ("CELADON CITY", "AGIA NAPA"), ("FUCHSIA CITY", "POLIS"), ("CINNABAR ISLAND", "KARPASIA"),
    ("INDIGO PLATEAU", "MT. OLYMPOS"), ("SAFFRON CITY", "LEFKOSIA"),
    ("VIRIDIAN FOREST", "MACHAIRAS WOODS"), ("MT. MOON", "COPPER MINE"),
    ("ROCK TUNNEL", "PENTADAKTYLOS"), ("POKéMON TOWER", "TOMBS OF KINGS"),
    ("SEAFOAM ISLANDS", "GRECO SEA CAVES"), ("DIGLETT'S CAVE", "NEOLITHIC DIG"),
    ("SAFARI ZONE", "AKAMAS PARK"), ("POKéMON MANSION", "KANTARA CASTLE"),
    ("CERULEAN CAVE", "AVAKAS GORGE"), ("POWER PLANT", "SOLAR PLANT"),
    ("VICTORY ROAD", "OLYMPOS PASS"), ("S.S. ANNE", "S.S. KYPRIS"),
    # bare city words (after the phrases above)
    ("PALLET", "LEFKARA"), ("VIRIDIAN", "LARNAKA"), ("PEWTER", "KOURION"),
    ("CERULEAN", "KERYNEIA"), ("LAVENDER", "PAFOS"), ("VERMILION", "LEMESOS"),
    ("CELADON", "AGIA NAPA"), ("FUCHSIA", "POLIS"), ("CINNABAR", "KARPASIA"),
    ("INDIGO", "OLYMPOS"), ("SAFFRON", "LEFKOSIA"), ("KANTO", "KYPROS"),
    # people
    ("PROF. OAK", "PROF. ELIA"), ("OAK", "ELIA"),
    ("BROCK", "PETROS"), ("MISTY", "MARINA"), ("LT. SURGE", "LAMBROS"), ("SURGE", "LAMBROS"),
    ("ERIKA", "DAFNI"), ("KOGA", "AKAMAS"), ("SABRINA", "ZENOVIA"), ("BLAINE", "HAMBIS"),
    ("LORELEI", "CHIONI"), ("BRUNO", "DIGENIS"), ("AGATHA", "YIAYIA"), ("LANCE", "EVAGORAS"),
]
SKIP_FILES = {"src/data/text/species_names.h", "src/data/text/move_names.h",
              "src/data/text/abilities.h", "src/data/pokemon/pokedex_entries.h"}
PATTERNS = [(re.compile(r'(?<![A-Za-z])' + re.escape(a) + r'(?![A-Za-z])'), b) for a, b in RENAMES]
STR_INC = re.compile(r'(\.string\s+")((?:[^"\\]|\\.)*)(")')
STR_C = re.compile(r'((?:\b_|COMPOUND_STRING)\(")((?:[^"\\]|\\.)*)("\))')

def visible_len(s):
    s = re.sub(r'\{PLAYER\}|\{RIVAL\}', 'XXXXXXX', s)
    s = re.sub(r'\{[^}]*\}', '', s)
    s = re.sub(r'\\[nlp]', '', s)
    return len(s.rstrip('$'))

def sub_all(text):
    for p, b in PATTERNS:
        text = p.sub(b, text)
    return text

warnings, changed = [], 0
def process(path, rx):
    global changed
    rel = str(path.relative_to(ROOT))
    if rel in SKIP_FILES: return
    src = path.read_text(encoding="utf-8")
    def repl(m):
        new = sub_all(m.group(2))
        if new != m.group(2) and visible_len(new) > max(visible_len(m.group(2)), 34):
            warnings.append(f"{rel}: {visible_len(new)} chars: {new}")
        return m.group(1) + new + m.group(3)
    out = rx.sub(repl, src)
    if out != src:
        path.write_text(out, encoding="utf-8"); changed += 1

for p in (ROOT / "data").rglob("*.inc"): process(p, STR_INC)
for p in list((ROOT / "src").rglob("*.c")) + list((ROOT / "src").rglob("*.h")):
    if "region_map_entry_strings" in p.name: continue  # generated
    process(p, STR_C)

# Region map section names
j = ROOT / "src/data/region_map/region_map_sections.json"
data = json.loads(j.read_text(encoding="utf-8"))
for sec in data["map_sections"]:
    if "name" in sec: sec["name"] = sub_all(sec["name"])
j.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

print(f"files changed: {changed}")
print("possible overflow lines:", len(warnings))
for w in warnings: print("  " + w)
