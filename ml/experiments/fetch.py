"""Download the open data of the experiments into ml/data/ (about 1.1 GB).

    python ml/experiments/fetch.py                  everything
    python ml/experiments/fetch.py swiss newyork    only these (also: india, satellite, netherlands)

A finished file is not loaded again. New York and OpenStreetMap change every day; the script says when a file is not the one our results
came from. Small differences in E5 and E6 are then expected.
"""
import argparse
import csv
import hashlib
import json
import subprocess
import sys
import time
from pathlib import Path

import requests

FOLDER = Path(__file__).resolve().parents[1] / "data"
WEB = requests.Session()
WEB.headers["User-Agent"] = "research-script/1.0"
SWISS = "swiss-dwellings-v3.0.0.zip"
CITIES = {"mumbai": "18.89,72.77,19.28,72.99", "bengaluru": "12.90,77.50,13.05,77.68"}        # south, west, north, east
CELLS = {"mumbai": "3be7", "bengaluru": "3bae", "hyderabad": "3bcb"}                     # S2 cells of the satellite map
HYDERABAD = "17.32,78.30,17.52,78.56"          # only for E12
USED = {    # SHA-256 of the files behind the committed results, 24 December 2026
    SWISS: "382e528fae3220b7747f4e6bc7d79261fee1b5d4d7902f18c548c0e6f22ef80a",
    "nyc/footprints.csv": "3950accc767754381c7f5aa3a1148f91e4246160610ed06d376ea69d20d5400f",
    "nyc/pluto.csv": "a5938e4269ee15bd130dcd240bc502aa73d457fbddd94b83e42ca079dd96229b",
    "osm/india_heights.csv": "933ea10b742465bd724d12720d0fb3f17c82c7c57ac059c650cce5aadb669acc",
}


def ask(method, url, **options):
    for wait in (0, 15, 45, 120):
        time.sleep(wait)
        try:
            answer = WEB.request(method, url, timeout=300, **options)
            if answer.ok:
                return answer
            problem = f"HTTP {answer.status_code}"
        except requests.RequestException as error:
            problem = type(error).__name__
        print(f"  {problem}, trying again", flush=True)
    sys.exit(f"could not load {url}")


def write(name, make):
    """Run `make(path)` unless the file is there, then compare it with the one our results came from."""
    path = FOLDER / name
    if not path.exists():
        path.parent.mkdir(parents=True, exist_ok=True)
        part = path.with_name(path.name + ".part")
        make(part)
        part.replace(path)
    with open(path, "rb") as f:
        same = hashlib.file_digest(f, "sha256").hexdigest() == USED.get(name)
    if name == SWISS and not same:
        sys.exit(f"{path} is damaged or not version 3.0.0; delete it and try again")
    print(f"{name}: " + ("the file our results came from" if same else "newer than the file our results came from" if name in USED else "ready"), flush=True)


def swiss():
    """Swiss Dwellings v3.0.0, Archilyse AG. CC BY 4.0, doi.org/10.5281/zenodo.7788422"""
    def load(path):
        with ask("GET", f"https://zenodo.org/api/records/7788422/files/{SWISS}/content", stream=True) as answer, open(path, "wb") as f:
            for block in answer.iter_content(1 << 20):
                f.write(block)
    write(SWISS, load)


def newyork():
    """Building footprints and PLUTO, City of New York, NYC Open Data"""
    def table(dataset, columns, only):
        def load(path):
            offset, step = 0, 50_000
            with open(path, "wb") as f:
                while True:
                    page = ask("GET", f"https://data.cityofnewyork.us/resource/{dataset}.csv",
                               params={"$select": columns, "$where": only, "$order": ":id", "$limit": step, "$offset": offset}).content
                    f.write(page if offset == 0 else page.split(b"\n", 1)[1])
                    offset += step
                    if page.count(b"\n") - 1 < step:
                        return
        return load
    write("nyc/pluto.csv", table("64uk-42ks", "bbl,numfloors,numbldgs,bldgclass,yearbuilt,unitsres,bldgarea,landuse", "numfloors>0"))
    write("nyc/footprints.csv", table("5zhs-2jue", "base_bbl,height_roof,ground_elevation,shape_area,feature_code,construction_year", "height_roof>0"))


def overpass(query):
    return ask("POST", "https://overpass-api.de/api/interpreter", data={"data": query}).json()["elements"]


