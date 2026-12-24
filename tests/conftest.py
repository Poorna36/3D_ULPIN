"""Every test run gets its own empty registry, filled with the two synthetic towers.

Without this the suite only passed on machines that already had a seeded registry.db.
"""
import contextlib
import io
import os
import shutil
import tempfile

import pytest

_DIR = tempfile.mkdtemp(prefix="ulpin-tests-")
# Set before any test imports the API, which opens its databases on first use.
os.environ["REGISTRY_DB_PATH"] = os.path.join(_DIR, "registry.db")
os.environ["RRR_DB_PATH"] = os.path.join(_DIR, "rrr.db")
# Results must not depend on whether the large photo model happens to be installed.
os.environ["ULPIN_PHOTO_MODEL"] = "off"


@pytest.fixture(scope="session", autouse=True)
def seeded_registry():
    from scripts.seed_hero_towers import seed_hero_towers
    with contextlib.redirect_stdout(io.StringIO()):
        seed_hero_towers()
    yield
    shutil.rmtree(_DIR, ignore_errors=True)


@pytest.fixture(autouse=True)
def demo_records_are_restored():
    """Some tests publish drone buildings into the shared demo list; undo that after each test."""
    from ulpin3d.api.demo.store import BUILDINGS_DB
    before = {city: list(records) for city, records in BUILDINGS_DB.items()}
    yield
    for city, records in before.items():
        BUILDINGS_DB[city][:] = records
