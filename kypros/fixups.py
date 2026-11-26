#!/usr/bin/env python3
"""Post-rename fixes: text-box overflow rewording, code symbol remaps, script tweaks. Idempotent."""
import re, glob, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
def edit(path, pairs, required=True):
    p = ROOT / path; s = p.read_text(encoding="utf-8"); o = s
    for a, b in pairs:
        if a in s: s = s.replace(a, b)
        elif required and b not in s: raise SystemExit(f"fixups: '{a}' not found in {path}")
    if s != o: p.write_text(s, encoding="utf-8")

# 1) Lines that grew past the text box after renaming (checked with textwidth.py)
OVERFLOW = {
 "I went inside PENTADAKTYLOS, but it's": "I went in PENTADAKTYLOS, but it's",
 "Master FIDIAS comes from a long line": "FIDIAS comes from a long line",
 "DIGENIS, who's a senior ahead of me,": "DIGENIS, my senior,",
 "It's a big map of the KYPROS region.": "A big map of the KYPROS region.",
 "Weren't those fossils from COPPER MINE": "Were those fossils from COPPER MINE",
 "A meteorite that fell on COPPER MINE.": "A meteorite from COPPER MINE.",
 "You can call me EVAGORAS the dragon": "Call me EVAGORAS the dragon",
 "You ruined our plans at COPPER MINE!": "You ruined us at COPPER MINE!",
 "If you're aiming to reach AMMOCHOSTOS": "If you're heading to AMMOCHOSTOS",
 "AMMOCHOSTOS\\n\"\n    .string \"TOWN, take PENTADAKTYLOS.": "AMMOCHOSTOS,\\n\"\n    .string \"take PENTADAKTYLOS.",
 "go to LEFKOSIA\\l\"\n    .string \"CITY…\\l": "go to LEFKOSIA…\\l\"\n    .string \"…\\l",
 "PENTADAKTYLOS appears to be a good": "PENTADAKTYLOS seems a good",
 "PETROS is cool. He's not just tough.": "PETROS is cool. Not just tough.",
 "PROF. ELIA reportedly lives with his\\n\"\n\t.string \"grandchildren, DAISY and {RIVAL}.$": "PROF. ELIA reportedly lives with\\n\"\n\t.string \"his grandkids, DAISY and {RIVAL}.$",
 "PROF. ELIA reportedly lives with his\\n\"\n\t.string \"grandchildren DAISY and {RIVAL}.$": "PROF. ELIA reportedly lives with\\n\"\n\t.string \"his grandkids, DAISY and {RIVAL}.$",
 "PETROS rarely laughs, but is said to\\n\"\n\t.string \"be unable to stop if he starts.$": "PETROS rarely laughs, but they say\\n\"\n\t.string \"he can't stop once he starts.$",
 "DIGENIS apparently joined the ELITE": "DIGENIS joined the ELITE",
 "EVAGORAS's grandfather is thought to": "EVAGORAS's grandpa is thought to",
 "I saw you in LEFKOSIA, so I decided\\n\"\n    .string \"to see if you got better!$": "I saw you in LEFKOSIA, so I\\n\"\n    .string \"wanted to see if you got better!$",
}
for f in glob.glob(str(ROOT / "data/**/*.inc"), recursive=True):
    p = pathlib.Path(f); s = p.read_text(encoding="utf-8"); o = s
    for a, b in OVERFLOW.items(): s = s.replace(a, b)
    if s != o: p.write_text(s, encoding="utf-8")

# 2) region_map.c refers to generated name symbols; remap to the renamed ones
code = (ROOT / "kypros/rename.py").read_text(encoding="utf-8")
ren = eval(re.search(r"RENAMES = (\[.*?\n\])", code, re.S).group(1))
def sym(name): return "sMapsecName_" + re.sub(rb"[^A-Za-z0-9]", b"_", name.encode("utf-8")).decode()
gen_src = (ROOT / "src/data/region_map/region_map_sections.json").read_text(encoding="utf-8")
rm = ROOT / "src/region_map.c"; s = rm.read_text(encoding="utf-8")
for old, new in ren:
    a, b = sym(old), sym(new)
    s = re.sub(r"\b" + re.escape(a) + r"\b", b, s)
rm.write_text(s, encoding="utf-8")

# 3) National Dex from day one (non-Kanto species appear in the wild)
edit("data/maps/PalletTown_ProfessorOaksLab/scripts.inc",
     [("\tsetflag FLAG_SYS_POKEDEX_GET\n\tspecial SetUnlockedPokedexFlags",
       "\tsetflag FLAG_SYS_POKEDEX_GET\n\tspecial EnableNationalPokedex  @ KYPROS\n\tspecial SetUnlockedPokedexFlags")])
print("fixups applied")
