"""Spatial address: the grid cells an object touches, at several cell sizes."""
from __future__ import annotations

import math
from functools import lru_cache
from typing import Any, Dict, List, Sequence, Tuple

import trimesh

from ulpin3d.identity.placement import Frame

LEVELS_M = (100.0, 10.0, 1.0)
MAX_CELLS_PER_LEVEL = 4096
BITS = 26                                   # per axis: enough for map coordinates of 10,000 km in 1 m cells
OFFSET_CELLS = 2 ** (BITS - 1)              # lets coordinates be negative


@lru_cache(maxsize=65_536)
def _spread(n: int) -> int:
    """Put two empty bits between the bits of a cell number."""
    if not 0 <= n < 2 ** BITS:
        raise ValueError(f"cell number {n} lies outside the {BITS}-bit grid")
    out = 0
    for i in range(BITS):
        out |= ((n >> i) & 1) << (3 * i)
    return out


def _gather(n: int) -> int:
    out = 0
    for i in range(BITS):
        out |= ((n >> (3 * i)) & 1) << i
    return out


def interleave(ix: int, iy: int, iz: int) -> int:
    """Morton code of three cell numbers. Numbers outside the grid are an error, never clipped."""
    return (_spread(iz) << 2) | (_spread(iy) << 1) | _spread(ix)


def morton_encode_3d(x: float, y: float, z: float, origin: Tuple[float, float, float] = (0.0, 0.0, 0.0),
                     cell_size_m: float = 1.0) -> int:
    """Morton code of the cell that holds a point."""
    return interleave(*(math.floor((v - o) / cell_size_m) for v, o in zip((x, y, z), origin)))


def morton_decode_3d(morton: int, origin: Tuple[float, float, float] = (0.0, 0.0, 0.0),
                     cell_size_m: float = 1.0) -> Tuple[float, float, float]:
    """Lower corner of the cell of a Morton code."""
    return tuple(round(o + _gather(morton >> k) * cell_size_m, 3) for k, o in enumerate(origin))


class SpatialCover(List[str]):
    """Cell codes. Every level in `levels` is covered completely; `skipped` lists levels that needed too many cells."""

    def __init__(self, codes: Sequence[str], levels: Sequence[float], skipped: Sequence[float]):
        super().__init__(codes)
        self.levels, self.skipped = tuple(levels), tuple(skipped)

    @property
    def complete(self) -> bool:
        return not self.skipped


def compute_sa_cover(mesh: trimesh.Trimesh, levels: Sequence[float] = LEVELS_M, frame: Frame = Frame("LOCAL:"),
                     max_cells: int = MAX_CELLS_PER_LEVEL) -> SpatialCover:
    """All cells that the object's bounding box touches, for each cell size.

    Codes on the map name their map zone, because the same cell numbers exist in every zone. A cell size that would
    need more than `max_cells` cells is left out and reported, never cut short.
    """
    low, high = mesh.bounds + [frame.origin, frame.origin]
    zone = f"{frame.name[5:]}-" if frame.on_map else ""
    codes, used, skipped = [], [], []
    for size in levels:
        # A face exactly on a grid line belongs to the cell below it, not to the next one.
        first = [math.floor(v / size + 1e-9) for v in low]
        last = [max(a, math.ceil(v / size - 1e-9) - 1) for a, v in zip(first, high)]
        if math.prod(b - a + 1 for a, b in zip(first, last)) > max_cells:
            skipped.append(size)
            continue
        used.append(size)
        codes += [f"SA-{zone}{size:g}M-{interleave(*(i + OFFSET_CELLS for i in (x, y, z))):020X}"
                  for x in range(first[0], last[0] + 1) for y in range(first[1], last[1] + 1)
                  for z in range(first[2], last[2] + 1)]
    return SpatialCover(sorted(codes), used, skipped)


@lru_cache(maxsize=4096)
def sa_lookup(cell_code: str) -> Dict[str, Any]:
    """Bounds of a cell, from its code: `SA-[map zone-]<size>M-<number>`."""
    kind, *zone, size_text, number = cell_code.split("-") if cell_code.count("-") in (2, 3) else [""] * 3
    if kind != "SA" or not size_text.endswith("M"):
        raise ValueError(f"invalid cell code {cell_code!r}")
    size, code = float(size_text[:-1]), int(number, 16)
    low = tuple(round((_gather(code >> k) - OFFSET_CELLS) * size, 3) for k in range(3))
    high = tuple(round(v + size, 3) for v in low)
    return {"cell_code": cell_code, "crs": f"EPSG:{zone[0]}" if zone else "LOCAL", "cell_size_m": size, "bounds": [*low, *high], "min_corner": low, "max_corner": high}


class SpatialAddressIndex:
    """Which objects touch which cell."""

    def __init__(self) -> None:
        self._cells: Dict[str, List[str]] = {}

    def insert(self, codes: Sequence[str], rid: str) -> None:
        for code in codes:
            rids = self._cells.setdefault(code, [])
            if rid not in rids:
                rids.append(rid)

    def lookup(self, cell_code: str) -> List[str]:
        return self._cells.get(cell_code, [])
