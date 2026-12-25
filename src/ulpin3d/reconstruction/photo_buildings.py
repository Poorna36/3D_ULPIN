"""H1: where does an aerial photo show buildings?

A network trained on French aerial photos gives the probability of "building" for every 20 cm pixel. It sees colour and
shape but no heights, so it is only used together with the measured surface (see `building_extraction.py`).
"""
from __future__ import annotations

import time
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Dict, Optional

import numpy as np

from ulpin3d.compute.models import PHOTO_MODELS, run
from ulpin3d.compute.modes import Choice, resolve

OVERLAP = 128        # pixels shared by neighbouring tiles; the middle of a tile counts most


@dataclass
class PhotoResult:
    probability: np.ndarray         # one value per 20 cm pixel, NaN where the photo is empty
    transform: Any
    crs: Any
    record: Dict[str, Any]          # model, mode, device and time: goes with every result


def _window(size: int) -> np.ndarray:
    ramp = np.minimum(np.arange(size) + 1, size - np.arange(size)) / OVERLAP
    edge = np.clip(ramp, 0.05, 1.0)
    return np.outer(edge, edge).astype(np.float32)


def read_photo(path: str | Path, pixel_m: float):
    """RGB photo on a grid of `pixel_m`, with the mask of empty pixels."""
    import rasterio
    from rasterio.enums import Resampling
    from rasterio.vrt import WarpedVRT
    with rasterio.open(path) as src:
        if src.crs is None or not src.crs.is_projected:
            raise ValueError("the photo needs a projected coordinate system")
        left, bottom, right, top = src.bounds
        width, height = max(1, round((right - left) / pixel_m)), max(1, round((top - bottom) / pixel_m))
        transform = rasterio.transform.from_origin(left, top, pixel_m, pixel_m)
        with WarpedVRT(src, crs=src.crs, transform=transform, width=width, height=height, resampling=Resampling.average) as view:
            rgb = view.read([1, 2, 3]).astype(np.float32)
            empty = view.dataset_mask() == 0
        if src.dtypes[0] == "uint16":
            rgb = rgb / 257.0
        return rgb, empty, transform, src.crs


def building_probability(photo: str | Path, choice: Optional[Choice] = None, model: Optional[str] = None) -> PhotoResult:
    """Probability of "building" for a photo, with the model of the compute mode (or a named one, for experiments)."""
    choice = choice or resolve()
    m = PHOTO_MODELS[model or choice.settings.photo_model]
    start = time.perf_counter()
    rgb, empty, transform, crs = read_photo(photo, m.pixel_m)
    _, h, w = rgb.shape
    t, step = m.tile, m.tile - OVERLAP
    rows = sorted({*range(0, max(h - t, 0) + 1, step), max(h - t, 0)})
    columns = sorted({*range(0, max(w - t, 0) + 1, step), max(w - t, 0)})
    places = [(r, c) for r in rows for c in columns if not empty[r:r + t, c:c + t].all()]
    total, weight, window = np.zeros((h, w), np.float32), np.zeros((h, w), np.float32), _window(t)
    batch = choice.settings.photo_batch
    for k in range(0, len(places), batch):
        tiles = np.zeros((len(places[k:k + batch]), 3, t, t), np.float32)
        for n, (r, c) in enumerate(places[k:k + batch]):
            part = rgb[:, r:r + t, c:c + t]
            tiles[n, :, :part.shape[1], :part.shape[2]] = part
        for (r, c), p in zip(places[k:k + batch], run(m.path, {"rgb": tiles}, device=choice.device)[0]):
            hh, ww = min(t, h - r), min(t, w - c)
            total[r:r + hh, c:c + ww] += p[:hh, :ww] * window[:hh, :ww]
            weight[r:r + hh, c:c + ww] += window[:hh, :ww]
    probability = np.where(empty | (weight == 0), np.nan, total / np.maximum(weight, 1e-6))
    return PhotoResult(probability, transform, crs, {
        "model": m.name, "revision": m.revision, "mode": choice.mode, "device": choice.device, "tiles": len(places), "pixel_m": m.pixel_m,
        "seconds": round(time.perf_counter() - start, 2)})
