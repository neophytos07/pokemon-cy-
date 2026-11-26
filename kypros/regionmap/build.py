#!/usr/bin/env python3
"""Generate the KYPROS town map from real terrain (kypros/geo/cyprus_grid.npz).

Outputs (overwritten):
  graphics/region_map/region_map.png   original 320 tiles + new island tiles appended
  graphics/region_map/region_map.pal   original 5 palettes + KYPROS palette in bank 5
  graphics/region_map/kanto.bin        30x20 tilemap for the main region
  src/data/region_map/region_map_layout_kanto.h   cursor grid (map + dungeon layers)
  kypros/regionmap/preview.png         full-colour preview
Run it on vanilla graphics (build_all.sh restores them first). A vanilla copy is cached in kypros/regionmap/vanilla/.

Projection: town-map cell (cx, cy) is 10 km square; cell (0,0) is at screen pixel (32,32).
  lon = 32.20 + cx * 10/91.1      lat = 35.75 - cy * 10/111.0
"""
import json, struct, pathlib, shutil
import numpy as np
from PIL import Image, ImageDraw

ROOT = pathlib.Path(__file__).resolve().parents[2]
HERE = ROOT / "kypros/regionmap"; VAN = HERE / "vanilla"
GFX = ROOT / "graphics/region_map"
KM_PER_CELL, KM_LON, KM_LAT = 10.0, 91.1, 111.0
BANK = 5

# ---------------------------------------------------------------- palette (bank 5)
PAL = [
    (255, 0, 255),    # 0  transparent (unused)
    (49, 98, 189),    # 1  deep sea
    (90, 148, 222),   # 2  sea
    (139, 189, 238),  # 3  shallows
    (238, 222, 156),  # 4  beach / salt flat
    (197, 213, 115),  # 5  plain (Mesaoria)
    (131, 189, 74),   # 6  lowland
    (74, 156, 57),    # 7  hills
    (32, 115, 49),    # 8  pine forest / mountains
    (148, 115, 74),   # 9  high rock
    (238, 238, 230),  # 10 peak / salt lake
    (230, 148, 16),   # 11 route
    (255, 222, 107),  # 12 route highlight / sea route
    (41, 41, 57),     # 13 outline
    (255, 255, 255),  # 14 white
    (0, 0, 0),        # 15 reserved (overwritten by the game's top-bar colour)
]

