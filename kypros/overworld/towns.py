#!/usr/bin/env python3
"""KOUKLIA and PAFOS sized and laid out after the real places.

Both towns keep FireRed's original town core at the same coordinates (so every scripted scene,
door, respawn point and the credits camera still work) and grow outward from it:

KOUKLIA (Pallet Town slot) - a small historic hill village (~700 people). It grows 10 columns east
  to take in the Sanctuary of Aphrodite at Palaipafos (fenced excavation with ruins), one more
  stone village house and a lane from the village. Still the smallest place on the map.
PAFOS (Viridian City slot) - a city. FireRed's town becomes KTIMA, the upper town, with its western
  rock cliffs as the escarpment. A new district, KATO PAFOS, is generated below it from the real
  coastline (~90 m per tile): the promontory with the mosaics park and lighthouse, the harbour quay
  and castle, an avenue down from Ktima, streets of houses, beaches, and the road east to ROUTE 1.
"""
import sys, json, pathlib
import numpy as np
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import autotile as A, gen as G

ROOT = G.ROOT
COL = 0x400          # collision bit in a block value
SIGNPOST = 0x02 | COL | 0x3000

def obj(gfx, x, y, script, move="MOVEMENT_TYPE_LOOK_AROUND"):
    return {"type": "object", "graphics_id": gfx, "x": x, "y": y, "elevation": 3, "movement_type": move,
            "movement_range_x": 1, "movement_range_y": 1, "trainer_type": "TRAINER_TYPE_NONE",
            "trainer_sight_or_berry_tree_id": "0", "script": script, "flag": "0"}

def sign(x, y, script):
    return {"type": "sign", "x": x, "y": y, "elevation": 0, "player_facing_dir": "BG_EVENT_PLAYER_FACING_ANY", "script": script}

def add_scripts(mapname, items):
    """items: [(label, kind, text)] kind = 'sign' | 'npc'. Appends scripts + texts once."""
    sp = ROOT / f"data/maps/{mapname}/scripts.inc"; tp = ROOT / f"data/maps/{mapname}/text.inc"
    s, t = sp.read_text(encoding="utf-8"), tp.read_text(encoding="utf-8")
    for label, kind, text in items:
        if f"{label}::" in s: continue
        box = "MSGBOX_SIGN" if kind == "sign" else "MSGBOX_NPC"
        s += f"\n{label}::\n\tmsgbox {label}_Text, {box}\n\tend\n"
        lines = text.split("\n")
        t += f"\n{label}_Text::\n" + "".join(f'    .string "{l}"\n' for l in lines[:-1]) + f'    .string "{lines[-1]}$"\n'
    sp.write_text(s, encoding="utf-8"); tp.write_text(t, encoding="utf-8")

def compose(base, ext_cls, region, stamps=(), fixed=()):
    """Autotile ext_cls (full canvas classes; base area marked OTHER), paste base + stamps."""
    blocks, miss = A.tile(ext_cls)
    h, w = base.shape
    x0, y0, x1, y1 = region
    out = blocks.copy()
    keep = np.ones(ext_cls.shape, bool); keep[y0:y1, x0:x1] = False
    out[:h, :w] = np.where(keep[:h, :w], base, out[:h, :w])   # original core stays exactly as it was
    for (sx, sy, st, only_secondary) in stamps:
        sh, sw = st.shape
        for yy in range(sh):
            for xx in range(sw):
                v = int(st[yy, xx])
                if only_secondary and (v & 0x3FF) < 0x280: continue
                out[sy + yy, sx + xx] = v
    for (x, y, v) in fixed: out[y, x] = v
    empty = [(x, y) for y in range(out.shape[0]) for x in range(out.shape[1]) if out[y, x] == 0]
    assert not empty, f"unfilled cells: {empty[:10]}"
    return out

