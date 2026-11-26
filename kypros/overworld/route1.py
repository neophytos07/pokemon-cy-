#!/usr/bin/env python3
"""ROUTE 1: KOUKLIA -> PAFOS along the real coastal plain (300 m per tile).

Real geography: the old road runs WNW from Kouklia through Geroskipou to Pafos's upper town (Ktima).
The sea and beaches lie to the south-west; the land rises to the Pafos foothills in the north-east.
PAFOS (Viridian City) attaches to the north edge at the west end, KOUKLIA (Pallet Town) to the south edge at the east end.
"""
import sys, pathlib
import numpy as np
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import autotile as A, gen as G

W, H, KM = 62, 28, 0.3
TOP_OPEN = (4, 8)        # x range on row 0 that meets PAFOS's south exit (Viridian x 22..25)
BOT_OPEN = (50, 52)      # x range on the last row that meets KOUKLIA's north exit (Pallet x 12..13)
VIRIDIAN_OFFSET = TOP_OPEN[0] - 22   # Viridian.x relative to Route 1
PALLET_OFFSET = BOT_OPEN[0] - 12
# The middle of the top exit sits on Ktima (Pafos upper town).
F = G.Frame(W, H, KM, ax=5.5, ay=0, alat=34.776, alon=32.425)

def build():
    e, land = F.terrain()
    land = G.clean_land(land)
    for _ in range(2):   # smooth single-cell sea notches (they read as puddles)
        sea = ~land; nb = np.zeros(sea.shape, int)
        nb[1:] += sea[:-1]; nb[:-1] += sea[1:]; nb[:, 1:] += sea[:, :-1]; nb[:, :-1] += sea[:, 1:]
        land = land | (sea & (nb < 2))
    cls = np.full((H, W), A.GRASS, np.uint8)
    cls[~land] = A.SEA
    # beaches: low land touching the sea
    near_sea = np.zeros_like(land)
    for dy in (-1, 0, 1):
        for dx in (-1, 0, 1):
            near_sea |= np.roll(np.roll(~land, dy, 0), dx, 1)
    cls[land & near_sea & (e < 25)] = A.SAND
    # foothills: trees above ~95 m, thinned by noise so the forest edge is ragged
    n = G.noise(W, H, "route1-trees", 5)
    cls[land & (e + 45 * n > 150)] = A.TREE
    # map frame: trees on land edges except the exits
    for x in range(W):
        for y in (0, H - 1):
            if land[y, x] and cls[y, x] not in (A.SEA, A.SAND): cls[y, x] = A.TREE
    for y in range(H):
        for x in (0, W - 1):
            if land[y, x] and cls[y, x] not in (A.SEA, A.SAND): cls[y, x] = A.TREE
    # the old road: cheapest walk over the plain, avoiding beach, hills and sea
    cost = np.where(cls == A.SEA, np.inf, 1.0 + np.clip(e - 30, 0, None) / 12)
    cost[cls == A.SAND] += 6; cost[cls == A.TREE] += 4
    # the real road keeps ~1 km (3 tiles) inland from the shore
    sea = cls == A.SEA; near = np.zeros_like(sea)
    for r in range(1, 5):
        for dy in range(-r, r + 1):
            for dx in range(-r, r + 1):
                near |= np.roll(np.roll(sea, dy, 0), dx, 1)
    cost[near & ~sea] += 5
    cost[0, :] = np.inf; cost[-1, :] = np.inf
    cost[0, TOP_OPEN[0]:TOP_OPEN[1]] = 1; cost[-1, BOT_OPEN[0]:BOT_OPEN[1]] = 1
    gx, gy = F.tile(34.757, 32.452)            # pass through Geroskipou
    p1 = G.astar(cost, (BOT_OPEN[0], H - 1), (gx, gy)); p2 = G.astar(cost, (gx, gy), (TOP_OPEN[0] + 1, 0))
    path = p1 + p2[1:]
    road = np.zeros((H, W), bool)
    for x, y in path:
        road[y, x] = True
        if x + 1 < W: road[y, x + 1] = True       # 2 tiles wide
    road[0, TOP_OPEN[0]:TOP_OPEN[1]] = True; road[1, TOP_OPEN[0]:TOP_OPEN[1]] = True
    road[-1, BOT_OPEN[0]:BOT_OPEN[1]] = True
    # clearings next to the road so it never runs through a wall of trees
    clear = np.zeros_like(road)
    for dy in (-1, 0, 1):
        for dx in (-1, 0, 1):
            clear |= np.roll(np.roll(road, dy, 0), dx, 1)
    cls[clear & (cls == A.TREE)] = A.GRASS
    cls[road] = A.PATH
    # restore the frame around the exits
    for x in range(W):
        if not road[0, x] and land[0, x] and cls[0, x] != A.SAND: cls[0, x] = A.TREE
        if not road[H - 1, x] and land[H - 1, x] and cls[H - 1, x] != A.SAND: cls[H - 1, x] = A.TREE
    # tall grass in the fields (farmland noise), kept off the road edge
    f = G.noise(W, H, "route1-fields", 4)
    fields = (cls == A.GRASS) & (f > 0.58) & ~clear
    cls[fields] = A.TALL
    # ledges along the slope: where the land drops toward the sea, one-way south jumps
    for y in range(3, H - 4):
        run = []
        for x in range(1, W - 1):
            ok = (cls[y, x] == A.GRASS and cls[y + 1, x] in (A.GRASS, A.TALL) and cls[y - 1, x] in (A.GRASS, A.TALL)
                  and e[y, x] > 45 and e[y, x] - e[y + 1, x] > 6 and not clear[y, x])
            if ok: run.append(x)
            else:
                if len(run) >= 4:
                    for xx in run: cls[y, xx] = A.LEDGE
                run = []
    return cls, path, e