def india():
    """Buildings of Mumbai and Bengaluru with a floor count, © OpenStreetMap contributors, ODbL"""
    def levels(box):
        def load(path):
            with open(path, "w", newline="") as f:
                table = csv.writer(f)
                table.writerow(["osm_way", "lat", "lon", "levels", "height", "building"])
                for e in overpass(f'[out:json][timeout:170];way["building"]["building:levels"]({box});out center tags;'):
                    t = e["tags"]
                    table.writerow([e["id"], e["center"]["lat"], e["center"]["lon"], t["building:levels"], t.get("height", ""), t["building"]])
        return load

    def heights(path):
        import pandas as pd
        from pyproj import Transformer
        from shapely.geometry import Polygon
        to_metres = Transformer.from_crs("EPSG:4326", "EPSG:32643", always_xy=True)      # Mumbai and Bengaluru are both in zone 43N
        rows = []
        for city in CITIES:
            d = pd.read_csv(FOLDER / "osm" / f"{city}_levels.csv")
            d["height"] = pd.to_numeric(d.height.astype(str).str.replace("m", "").str.strip(), errors="coerce")
            d["levels"] = pd.to_numeric(d.levels, errors="coerce")
            d = d[d.height.gt(0) & d.levels.gt(0)].set_index("osm_way")
            for way in overpass(f"[out:json][timeout:120];way(id:{','.join(map(str, d.index))});out geom;"):
                ring = [to_metres.transform(p["lon"], p["lat"]) for p in way["geometry"]]
                if len(ring) >= 4:
                    b = d.loc[way["id"]]
                    rows.append({"city": city, "osm_way": way["id"], "height": b.height, "floors": b.levels, "area": round(Polygon(ring).area, 1),
                                 "building": way["tags"].get("building", "")})
        pd.DataFrame(rows).to_csv(path, index=False)

    for city, box in CITIES.items():
        write(f"osm/{city}_levels.csv", levels(box))
    write("osm/india_heights.csv", heights)


def satellite():
    """The same buildings and those of Hyderabad, with the height that Google estimated from satellite pictures of June 2023 (CC BY 4.0)."""
    def load(path):
        from concurrent.futures import ThreadPoolExecutor

        import pandas as pd
        from shapely.geometry import Polygon

        from ulpin3d.evidence.satellite_heights import HeightMap, tiles_at
        rows = []
        for city, box in (*CITIES.items(), ("hyderabad", HYDERABAD)):
            south, west, north, east = map(float, box.split(","))
            ways = overpass(f'[out:json][timeout:170];(way["building"]["building:levels"]({box});way["building"]["height"]({box}););out geom meta;')
            corners = {(x, y): (west + (east - west) * x / 6, south + (north - south) * y / 6) for x in range(7) for y in range(7)}
            sheets = sorted({s for found in tiles_at(corners, CELLS[city]).values() for s in found})
            shapes = {w["id"]: Polygon([(p["lon"], p["lat"]) for p in w["geometry"]]) for w in ways if len(w["geometry"]) >= 4}
            ways = sorted((w for w in ways if w["id"] in shapes), key=lambda w: (round(shapes[w["id"]].centroid.y, 2), shapes[w["id"]].centroid.x))

            def measure(sheet):
                heights = HeightMap(sheet)
                return {ident: m for ident, shape in ((w["id"], shapes[w["id"]]) for w in ways) if (m := heights.at(shape, coarse=4))}

            with ThreadPoolExecutor(8) as pool:
                seen = {k: v for found in pool.map(measure, sheets) for k, v in found.items()}
            for w in ways:
                if m := seen.get(w["id"]):
                    t = w["tags"]
                    rows.append({"city": city, "osm_way": w["id"], "changed": w["timestamp"][:10], "building": t["building"], "floors": t.get("building:levels", ""),
                                 "height_tag": t.get("height", ""), "area": m.area_m2, "middle": m.middle, "high": m.high, "presence": m.presence})
            print(f"  {city}: {len(ways)} buildings, {len(seen)} measured on {len(sheets)} sheets", flush=True)
            time.sleep(10)                      # the OpenStreetMap server is free and shared
        pd.DataFrame(rows).to_csv(path, index=False)

    write("osm/satellite_heights.csv", load)


def netherlands():
    """24 squares: heights AHN (CC0), outlines BAG (CC0), photos Beeldmateriaal Nederland (CC BY 4.0), all from pdok.nl"""
    subprocess.run([sys.executable, str(Path(__file__).parent / "E08_buildings" / "fetch.py"), str(FOLDER / "nl")], check=True)
    print(f"nl: {len(list((FOLDER / 'nl').glob('*/reference.geojson')))} squares ready")


SOURCES = {f.__name__: f for f in (swiss, newyork, india, satellite, netherlands)}

if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("sources", nargs="*", metavar="source", help=", ".join(SOURCES))
    wanted = p.parse_args().sources or list(SOURCES)
    if unknown := set(wanted) - set(SOURCES):
        p.error(f"unknown: {', '.join(unknown)}")
    FOLDER.mkdir(parents=True, exist_ok=True)
    (FOLDER / "sources.json").write_text(json.dumps({n: f.__doc__ for n, f in SOURCES.items()}, indent=1, ensure_ascii=False))
    for name in wanted:
        SOURCES[name]()
