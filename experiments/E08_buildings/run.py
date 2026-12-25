"""E8 and the photo part of E11: how well are buildings found, and what does the large model add?

    python experiments/E08_buildings/run.py data/external/nl

Compared with the official Dutch building register. Row houses share walls that no camera can see, so buildings that
touch are joined to blocks before comparing. Registered buildings lower than 1.5 m above ground (underground car parks,
buildings that are gone) cannot be seen from above and are left out.

The first square of each city was used to choose the settings; results are for the other 16.
"""
import argparse
import json
import pickle
import sys
import time
from pathlib import Path

import numpy as np
import rasterio
from rasterio import features
from shapely.geometry import Polygon, box, shape
from shapely.ops import unary_union

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from common import bootstrap, save  # noqa: E402

from ulpin3d.compute.models import PHOTO_MODELS  # noqa: E402
from ulpin3d.compute.modes import CHOICES, resolve  # noqa: E402
from ulpin3d.reconstruction.photo_buildings import building_probability  # noqa: E402
from ulpin3d.reconstruction.photogrammetry.geometry.building_extraction import _photo_on_grid, extract_buildings  # noqa: E402

MIN_AREA = 30.0


def joined_outline(buildings, disputed=False):
    return unary_union([Polygon(b["footprint_projected"], b["courtyards_projected"]).buffer(0) for b in buildings if b["disputed"] == disputed])


def parts(geometry):
    return [g for g in getattr(geometry, "geoms", [geometry]) if g.geom_type == "Polygon" and g.area >= MIN_AREA]


def reference(folder, ndsm, profile):
    d = json.loads((folder / "reference.geojson").read_text())
    x, y, size = d["square"]
    seen, hidden = [], 0
    for f in d["features"]:
        g = shape(f["geometry"]).buffer(0).intersection(box(x, y, x + size, y + size))
        if g.is_empty or g.area < 1:
            continue
        inside = features.geometry_mask([g], ndsm.shape, profile["transform"], invert=True)
        values = ndsm[inside]
        values = values[~np.isnan(values)]
        if len(values) and np.median(values) < 1.5:
            hidden += 1
        else:
            seen.append(g)
    joined = unary_union([g.buffer(0.15, join_style="mitre") for g in seen]).buffer(-0.15, join_style="mitre")
    return joined, hidden


