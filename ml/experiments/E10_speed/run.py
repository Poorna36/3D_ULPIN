"""E10: how fast is the registry, and do other programs accept our exports?

    python ml/experiments/E10_speed/run.py [--sizes 1000 10000 100000 1000000] [--folder DIR]

The registry is filled with simple flats written in large batches. What is timed is the normal way through the code. The outside
validators run in containers without network: cjval 0.8.2 and val3dity 2.7.0 of TU Delft (see val3dity.Dockerfile).
"""
import argparse
import json
import os
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path

import numpy as np
import trimesh

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from common import save  # noqa: E402

from ulpin3d.compute.modes import detect_hardware  # noqa: E402
from ulpin3d.evidence.ifc_reader import read_solids  # noqa: E402
from ulpin3d.identity.allocator import ULPIN3DAllocator  # noqa: E402
from ulpin3d.identity.checkpoint import make_checkpoint, new_key  # noqa: E402
from ulpin3d.identity.grammar import format_rid  # noqa: E402
from ulpin3d.identity.natural_key import compute_nk  # noqa: E402
from ulpin3d.identity.registry import RegistryStore  # noqa: E402
from ulpin3d.rights.export import ExportBuilding, to_cityjson, to_ifc  # noqa: E402
from ulpin3d.rights.rrr_model import RRRStore  # noqa: E402
from ulpin3d.simulation import building_gen as b  # noqa: E402
from ulpin3d.validation.service import ObjectChecker  # noqa: E402

LON, LAT = 72.80, 18.90
KINDS = ("IfcSite", "IfcBuilding", "IfcBuildingStorey", "IfcSpace", "IfcSpatialZone")


def flat(x=0.0, y=0.0, z=0.0):
    m = trimesh.creation.box(extents=(9.8, 7.8, 2.8))
    m.apply_translation([x + 4.9, y + 3.9, z + 1.4])
    return m


