#!/usr/bin/env python3
"""Data-driven autotiler for the gTileset_General primary tileset.

It learns from every vanilla layout that uses gTileset_General: for each cell it records
  (terrain class of the cell, classes of its 8 neighbours, x%2, y%2) -> full block value
and when generating, it picks the most common block for the same pattern, with progressively
coarser fallbacks. The result reuses exactly the tiles Game Freak used for the same situation
(shorelines, forest edges, path edges, tree 2x2 patterns, ...).
"""
import json, re, struct, pathlib, collections
import numpy as np

ROOT = pathlib.Path(__file__).resolve().parents[2]
CACHE = pathlib.Path(__file__).with_name("autotile_rules.json")

SEA, SAND, GRASS, TALL, PATH, TREE, LEDGE, OTHER, PAVE, CLIFF, FENCE = range(11)
NAMES = ["sea", "sand", "grass", "tall", "path", "tree", "ledge", "other", "pave", "cliff", "fence"]
TREE_IDS = {0x14, 0x15, 0x16, 0x17, 0x1c, 0x1d, 0x1e, 0x1f, 0x24, 0x25, 0x26, 0x27}
PATH_IDS = {0xd3, 0xd4, 0xd5, 0xdb, 0xdc, 0xdd, 0xe3, 0xe4, 0xe5, 0x102, 0x103, 0x104, 0x105}
GRASS_IDS = {0x1, 0x4, 0x8, 0x9, 0xa, 0xb, 0xe, 0xf, 0x10, 0x11}
PAVE_IDS = {0x158, 0x159, 0x15e, 0x160, 0x165, 0x166, 0x167, 0x16d, 0x16e, 0x16f, 0x175, 0x176, 0x177}
CLIFF_IDS = {0x69, 0x6b, 0x6c, 0x6d, 0x71, 0x72, 0x73, 0x75, 0x79, 0x7a, 0x7b, 0x7c, 0x7d, 0xb2, 0xba, 0xbb, 0x61, 0x62, 0x63, 0x64, 0x65, 0x66, 0x67, 0x68, 0x6a, 0x6e, 0x6f, 0x70, 0x74, 0x76, 0x77, 0x78}
FENCE_IDS = {0xe7, 0xec, 0xed, 0xf4, 0xf5, 0xfc, 0xfd, 0xe6, 0xe8, 0xee, 0xef}
WATER_ROCKS = {0x108, 0x109, 0x110, 0x111, 0x118, 0x119, 0x1cb, 0x1cc, 0x1d3, 0x1d4}

def behaviours():
    src = (ROOT / "include/constants/metatile_behaviors.h").read_text()
    names = {}
    for m in re.finditer(r"#define (MB_\w+)\s+(0x[0-9A-Fa-f]+|\d+)", src): names[int(m.group(2), 0)] = m.group(1)
    if not names:
        body = src[src.index("{"):src.index("}")] if "{" in src else src
        for i, n in enumerate(re.findall(r"(MB_\w+)", body)): names.setdefault(i, n)
    return names

def general_attrs():
    a = (ROOT / "data/tilesets/primary/general/metatile_attributes.bin").read_bytes()
    return struct.unpack(f"<{len(a)//4}I", a)

def classify(block, attrs, beh):
    mid, col = block & 0x3FF, (block >> 10) & 3
    if mid >= 0x280: return OTHER
    b = beh.get(attrs[mid] & 0x1FF, "") if mid < len(attrs) else ""
    if mid in WATER_ROCKS: return OTHER
    if "WATER" in b and "WATERFALL" not in b: return SEA
    if b == "MB_SAND": return SAND
    if b == "MB_TALL_GRASS": return TALL
    if b.startswith("MB_JUMP_SOUTH"): return LEDGE
    if mid in TREE_IDS and col: return TREE
    if mid in PAVE_IDS and not col: return PAVE
    if mid in CLIFF_IDS and col: return CLIFF
    if mid in FENCE_IDS and col: return FENCE
    if mid in PATH_IDS and not col: return PATH
    if mid in GRASS_IDS and not col: return GRASS
    return OTHER

NB8 = [(-1, -1), (0, -1), (1, -1), (-1, 0), (1, 0), (-1, 1), (0, 1), (1, 1)]
def keys(cls, x, y):
    h, w = cls.shape
    def c(dx, dy):
        xx, yy = min(max(x + dx, 0), w - 1), min(max(y + dy, 0), h - 1)
        return int(cls[yy, xx])
    n8 = tuple(c(dx, dy) for dx, dy in NB8)
    n4 = (n8[1], n8[3], n8[4], n8[6])
    p = (x % 2, y % 2); me = int(cls[y, x])
    return [("a", me, n8, p), ("b", me, n8), ("c", me, n4, p), ("d", me, n4), ("e", me, p), ("f", me)]

def learn():
    beh = behaviours(); attrs = general_attrs()
    L = json.load(open(ROOT / "data/layouts/layouts.json"))["layouts"]
    rules = collections.defaultdict(collections.Counter)
    for l in L:
        if l.get("primary_tileset") != "gTileset_General": continue
        d = (ROOT / l["blockdata_filepath"]).read_bytes()
        g = np.array(struct.unpack(f"<{len(d)//2}H", d)).reshape(l["height"], l["width"])
        cls = np.vectorize(lambda v: classify(int(v), attrs, beh))(g)
        for y in range(l["height"]):
            for x in range(l["width"]):
                if cls[y, x] == OTHER: continue
                for k in keys(cls, x, y): rules[repr(k)][int(g[y, x])] += 1
    out = {k: v.most_common(1)[0][0] for k, v in rules.items()}
    CACHE.write_text(json.dumps(out))
    return out

_rules = None
def rules():
    global _rules
    if _rules is None:
        _rules = json.loads(CACHE.read_text()) if CACHE.exists() else learn()
    return _rules

def tile(cls):
    """cls: 2D array of terrain classes -> 2D array of block values (uint16)."""
    R = rules(); h, w = cls.shape; out = np.zeros((h, w), np.uint16); miss = collections.Counter()
    for y in range(h):
        for x in range(w):
            if cls[y, x] == OTHER: continue          # filled by the caller (original map or a stamp)
            for i, k in enumerate(keys(cls, x, y)):
                v = R.get(repr(k))
                if v is not None:
                    out[y, x] = v
                    if i >= 2: miss[NAMES[cls[y, x]], i] += 1
                    break
            else: raise KeyError(f"no tile for class {NAMES[cls[y, x]]}")
    return out, miss

if __name__ == "__main__":
    r = learn(); print("learned patterns:", len(r))
