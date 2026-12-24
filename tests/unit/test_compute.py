"""GPU modes: the right mode for the hardware, no silent fallback, and the same verdicts in every mode."""
import ast
import pathlib

import numpy as np
import pytest

from ulpin3d.compute import models, modes
from ulpin3d.compute.modes import CHOICES, MIN_GPU_GB, MODES, Gpu, Hardware, resolve

ROOT = pathlib.Path(__file__).parents[2] / "src" / "ulpin3d"
RTX = Gpu("GeForce RTX 4070", "NVIDIA", 12.0)
MACHINES = {
    "no card": Hardware("Linux", 4, 8.0, (), ("cpu",)),
    "Intel laptop": Hardware("Linux", 8, 16.0, (Gpu("Arc Graphics 140V", "Intel"),), ("cpu",)),
    "Intel with OpenVINO": Hardware("Linux", 8, 16.0, (Gpu("Arc Graphics 140V", "Intel"),), ("openvino", "cpu")),
    "Intel with driver": Hardware("Linux", 8, 16.0, (Gpu("Arc Graphics 140V", "Intel"),), ("intel-gpu", "openvino", "cpu")),
    "AMD desktop": Hardware("Windows", 16, 32.0, (Gpu("Radeon RX 7900", "AMD"),), ("cpu",)),
    "small NVIDIA": Hardware("Linux", 8, 16.0, (Gpu("GTX 1650", "NVIDIA", 4.0),), ("cuda", "cpu")),
    "NVIDIA without runtime": Hardware("Linux", 8, 16.0, (RTX,), ("cpu",)),
    "large NVIDIA": Hardware("Linux", 16, 64.0, (Gpu("Arc", "Intel"), RTX), ("cuda", "cpu")),
}


@pytest.fixture(autouse=True)
def no_settings(monkeypatch):
    monkeypatch.delenv("ULPIN_COMPUTE", raising=False)


@pytest.mark.parametrize("machine", MACHINES)
@pytest.mark.parametrize("wish", CHOICES)
def test_every_machine_gets_a_mode_it_can_run(machine, wish):
    c = resolve(wish, MACHINES[machine])
    able = machine == "large NVIDIA"
    assert c.mode == ("high" if able and wish != "normal" else "normal")
    assert c.device == ("cuda" if c.mode == "high" else {"Intel with OpenVINO": "openvino", "Intel with driver": "intel-gpu"}.get(machine, "cpu"))
    assert (c.warning == "High-end GPU not found, running Normal.") == (wish == "high" and not able)     # never silent
    assert c.reason


def test_reasons_name_the_obstacle():
    assert "4 GB of memory, 8 GB are needed" in resolve("high", MACHINES["small NVIDIA"]).reason
    assert "ONNX Runtime cannot use it" in resolve("high", MACHINES["NVIDIA without runtime"]).reason
    assert MIN_GPU_GB == 8


def test_the_job_wins_over_the_environment(monkeypatch):
    monkeypatch.setenv("ULPIN_COMPUTE", "normal")
    assert resolve("high", MACHINES["large NVIDIA"]).mode == "high"
    c = resolve("auto", MACHINES["large NVIDIA"])
    assert (c.mode, c.source) == ("normal", "environment")
    monkeypatch.setenv("ULPIN_COMPUTE", "turbo")
    with pytest.raises(ValueError, match="turbo"):
        resolve(None, MACHINES["no card"])


def test_rules_never_look_at_the_mode():
    """Identity, checks and rights must give the same answer everywhere, so they may not even import the modes."""
    for folder in ("identity", "validation", "rights", "delineation"):
        for path in (ROOT / folder).glob("*.py"):
            for node in ast.walk(ast.parse(path.read_text(encoding="utf-8"))):
                names = [a.name for a in node.names] if isinstance(node, ast.Import) else [node.module or ""] if isinstance(node, ast.ImportFrom) else []
                assert not any(n.startswith("ulpin3d.compute.modes") for n in names), path


