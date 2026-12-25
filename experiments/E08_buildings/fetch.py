"""Reference data for E8: 24 random squares of 300 m in eight Dutch cities.

    python experiments/E08_buildings/fetch.py data/external/nl

Heights: AHN (CC0). Outlines: BAG, the official building register (CC0). Photos: Beeldmateriaal Nederland (CC BY 4.0).
All from pdok.nl. Squares are drawn with a fixed seed; only squares with fewer than 20 buildings are skipped.
"""
import io
import json
import sys
import time
from pathlib import Path

import numpy as np
import rasterio
import requests
from PIL import Image
from rasterio.fill import fillnodata
from rasterio.transform import from_origin

SIZE = 300
CITIES = {"Amsterdam": (121000, 487000), "Rotterdam": (92500, 437500), "Den Haag": (81000, 455000), "Utrecht": (136000, 456000),
          "Eindhoven": (161000, 383000), "Groningen": (233500, 582000), "Zwolle": (203000, 503000), "Maastricht": (176500, 318000)}
GONE = {"Bouwvergunning verleend", "Bouw gestart", "Niet gerealiseerd pand", "Pand gesloopt", "Pand ten onrechte opgevoerd"}
WEB = requests.Session()
WEB.headers["User-Agent"] = "research-script/1.0"


def get(url, **params):
    for wait in (0, 5, 20, 60):
        time.sleep(wait)
        r = WEB.get(url, params=params, timeout=120)
        if r.ok and b"ExceptionReport" not in r.content[:2000]:
            return r
    raise RuntimeError(f"{r.status_code} from {r.url}: {r.text[:300]}")


def outlines(x, y):
    box = f"{x},{y},{x + SIZE},{y + SIZE},urn:ogc:def:crs:EPSG::28992"
    found, start = [], 0
    while True:
        page = get("https://service.pdok.nl/lv/bag/wfs/v2_0", service="WFS", version="2.0.0", request="GetFeature", typeNames="bag:pand",
                   outputFormat="application/json", srsName="urn:ogc:def:crs:EPSG::28992", bbox=box, count=1000, startIndex=start).json()["features"]
        found += page
        start += 1000
        if len(page) < 1000:
            return [f for f in found if f["properties"]["status"] not in GONE]


def heights(layer, x, y):
    data = get("https://service.pdok.nl/rws/ahn/wcs/v1_0", service="WCS", version="2.0.1", request="GetCoverage", coverageId=layer,
               format="image/tiff", subset=[f"x({x},{x + SIZE})", f"y({y},{y + SIZE})"]).content
    with rasterio.open(io.BytesIO(data)) as src:
        band = src.read(1).astype("float32")
        band[(band > 1e6) | (band < -1e3)] = np.nan
        return band, src.transform


def write(path, data, transform):
    data = data if data.ndim == 3 else data[None]
    with rasterio.open(path, "w", driver="GTiff", height=data.shape[1], width=data.shape[2], count=len(data), dtype=data.dtype, crs="EPSG:28992",
                       transform=transform, compress="deflate", nodata=np.nan if data.dtype == np.float32 else None) as out:
        out.write(data)


def main():
    folder, rng = Path(sys.argv[1]), np.random.default_rng(0)
    folder.mkdir(parents=True, exist_ok=True)
    for city, (cx, cy) in CITIES.items():
        done = 0
        while done < 3:
            x, y = (int(v) for v in np.round(np.array([cx, cy]) + rng.uniform(-3000, 3000, 2), -1))
            target = folder / f"{city.lower().replace(' ', '_')}_{done + 1}"
            if (target / "reference.geojson").exists():
                done += 1
                continue
            features = outlines(x, y)
            if len(features) < 20:
                continue
            target.mkdir(exist_ok=True)
            dsm, grid = heights("dsm_05m", x, y)
            dtm, _ = heights("dtm_05m", x, y)
            # The ground model is empty under buildings; a drone survey fills it the same way.
            dtm = fillnodata(np.nan_to_num(dtm, nan=0.0), mask=(~np.isnan(dtm)).astype("uint8"), max_search_distance=400).astype("float32")
            write(target / "dsm.tif", dsm, grid)
            write(target / "dtm.tif", dtm, grid)
            pixels = SIZE * 5
            photo = get("https://service.pdok.nl/hwh/luchtfotorgb/wms/v1_0", service="WMS", version="1.3.0", request="GetMap", styles="",
                        layers="Actueel_orthoHR", crs="EPSG:28992", bbox=f"{x},{y},{x + SIZE},{y + SIZE}", width=pixels, height=pixels, format="image/png")
            write(target / "photo.tif", np.moveaxis(np.array(Image.open(io.BytesIO(photo.content)).convert("RGB")), 2, 0), from_origin(x, y + SIZE, 0.2, 0.2))
            (target / "reference.geojson").write_text(json.dumps({"type": "FeatureCollection", "crs": "EPSG:28992", "square": [x, y, SIZE], "features": [
                {"type": "Feature", "geometry": f["geometry"], "properties": {k: f["properties"].get(k) for k in ("identificatie", "bouwjaar", "status")}}
                for f in features]}))
            print(f"{target.name}: {len(features)} buildings, heights measured for {np.mean(~np.isnan(dsm)):.0%}", flush=True)
            done += 1


if __name__ == "__main__":
    main()
