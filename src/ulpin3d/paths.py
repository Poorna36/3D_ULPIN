"""Where the repository keeps its files. `ULPIN_ROOT` overrides the location."""
import os
from pathlib import Path

ROOT = Path(os.environ.get("ULPIN_ROOT") or Path(__file__).resolve().parents[2])
DATA = ROOT / "data"
REFERENCE = DATA / "reference"   # real data with a recorded source and licence
PROXY = DATA / "proxy"           # stand-ins: hand-drawn or unverified
SYNTHETIC = DATA / "synthetic"   # generated
EXTERNAL = DATA / "external"     # downloaded by script, never committed