# ---------------------------------------------------------------- places (real coords -> cells)
# Town cells are floor() of the projected real coordinates (nudged only where two would collide).
TOWNS = {
    "MAPSEC_PALLET_TOWN":     ((3, 11), "KOUKLIA"),
    "MAPSEC_VIRIDIAN_CITY":   ((2, 10), "PAFOS"),
    "MAPSEC_PEWTER_CITY":     ((2, 7),  "POLIS"),
    "MAPSEC_CERULEAN_CITY":   ((10, 4), "KERYNEIA"),
    "MAPSEC_SAFFRON_CITY":    ((10, 6), "LEFKOSIA"),
    "MAPSEC_CELADON_CITY":    ((7, 6),  "MORFOU"),
    "MAPSEC_LAVENDER_TOWN":   ((15, 7), "AMMOCHOSTOS"),
    "MAPSEC_VERMILION_CITY":  ((7, 11), "LEMESOS"),
    "MAPSEC_FUCHSIA_CITY":    ((13, 9), "LARNAKA"),
    "MAPSEC_CINNABAR_ISLAND": ((6, 12), "KOURION"),
    "MAPSEC_INDIGO_PLATEAU":  ((6, 8),  "MT. OLYMPOS"),
}
T = {k: v[0] for k, v in TOWNS.items()}
# Each route: (mapsec, [from], cells..., [to], sea?)
ROUTES = [
    ("MAPSEC_ROUTE_1",  T["MAPSEC_PALLET_TOWN"], [(3, 10)], T["MAPSEC_VIRIDIAN_CITY"], False),
    ("MAPSEC_ROUTE_2",  T["MAPSEC_VIRIDIAN_CITY"], [(2, 9), (2, 8)], T["MAPSEC_PEWTER_CITY"], False),
    ("MAPSEC_ROUTE_22", T["MAPSEC_VIRIDIAN_CITY"], [(3, 9), (4, 9)], None, False),
    ("MAPSEC_ROUTE_23", (4, 9), [(5, 9), (5, 8)], T["MAPSEC_INDIGO_PLATEAU"], False),
    ("MAPSEC_ROUTE_3",  T["MAPSEC_PEWTER_CITY"], [(3, 7), (4, 7)], None, False),
    ("MAPSEC_ROUTE_4_POKECENTER", (4, 7), [(5, 7)], None, False),
    ("MAPSEC_ROUTE_4",  (5, 7), [(6, 7), (6, 6), (7, 5), (8, 5), (9, 5)], T["MAPSEC_CERULEAN_CITY"], False),
    ("MAPSEC_ROUTE_24", T["MAPSEC_CERULEAN_CITY"], [(9, 4)], None, False),
    ("MAPSEC_ROUTE_25", (9, 4), [(8, 4), (7, 4), (6, 4)], None, False),
    ("MAPSEC_ROUTE_5",  T["MAPSEC_CERULEAN_CITY"], [(10, 5)], T["MAPSEC_SAFFRON_CITY"], False),
    ("MAPSEC_ROUTE_6",  T["MAPSEC_SAFFRON_CITY"], [(10, 7), (10, 8), (9, 9), (8, 10)], T["MAPSEC_VERMILION_CITY"], False),
    ("MAPSEC_ROUTE_7",  T["MAPSEC_SAFFRON_CITY"], [(9, 6), (8, 6)], T["MAPSEC_CELADON_CITY"], False),
    ("MAPSEC_ROUTE_8",  T["MAPSEC_SAFFRON_CITY"], [(11, 6), (12, 6), (13, 7), (14, 7)], T["MAPSEC_LAVENDER_TOWN"], False),
    ("MAPSEC_ROUTE_9",  T["MAPSEC_CERULEAN_CITY"], [(11, 4), (12, 4)], None, False),
    ("MAPSEC_ROUTE_10_POKECENTER", (12, 4), [(13, 4)], None, False),
    ("MAPSEC_ROUTE_10", (13, 4), [(13, 5), (14, 5), (14, 6), (15, 6)], T["MAPSEC_LAVENDER_TOWN"], False),
    ("MAPSEC_ROUTE_11", T["MAPSEC_VERMILION_CITY"], [(8, 11), (9, 11), (10, 11)], None, False),
    ("MAPSEC_ROUTE_12", T["MAPSEC_LAVENDER_TOWN"], [(16, 8)], None, False),
    ("MAPSEC_ROUTE_13", (16, 8), [(15, 8)], None, False),
    ("MAPSEC_ROUTE_14", (15, 8), [(14, 8)], None, False),
    ("MAPSEC_ROUTE_15", (14, 8), [(13, 8)], T["MAPSEC_FUCHSIA_CITY"], False),
    ("MAPSEC_ROUTE_16", T["MAPSEC_CELADON_CITY"], [(7, 7)], None, False),
    ("MAPSEC_ROUTE_17", (7, 7), [(8, 8), (8, 9), (9, 10)], None, False),
    ("MAPSEC_ROUTE_18", (9, 10), [(10, 10), (11, 10), (12, 10)], T["MAPSEC_FUCHSIA_CITY"], False),
    ("MAPSEC_ROUTE_21", T["MAPSEC_PALLET_TOWN"], [(4, 12), (5, 12)], T["MAPSEC_CINNABAR_ISLAND"], True),
    ("MAPSEC_ROUTE_20", T["MAPSEC_CINNABAR_ISLAND"], [(6, 13), (7, 13), (8, 13), (9, 12), (10, 12)], None, True),
    ("MAPSEC_ROUTE_19", (10, 12), [(11, 11), (12, 11), (13, 10)], T["MAPSEC_FUCHSIA_CITY"], True),
]
DUNGEONS = {
    "MAPSEC_VIRIDIAN_FOREST": (2, 8), "MAPSEC_DIGLETTS_CAVE": [(2, 9), (10, 11)],
    "MAPSEC_MT_MOON": (6, 7), "MAPSEC_CERULEAN_CAVE": (9, 4), "MAPSEC_ROCK_TUNNEL": (13, 4),
    "MAPSEC_POWER_PLANT": (13, 5), "MAPSEC_POKEMON_TOWER": (15, 7), "MAPSEC_KANTO_SAFARI_ZONE": (13, 9),
    "MAPSEC_POKEMON_MANSION": (6, 12), "MAPSEC_SEAFOAM_ISLANDS": (7, 13), "MAPSEC_KANTO_VICTORY_ROAD": (5, 8),
}
SALT_LAKES = [  # (lat, lon, semi-axis km x, y)
    (34.615, 32.965, 2.6, 1.6),   # Akrotiri salt lake
    (34.895, 33.615, 1.4, 1.0),   # Larnaka salt lake
]

