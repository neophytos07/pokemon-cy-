#!/usr/bin/env python3
"""Walkable-scale terrain blueprint of Cyprus for the overworld rebuild.
1 metatile (16x16 px in game) = 400 m  ->  island ~530 x 320 metatiles.
Writes blueprint.png (1 px per metatile, terrain classes) and blueprint_x2.png (labelled preview)."""
import pathlib, numpy as np
from PIL import Image, ImageDraw
HERE = pathlib.Path(__file__).resolve().parent; ROOT = HERE.parents[1]
g = np.load(ROOT / "kypros/geo/cyprus_grid.npz"); elev, land = g["elev"], g["land"]
LON0, LON1, LAT0, LAT1, RES = g["bbox"]
KM = 0.4
W = int((LON1 - LON0) * 91.1 / KM); H = int((LAT0 - LAT1) * 111.0 / KM)
CLASSES = [  # name, colour, rule (elevation m)
    ("sea", (49, 98, 189)), ("beach", (238, 222, 156)), ("plain", (205, 213, 123)),
    ("lowland", (131, 189, 74)), ("hills", (74, 156, 57)), ("forest", (32, 115, 49)),
    ("mountain", (148, 115, 74)), ("peak", (238, 238, 230)), ("salt lake", (246, 206, 222)),
]
out = np.zeros((H, W), np.uint8)
for y in range(H):
    for x in range(W):
        lon = LON0 + (x + .5) * KM / 91.1; lat = LAT0 - (y + .5) * KM / 111.0
        gx = int((lon - LON0) / RES); gy = int((LAT0 - lat) / RES)
        gx = min(gx, land.shape[1] - 1); gy = min(gy, land.shape[0] - 1)
        if not land[gy, gx]: continue
        e = elev[gy, gx]
        out[y, x] = 2 if e < 160 else 3 if e < 350 else 4 if e < 650 else 5 if e < 1150 else 6 if e < 1650 else 7
sea = out == 0
edge = np.zeros_like(sea); edge[1:] |= sea[:-1]; edge[:-1] |= sea[1:]; edge[:, 1:] |= sea[:, :-1]; edge[:, :-1] |= sea[:, 1:]
out[edge & ~sea & (out <= 3)] = 1
for lat, lon, ax, ay in [(34.615, 32.965, 2.6, 1.6), (34.895, 33.615, 1.4, 1.0)]:
    cx = (lon - LON0) * 91.1 / KM; cy = (LAT0 - lat) * 111 / KM
    yy, xx = np.ogrid[:H, :W]; out[((xx - cx) / (ax / KM)) ** 2 + ((yy - cy) / (ay / KM)) ** 2 <= 1] = 8
pal = np.array([c for _, c in CLASSES], np.uint8)
Image.fromarray(pal[out]).save(HERE / "blueprint.png")
PLACES = {"KOUKLIA": (34.705, 32.575), "PAFOS": (34.775, 32.42), "POLIS": (35.035, 32.425),
          "KERYNEIA": (35.34, 33.32), "LEFKOSIA": (35.17, 33.36), "MORFOU": (35.20, 32.99),
          "AMMOCHOSTOS": (35.12, 33.94), "LEMESOS": (34.68, 33.04), "LARNAKA": (34.92, 33.63),
          "KOURION": (34.665, 32.885), "MT. OLYMPOS": (34.937, 32.863), "LEFKARA": (34.867, 33.31),
          "AGIA NAPA": (34.99, 34.00), "KANTARA": (35.406, 33.923), "RIZOKARPASO": (35.60, 34.38),
          "KYKKOS": (34.984, 32.741), "OMODOS": (34.85, 32.81), "AKAMAS": (35.05, 32.32)}
big = Image.fromarray(pal[out]).resize((W * 2, H * 2), Image.NEAREST); d = ImageDraw.Draw(big)
for n, (la, lo) in PLACES.items():
    x = (lo - LON0) * 91.1 / KM * 2; y = (LAT0 - la) * 111 / KM * 2
    d.rectangle([x - 3, y - 3, x + 3, y + 3], fill=(200, 30, 30), outline=(0, 0, 0)); d.text((x + 6, y - 6), n, fill=(0, 0, 0))
big.save(HERE / "blueprint_x2.png")
print(f"blueprint {W}x{H} metatiles", {CLASSES[i][0]: int((out == i).sum()) for i in range(len(CLASSES))})
