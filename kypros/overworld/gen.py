#!/usr/bin/env python3
"""Shared helpers for generating KYPROS overworld maps from the real terrain grid."""
import json, struct, heapq, pathlib, hashlib
import numpy as np
import autotile as A

ROOT = pathlib.Path(__file__).resolve().parents[2]
GRID = np.load(ROOT / "kypros/geo/cyprus_grid.npz")
ELEV, LAND = GRID["elev"].astype(float), GRID["land"]
LON0, LON1, LAT0, LAT1, RES = GRID["bbox"]

def sample(lat, lon):
    x = int((lon - LON0) / RES); y = int((LAT0 - lat) / RES)
    x = min(max(x, 0), LAND.shape[1] - 1); y = min(max(y, 0), LAND.shape[0] - 1)
    ys, xs = slice(max(y - 1, 0), y + 2), slice(max(x - 1, 0), x + 2)
    return float(ELEV[ys, xs].mean()), bool(LAND[y, x])

class Frame:
    """Maps tile (x, y) to real lat/lon. (ax, ay) is the tile that sits on (alat, alon)."""
    def __init__(self, w, h, km, ax, ay, alat, alon):
        self.w, self.h, self.km = w, h, km
        self.lon0 = alon - (ax + 0.5) * km / 91.1; self.lat0 = alat + (ay + 0.5) * km / 111.0
    def ll(self, x, y): return self.lat0 - (y + 0.5) * self.km / 111.0, self.lon0 + (x + 0.5) * self.km / 91.1
    def tile(self, lat, lon): return int((lon - self.lon0) * 91.1 / self.km), int((self.lat0 - lat) * 111.0 / self.km)
    def terrain(self):
        e = np.zeros((self.h, self.w)); land = np.zeros((self.h, self.w), bool)
        for y in range(self.h):
            for x in range(self.w): e[y, x], land[y, x] = sample(*self.ll(x, y))
        return e, land

def noise(w, h, seed, scale=6):
    """Smooth deterministic value noise in [0,1]."""
    rng = np.random.default_rng(int(hashlib.md5(seed.encode()).hexdigest()[:8], 16))
    gw, gh = w // scale + 3, h // scale + 3; g = rng.random((gh, gw))
    out = np.zeros((h, w))
    for y in range(h):
        for x in range(w):
            fx, fy = x / scale, y / scale; ix, iy = int(fx), int(fy); tx, ty = fx - ix, fy - iy
            tx, ty = tx * tx * (3 - 2 * tx), ty * ty * (3 - 2 * ty)
            a = g[iy, ix] * (1 - tx) + g[iy, ix + 1] * tx; b = g[iy + 1, ix] * (1 - tx) + g[iy + 1, ix + 1] * tx
            out[y, x] = a * (1 - ty) + b * ty
    return out

def astar(cost, start, goal):
    h, w = cost.shape; dist = {start: 0}; prev = {}; pq = [(0, start)]
    while pq:
        d, (x, y) = heapq.heappop(pq)
        if (x, y) == goal: break
        if d > dist[(x, y)]: continue
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            nx, ny = x + dx, y + dy
            if 0 <= nx < w and 0 <= ny < h and np.isfinite(cost[ny, nx]):
                nd = d + cost[ny, nx]
                if nd < dist.get((nx, ny), 1e18): dist[(nx, ny)] = nd; prev[(nx, ny)] = (x, y); heapq.heappush(pq, (nd, (nx, ny)))
    path = [goal]
    while path[-1] != start: path.append(prev[path[-1]])
    return path[::-1]

def write_layout(layout_id, blocks, border):
    L = json.load(open(ROOT / "data/layouts/layouts.json"))
    lay = next(l for l in L["layouts"] if l.get("id") == layout_id)
    h, w = blocks.shape
    assert (w + 15) * (h + 14) <= 0x2800, "map too large for the GBA map buffer"
    lay["width"], lay["height"] = w, h
    (ROOT / lay["blockdata_filepath"]).write_bytes(struct.pack(f"<{w*h}H", *[int(v) for v in blocks.flatten()]))
    if border is not None: (ROOT / lay["border_filepath"]).write_bytes(struct.pack("<4H", *border))
    (ROOT / "data/layouts/layouts.json").write_text(json.dumps(L, indent=2) + "\n")

def edit_map(name, fn):
    p = ROOT / f"data/maps/{name}/map.json"; m = json.loads(p.read_text()); fn(m)
    p.write_text(json.dumps(m, indent=2) + "\n")

def set_connection(m, target, direction, offset):
    for c in m["connections"]:
        if c["map"] == target: c["direction"], c["offset"] = direction, offset; return
    m["connections"].append({"map": target, "offset": offset, "direction": direction})

def clean_land(land, min_island=6):
    """Drop inland 'sea' cells not connected to the map edge (data noise) and tiny islets."""
    h, w = land.shape; sea = ~land; seen = np.zeros_like(sea)
    stack = [(x, y) for x in range(w) for y in (0, h - 1) if sea[y, x]] + [(x, y) for y in range(h) for x in (0, w - 1) if sea[y, x]]
    while stack:
        x, y = stack.pop()
        if seen[y, x] or not sea[y, x]: continue
        seen[y, x] = True
        stack += [(x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)] if 0 < x < w - 1 and 0 < y < h - 1 else \
                 [(a, b) for a, b in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)) if 0 <= a < w and 0 <= b < h]
    land = land | (sea & ~seen)
    # remove islets smaller than min_island
    lab = np.zeros((h, w), int); n = 0
    for y in range(h):
        for x in range(w):
            if land[y, x] and not lab[y, x]:
                n += 1; comp = []; st = [(x, y)]
                while st:
                    a, b = st.pop()
                    if 0 <= a < w and 0 <= b < h and land[b, a] and not lab[b, a]:
                        lab[b, a] = n; comp.append((a, b)); st += [(a + 1, b), (a - 1, b), (a, b + 1), (a, b - 1)]
                if len(comp) < min_island:
                    for a, b in comp: land[b, a] = False
    return land

def land_smooth(lat, lon):
    """Bilinear land fraction (0..1) for smooth coastlines when zoomed in past the grid resolution."""
    fx = (lon - LON0) / RES - 0.5; fy = (LAT0 - lat) / RES - 0.5
    x0, y0 = int(np.floor(fx)), int(np.floor(fy)); tx, ty = fx - x0, fy - y0
    def L(x, y): return float(LAND[min(max(y, 0), LAND.shape[0] - 1), min(max(x, 0), LAND.shape[1] - 1)])
    a = L(x0, y0) * (1 - tx) + L(x0 + 1, y0) * tx; b = L(x0, y0 + 1) * (1 - tx) + L(x0 + 1, y0 + 1) * tx
    return a * (1 - ty) + b * ty

def stamp(layout_id, x0, y0, w, h):
    import sys; sys.path.insert(0, str(ROOT / "kypros/tools")); import maprender as M
    g, _ = M.load_blocks(layout_id)
    return g[y0:y0 + h, x0:x0 + w].copy()
