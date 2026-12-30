"""The command `ulpin3d`: the main parts of the project without the website.

    ulpin3d serve                                        start the server on http://127.0.0.1:8000
    ulpin3d check 2.90 --at-least 3.00 --error 0.10      does a survey prove a violation?
    ulpin3d flats backend/examples/storey.json           which rooms form a flat? JSON or DXF
    ulpin3d storeys scan.laz --error 0.02                floors in a laser scan of the inside
    ulpin3d models                                       all models, and what they are worth

Add --json for an answer that another program can read. The exit code is 0 for an answer, 1 for a proven violation (check), 2 for an error.
"""
from __future__ import annotations

import argparse
import json
import sys
from dataclasses import asdict
from pathlib import Path
from typing import Any, List, Optional

from ulpin3d import __version__


class Refused(Exception):
    """The input cannot be used; the message says why."""


def serve(a) -> int:
    import uvicorn
    print(f"Server on http://{a.host}:{a.port}, requests at /docs. It has no login, so keep it to yourself. Ctrl+C stops it.", file=sys.stderr)
    uvicorn.run("ulpin3d.api.main:app", host=a.host, port=a.port)
    return 0


def check(a) -> int:
    from ulpin3d.validation.decision import decide
    limit = a.at_least if a.at_least is not None else a.at_most
    d = decide(a.value, limit, a.error, at_least=a.at_least is not None)
    _show(a, d.to_dict(), [f"{d.status}: {d.explain('m')}"])
    return 1 if d.status == "FAIL" else 0


def _storeys_of(path: Path) -> List[dict]:
    """The answer of the server for each storey of a plan, so that both always say the same."""
    from fastapi import HTTPException
    from pydantic import ValidationError

    from ulpin3d.api.main import propose_units
    from ulpin3d.api.schemas import StoreyRequest
    from ulpin3d.evidence.plan_parser import DXFParser
    try:
        if path.suffix.lower() == ".dxf":
            levels = DXFParser.parse(str(path))["levels"]
            wanted = [{"level_no": v["level_no"], "z_bottom": v["z_bottom"], "height": v["height"],
                       "rooms": [{k: r.get(k) for k in ("room_id", "label", "polygon", "assigned_unit") if r.get(k)} for r in v["rooms"]]} for v in levels]
        else:
            wanted = [json.loads(path.read_text(encoding="utf-8"))]
        return [propose_units(StoreyRequest(**w)).model_dump() for w in wanted]
    except HTTPException as e:
        raise Refused(e.detail) from e
    except ValidationError as e:
        raise Refused("; ".join(f"{'.'.join(map(str, x['loc']))}: {x['msg']}" for x in e.errors()[:5])) from e
    except (ValueError, KeyError) as e:
        raise Refused(f"{path.name} is not a plan this command can read: {e}") from e


def flats(a) -> int:
    answers = _storeys_of(a.plan)
    lines = []
    for storey in answers:
        homes = [u for u in storey["units"] if u["kind"] == "U"]
        lines.append(f"{len(homes)} flats" if len(homes) != 1 else "1 flat")
        for u in homes:
            sure = "named by the plan" if u["proposed_by"] == "plan" else "no confidence" if u["confidence"] is None else (
                f"such proposals were right in {100 * u['confidence']:.0f}% of cases")
            lines.append(f"  {u['unit_id']}: {len(u['rooms'])} rooms, {u['floor_area_m2']:.1f} m2, {sure}")
        lines.append(storey["note"])
    _show(a, answers, lines)
    return 0


def storeys(a) -> int:
    from ulpin3d.reconstruction.level_inferencer import find_storeys, read_heights
    try:
        with a.scan.open("rb") as f:
            points = read_heights(f)
    except OSError as e:
        raise Refused(str(e)) from e
    except Exception as e:  # noqa: BLE001 - the reader raises many kinds of errors for a broken file
        raise Refused(f"{a.scan.name} is not a readable LAS or LAZ file") from e
    found = find_storeys(points, a.error)
    lines = [f"Cannot tell. {found.reason}"] if found.reason else [f"{len(found.floors)} floors", *(
        f"  {v.z:8.3f} m" + (f", error {100 * v.sigma:.1f} cm" if v.sigma else ", error unknown") for v in found.floors)]
    _show(a, {"floors": len(found.floors), "reason": found.reason, "levels": [asdict(v) for v in found.levels]}, lines)
    return 0


def models(a) -> int:
    from ulpin3d.compute.register import listed
    found = listed()
    _show(a, found, [line for m in found for line in (
        f"{m['name']} ({m['id']}){'' if m['installed'] else ', not installed: ' + m['to_install']}", f"  {m['task']}. {m['kind']}.",
        f"  Measured: {m['measured']}.", f"  India: {m['india']}.")])
    return 0


def _show(a, answer: Any, lines: List[str]) -> None:
    print(json.dumps(answer, ensure_ascii=False, indent=1, default=float) if a.json else "\n".join(lines))


def main(argv: Optional[List[str]] = None) -> int:
    p = argparse.ArgumentParser(prog="ulpin3d", description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--version", action="version", version=__version__)
    sub = p.add_subparsers(required=True, metavar="command")

    def command(run, about: str):
        c = sub.add_parser(run.__name__, help=about, description=about)
        c.add_argument("--json", action="store_true", help="an answer for programs")
        c.set_defaults(run=run)
        return c

    c = command(serve, "Start the server")
    c.add_argument("--host", default="127.0.0.1")
    c.add_argument("--port", type=int, default=8000)
    c = command(check, "Does a measured value prove that a limit is kept or broken?")
    c.add_argument("value", type=float, help="what the survey measured, in metres")
    limit = c.add_mutually_exclusive_group(required=True)
    limit.add_argument("--at-least", type=float, metavar="LIMIT")
    limit.add_argument("--at-most", type=float, metavar="LIMIT")
    c.add_argument("--error", type=float, help="standard error of the value in metres; without it nothing can be proven")
    c = command(flats, "Which rooms of a plan form a flat? A model proposes, a person has to approve")
    c.add_argument("plan", type=Path, help="JSON like backend/examples/storey.json, or DXF")
    c = command(storeys, "Floors in a laser scan of the inside of one building")
    c.add_argument("scan", type=Path, help="LAS or LAZ, in metres")
    c.add_argument("--error", type=float, default=0.02, help="standard error of a height within the scan, in metres (default 0.02)")
    command(models, "All models, and what they are worth")

    a = p.parse_args(argv)
    try:
        return a.run(a)
    except (Refused, FileNotFoundError) as e:
        print(f"ulpin3d: {e}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