def cell_px(c): return 32 + 8 * c[0] + 4, 32 + 8 * c[1] + 4

# ---------------------------------------------------------------- terrain raster
def terrain():
    g = np.load(ROOT / "kypros/geo/cyprus_grid.npz")
    elev, land = g["elev"].astype(float), g["land"]
    LON0, LON1, LAT0, LAT1, RES = g["bbox"]
    W, H = 240, 160
    img = np.zeros((H, W), np.uint8)
    isl = np.zeros((H, W), bool); el = np.zeros((H, W))
    for py in range(H):
        for px in range(W):
            lon0 = 32.20 + (px - 32) / 8 * KM_PER_CELL / KM_LON; lon1 = lon0 + KM_PER_CELL / 8 / KM_LON
            lat0 = 35.75 - (py - 32) / 8 * KM_PER_CELL / KM_LAT; lat1 = lat0 - KM_PER_CELL / 8 / KM_LAT
            x0, x1 = int((lon0 - LON0) / RES), int((lon1 - LON0) / RES)
            y0, y1 = int((LAT0 - lat0) / RES), int((LAT0 - lat1) / RES)
            if x1 <= 0 or y1 <= 0 or x0 >= land.shape[1] or y0 >= land.shape[0]: continue
            x0, y0 = max(x0, 0), max(y0, 0)
            bl = land[y0:max(y1, y0 + 1), x0:max(x1, x0 + 1)]; be = elev[y0:max(y1, y0 + 1), x0:max(x1, x0 + 1)]
            if bl.size and bl.mean() >= 0.5:
                isl[py, px] = True; el[py, px] = 0.6 * be.max() + 0.4 * be.mean()
    # distance to coast (in px) for sea shading
    sea = ~isl; dist = np.full((H, W), 99)
    frontier = isl.copy(); d = 0
    while frontier.any() and d < 6:
        d += 1
        grow = np.zeros_like(frontier)
        grow[1:] |= frontier[:-1]; grow[:-1] |= frontier[1:]; grow[:, 1:] |= frontier[:, :-1]; grow[:, :-1] |= frontier[:, 1:]
        new = grow & sea & (dist == 99); dist[new] = d; frontier = new
    for py in range(H):
        for px in range(W):
            if isl[py, px]:
                e = el[py, px]
                coast = any(0 <= py + dy < H and 0 <= px + dx < W and not isl[py + dy, px + dx]
                            for dy, dx in ((0, 1), (1, 0), (0, -1), (-1, 0)))
                img[py, px] = (4 if coast and e < 60 else 5 if e < 160 else 6 if e < 350 else
                               7 if e < 650 else 8 if e < 1150 else 9 if e < 1650 else 10)
            else:
                img[py, px] = 3 if dist[py, px] <= 1 else 2 if dist[py, px] <= 3 else (1 if py % 3 else 2)
    for lat, lon, ax, ay in SALT_LAKES:
        cx = 32 + (lon - 32.20) * KM_LON / KM_PER_CELL * 8; cy = 32 + (35.75 - lat) * KM_LAT / KM_PER_CELL * 8
        rx, ry = ax / 1.25, ay / 1.25
        for py in range(int(cy - ry - 1), int(cy + ry + 2)):
            for px in range(int(cx - rx - 1), int(cx + rx + 2)):
                if ((px + .5 - cx) / rx) ** 2 + ((py + .5 - cy) / ry) ** 2 <= 1: img[py, px] = 10
    return img

def draw_routes(img):
    im = Image.fromarray(img, "P"); dr = ImageDraw.Draw(im)
    for _, a, cells, b, sea in ROUTES:
        pts = ([a] if a else []) + cells + ([b] if b else [])
        xy = [cell_px(c) for c in pts]
        if sea:
            for (x0, y0), (x1, y1) in zip(xy, xy[1:]):
                n = max(abs(x1 - x0), abs(y1 - y0))
                for i in range(0, n + 1, 3):
                    x = round(x0 + (x1 - x0) * i / n); y = round(y0 + (y1 - y0) * i / n)
                    dr.rectangle([x, y, x + 1, y + 1], fill=12)
        else:
            dr.line(xy, fill=13, width=4, joint="curve")
            dr.line(xy, fill=11, width=2, joint="curve")
    for c in T.values():
        x, y = cell_px(c)
        dr.rectangle([x - 3, y - 3, x + 2, y + 2], fill=13)
        dr.rectangle([x - 2, y - 2, x + 1, y + 1], fill=14)
        dr.rectangle([x - 1, y - 1, x, y], fill=11)
    return np.array(im)

