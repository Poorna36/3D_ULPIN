"""Outlines of the Indian OpenStreetMap buildings that carry both a height and a floor count.

    python experiments/E05_floors/fetch_india.py data/external/osm

Reads `<city>_levels.csv` and writes `india_heights.csv`. Data © OpenStreetMap contributors, ODbL.
"""
import sys
import time
from pathlib import Path

import pandas as pd
import requests
from pyproj import Transformer
from shapely.geometry import Polygon

folder, rows = Path(sys.argv[1]), []
to_metres = Transformer.from_crs("EPSG:4326", "EPSG:32643", always_xy=True)      # Mumbai and Bengaluru are both in zone 43N
for city in ("mumbai", "bengaluru"):
    d = pd.read_csv(folder / f"{city}_levels.csv")
    d["height"] = pd.to_numeric(d.height.astype(str).str.replace("m", "").str.strip(), errors="coerce")
    d["levels"] = pd.to_numeric(d.levels, errors="coerce")
    d = d[d.height.gt(0) & d.levels.gt(0)].set_index("osm_way")
    query = f"[out:json][timeout:120];way(id:{','.join(map(str, d.index))});out geom;"
    for wait in (0, 15, 45):
        time.sleep(wait)
        r = requests.post("https://overpass-api.de/api/interpreter", data={"data": query}, headers={"User-Agent": "research-script/1.0"}, timeout=180)
        if r.ok:
            break
    r.raise_for_status()
    for way in r.json()["elements"]:
        ring = [to_metres.transform(p["lon"], p["lat"]) for p in way["geometry"]]
        if len(ring) >= 4:
            b = d.loc[way["id"]]
            rows.append({"city": city, "osm_way": way["id"], "height": b.height, "floors": b.levels, "area": round(Polygon(ring).area, 1),
                         "building": way["tags"].get("building", "")})
out = pd.DataFrame(rows)
out.to_csv(folder / "india_heights.csv", index=False)
print(out.groupby("city").size().to_dict(), "buildings written")
