#!/usr/bin/env python3
"""Kypros hand-written content: replaces labelled text blocks in .inc files.
Each entry: (file, label, text). In text, newline-separated lines; a line ending
with '\\p' / '\\l' / '\\n' keeps that control; the final '$' is added for you."""
import re, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
GYM = "{PLAY_BGM}{MUS_ENCOUNTER_GYM_LEADER}"

T = {}
def put(f, label, body): T.setdefault(f, []).append((label, body))

# ---------------- Professor ELIA's intro ----------------
NI = "data/text/new_game_intro.inc"
put(NI, "gOakSpeech_Text_WelcomeToTheWorld", r"""Ela! Kalós írtes!\n
Welcome, welcome!\p
Welcome to the island of KYPROS,\n
and to the world of POKéMON!\p
My name is ELIA.\n
Like the olive, I'm rooted here.\p
People affectionately call me\n
the POKéMON PROFESSOR.\p""")
put(NI, "gOakSpeech_Text_IStudyPokemon", r"""For some people, POKéMON are pets.\n
Others use them for battling.\p
As for myself…\p
I study the POKéMON of KYPROS,\n
from the TROODOS peaks to the sea.\p""")
put(NI, "gOakSpeech_Text_LetsGo", r"""{PLAYER}!\p
Your very own POKéMON legend is\n
about to unfold on KYPROS!\p
Sun, sea, mountains, and mezé…\n
Adventure awaits! So áde, let's go!""")

# ---------------- Town signs ----------------
signs = {
 ("PalletTown", "PalletTown_Text_TownSign"): "KOUKLIA\\n\nWhere Aphrodite's Temple Stands",
 ("ViridianCity", "ViridianCity_Text_CitySign"): "PAFOS\\n\nCity of Mosaics and Kings",
 ("PewterCity", "PewterCity_Text_CitySign"): "POLIS\\n\nGateway to the Wild AKAMAS",
 ("CeruleanCity", "CeruleanCity_Text_CitySign"): "KERYNEIA\\n\nA Harbor Watched by a Castle",
 ("LavenderTown", "LavenderTown_Text_TownSign"): "AMMOCHOSTOS\\n\nGuardian of Ancient SALAMIS",
 ("VermilionCity", "VermilionCity_Text_CitySign"): "LEMESOS\\n\nPort of Wine and Carnival",
 ("CeladonCity", "CeladonCity_Text_CitySign"): "MORFOU\\n\nCity of Orange Blossoms",
 ("FuchsiaCity", "FuchsiaCity_Text_CitySign"): "LARNAKA\\n\nWhere Flamingos Winter",
 ("CinnabarIsland", "CinnabarIsland_Text_IslandSign"): "KOURION\\n\nTheater on the Cliffs",
 ("SaffronCity", "SaffronCity_Text_CitySign"): "LEFKOSIA\\n\nThe Walled Heart of KYPROS",
}
for (m, label), body in signs.items(): put(f"data/maps/{m}/text.inc", label, body)

# ---------------- MOM ----------------
H = "data/maps/PalletTown_PlayersHouse_1F/text.inc"
put(H, "PalletTown_PlayersHouse_1F_Text_AllBoysLeaveOakLookingForYou", r"""MOM: …Right.\n
All boys leave home someday.\l
Just like your father did.\p
Here, take some koulourákia for\n
the road. Don't argue!\p
Oh, and PROF. ELIA next door was\n
looking for you.""")
put(H, "PalletTown_PlayersHouse_1F_Text_AllGirlsLeaveOakLookingForYou", r"""MOM: …Right.\n
All girls leave home someday.\l
Just like I did, years ago.\p
Here, take some koulourákia for\n
the road. Don't argue!\p
Oh, and PROF. ELIA next door was\n
looking for you.""")
put(H, "PalletTown_PlayersHouse_1F_Text_YouShouldTakeQuickRest", r"""MOM: {PLAYER}! Ela, sit!\n
You should take a quick rest.""")
put(H, "PalletTown_PlayersHouse_1F_Text_LookingGreatTakeCare", r"""MOM: Oh, good! You and your\n
POKéMON are looking great.\l
Call your mother sometimes, eh?""")

