"""Neural networks and tree models as ONNX files, run by ONNX Runtime."""
from __future__ import annotations

import os
from dataclasses import dataclass
from functools import lru_cache
from pathlib import Path
from typing import Any, Dict, List, Sequence, Tuple

import numpy as np

from ulpin3d.paths import ROOT

MODELS = ROOT / "models"
# Only providers that compute on this machine. Some builds also offer a cloud provider, which must never be used.
LOCAL_PROVIDERS = {"cuda": "CUDAExecutionProvider", "openvino": "OpenVINOExecutionProvider", "cpu": "CPUExecutionProvider"}

IGN = "https://huggingface.co/IGNF/{0}/resolve/{1}/{0}.safetensors"


@dataclass(frozen=True)
class PhotoModel:
    """A network that finds buildings in aerial photos, trained by IGN on the FLAIR-HUB data (licence Etalab 2.0)."""
    name: str
    repository: str
    revision: str
    sha256: str
    encoder: str
    megabytes: int
    published_iou: float         # building overlap on IGN's own French test images, in percent
    summary: str
    pixel_m: float = 0.20        # ground size of a pixel in the training images
    tile: int = 512

    @property
    def url(self) -> str:
        return IGN.format(self.repository, self.revision)

    @property
    def path(self) -> Path:
        return MODELS / "photo" / f"{self.name}.onnx"


PHOTO_MODELS: Dict[str, PhotoModel] = {m.name: m for m in (
    PhotoModel("flair-tiny", "FLAIR-HUB_LC-A_RGB_swintiny-upernet", "ac1210931c2824b3f22725647ce68353feadf07f",
               "4abb83ca849f5e2e7c642987b19117afb40ac5957c84bc929b3a2449b088590b", "swin_tiny_patch4_window7_224", 121, 82.4,
               "Swin-Tiny, for Normal mode"),
    PhotoModel("flair-large", "FLAIR-HUB_LC-A_RGB_swinlarge-upernet", "0d512dbfcacc3c00d60406ee0879e56888cd0a8d",
               "c8fee99cc59fd55c49fa0b1f62454b2210683e233dc78a6047df7bf531dcad78", "swin_large_patch4_window12_384", 810, 84.0,
               "Swin-Large, for High-end mode"),
)}


def providers(device: str) -> List[Any]:
    """Provider for a device, with the CPU behind it for operations the device does not know."""
    import onnxruntime
    wanted = LOCAL_PROVIDERS[device]
    if wanted not in onnxruntime.get_available_providers():
        raise RuntimeError(f"this installation of ONNX Runtime cannot use {device}")
    if device == "cpu":
        return [wanted]
    # On Intel, OpenVINO takes the graphics card when its driver is installed, otherwise the processor.
    return [(wanted, {"device_type": "AUTO:GPU,CPU"}) if device == "openvino" else wanted, LOCAL_PROVIDERS["cpu"]]


@lru_cache(maxsize=16)
def _session(path: str, device: str):
    import onnxruntime
    options = onnxruntime.SessionOptions()
    options.log_severity_level = 3
    options.intra_op_num_threads = int(os.environ.get("ULPIN_THREADS", 0))      # 0: all cores
    return onnxruntime.InferenceSession(path, options, providers=providers(device))


def run(path: Path, inputs: Dict[str, np.ndarray], outputs: Sequence[str] = (), device: str = "cpu") -> Tuple[np.ndarray, ...]:
    if not Path(path).exists():
        raise FileNotFoundError(f"model {Path(path).name} is missing; see models/README.md")
    return tuple(_session(str(path), device).run(list(outputs) or None, inputs))