def fill(store, start, stop):
    """Flats in towers of 20 storeys with 4 flats each, 40 m apart."""
    base = flat()
    faces, vertices = base.faces.tolist(), base.vertices
    for first in range(start, stop, 5000):
        with store.transaction():
            for i in range(first, min(first + 5000, stop)):
                tower, unit = divmod(i, 80)
                place = [LON + 0.0004 * (tower % 400), LAT + 0.0004 * (tower // 400), 0.0]
                v = vertices + [10.0 * (unit % 4), 0.0, 3.0 * (unit // 4)]
                ulpin = f"MH{tower:012d}"
                rid = format_rid(ulpin, "B0001", "U", f"{unit + 1:05d}")
                store.insert_object(rid, "U", ulpin, "B0001", f"{unit + 1:05d}", "MH", "SYNTHETIC")
                store.append_binding_version(rid, f"FILLER{i}", "M3D0", [], json.dumps({
                    "vertices": v.round(3).tolist(), "faces": faces, "origin": place, "height_reference": "MSL", "crs": "EPSG:32643"}), "V1", "NONE")


def timed(action, repeats):
    times = []
    for k in range(repeats):
        start = time.perf_counter()
        action(k)
        times.append(1000 * (time.perf_counter() - start))
    return {"median_ms": round(float(np.median(times)), 2), "p99_ms": round(float(np.percentile(times, 99)), 2), "repeats": repeats}


def speed(sizes, folder):
    path, rows, done = Path(folder) / "speed.db", {}, 0
    store, rights = RegistryStore(str(path)), RRRStore(str(Path(folder) / "rights.db"))
    allocator, rng = ULPIN3DAllocator(store), np.random.default_rng(0)
    for size in sizes:
        start = time.perf_counter()
        fill(store, done, size)
        done, filled = size, time.perf_counter() - start
        towers = max(size // 80, 1)

        def rid(k):
            i = int(rng.integers(size))
            return format_rid(f"MH{i // 80:012d}", "B0001", "U", f"{i % 80 + 1:05d}")

        def area(k):
            t = int(rng.integers(towers))
            x, y = LON + 0.0004 * (t % 400), LAT + 0.0004 * (t // 400)
            return store.search_cover(x, y, 0.0, x + 0.001, y + 0.001, 100.0)

        def register(k):
            place = (LON - 0.05 - 0.0005 * k, LAT - 0.0005 * (size % 997), 0.0)
            allocator.allocate("KA0000000000AA", "U", flat(), geo_anchor=place)
        rows[str(size)] = {"resolve": timed(lambda k: store.resolve_rid(rid(k)), 2000), "map_search_100_m": timed(area, 500),
                           "register": timed(register, 200),
                           "validate": timed(lambda k: ObjectChecker(store, rights, rid(k)).run(), 50),
                           "database_mb": round(path.stat().st_size / 1e6, 1), "filled_in_s": round(filled, 1)}
        print(size, rows[str(size)], flush=True)
    for i in range(10_000):
        store.append_audit_log("X", "TEST", "speed", {"n": i})
    entries = store.audit_hashes()
    log = {"entries": len(entries), "verify_chain_ms": timed(lambda k: store.verify_audit_chain(), 5)["median_ms"],
           "make_checkpoint_ms": timed(lambda k: make_checkpoint(entries, KEY), 5)["median_ms"]}
    print("log", log)
    return rows, log


KEY = new_key()


def container(image, folder, *command):
    return subprocess.run(["docker", "run", "--rm", "--network", "none", "-v", f"{folder}:/data", image, *command], capture_output=True, text=True)


def exports(folder):
    folder = Path(folder)
    os.chmod(folder, 0o777)
    have = shutil.which("docker") and all(subprocess.run(["docker", "image", "inspect", i], capture_output=True).returncode == 0
                                          for i in ("val3dity:2.7.0", "tudelft3d/cjval:0.8.2"))
    rows = {}
    for make in (b.generate_mz1_hero_tower, b.generate_bz1_hero_tower, b.generate_podium_tower, b.generate_stepped_tower, b.generate_commercial_campus):
        building = ExportBuilding.from_structure(make())
        name, shapes = building.name, {o.rid: o for o in building.objects}
        file = folder / f"{name}.city.json"
        file.write_text(json.dumps(to_cityjson(building)))
        ifc = folder / f"{name}.ifc"
        to_ifc(building).write(str(ifc))
        same_key = same_volume = 0
        for s in read_solids(str(ifc), KINDS):
            if s.name in shapes:
                o = shapes[s.name]
                key = compute_nk(o.mesh, o.cls)
                same_key += compute_nk(s.mesh, o.cls, stored=key.parameters()).digest == key.digest
                same_volume += abs(abs(s.mesh.volume) - abs(o.mesh.volume)) < 1e-6 * abs(o.mesh.volume)
        rows[name] = {"objects": len(shapes), "ifc_same_volume": same_volume, "ifc_same_key": same_key}
        if have:
            rows[name]["cjval"] = "valid" if "valid" in container("tudelft3d/cjval:0.8.2", folder, "cjval", f"/data/{file.name}").stdout \
                and "invalid" not in container("tudelft3d/cjval:0.8.2", folder, "cjval", f"/data/{file.name}").stdout.lower() else "invalid"
            container("val3dity:2.7.0", folder, f"/data/{file.name}", "--report", f"/data/{name}.report.json")
            r = json.loads((folder / f"{name}.report.json").read_text())
            solids = r["primitives_overview"][0]
            rows[name] |= {"val3dity_solids": solids["total"], "val3dity_valid": solids["valid"], "val3dity_errors": r["all_errors"], "val3dity_accepts": r["validity"]}
        print(name, rows[name], flush=True)
    return rows, bool(have)


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--sizes", type=int, nargs="+", default=[1000, 10_000, 100_000, 1_000_000])
    p.add_argument("--folder", help="where to put the test database (about 1.5 GB for a million objects)")
    a = p.parse_args()
    with tempfile.TemporaryDirectory(dir=a.folder) as folder:
        files, outside = exports(folder)
        rows, log = speed(a.sizes, folder)
    h = detect_hardware()
    save("E10_speed", {"question": "How fast is the registry, and do other programs accept our exports?", "data": "synthetic flats and buildings",
                       "machine": {"cpu_cores": h.cpu_cores, "memory_gb": h.memory_gb}, "speed": rows, "log": log, "exports": files,
                       "exports_total": {k: sum(f[k] for f in files.values()) for k in ("objects", "ifc_same_volume", "ifc_same_key", "val3dity_solids", "val3dity_valid")
                                         if all(k in f for f in files.values())},
                       "outside_validators": ["cjval 0.8.2", "val3dity 2.7.0"] if outside else "not run: containers missing"})


if __name__ == "__main__":
    main()