# ---------------- GYM LEADERS ----------------
put("data/maps/PewterCity_Gym/text.inc", "PewterCity_Gym_Text_BrockIntro", r"""Kaliméra. I'm PETROS,\n
LEADER of the POLIS GYM.\p
Beyond this town lie the sea cliffs\n
and gorges of the AKAMAS.\p
Waves have beaten those rocks for\n
a million years…\p
And still the stone endures.\n
My ROCK POKéMON are the same.\p
Let's see if you can crack stone\n
that the sea itself couldn't!""" + GYM)
put("data/maps/CeruleanCity_Gym/text.inc", "CeruleanCity_Gym_Text_MistyIntro", r"""Hi! I'm MARINA!\p
I grew up diving off the old\n
harbor walls of KERYNEIA.\p
An ancient merchant ship sank off\n
this coast over 2,000 years ago.\p
Want to see how you'll sink?\n
Then take on my WATER POKéMON!""" + GYM)
put("data/maps/VermilionCity_Gym/text.inc", "VermilionCity_Gym_Text_LtSurgeIntro", r"""Ela re! The name's LAMBROS!\p
It means “shining,” like the\n
lightning over LEMESOS bay!\p
This port runs on sunshine and\n
power, re koumbáre!\p
My ELECTRIC POKéMON zapped every\n
sailor who docked here.\p
I'll do the same to you!""" + GYM)
put("data/maps/CeladonCity_Gym/text.inc", "CeladonCity_Gym_Text_ErikaIntro", r"""Kalós írtes. I am DAFNI.\p
My name means laurel, the leaf\n
the ancients wove into crowns.\p
MORFOU is famous for its orange\n
groves. In spring, the whole town\l
smells of blossom.\p
My GRASS POKéMON are just as\n
tough as they are fragrant.\p
I will not lose easily!""" + GYM)
put("data/maps/FuchsiaCity_Gym/text.inc", "FuchsiaCity_Gym_Text_KogaIntro", r"""Fwahahaha!\p
I am FIDIAS! “Fídi” means snake,\n
and snakes are my specialty!\p
Around the SALT LAKE, my POISON\n
POKéMON wait among the reeds.\p
Can you endure their sting?\n
Hoo hah!""" + GYM)
put("data/maps/SaffronCity_Gym/text.inc", "SaffronCity_Gym_Text_SabrinaIntro", r"""I am ZENOVIA.\p
I follow ZENO of KITION, the\n
island's great STOIC philosopher.\p
Accept what you cannot change.\n
Master what you can.\p
Through that discipline, my\n
PSYCHIC powers awakened.\p
I foresaw your arrival.\n
I also foresee your defeat.""" + GYM)
put("data/maps/CinnabarIsland_Gym/text.inc", "CinnabarIsland_Gym_Text_BlaineIntro", r"""Hah! Kopiáste! I am HAMBIS!\p
I've grilled souvla below the\n
cliffs of KOURION for fifty years!\p
My FIRE POKéMON burn hotter than\n
an August afternoon in LEFKOSIA!\p
Come, share the heat!\n
You'd better have WATER handy!""" + GYM)

# ---------------- ELITE FOUR ----------------
E = "data/maps/PokemonLeague_{}/text.inc"
put(E.format("LoreleisRoom"), "PokemonLeague_LoreleisRoom_Text_Intro", r"""Welcome to the POKéMON LEAGUE.\p
I am CHIONI of the ELITE FOUR.\p
My name means “snow.” In winter,\n
it falls thick on MT. OLYMPOS.\p
People forget KYPROS has winter.\n
My ICE POKéMON never let them.\p
Are you ready?""" + GYM)
put(E.format("BrunosRoom"), "PokemonLeague_BrunosRoom_Text_Intro", r"""I am DIGENIS of the ELITE FOUR!\p
Legend says my namesake gripped the\n
mountains so hard he left five\l
fingermarks: PENTADAKTYLOS!\p
Then he hurled a boulder into the\n
sea at PAFOS!\p
My FIGHTING POKéMON carry that\n
same strength!\p
Hoo hah!""" + GYM)
put(E.format("AgathasRoom"), "PokemonLeague_AgathasRoom_Text_Intro", r"""Ah, come in, my child.\n
Have you eaten? You look thin.\p
I am YIAYIA of the ELITE FOUR.\p
I've lit candles for the departed\n
since before your mother was born.\p
My GHOST POKéMON keep me company\n
on the long village nights.\p
Now… let me show you how a\n
yiayiá battles!""" + GYM)
put(E.format("LancesRoom"), "PokemonLeague_LancesRoom_Text_Intro", r"""Ah! I've heard about you,\n
{PLAYER}!\p
I am EVAGORAS, named for the great\n
king of ancient SALAMIS.\p
I lead the ELITE FOUR.\p
A true king must be strong.\n
So must his POKéMON.\p
My DRAGONS will put you to the\n
test, {PLAYER}!""" + GYM)

