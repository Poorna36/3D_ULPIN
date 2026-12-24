"""E11: speed and memory of both modes. The accuracy side is experiment E8.

    python experiments/E11_modes/run.py                  the mode this machine gets
    python experiments/E11_modes/run.py --mode high      fails when there is no suitable NVIDIA card
"""
import argparse
import sys
import time
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from common import save  # noqa: E402

from ulpin3d.compute.models import PHOTO_MODELS, run  # noqa: E402
from ulpin3d.compute.modes import CHOICES, detect_hardware, resolve  # noqa: E402
from ulpin3d.delineation.rooms import USES, build_graph  # noqa: E402
from ulpin3d.delineation.scores import network_scores  # noqa: E402


def gpu_memory_gb():
    import subprocess
    try:
        out = subprocess.run(["nvidia-smi", "--query-gpu=memory.used", "--format=csv,noheader,nounits"], capture_output=True, text=True, check=True)
        return max(int(v) for v in out.stdout.split()) / 1024
    except (OSError, subprocess.SubprocessError, ValueError):
        return None


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--mode", choices=CHOICES, default="auto")
    p.add_argument("--repeats", type=int, default=8)
    a = p.parse_args()
    choice = resolve(a.mode)
    if choice.warning:
        raise SystemExit(f"{choice.warning} {choice.reason}")
    rng, rows = np.random.default_rng(0), {}
    for name, m in PHOTO_MODELS.items():
        if not m.path.exists():
            continue
        batch = choice.settings.photo_batch
        tiles = rng.uniform(0, 255, (batch, 3, m.tile, m.tile)).astype(np.float32)
        run(m.path, {"rgb": tiles}, device=choice.device)             # loading and first run do not count
        times = []
        for _ in range(a.repeats):
            start = time.perf_counter()
            run(m.path, {"rgb": tiles}, device=choice.device)
            times.append((time.perf_counter() - start) / batch)
        tile_ha = (m.tile * m.pixel_m) ** 2 / 10_000
        rows[name] = {"seconds_per_tile": round(float(np.median(times)), 3), "hectares_per_minute": round(60 * tile_ha / float(np.median(times)), 1),
                      "tiles_per_step": batch, "gpu_memory_gb": gpu_memory_gb()}
        print(name, rows[name])
    from shapely.geometry import box
    rooms = [box(4 * (i % 8), 4 * (i // 8), 4 * (i % 8) + 3.85, 4 * (i // 8) + 3.85) for i in range(64)]
    graph = build_graph(rooms, [USES[1 + i % 5] for i in range(64)], [])
    network_scores(graph)
    start = time.perf_counter()
    for _ in range(50):
        network_scores(graph)
    rows["rooms to flats, 64 rooms"] = {"milliseconds": round((time.perf_counter() - start) * 20, 1), "device": "cpu in both modes"}
    print(rows["rooms to flats, 64 rooms"])
    hardware = detect_hardware()
    save("E11_modes", {"question": "How fast is each model on this machine?", "mode": choice.mode, "device": choice.device,
                       "hardware": {"cpu_cores": hardware.cpu_cores, "memory_gb": hardware.memory_gb, "gpus": [g.name for g in hardware.gpus]},
                       "results": rows}, choice.mode)


if __name__ == "__main__":
    main()
