#!/usr/bin/env python3
"""Build kypros/geo/cyprus_grid.npz from SRTM (AWS terrain tiles, 1") + Natural Earth 10m land.
Usage: make_grid.py GEODATA_DIR   (dir containing N3xE03x.hgt and ne_10m_land.geojson)
Fetch: see fetch.sh. Grid: 10 arc-seconds (~0.25 x 0.31 km), lon 32.20..34.65, lat 35.75..34.50"""
import sys, json, numpy as np, pathlib
from PIL import Image, ImageDraw
D = pathlib.Path(sys.argv[1]); OUT = pathlib.Path(__file__).with_name("cyprus_grid.npz")
LON0, LON1, LAT0, LAT1, RES = 32.20, 34.65, 35.75, 34.50, 1/360   # LAT0 = north edge
W = round((LON1-LON0)/RES); H = round((LAT0-LAT1)/RES)
elev = np.zeros((H, W), np.int16)
lons = LON0 + (np.arange(W)+0.5)*RES; lats = LAT0 - (np.arange(H)+0.5)*RES
for la in (34, 35):
    for lo in (32, 33, 34):
        t = np.fromfile(D/f"N{la}E{lo:03d}.hgt", ">i2").reshape(3601, 3601)
        xs = np.where((lons >= lo) & (lons < lo+1))[0]; ys = np.where((lats >= la) & (lats < la+1))[0]
        if len(xs) == 0 or len(ys) == 0: continue
        cx = np.round((lons[xs]-lo)*3600).astype(int); cy = np.round((la+1-lats[ys])*3600).astype(int)
        elev[np.ix_(ys, xs)] = t[np.ix_(cy, cx)]
elev[elev < -100] = 0
land = Image.new("L", (W, H), 0); dr = ImageDraw.Draw(land)
gj = json.load(open(D/"ne_10m_land.geojson"))
def ring(r): return [((x-LON0)/RES, (LAT0-y)/RES) for x, y in r]
for f in gj["features"]:
    g = f["geometry"]; polys = g["coordinates"] if g["type"] == "MultiPolygon" else [g["coordinates"]]
    for poly in polys:
        xs = [p[0] for p in poly[0]]; ys = [p[1] for p in poly[0]]
        if max(xs) < LON0 or min(xs) > LON1 or max(ys) < LAT1 or min(ys) > LAT0: continue
        dr.polygon(ring(poly[0]), fill=1)
        for hole in poly[1:]: dr.polygon(ring(hole), fill=0)
land = np.array(land, bool) | (elev > 5)   # SRTM refines the coarse NE coastline
np.savez_compressed(OUT, elev=elev, land=land, bbox=np.array([LON0, LON1, LAT0, LAT1, RES]))
print(OUT, elev.shape, "max elev", elev.max(), "land cells", land.sum())