def test_no_provider_leaves_the_machine():
    assert {name for name, _ in models.LOCAL_PROVIDERS.values()} == {"CUDAExecutionProvider", "OpenVINOExecutionProvider", "CPUExecutionProvider"}
    assert models.providers("cpu") == [("CPUExecutionProvider", {})]


def test_a_device_counts_only_when_it_really_runs(monkeypatch):
    """ONNX Runtime falls back to the processor with nothing but a warning. That must not be recorded as the wanted device."""
    import onnxruntime

    class Session:
        def __init__(self, *args, **kwargs): pass
        def get_providers(self): return ["CPUExecutionProvider"]
    monkeypatch.setattr(onnxruntime, "get_available_providers", lambda: ["CUDAExecutionProvider", "CPUExecutionProvider"])
    monkeypatch.setattr(onnxruntime, "InferenceSession", Session)
    models._session.cache_clear(), models.works.cache_clear()
    try:
        assert modes._runtimes() == ("cpu",)
        with pytest.raises(RuntimeError, match="does not start"):
            models.run(models.MODELS / "units" / "network.onnx", {}, device="cuda")
    finally:
        models._session.cache_clear(), models.works.cache_clear()


def test_models_are_pinned_to_a_revision_and_a_hash():
    assert {m.photo_model for m in MODES.values()} == set(models.PHOTO_MODELS)
    for m in models.PHOTO_MODELS.values():
        assert len(m.sha256) == 64 and len(m.revision) == 40 and m.revision in m.url


def test_a_damaged_download_is_refused(tmp_path):
    from ulpin3d.compute.fetch import download
    source = tmp_path / "file"
    source.write_bytes(b"something else")
    with pytest.raises(RuntimeError, match="expected content"):
        download(source.as_uri(), tmp_path / "model", "0" * 64)
    assert list(tmp_path.iterdir()) == [source]


@pytest.fixture
def client(monkeypatch):
    from fastapi.testclient import TestClient

    import ulpin3d.api.main as api
    monkeypatch.setattr(modes, "detect_hardware", lambda: MACHINES["Intel laptop"])
    monkeypatch.setattr(api, "detect_hardware", lambda: MACHINES["Intel laptop"])
    return TestClient(api.app)


def test_the_api_reports_what_would_run(client):
    d = client.get("/api/compute", params={"requested": "high"}).json()
    assert d["choice"]["mode"] == "normal" and "not found" in d["choice"]["warning"] and not d["can_run_high"]
    assert [m["id"] for m in d["modes"]] == ["normal", "high"]
    assert client.get("/api/compute", params={"requested": "turbo"}).status_code == 422


def test_photo_tiles_are_joined_without_seams(tmp_path, monkeypatch):
    """The network is replaced by "brightness", so the joined result must equal the brightness of the photo."""
    rasterio = pytest.importorskip("rasterio")
    from ulpin3d.reconstruction import photo_buildings
    rng = np.random.default_rng(0)
    rgb = np.repeat(np.repeat(rng.integers(1, 255, (3, 30, 45), dtype=np.uint8), 30, axis=1), 30, axis=2)
    path = tmp_path / "photo.tif"
    with rasterio.open(path, "w", driver="GTiff", height=900, width=1350, count=3, dtype="uint8", crs="EPSG:32643",
                       transform=rasterio.transform.from_origin(2.7e5, 2.1e6, 0.2, 0.2)) as f:
        f.write(rgb)
    monkeypatch.setattr(photo_buildings, "run", lambda path, inputs, device: (inputs["rgb"].mean(axis=1) / 255,))
    r = photo_buildings.building_probability(path, resolve("normal", MACHINES["no card"]))
    assert r.probability.shape == (900, 1350) and np.allclose(r.probability, rgb.mean(axis=0) / 255, atol=1e-5)
    assert r.record["model"] == "flair-tiny" and r.record["device"] == "cpu"