# =============================================================================================== PAFOS
def pafos():
    base, _ = __import__("maprender").load_blocks("LAYOUT_VIRIDIAN_CITY")
    W, H, BH = 48, 58, 40
    F = G.Frame(W, H, 0.09, ax=30, ay=20, alat=34.776, alon=32.425)   # Ktima = Viridian's town centre
    cls = np.full((H, W), A.OTHER, np.uint8)
    land = np.array([[G.land_smooth(*F.ll(x, y)) >= 0.5 for x in range(W)] for y in range(H)])
    ext = np.zeros((H, W), bool); ext[BH:, :] = True
    cls[ext & land] = A.GRASS; cls[ext & ~land] = A.SEA
    # the original town's bottom rows are context for the autotiler (classified, not re-tiled)
    beh, at = A.behaviours(), A.general_attrs()
    for y in range(BH - 3, BH):
        for x in range(W): cls[y, x] = A.classify(int(base[y, x]), at, beh)
    def rect(c, x0, y0, x1, y1): cls[y0:y1 + 1, x0:x1 + 1] = c
    # beaches
    for y in range(BH, H):
        for x in range(W):
            if cls[y, x] == A.GRASS and any(0 <= y + dy < H and 0 <= x + dx < W and cls[y + dy, x + dx] == A.SEA
                                            for dy in (-1, 0, 1) for dx in (-1, 0, 1)): cls[y, x] = A.SAND
    # mosaics archaeological park on the promontory (fence with a gate on the east side)
    rect(A.FENCE, 10, 40, 16, 43); rect(A.GRASS, 11, 41, 15, 42); cls[41:43, 16] = A.GRASS
    rect(A.SAND, 12, 41, 13, 42)                                   # excavated floor with the mosaics
    # avenue down from Ktima (Apostolou Pavlou) and the harbour quay
    rect(A.PAVE, 22, 40, 25, 45); rect(A.PAVE, 9, 44, 21, 45)
    # Pafos Castle at the end of the quay
    rect(A.CLIFF, 6, 43, 8, 45)
    # east road toward Geroskipou / ROUTE 1, and two residential streets
    rect(A.PAVE, 26, 41, 43, 42); rect(A.PAVE, 40, 43, 43, H - 1)
    rect(A.PAVE, 26, 49, 39, 49); rect(A.PAVE, 26, 55, 39, 55); rect(A.PAVE, 26, 43, 26, 55)
    # frame: trees on the east edge and the land part of the bottom edge (except the ROUTE 1 exit)
    for y in range(BH, H):
        if cls[y, W - 1] not in (A.SEA, A.PAVE): cls[y, W - 1] = A.TREE
    for x in range(W):
        if cls[H - 1, x] in (A.GRASS, A.SAND) and not 40 <= x <= 43: cls[H - 1, x] = A.TREE
    for (x0, y0) in ((44, 44), (44, 50), (44, 54), (30, 56)):
        if cls[y0, x0] == A.GRASS: rect(A.TREE, x0, y0, x0 + 1, y0 + 1)
    # houses (Viridian house stamp: rows 8..12, x 23..28 of the original; door at stamp (2,3))
    house = G.stamp("LAYOUT_VIRIDIAN_CITY", 23, 8, 6, 5)
    homes = [(27, 44), (33, 44), (27, 50), (33, 50)]
    for hx, hy in homes:
        for yy in range(5):
            for xx in range(6):
                cls[hy + yy, hx + xx] = A.OTHER if (int(house[yy, xx]) & 0x3FF) >= 0x280 else A.GRASS
    blocks = compose(base, cls, (0, BH, W, H), stamps=[(hx, hy, house, True) for hx, hy in homes])
    doors = []
    for hx, hy in homes:
        dx, dy = hx + 2, hy + 3; blocks[dy, dx] |= COL; doors.append((dx, dy))
    signs = [(9, 42, "KatoPafos_EventScript_CastleSign"), (17, 40, "KatoPafos_EventScript_MosaicsSign"),
             (11, 41, "KatoPafos_EventScript_LighthouseSign"), (27, 40, "KatoPafos_EventScript_DistrictSign")]
    for x, y, _ in signs: blocks[y, x] = SIGNPOST
    G.write_layout("LAYOUT_VIRIDIAN_CITY", blocks, border=None)
    add_scripts("ViridianCity", [
        ("KatoPafos_EventScript_DistrictSign", "sign", "KATO PAFOS\\n\nHarbour, Mosaics and the Sea"),
        ("KatoPafos_EventScript_CastleSign", "sign", "PAFOS CASTLE\\p\nFirst a Byzantine fort guarding the\\n\nharbour, rebuilt by the Venetians\\l\nand the Ottomans."),
        ("KatoPafos_EventScript_MosaicsSign", "sign", "HOUSE OF DIONYSOS\\n\nRoman mosaic floors, 2nd century.\\p\nPlease don't let your POKéMON\\n\ndig in the excavations!"),
        ("KatoPafos_EventScript_LighthouseSign", "sign", "PAFOS LIGHTHOUSE\\n\nIt stands right in the ancient city."),
        ("KatoPafos_EventScript_LockedDoor", "sign", "The door is locked…\\n\nNobody's home. Gone to the beach."),
        ("KatoPafos_EventScript_Fisher", "npc", "Ela re! Fresh barboúnia today!\\p\nWhen the sea is calm like this,\\n\nTENTACOOL drift into the harbour.\\l\nWatch your feet!"),
        ("KatoPafos_EventScript_Tourist", "npc", "These mosaics are 1,800 years old!\\p\nThere's Dionysos with his wine…\\n\nNicer than my flat's floor!"),
        ("KatoPafos_EventScript_Yiayia", "npc", "Kalós írtes, my child!\\p\nKTIMA up the hill is where we\\n\ndo our shopping. Down here in KATO\\l\nPAFOS it's tourists and the sea.\\p\nAnd don't walk around hungry, eh?"),
    ])
    def ev(m):
        m["object_events"] += [obj("OBJ_EVENT_GFX_FISHER", 14, 45, "KatoPafos_EventScript_Fisher", "MOVEMENT_TYPE_FACE_DOWN"),
                               obj("OBJ_EVENT_GFX_BEAUTY", 14, 41, "KatoPafos_EventScript_Tourist", "MOVEMENT_TYPE_WANDER_LEFT_AND_RIGHT"),
                               obj("OBJ_EVENT_GFX_OLD_WOMAN", 31, 49, "KatoPafos_EventScript_Yiayia")]
        m["bg_events"] += [sign(x, y, s) for x, y, s in signs] + [sign(x, y, "KatoPafos_EventScript_LockedDoor") for x, y in doors]
        G.set_connection(m, "MAP_ROUTE1", "down", 40 - 4)       # ROUTE 1 top exit (x 4..7) meets x 40..43
    G.edit_map("ViridianCity", ev)
    G.edit_map("Route1", lambda m: G.set_connection(m, "MAP_VIRIDIAN_CITY", "up", 4 - 40))
    return blocks

