"""Normal and High-end mode: which models and settings a calculation uses.

The mode changes speed and the quality of proposals. It never changes a rule: identity, checks and rights run the same
code in both modes, and tests/unit/test_compute.py keeps it that way.

Choice, first match wins: the job itself, the environment variable ULPIN_COMPUTE, then automatic. Asking for High-end on
a machine that cannot do it runs Normal and says so.
"""
from __future__ import annotations

import os
import platform
import re
import shutil
import subprocess
from dataclasses import asdict, dataclass, field
from functools import lru_cache
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

CHOICES = ("auto", "normal", "high")
MIN_GPU_GB = 8.0              # smallest NVIDIA card for High-end; experiment E11 measures what the models need
VENDORS = {"0x10de": "NVIDIA", "0x8086": "Intel", "0x1002": "AMD"}


@dataclass(frozen=True)
class Mode:
    id: str
    label: str
    summary: str
    photo_model: str          # finds buildings in aerial photos, see compute/models.py
    photo_batch: int          # image tiles per step
    survey_profiles: Tuple[str, ...]     # photogrammetry profiles, best first
    odm_service: str          # container for photogrammetry


MODES: Dict[str, Mode] = {m.id: m for m in (
    Mode("normal", "Normal GPU", "Any computer, with or without a graphics card. Small models, photogrammetry on the processor.",
         "flair-tiny", 1, ("high", "standard", "lite"), "nodeodm"),
    Mode("high", "High-end GPU", f"NVIDIA card with at least {MIN_GPU_GB:.0f} GB. Large models, photogrammetry on the graphics card.",
         "flair-large", 8, ("ultra", "high", "standard", "lite"), "nodeodm-gpu"),
)}


@dataclass(frozen=True)
class Gpu:
    name: str
    vendor: str
    memory_gb: Optional[float] = None      # own memory; None when it shares the main memory or is unknown


@dataclass(frozen=True)
class Hardware:
    system: str
    cpu_cores: int
    memory_gb: float
    gpus: Tuple[Gpu, ...] = ()
    runtimes: Tuple[str, ...] = ("cpu",)   # what the installed ONNX Runtime can use: cuda, openvino, cpu

    @property
    def nvidia(self) -> Optional[Gpu]:
        """The NVIDIA card with the most memory."""
        return max((g for g in self.gpus if g.vendor == "NVIDIA"), key=lambda g: g.memory_gb or 0, default=None)

    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)


def _nvidia() -> List[Gpu]:
    if not shutil.which("nvidia-smi"):
        return []
    try:
        out = subprocess.run(["nvidia-smi", "--query-gpu=name,memory.total", "--format=csv,noheader,nounits"], capture_output=True, text=True,
                             timeout=5, check=True).stdout
        rows = [line.rsplit(",", 1) for line in out.strip().splitlines()]
        return [Gpu(name.strip(), "NVIDIA", round(int(memory) / 1024, 1)) for name, memory in rows]
    except (subprocess.SubprocessError, ValueError, OSError):
        return []


def _short(name: str) -> str:
    """"Intel Corporation Core Ultra 200V Series Processors Arc Graphics 130V/140V GPU" → "Arc Graphics 130V/140V"."""
    found = re.search(r"\b(Arc|Iris|UHD|HD Graphics|Radeon|GeForce|RTX|GTX|Quadro|Tesla)\b.*", name)
    return re.sub(r"\s+GPU$", "", found.group(0) if found else name).strip()


def _others() -> List[Gpu]:
    """Intel and AMD graphics, as far as the system names them."""
    found = []
    if platform.system() == "Linux":
        names = {}
        if shutil.which("lspci"):
            try:
                for line in subprocess.run(["lspci", "-D"], capture_output=True, text=True, timeout=5).stdout.splitlines():
                    slot, _, text = line.partition(" ")
                    names[slot] = text.split(": ", 1)[-1].split(" (rev")[0]
            except (subprocess.SubprocessError, OSError):
                pass
        for card in sorted(Path("/sys/class/drm").glob("card[0-9]")):
            try:
                vendor = VENDORS.get((card / "device/vendor").read_text().strip())
                slot = (card / "device").resolve().name
            except OSError:
                continue
            if vendor and vendor != "NVIDIA":
                found.append(Gpu(_short(names.get(slot, f"{vendor} graphics")), vendor))
    elif platform.system() == "Windows":
        try:
            out = subprocess.run(["powershell", "-NoProfile", "-Command", "(Get-CimInstance Win32_VideoController).Name"], capture_output=True,
                                 text=True, timeout=10).stdout
            for name in filter(None, map(str.strip, out.splitlines())):
                vendor = next((v for v in ("Intel", "AMD") if v.lower() in name.lower()), "AMD" if "radeon" in name.lower() else None)
                if vendor:
                    found.append(Gpu(name, vendor))
        except (subprocess.SubprocessError, OSError):
            pass
    elif platform.system() == "Darwin" and platform.machine() == "arm64":
        found.append(Gpu("Apple graphics", "Apple"))
    return found


