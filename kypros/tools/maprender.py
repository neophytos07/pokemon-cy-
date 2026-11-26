#!/usr/bin/env python3
"""Render a map layout (or a raw metatile grid) to PNG using the real tilesets.
Usage: maprender.py LAYOUT_ID out.png [--grid]   (--grid overlays metatile ids every 1 tile)"""
import json, struct, sys, pathlib, functools
import numpy as np
from PIL import Image, ImageDraw
ROOT = pathlib.Path(__file__).resolve().parents[2]
NUM_PRIMARY_METATILES, NUM_PRIMARY_TILES = 640, 640

def ts_dir(label):
    import re
    s = label.replace("gTileset_", "")
    snake = re.sub(r"(?<!^)(?=[A-Z])", "_", s).lower()
    for kind in ("primary", "secondary"):
        p = ROOT / "data/tilesets" / kind / snake
        if p.exists(): return p
    for kind in ("primary", "secondary"):
        for p in (ROOT / "data/tilesets" / kind).iterdir():
            if p.name.replace("_", "") == s.lower(): return p
    raise FileNotFoundError(label)

def load_pal(p):
    L = p.read_text().split("\n")[3:]
    return [tuple(map(int, l.split())) for l in L if l.strip()][:16]

@functools.lru_cache(None)
def tileset(primary, secondary):
    P, S = ts_dir(primary), ts_dir(secondary)
    pals = [load_pal(P / f"palettes/{i:02d}.pal") for i in range(7)] + [load_pal(S / f"palettes/{i:02d}.pal") for i in range(7, 13)]
    tp = np.array(Image.open(P / "tiles.png")); tsec = np.array(Image.open(S / "tiles.png"))
    def tiles_of(a): return [a[(i // (a.shape[1] // 8)) * 8:(i // (a.shape[1] // 8)) * 8 + 8, (i % (a.shape[1] // 8)) * 8:(i % (a.shape[1] // 8)) * 8 + 8] & 15 for i in range((a.shape[0] // 8) * (a.shape[1] // 8))]
    tiles = tiles_of(tp); tiles += [np.zeros((8, 8), np.uint8)] * (NUM_PRIMARY_TILES - len(tiles)); tiles += tiles_of(tsec)
    mp = (P / "metatiles.bin").read_bytes(); ms = (S / "metatiles.bin").read_bytes()
    meta = [struct.unpack_from("<8H", mp, i * 16) for i in range(len(mp) // 16)]
    meta += [(0,) * 8] * (NUM_PRIMARY_METATILES - len(meta)); meta += [struct.unpack_from("<8H", ms, i * 16) for i in range(len(ms) // 16)]
    ap = (P / "metatile_attributes.bin").read_bytes(); as_ = (S / "metatile_attributes.bin").read_bytes()
    attrs = list(struct.unpack(f"<{len(ap)//4}I", ap)) + [0] * (NUM_PRIMARY_METATILES - len(ap) // 4) + list(struct.unpack(f"<{len(as_)//4}I", as_))
    return tiles, pals, meta, attrs

@functools.lru_cache(None)
def metatile_img(primary, secondary, mid):
    tiles, pals, meta, _ = tileset(primary, secondary)
    out = np.zeros((16, 16, 3), np.uint8)
    if mid >= len(meta): out[:] = (255, 0, 255); return out
    m = meta[mid]
    out[:] = pals[0][0]
    for layer in range(2):
        for q in range(4):
            e = m[layer * 4 + q]; t = e & 0x3FF; hf, vf, pb = e >> 10 & 1, e >> 11 & 1, e >> 12
            if t >= len(tiles): continue
            tt = tiles[t]
            if hf: tt = tt[:, ::-1]
            if vf: tt = tt[::-1]
            pal = pals[pb] if pb < len(pals) else pals[0]
            ox, oy = (q % 2) * 8, (q // 2) * 8
            for y in range(8):
                for x in range(8):
                    c = tt[y, x]
                    if c: out[oy + y, ox + x] = pal[c]
    return out

def layout(lid):
    L = json.load(open(ROOT / "data/layouts/layouts.json"))["layouts"]
    return next(l for l in L if l.get("id") == lid)

def render_grid(grid, primary, secondary, out, ids=False, scale=1):
    h, w = grid.shape
    img = np.zeros((h * 16, w * 16, 3), np.uint8)
    for y in range(h):
        for x in range(w):
            img[y * 16:y * 16 + 16, x * 16:x * 16 + 16] = metatile_img(primary, secondary, int(grid[y, x]) & 0x3FF)
    im = Image.fromarray(img)
    if ids:
        d = ImageDraw.Draw(im)
        for y in range(h):
            for x in range(w): d.text((x * 16 + 1, y * 16 + 3), "%x" % (int(grid[y, x]) & 0x3FF), fill=(255, 0, 0))
    if scale != 1: im = im.resize((im.width * scale, im.height * scale), Image.NEAREST)
    im.save(out)

def load_blocks(lid):
    l = layout(lid)
    d = (ROOT / l["blockdata_filepath"]).read_bytes()
    return np.array(struct.unpack(f"<{len(d)//2}H", d), np.uint16).reshape(l["height"], l["width"]), l

if __name__ == "__main__":
    g, l = load_blocks(sys.argv[1])
    render_grid(g, l["primary_tileset"], l["secondary_tileset"], sys.argv[2], ids="--grid" in sys.argv)