def place_events(cls, path):
    n = len(path)
    def beside(i, side=1):
        x, y = path[i]
        for dx, dy in ((-1, 0), (2, 0), (0, -1), (0, 1), (-2, 0), (3, 0)):
            xx, yy = x + dx, y + dy
            if 0 < xx < W - 1 and 0 < yy < H - 1 and cls[yy, xx] == A.GRASS: return xx, yy
        return x, y
    clerk = beside(int(n * 0.15))                # near KOUKLIA, by the road
    boy = beside(int(n * 0.55))                  # mid-route by the ledges
    sign = beside(int(n * 0.05))                 # route sign at the KOUKLIA end
    return clerk, boy, sign

def main():
    cls, path, e = build()
    blocks, miss = A.tile(cls)
    G.write_layout("LAYOUT_ROUTE1", blocks, border=[0x14 | 0x400 | 0x3000, 0x15 | 0x400 | 0x3000, 0x1c | 0x400 | 0x3000, 0x1d | 0x400 | 0x3000])
    clerk, boy, sign = place_events(cls, path)
    # signposts must sit on a solid tile
    sx, sy = sign; cls[sy, sx] = A.OTHER
    blocks[sy, sx] = 0x02 | 0x400 | 0x3000           # signpost metatile
    G.write_layout("LAYOUT_ROUTE1", blocks, border=[0x14 | 0x400 | 0x3000, 0x15 | 0x400 | 0x3000, 0x1c | 0x400 | 0x3000, 0x1d | 0x400 | 0x3000])
    def ev(m):
        m["connections"] = [{"map": "MAP_VIRIDIAN_CITY", "offset": VIRIDIAN_OFFSET, "direction": "up"},
                            {"map": "MAP_PALLET_TOWN", "offset": PALLET_OFFSET, "direction": "down"}]
        m["object_events"][0]["x"], m["object_events"][0]["y"] = clerk
        m["object_events"][1]["x"], m["object_events"][1]["y"] = boy
        m["bg_events"][0]["x"], m["bg_events"][0]["y"] = sign
    G.edit_map("Route1", ev)
    G.edit_map("ViridianCity", lambda m: G.set_connection(m, "MAP_ROUTE1", "down", -VIRIDIAN_OFFSET))
    G.edit_map("PalletTown", lambda m: G.set_connection(m, "MAP_ROUTE1", "up", -PALLET_OFFSET))
    np.save(pathlib.Path(__file__).with_name("route1_path.npy"), np.array(path))
    print("ROUTE 1 generated", W, "x", H, "| road tiles:", len(path), "| fallback tiles:", dict(miss))

if __name__ == "__main__":
    main()