# ---------------- Townsfolk speaking Cypriot ----------------
def npc(m, l, body): put(f"data/maps/{m}/text.inc", f"{m}_Text_{l}", body)
npc("PalletTown", "RaisingMonsToo", r"""Ela! I'm raising POKéMON too.\p
When they get strong, they'll\n
protect me. Étsi en!""")
npc("PalletTown", "CanStoreItemsAndMonsInPC", r"""Aman, technology! Pellára!\p
You can store items and POKéMON\n
as data in a PC now!""")
npc("ViridianCity", "GrandpaHasntHadCoffeeYet", r"""Pappoú! Don't be so grumpy!\p
I'm so sorry. He hasn't had his\n
kafés yet. Then he's an angel.""")
npc("ViridianCity", "CanCarryMonsAnywhere", r"""Inda pou kámneis? Those POKé BALLS\n
at your waist! You have POKéMON!\p
It's great that you can carry\n
POKéMON anytime, anywhere.""")
npc("PewterCity", "BrockOnlySeriousTrainerHere", r"""There aren't many serious POKéMON\n
TRAINERS here.\p
Most just sit at the kafenío\n
playing távli all day.\p
But POLIS GYM's PETROS isn't like\n
that, not one bit.""")
npc("CeruleanCity", "TrainerLifeIsToughIsntIt", r"""You're a TRAINER too, re?\p
Collecting, battling…\n
Tough life, eh, koumbáre?""")
npc("VermilionCity", "DidYouSeeSSAnneInHarbor", r"""Ela, did you see the S.S. KYPRIS\n
in the harbor? Big like a village!""")
npc("CeladonCity", "ScaldedTongueOnTea", r"""Aaaagh, aman…\n
I burned my tongue!\p
A nice yiayiá in the MANSION gave\n
me some mountain tea.\p
But it was kaftó, boiling hot!\n
Gotta cool it to drink it.""")
npc("SaffronCity", "SafeToGoOutAgain", r"""Ela! TEAM ROCKET is gone!\n
It's safe to go out again!""")
npc("SaffronCity", "PeopleComingBackToSaffron", r"""People fled from here when those\n
ROCKETS came.\p
Now oúllos o kósmos is coming back\n
to LEFKOSIA. The kafenía are full!""")
npc("LavenderTown", "TownKnownAsMonGraveSite", r"""This town watches over the\n
ancient kings of SALAMIS.\p
Memorial services are held in\n
SALAMIS TOMBS.""")
npc("FuchsiaCity", "DidYouTrySafariGame", r"""Did you try the SAFARI GAME at\n
the SALT LAKE?\p
In winter the flamingos come,\n
and rare POKéMON hide in the reeds.""")
npc("CinnabarIsland", "BlaineLivedHereSinceBeforeLab", r"""KOURION GYM's HAMBIS? En tzai\n
pellós, that one. A bit crazy!\p
He's lived here since way before\n
the LAB was built.""")

def render(body):
    out = []
    for raw in body.split("\n"):
        out.append(raw)
    out[-1] += "$"
    return "".join(f'    .string "{l}"\n' for l in out)

def apply():
    for f, items in T.items():
        p = ROOT / f; s = p.read_text(encoding="utf-8")
        for label, body in items:
            rx = re.compile(r"^(" + re.escape(label) + r"::\n)((?:[ \t]*\.string[^\n]*\n)+)", re.M)
            s, n = rx.subn(lambda m: m.group(1) + render(body), s)
            assert n == 1, f"label not found once: {label} in {f} ({n})"
        p.write_text(s, encoding="utf-8")
    print("content blocks applied:", sum(len(v) for v in T.values()))

# ---------------- Name presets (src/oak_speech.c) ----------------
MALE = ["ANDREAS", "NICOS", "GIORGOS", "MARIOS", "STELIOS", "SAVVAS", "PAMBOS", "SOTIRIS",
        "ANTONIS", "COSTAS", "LOUKAS", "TASOS", "YIANNIS", "KLEO", "LAKIS", "FANIS"]
FEMALE = ["ELENI", "MARIA", "ANNA", "CHRYSO", "DESPO", "ANDRIA", "STELLA", "KATIA",
          "SOTIRIA", "ELLI", "ANTHI", "ANTRI", "XENIA", "EFI", "MYRTO", "RODOULA"]
RIVAL = ["PANIKOS", "STAVROS", "MIKIS", "KOULIS"]
def presets():
    p = ROOT / "src/oak_speech.c"; s = p.read_text(encoding="utf-8")
    def arr(name, names, tag):
        defs = "".join(f'static const u8 sKyName_{tag}{i}[] = _("{n}");\n' for i, n in enumerate(names))
        body = "".join(f"    sKyName_{tag}{i},\n" for i in range(len(names)))
        return defs + f"static const u8 *const {name}[] =\n{{\n{body}}};\n"
    for name, names, tag in (("sMaleNameChoices", MALE, "M"), ("sFemaleNameChoices", FEMALE, "F"),
                             ("sRivalNameChoices", RIVAL, "R")):
        rx = re.compile(r"(?:static const u8 sKyName_" + tag + r"\d+\[\] = [^\n]*\n)*static const u8 \*const " + name + r"\[\] =\n\{\n.*?\n\};\n", re.S)
        s, n = rx.subn(lambda m: arr(name, names, tag), s)
        assert n == 1, name
    p.write_text(s, encoding="utf-8")
    assert all(len(n) <= 7 for n in MALE + FEMALE + RIVAL)
    print("name presets applied")

if __name__ == "__main__":
    apply(); presets()
