"""Where this branch and the code are. The code is a copy of the main branch in the folder code/, which git ignores here:

    git worktree add code pro1

`ULPIN_CODE` names another place.
"""
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CODE = Path(os.environ.get("ULPIN_CODE") or ROOT / "code").resolve()
RESULTS = CODE / "ml" / "results"
if not RESULTS.is_dir():
    sys.exit(f"No result files in {RESULTS}. Get the code first: git worktree add code pro1")
sys.path[:0] = [str(CODE / folder) for folder in ("ml", "backend", ".github/scripts")]