# ============================================================================================= KOUKLIA
def kouklia():
    base, _ = __import__("maprender").load_blocks("LAYOUT_PALLET_TOWN")
    W, H, BW = 34, 20, 24
    cls = np.full((H, W), A.GRASS, np.uint8)
    cls[:, :BW] = A.OTHER
    beh, at = A.behaviours(), A.general_attrs()
    for y in range(H):
        for x in range(BW - 2, BW): cls[y, x] = A.classify(int(base[y, x]), at, beh)
    def rect(c, x0, y0, x1, y1): cls[y0:y1 + 1, x0:x1 + 1] = c
    # frame
    rect(A.TREE, BW, 0, W - 1, 1); rect(A.TREE, BW, H - 2, W - 1, H - 1); rect(A.TREE, W - 2, 0, W - 1, H - 1)
    # lane out of the village (through the old tree wall) to the sanctuary gate
    rect(A.PATH, 22, 15, 26, 16)
    # Sanctuary of Aphrodite: fenced excavation, sand floor, standing stones
    rect(A.FENCE, 26, 9, 31, 17); rect(A.SAND, 27, 10, 30, 16); cls[15:17, 26] = A.PATH
    for (x, y) in ((28, 11), (30, 12), (28, 14)): cls[y, x] = A.CLIFF
    # another stone house of the village, with a path to it
    rect(A.OTHER, 24, 2, 28, 6); rect(A.PATH, 25, 7, 25, 14)
    blocks = compose(base, cls, (BW - 2, 0, W, H),
                     stamps=[(24, 2, G.stamp("LAYOUT_PALLET_TOWN", 5, 3, 5, 5), False)])
    # open the old east tree wall at the lane
    blocks[15, 21] = base[15, 20]; blocks[16, 21] = base[16, 20]
    door = (25, 6); blocks[6, 25] |= COL
    signs = [(24, 14, "Kouklia_EventScript_SanctuarySign")]
    for x, y, _ in signs: blocks[y, x] = SIGNPOST
    G.write_layout("LAYOUT_PALLET_TOWN", blocks, border=None)
    add_scripts("PalletTown", [
        ("Kouklia_EventScript_SanctuarySign", "sign", "SANCTUARY OF APHRODITE\\n\nPALAIPAFOS, 12th century BC.\\p\nPilgrims came from all over the\\n\nancient world to worship here."),
        ("Kouklia_EventScript_LockedDoor", "sign", "The door is locked…\\n\nThe family must be at the kafenío."),
        ("Kouklia_EventScript_Archaeologist", "npc", "Ela, come see! These stones were\\n\nthe temple of Aphrodite herself.\\p\nPeople say she rose from the sea\\n\nat PETRA TOU ROMIOU, just east of\\l\nhere. The whole village is proud!"),
        ("Kouklia_EventScript_Yiayia", "npc", "Ah, PROF. ELIA's young helper!\\p\nIn KOUKLIA we all know each other.\\n\nYou can't sneeze without three\\l\nyiayiádes saying “Yia sou!”"),
    ])
    def ev(m):
        m["object_events"] += [obj("OBJ_EVENT_GFX_SCIENTIST", 29, 13, "Kouklia_EventScript_Archaeologist", "MOVEMENT_TYPE_WANDER_AROUND"),
                               obj("OBJ_EVENT_GFX_OLD_WOMAN", 27, 8, "Kouklia_EventScript_Yiayia")]
        m["bg_events"] += [sign(x, y, s) for x, y, s in signs] + [sign(*door, "Kouklia_EventScript_LockedDoor")]
    G.edit_map("PalletTown", ev)
    return blocks

def main():
    import maprender  # noqa: F401  (path set below)
    pafos(); kouklia()
    print("towns: KOUKLIA 34x20 (village), PAFOS 48x58 (city: Ktima + Kato Pafos)")

if __name__ == "__main__":
    sys.path.insert(0, str(ROOT / "kypros/tools"))
    main()
