"""Load project modules from the old layout (backend/, ml/) or the new one (src/ulpin3d/).

Databases stay in memory, so running the audit never touches a registry file.
"""
import importlib
import os
import pathlib
import sqlite3
import sys

NEW_TO_OLD = {
    "identity.grammar": "backend.core.grammar", "identity.natural_key": "backend.core.grammar",
    "identity.spatial_address": "backend.core.grammar", "rights.statutes": "backend.core.grammar",
    "identity.registry": "backend.core.registry", "identity.ict": "backend.core.ict",
    "identity.allocator": "backend.identity.allocator",
    "validation.t3_reconciliation": "backend.validation.t3_reconciliation",
    "validation.t4_admin": "backend.expected_model.rera_validator",
    "simulation.building_gen": "backend.simulation.building_gen",
    "simulation.defect_injector": "backend.simulation.defect_injector",
    "rights.export": "backend.rights.export", "evidence.plan_parser": "backend.ingestion.plan_parser",
    "evidence.ifc_reader": "backend.ingestion.ifc_reader", "evidence.lidar_reader": "backend.ingestion.lidar_reader",
    "evidence.plan_to_levels": "backend.expected_model.plan_to_levels",
    "evidence.datum_transform": "backend.georegistration.datum_transform",
    "reconstruction.level_inferencer": "ml.h2_level_inferencer",
    "delineation.units": "ml.h3_delineation", "validation.triage": "ml.h4_topology_validator",
    "api.main": "backend.api.main", "api.demo.store": "services.api.store",
}
ROOT = pathlib.Path(__file__).resolve().parents[2]
_anchors: dict = {}
_connect = sqlite3.connect


def _memory(path, *args, **kwargs):
    """sqlite3.connect replacement: one shared in-memory database per path."""
    name = "audit_" + "".join(c for c in str(path) if c.isalnum())
    uri = f"file:{name}?mode=memory&cache=shared"
    kwargs.update(uri=True, check_same_thread=False)
    _anchors.setdefault(name, _connect(uri, uri=True, check_same_thread=False))
    return _connect(uri, *args, **kwargs)


def setup(root=None) -> None:
    global ROOT
    ROOT = pathlib.Path(root or ROOT).resolve()
    sqlite3.connect = _memory
    os.environ.update(REGISTRY_DB_PATH="audit_registry", RRR_DB_PATH="audit_rights")
    os.chdir(ROOT)
    sys.path[:0] = [str(ROOT / "src"), str(ROOT)]


def load(name: str):
    """A module of the audited checkout. An installed copy of the project must not answer in its place."""
    module = importlib.import_module(f"ulpin3d.{name}" if new_layout() else NEW_TO_OLD[name])
    if ROOT not in pathlib.Path(module.__file__).resolve().parents:
        raise RuntimeError(f"{module.__name__} comes from {module.__file__}, not from {ROOT}")
    return module


def new_layout() -> bool:
    return (ROOT / "src" / "ulpin3d").exists()


def files(*patterns: str) -> dict:
    """Name and text of all files that match, for checks that read documents or the site's code."""
    return {str(p.relative_to(ROOT)): p.read_text(encoding="utf-8", errors="replace") for g in patterns for p in sorted(ROOT.glob(g)) if p.is_file()}


def connection(path):
    return _memory(path)


def text(*candidates: str) -> str:
    """Contents of the first file that exists, for checks that read documents or data."""
    for c in candidates:
        if (ROOT / c).exists():
            return (ROOT / c).read_text(encoding="utf-8")
    raise FileNotFoundError(candidates)