def compare(found, truth, ndsm, profile):
    """Overlap in square metres, and blocks found (at least half of their joint area shared)."""
    grid = dict(out_shape=ndsm.shape, transform=profile["transform"])
    draw = lambda g: features.rasterize([(g, 1)], **grid) == 1 if not g.is_empty else np.zeros(ndsm.shape, bool)  # noqa: E731
    known = ~np.isnan(ndsm)
    a, b = draw(found) & known, draw(truth) & known
    x, y = parts(found), parts(truth)
    matched = sum(any(p.intersects(q) and p.intersection(q).area >= 0.5 * p.union(q).area for q in y) for p in x)
    hit = sum(any(p.intersects(q) and p.intersection(q).area >= 0.5 * p.union(q).area for p in x) for q in y)
    return [int((a & b).sum()), int((a & ~b).sum()), int((~a & b).sum()), matched, len(x), hit, len(y)]


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("data", type=Path)
    p.add_argument("--mode", choices=CHOICES, default="normal")
    p.add_argument("--models", nargs="*", default=[m for m in PHOTO_MODELS if PHOTO_MODELS[m].path.exists()])
    a = p.parse_args()
    choice, rows, seconds, hidden, disputed = resolve(a.mode), {}, {}, 0, {}
    squares = sorted(d for d in a.data.iterdir() if (d / "reference.geojson").exists() and not d.name.endswith("_1"))
    for folder in squares:
        with rasterio.open(folder / "dsm.tif") as s, rasterio.open(folder / "dtm.tif") as t:
            ndsm, profile = s.read(1) - t.read(1), s.profile
        truth, low = reference(folder, ndsm, profile)
        hidden += low
        start = time.perf_counter()
        results = {"heights only": extract_buildings(folder / "dsm.tif", folder / "dtm.tif", folder / "photo.tif")["buildings"]}
        seconds.setdefault("heights only", []).append(time.perf_counter() - start)
        outlines = {k: joined_outline(v) for k, v in results.items()}
        for name in a.models:
            cache = folder / f"{name}.pkl"
            if cache.exists():
                photo = pickle.loads(cache.read_bytes())
            else:
                photo = building_probability(folder / "photo.tif", choice, name)
                cache.write_bytes(pickle.dumps(photo))
            seconds.setdefault(name, []).append(photo.record["seconds"])
            mask = _photo_on_grid(photo, profile) >= 0.5
            outlines[f"{name}, photo only"] = unary_union([shape(g) for g, v in features.shapes(mask.astype("uint8"), mask=mask, transform=profile["transform"])])
            found = extract_buildings(folder / "dsm.tif", folder / "dtm.tif", folder / "photo.tif", photo=photo)["buildings"]
            outlines[f"{name} + heights"] = joined_outline(found)
            for d in parts(joined_outline(found, disputed=True)):
                disputed.setdefault(name, []).append(d.intersection(truth).area >= 0.5 * d.area)
        for name, found in outlines.items():
            rows.setdefault(name, []).append(compare(found, truth, ndsm, profile))
        print(folder.name, {k: f"{v[-1][0] / max(sum(v[-1][:3]), 1):.2f}" for k, v in rows.items()}, flush=True)
    cities, table = np.array([f.name.rsplit("_", 1)[0] for f in squares]), {}
    squares_id = np.arange(len(squares))
    for name, v in rows.items():
        v = np.array(v, float)
        iou = lambda i, v=v: float(v[i, 0].sum() / v[i, :3].sum())  # noqa: E731
        table[name] = {"iou": round(iou(squares_id), 4), "iou_ci95": [round(c, 4) for c in bootstrap(squares_id, iou)],
                       "precision": round(v[:, 0].sum() / v[:, :2].sum(), 4), "recall": round(v[:, 0].sum() / v[:, [0, 2]].sum(), 4),
                       "blocks_right": round(v[:, 3].sum() / v[:, 4].sum(), 4), "blocks_found": round(v[:, 5].sum() / v[:, 6].sum(), 4),
                       "blocks_proposed": int(v[:, 4].sum())}
        print(f"{name:26}", table[name])
    print("disputed:", {k: f"{np.mean(v):.0%} of {len(v)} are buildings" for k, v in disputed.items()})
    both = [n for n in rows if n.endswith("+ heights")]
    gain = {}
    if len(both) == 2:
        small, large = (np.array(rows[n], float) for n in sorted(both, key=lambda n: "large" in n))
        better = lambda i: float(large[i, 0].sum() / large[i, :3].sum() - small[i, 0].sum() / small[i, :3].sum())  # noqa: E731
        gain = {"iou": round(better(squares_id), 4), "ci95": [round(c, 4) for c in bootstrap(squares_id, better)]}
        print("large against small model, with heights:", gain)
    save("E08_buildings", {"question": "How well are buildings found, and what does the large photo model add?",
                           "data": "Netherlands: AHN heights and BAG outlines (CC0), aerial photos of Beeldmateriaal Nederland (CC BY 4.0)",
                           "squares": len(squares), "cities": len(set(cities)), "blocks": int(np.array(rows["heights only"])[:, 6].sum()),
                           "not_visible_from_above": hidden, "results": table, "large_minus_small": gain,
                           "disputed": {k: {"blocks": len(v), "really_buildings": round(float(np.mean(v)), 4)} for k, v in disputed.items()}, "device": choice.device,
                           "seconds_per_square": {k: round(float(np.median(v)), 1) for k, v in seconds.items()}}, None if choice.mode == "normal" else choice.mode)


if __name__ == "__main__":
    main()
