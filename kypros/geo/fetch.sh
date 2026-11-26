#!/bin/sh
# Download source data for make_grid.py into $1 (SRTM via AWS Terrain Tiles; Natural Earth land, public domain)
set -e; mkdir -p "$1"; cd "$1"
for t in N34E032 N34E033 N34E034 N35E032 N35E033 N35E034; do
  curl -sfo $t.hgt.gz https://s3.amazonaws.com/elevation-tiles-prod/skadi/$(echo $t | cut -c1-3)/$t.hgt.gz && gunzip -f $t.hgt.gz
done
curl -sfo ne_10m_land.geojson https://raw.githubusercontent.com/nvkelso/natural-earth-vector/master/geojson/ne_10m_land.geojson