# ---------------------------------------------------------------- tiles
def main():
    VAN.mkdir(exist_ok=True)
    for f in ("region_map.png", "region_map.pal", "kanto.bin"):
        if not (VAN / f).exists(): shutil.copy(GFX / f, VAN / f)
    lay = ROOT / "src/data/region_map/region_map_layout_kanto.h"
    if not (VAN / "region_map_layout_kanto.h").exists(): shutil.copy(lay, VAN / "region_map_layout_kanto.h")

    img = draw_routes(terrain())
    Image.fromarray(np.array([PAL[i] for i in img.flatten()], np.uint8).reshape(160, 240, 3)).resize((720, 480), Image.NEAREST).save(HERE / "preview.png")

    ts = Image.open(VAN / "region_map.png"); tsa = np.array(ts)
    n_old = (tsa.shape[0] // 8) * (tsa.shape[1] // 8)
    tiles = [tsa[(i // 16) * 8:(i // 16) * 8 + 8, (i % 16) * 8:(i % 16) * 8 + 8] for i in range(n_old)]
    tmap = list(struct.unpack("<600H", (VAN / "kanto.bin").read_bytes()))
    seen = {}
    def add(t):
        for hf in (0, 1):
            for vf in (0, 1):
                k = (t[:, ::-1] if hf else t)
                k = (k[::-1] if vf else k).tobytes()
                if k in seen: return seen[k] | (hf << 10) | (vf << 11)
        seen[t.tobytes()] = len(tiles); tiles.append(t.copy()); return seen[t.tobytes()]
    for ty in range(2, 20):
        for tx in range(3, 27):
            if 24 <= tx <= 26 and 16 <= ty <= 18: continue   # keep the Sevii switch box
            t = img[ty * 8:ty * 8 + 8, tx * 8:tx * 8 + 8]
            tmap[ty * 30 + tx] = add(t) | (BANK << 12)
    assert len(tiles) <= 512, f"too many tiles: {len(tiles)}"
    rows = (len(tiles) + 15) // 16
    out = np.zeros((rows * 8, 128), np.uint8)
    for i, t in enumerate(tiles): out[(i // 16) * 8:(i // 16) * 8 + 8, (i % 16) * 8:(i % 16) * 8 + 8] = t
    o = Image.fromarray(out, "P"); o.putpalette(ts.getpalette()); o.save(GFX / "region_map.png")
    (GFX / "kanto.bin").write_bytes(struct.pack("<600H", *tmap))
    pal = (VAN / "region_map.pal").read_text().split("\n")
    cols = [l for l in pal[3:] if l.strip()]
    assert len(cols) == 80
    cols += [f"{r} {g} {b}" for r, g, b in PAL]
    (GFX / "region_map.pal").write_text("JASC-PAL\n0100\n%d\n" % len(cols) + "\n".join(cols) + "\n")

    # cursor grid
    grid = [[["MAPSEC_NONE"] * 22 for _ in range(15)] for _ in range(2)]
    def put(layer, c, sec):
        assert grid[layer][c[1]][c[0]] == "MAPSEC_NONE", (sec, c, grid[layer][c[1]][c[0]])
        grid[layer][c[1]][c[0]] = sec
    for sec, c in T.items(): put(0, c, sec)
    for sec, _, cells, _, _ in ROUTES:
        for c in cells: put(0, c, sec)
    for sec, cs in DUNGEONS.items():
        for c in (cs if isinstance(cs, list) else [cs]): put(1, c, sec)
    body = ["static const u8 sRegionMapSections_Kanto[LAYER_COUNT][MAP_HEIGHT][MAP_WIDTH] = {"]
    for name, g in (("LAYER_MAP", grid[0]), ("LAYER_DUNGEON", grid[1])):
        body.append(f"    [{name}] =\n    {{")
        body += ["        {" + ", ".join(r) + "}," for r in g]
        body.append("    },")
    body.append("};")
    lay.write_text("// Generated by kypros/regionmap/build.py from real Cyprus terrain\n" + "\n".join(body) + "\n")
    print(f"region map: {len(tiles) - n_old} new tiles ({len(tiles)} total), preview -> {HERE / 'preview.png'}")

if __name__ == "__main__":
    main()
