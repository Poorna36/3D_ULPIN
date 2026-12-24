"""Neural networks and tree models as ONNX files, run by ONNX Runtime."""
from __future__ import annotations

import os
from functools import lru_cache
from pathlib import Path
from typing import Dict, List, Sequence, Tuple

import numpy as np

from ulpin3d.paths import ROOT

MODELS = ROOT / "models"
# Only providers that compute on this machine. Some builds also offer a cloud provider, which must never be used.
LOCAL_PROVIDERS = {"cuda": "CUDAExecutionProvider", "openvino": "OpenVINOExecutionProvider", "cpu": "CPUExecutionProvider"}


def providers(device: str) -> List[str]:
    """Provider for a device, with the CPU behind it for operations the device does not know."""
    import onnxruntime
    wanted = LOCAL_PROVIDERS[device]
    if wanted not in onnxruntime.get_available_providers():
        raise RuntimeError(f"this installation of ONNX Runtime cannot use {device}")
    return list(dict.fromkeys([wanted, LOCAL_PROVIDERS["cpu"]]))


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
