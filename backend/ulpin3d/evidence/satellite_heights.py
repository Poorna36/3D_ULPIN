"""Building heights that Google estimated from satellite pictures: Open Buildings 2.5D Temporal, CC BY 4.0 or ODbL.

https://sites.research.google/gr/open-buildings/temporal/ (Sirko et al. 2024). A model estimated them from Sentinel-2 pictures of 10 m per
pixel, for one day of each year from 2016 to 2023. They are a second opinion about a height, not a survey:

- the map is blurred over about 4 m, so small and narrow buildings come out too low, and neighbours leak into each other;
- it ends at 100 m, and already from about 85 m on it only says "at least this high" (experiment E12);
- a building that was not finished on that day is missing or too low.
"""
import json
import os
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass
from typing import Dict, List, Optional

import numpy as np
from shapely import transform
from shapely.geometry import Polygon

YEAR = 2023
BUCKET = "open-buildings-temporal-data"
CREDIT = "Google Open Buildings 2.5D Temporal, CC BY 4.0"
CEILING_M = 85.0             # from here on a height is only a lower limit
MIN_AREA_M2, MIN_PRESENCE = 150.0, 0.5
os.environ.setdefault("GDAL_DISABLE_READDIR_ON_OPEN", "EMPTY_DIR")
os.environ.setdefault("CPL_VSIL_CURL_ALLOWED_EXTENSIONS", ".tif")


@dataclass
class Measured:
    middle: float            # median height inside the outline, in metres above the ground
    high: float              # nine tenths of the outline are lower than this
    presence: float          # how sure the model is that a building stands there, 0 to 1
    area_m2: float

    @property
    def clear(self) -> bool:
        """Large and certain enough to say something."""
        return self.area_m2 >= MIN_AREA_M2 and self.presence >= MIN_PRESENCE and self.middle > 0

    @property
    def only_a_lower_limit(self) -> bool:
        return self.high >= CEILING_M


def _list(prefix: str, folders: bool) -> List[str]:
    url = f"https://storage.googleapis.com/storage/v1/b/{BUCKET}/o?maxResults=1000&prefix={prefix}" + ("&delimiter=/" if folders else "")
    names, page = [], ""
    while True:
        with urllib.request.urlopen(url + (f"&pageToken={page}" if page else ""), timeout=60) as r:
            answer = json.load(r)
        names += answer.get("prefixes", []) if folders else [i["name"] for i in answer.get("items", [])]
        page = answer.get("nextPageToken")
        if not page:
            return names


def tiles_at(places: Dict[str, tuple], cell: str) -> Dict[str, List[str]]:
    """The map sheets that hold each (longitude, latitude). `cell` is the start of the S2 cell name, such as 3bcb for Hyderabad."""
    import rasterio
    from rasterio.warp import transform as warp
    sheets = [n for folder in _list(f"v1/geotiffs/{cell}", True) if f"_{YEAR}_" in folder for n in _list(folder, False)]

    def holds(name: str) -> List[str]:
        with rasterio.open(f"/vsicurl/https://storage.googleapis.com/{BUCKET}/{name}") as sheet:
            box, found = sheet.bounds, []
            for place, (lon, lat) in places.items():
                (x,), (y,) = warp("EPSG:4326", sheet.crs, [lon], [lat])
                if box.left <= x <= box.right and box.bottom <= y <= box.top:
                    found.append(place)
            return found

    with ThreadPoolExecutor(12) as pool:
        held = list(pool.map(holds, sheets))
    return {place: [s for s, h in zip(sheets, held) if place in h] for place in places}


class HeightMap:
    """One sheet of 12.5 x 12.5 km, read over the network piece by piece."""

    def __init__(self, sheet: str):
        import rasterio
        from pyproj import Transformer
        self.sheet = sheet
        self.data = rasterio.open(f"/vsicurl/https://storage.googleapis.com/{BUCKET}/{sheet}")
        self.to_metres = Transformer.from_crs(4326, self.data.crs, always_xy=True)

    def at(self, outline: Polygon, coarse: int = 1) -> Optional[Measured]:
        """Height inside an outline in longitude and latitude. None when its middle is not on this sheet or has no data.

        `coarse` 4 reads pixels of 2 m instead of 0.5 m, which is enough for statistics and much faster.
        """
        from rasterio.features import geometry_mask
        from rasterio.windows import Window, from_bounds
        shape = transform(outline, lambda p: np.column_stack(self.to_metres.transform(p[:, 0], p[:, 1]))).buffer(0)
        west, south, east, north = shape.bounds
        box = self.data.bounds
        if shape.is_empty or not (box.left <= shape.centroid.x <= box.right and box.bottom <= shape.centroid.y <= box.top):
            return None
        w = from_bounds(west, south, east, north, self.data.transform)
        left, top = (int(np.floor(v / coarse)) * coarse for v in (w.col_off, w.row_off))
        wide, tall = (-(-(int(a + b) + 1 - c) // coarse) for a, b, c in ((w.col_off, w.width, left), (w.row_off, w.height, top)))
        window = Window(left, top, wide * coarse, tall * coarse)
        height, presence = self.data.read([2, 3], window=window, out_shape=(2, tall, wide), boundless=True, fill_value=-99)
        grid = self.data.window_transform(window) * self.data.transform.scale(coarse)
        inner = shape.buffer(-2)                              # the blurred edge would make every building lower
        inside = ~geometry_mask([shape if inner.area < 0.3 * shape.area else inner], (tall, wide), grid) & (height > -90)
        if inside.sum() < 4:
            return None
        middle, high = np.percentile(height[inside], [50, 90])
        return Measured(round(float(middle), 1), round(float(high), 1), round(float(presence[inside].mean()), 2), round(shape.area, 1))
