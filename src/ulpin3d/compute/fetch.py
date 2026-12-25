"""`ulpin3d-models`: download the large models, check them, and convert them to ONNX.

    ulpin3d-models list
    ulpin3d-models fetch flair-tiny          Normal mode, 121 MB
    ulpin3d-models fetch flair-large         High-end mode, 810 MB

The originals are PyTorch weights published by IGN, the French mapping agency (licence Etalab 2.0). Each file is checked
against a fixed hash. The conversion needs `pip install -e .[convert]`; running the result does not.
"""
from __future__ import annotations

import argparse
import hashlib
import sys
import urllib.request
from pathlib import Path

import numpy as np

from ulpin3d.compute.models import PHOTO_MODELS, PhotoModel


def download(url: str, target: Path, sha256: str) -> None:
    """Download a file and keep it only when its hash is right."""
    target.parent.mkdir(parents=True, exist_ok=True)
    part, digest, done = target.with_suffix(target.suffix + ".part"), hashlib.sha256(), 0
    request = urllib.request.Request(url, headers={"User-Agent": "ulpin3d-models/1.0"})
    with urllib.request.urlopen(request, timeout=60) as source, open(part, "wb") as out:
        total = int(source.headers.get("Content-Length") or 0)
        while block := source.read(1 << 20):
            out.write(block)
            digest.update(block)
            done += len(block)
            if total and sys.stderr.isatty():
                print(f"\r{target.name}: {done / 1e6:.0f} of {total / 1e6:.0f} MB", end="", file=sys.stderr)
    if digest.hexdigest() != sha256:
        part.unlink()
        raise RuntimeError(f"{url} does not have the expected content (SHA-256 {digest.hexdigest()})")
    part.replace(target)


def convert(model: PhotoModel, weights: Path, target: Path) -> float:
    """Write the ONNX file. Input: RGB tiles with values 0 to 255. Output: probability of "building" for every pixel.

    Returns the largest difference between the original and the converted network on a test image.
    """
    import torch
    from safetensors.torch import load_file
    from segmentation_models_pytorch import create_model

    class Pool(torch.nn.Module):
        """Adaptive average pooling of a 16 x 16 map, written as two matrix products. ONNX has no operator for output
        sizes that do not divide the input size; the result is the same."""

        def __init__(self, size: int, inputs: int = 16) -> None:
            super().__init__()
            weights = torch.zeros(size, inputs)
            for i in range(size):
                first, last = i * inputs // size, -(-(i + 1) * inputs // size)
                weights[i, first:last] = 1 / (last - first)
            self.register_buffer("weights", weights, persistent=False)

        def forward(self, x: "torch.Tensor") -> "torch.Tensor":
            return self.weights @ x @ self.weights.T

    class Buildings(torch.nn.Module):
        def __init__(self) -> None:
            super().__init__()
            self.net = create_model("upernet", encoder_name=f"tu-{model.encoder}", encoder_weights=None, classes=19, in_channels=3, img_size=512)
            encoder, decoder = "model.encoders.AERIAL_RGBI.seg_model.", "model.main_decoders.AERIAL_LABEL-COSIA.seg_model."
            unused = "decoder.fpn_stages.4."       # for the input image, which this decoder never looks at
            state = {}
            for key, value in load_file(weights).items():
                if key.startswith(encoder):
                    state["encoder." + key[len(encoder):]] = value
                elif key.startswith(decoder):
                    state[key[len(decoder):]] = value
            state = {k: v for k, v in state.items() if not k.startswith(unused)}
            missing, unexpected = self.net.load_state_dict(state, strict=False)
            computed = ("relative_position_index", "attn_mask")
            missing = [k for k in missing if not k.endswith(computed) and not k.startswith(unused)]
            if missing or unexpected:
                raise RuntimeError(f"the weights do not fit the network: missing {missing[:3]}, unexpected {unexpected[:3]}")
            for block in self.net.decoder.psp.blocks:
                block[0] = Pool(block[0].output_size if isinstance(block[0].output_size, int) else block[0].output_size[0])
            self.register_buffer("mean", torch.tensor([105.66, 111.35, 102.18]).view(1, 3, 1, 1))
            self.register_buffer("std", torch.tensor([52.23, 45.62, 44.30]).view(1, 3, 1, 1))

        def forward(self, rgb: "torch.Tensor") -> "torch.Tensor":
            # Classes 15 to 18 were never trained, so they take no part.
            return torch.softmax(self.net((rgb - self.mean) / self.std)[:, :15], dim=1)[:, 0]

    net = Buildings().eval()
    example = torch.from_numpy(np.random.default_rng(0).uniform(0, 255, (2, 3, 512, 512)).astype(np.float32))
    target.parent.mkdir(parents=True, exist_ok=True)
    with torch.no_grad():
        torch.onnx.export(net, (example,), str(target), input_names=["rgb"], output_names=["building"],
                          dynamic_axes={"rgb": {0: "tiles"}, "building": {0: "tiles"}}, opset_version=17, dynamo=False)
        expected = net(example[:1]).numpy()
    import onnxruntime
    found = onnxruntime.InferenceSession(str(target), providers=["CPUExecutionProvider"]).run(None, {"rgb": example[:1].numpy()})[0]
    gap = float(np.abs(found - expected).max())
    if gap > 1e-3:
        target.unlink()
        raise RuntimeError(f"the converted network differs from the original by {gap}")
    return gap


def fetch(name: str, keep_original: bool = False) -> Path:
    model = PHOTO_MODELS[name]
    if model.path.exists():
        return model.path
    try:
        import safetensors  # noqa: F401
        import segmentation_models_pytorch  # noqa: F401
    except ImportError:
        raise SystemExit("The conversion needs more packages: pip install -e .[convert]")
    weights = model.path.with_suffix(".safetensors")
    if not weights.exists() or hashlib.sha256(weights.read_bytes()).hexdigest() != model.sha256:
        download(model.url, weights, model.sha256)
    gap = convert(model, weights, model.path)
    if not keep_original:
        weights.unlink()
    print(f"{name}: {model.path} ({model.path.stat().st_size / 1e6:.0f} MB), largest difference to the original {gap:.1e}")
    return model.path


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(prog="ulpin3d-models", description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="command", required=True)
    sub.add_parser("list", help="show all models and whether they are installed")
    f = sub.add_parser("fetch", help="download and convert a model")
    f.add_argument("name", choices=sorted(PHOTO_MODELS))
    f.add_argument("--keep-original", action="store_true")
    a = p.parse_args(argv)
    if a.command == "list":
        for name, m in PHOTO_MODELS.items():
            print(f"{name:12} {'installed' if m.path.exists() else 'not installed':14} {m.megabytes:4} MB  {m.summary}")
        return 0
    fetch(a.name, a.keep_original)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
