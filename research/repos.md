# Related open-source software

| Tool | What it does | Licence | Version seen | How we use it |
|---|---|---|---|---|
| [val3dity](https://github.com/tudelft3d/val3dity) | Checks solids against ISO 19107 | GPL-3.0 | 2.7.0, Aug 2026 | Run as a separate program, never linked. Not on PyPI |
| [cjval](https://github.com/cityjson/cjval) / cjvalpy | Official CityJSON schema check | MIT | 0.10.0 / 0.4.1 | Export tests |
| [IfcOpenShell](https://ifcopenshell.org) and ifctester | Read and write IFC, run IDS checks | LGPL-3.0 | 0.9.0, Sep-Oct 2026 | Real IFC export and import, IDS file |
| [roofer](https://github.com/3DBAG/roofer) | Buildings from LiDAR and outlines, used for 3DBAG | GPL-3.0 | 1.0.0, Apr 2026 | Possible alternative to H1 |
| [OpenDroneMap / NodeODM](https://github.com/OpenDroneMap/NodeODM) | Photogrammetry | AGPL-3.0 | already used | CPU worker, or GPU worker in High-end mode |
| [UBID](https://github.com/pnnl/buildingid) | 2D building key | BSD-2-Clause | spec on GitHub | Baseline in E2 |
| [Overture GERS](https://docs.overturemaps.org/gers/) | Stable random IDs plus bridge files to other datasets | see site | docs | Model for our legacy ID table |
| [ONNX Runtime](https://onnxruntime.ai) | Runs one model file on CPU, NVIDIA or Intel | MIT | docs | GPU modes |
| [geocrc](https://peng-luo.com/geocrc/) | Risk control by region | MIT | 0.1.0, Dec 2026 | Reference for M4; not a dependency |

Licences for NodeODM and ONNX Runtime are from general knowledge and must be confirmed on their pages before
publication. All others were read from GitHub or PyPI on 24 December 2026.