def _memory_gb() -> float:
    try:
        return round(os.sysconf("SC_PAGE_SIZE") * os.sysconf("SC_PHYS_PAGES") / 1024 ** 3, 1)
    except (ValueError, OSError, AttributeError):
        try:
            import ctypes

            class Status(ctypes.Structure):
                _fields_ = [("length", ctypes.c_ulong), ("load", ctypes.c_ulong), ("total", ctypes.c_ulonglong),
                            *((n, ctypes.c_ulonglong) for n in ("a", "b", "c", "d", "e", "f"))]
            status = Status(length=ctypes.sizeof(Status))
            ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(status))
            return round(status.total / 1024 ** 3, 1)
        except (AttributeError, OSError):
            return 0.0


def _runtimes() -> Tuple[str, ...]:
    from ulpin3d.compute.models import LOCAL_PROVIDERS
    try:
        import onnxruntime
        have = onnxruntime.get_available_providers()
    except ImportError:
        return ()
    return tuple(name for name, provider in LOCAL_PROVIDERS.items() if provider in have)


@lru_cache(maxsize=1)
def detect_hardware() -> Hardware:
    """What this machine has. Detected once per process."""
    return Hardware(platform.system(), os.cpu_count() or 1, _memory_gb(), tuple(_nvidia() + _others()), _runtimes())


@dataclass(frozen=True)
class Choice:
    """The mode that is used, where the wish came from, and why."""
    mode: str                 # normal or high
    device: str               # cuda, openvino or cpu
    requested: str            # auto, normal or high
    source: str               # job, environment or automatic
    reason: str
    warning: str = ""         # set when the wish could not be met
    gpus: List[Dict[str, Any]] = field(default_factory=list)

    @property
    def settings(self) -> Mode:
        return MODES[self.mode]

    def to_dict(self) -> Dict[str, Any]:
        return asdict(self) | {"label": self.settings.label}


def why_not_high(hardware: Hardware) -> str:
    """Reason why this machine cannot run High-end, or an empty text."""
    card = hardware.nvidia
    if card is None:
        others = ", ".join(g.name for g in hardware.gpus) or "no graphics card"
        return f"no NVIDIA card was found ({others})"
    if (card.memory_gb or 0) < MIN_GPU_GB:
        return f"the {card.name} has {card.memory_gb:g} GB of memory, {MIN_GPU_GB:.0f} GB are needed"
    if "cuda" not in hardware.runtimes:
        return f"the {card.name} is there, but ONNX Runtime was installed without NVIDIA support (make setup-nvidia)"
    return ""


def resolve(requested: Optional[str] = None, hardware: Optional[Hardware] = None) -> Choice:
    """Mode for a job. `requested` is what the job asks for; None or "auto" leaves it to the settings."""
    hardware = hardware or detect_hardware()
    wish, source = (requested or "").strip().lower(), "job"
    if wish in ("", "auto"):
        wish, source = os.environ.get("ULPIN_COMPUTE", "").strip().lower(), "environment"
    if wish in ("", "auto"):
        wish, source = "auto", "automatic"
    if wish not in CHOICES:
        raise ValueError(f"unknown compute mode {wish!r}; choose one of {', '.join(CHOICES)}")
    obstacle = why_not_high(hardware)
    normal_device = next((r for r in ("openvino", "cpu") if r in hardware.runtimes), "cpu")
    gpus = [asdict(g) for g in hardware.gpus]
    if wish == "normal":
        return Choice("normal", normal_device, wish, source, "Normal was chosen.", gpus=gpus)
    if not obstacle:
        reason = "High-end was chosen." if wish == "high" else f"{hardware.nvidia.name} with {hardware.nvidia.memory_gb:g} GB was found."
        return Choice("high", "cuda", wish, source, reason, gpus=gpus)
    if wish == "high":
        return Choice("normal", normal_device, wish, source, obstacle[0].upper() + obstacle[1:] + ".",
                      "High-end GPU not found, running Normal.", gpus)
    return Choice("normal", normal_device, wish, source, obstacle[0].upper() + obstacle[1:] + ".", gpus=gpus)
