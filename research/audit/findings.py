"""One check per audit finding. Each returns (passed, what was observed)."""
import inspect
import itertools
import json
import re

import numpy as np
import trimesh

import compat

CHECKS: dict = {}


def finding(code: str, title: str):
    def register(fn):
        CHECKS[code] = (title, fn)
        return fn
    return register


# ---------------------------------------------------------------- helpers
FACES = [[0, 1, 3], [0, 3, 2], [4, 6, 7], [4, 7, 5], [0, 4, 5], [0, 5, 1],
         [2, 3, 7], [2, 7, 6], [0, 2, 6], [0, 6, 4], [1, 5, 7], [1, 7, 3]]
_client = None


def client():
    global _client
    if _client is None:
        from fastapi.testclient import TestClient
        _client = TestClient(compat.load("api.main").app)
    return _client


def solid(dx=0.0, dy=0.0):
    return {"type": "Solid", "faces": FACES,
            "vertices": [[x + dx, y + dy, z] for x in (0, 10) for y in (0, 10) for z in (0, 3)]}


def allocate(geometry, ulpin="MH2700010001AA", **extra):
    return client().post("/allocate", json={"parent_ulpin": ulpin, "cls": "U", "issuer_node_id": "MH",
                                            "data_provenance": "SYNTHETIC", "geometry": geometry, **extra})


def tiers(rid):
    d = client().get(f"/validate/{rid}").json()
    return d, {t["tier"]: t["status"] for t in d["tier_results"]}


def box(extents, at=(0, 0, 0)):
    m = trimesh.creation.box(extents=extents)
    m.apply_translation(np.asarray(at, float) + np.asarray(extents, float) / 2)
    return m


# ---------------------------------------------------------------- API
@finding("A1", "Invalid geometry must not receive an ID")
def a1():
    r = allocate({"type": "Solid", "coordinates": [[0, 0, 0]]}, ulpin="MH2700010001A1")
    return r.status_code >= 400, f"one point sent to /allocate: HTTP {r.status_code}, ID {r.json().get('rid')}"


@finding("A2", "Validation must not pass a check that did not run")
def a2():
    allocate(solid(), ulpin="MH2700010001A2")
    rid = allocate(solid(dx=5), ulpin="MH2700010001A2").json().get("rid")
    if not rid:
        return True, "the second, overlapping flat was refused"
    d, t = tiers(rid)
    missing = [x for x in ("T0", "T1", "T2", "T3", "T4") if x not in t]
    vacuous = [x for x in ("T3", "T4") if t.get(x) == "PASS"]
    ok = not missing and not vacuous and d["overall_status"] != "PASS"
    return ok, (f"flat overlapping its neighbour by half: overall {d['overall_status']}, "
                f"tiers missing from the answer {missing}, passed with no evidence {vacuous}")


@finding("A3", "Reported status, sign-off and confidence must come from records")
def a3():
    rid = allocate(solid(), ulpin="MH2700010001A3").json()["rid"]
    f = client().get("/cover", params={"bbox": "-1,-1,-1,20,20,20", "format": "geojson_3d"}).json()["features"]
    cover = {x["properties"]["validation_status"] for x in f}
    sign = (client().get(f"/lineage/{rid}").json()["versions"][0].get("sign_off") or {}).get("examiner_id")
    conf = client().post("/verify", json={"rid": rid, "geometry": solid()}).json().get("confidence")
    ok = cover != {"PASS"} and sign != "SYS_ADMIN" and conf != 0.99
    return ok, f"unvalidated object shown as {cover}, unsigned record signed by {sign}, confidence {conf}"


# ---------------------------------------------------------------- floors and units
@finding("A4", "Missing floors must be reported, and a height offset is not ten violations")
def a4():
    t3 = compat.load("validation.t3_reconciliation").T3ReconciliationValidator
    plan = [(f"L{i}", 3.0 * i) for i in range(10)]
    res, _ = t3.match_levels(plan, [3.0 * i for i in range(10) if i not in (4, 5, 6)])
    missing = sum(r.status == "MISSING" for r in res)
    _, shifted = t3.match_levels(plan, [3.0 * i + 0.6 for i in range(10)])
    fails = sum(f.status == "FAIL" for f in shifted)
    return missing == 3 and fails <= 1, f"3 floors missing: {missing} reported. 0.6 m datum offset: {fails} failures"


@finding("A5", "Extra floors must be reported by the level detector")
def a5():
    m = compat.load("reconstruction.level_inferencer")
    peaks = [m.CandidatePeak(3.0 * i, 500, 500) for i in range(12)]
    r = m.LevelInferencer.viterbi_align([3.0 * i for i in range(10)], peaks)
    extra = sum(x.flag == "EXTRA" for x in r)
    return extra == 2, f"12 floors seen, 10 planned: {extra} extra floors reported"


@finding("A6", "Two flats without labels must not be merged silently")
def a6():
    h3 = compat.load("delineation.units").H3Delineator
    sq = lambda x, y: [[x, y], [x + 5, y], [x + 5, y + 5], [x, y + 5]]  # noqa: E731
    rooms = [dict(room_id=f"r{i}", room_type="UNIT", polygon=sq(5 * (i % 4), 5 * (i // 4)), area_sqm=25.0,
                  assigned_unit=None) for i in range(8)]
    u = h3.delineate_level(dict(level_no=1, level_name="x", z_bottom=0.0, height=3.0, rooms=rooms))
    top = max(x.confidence for x in u)
    return not (len(u) == 1 and top >= 0.9), f"8 unlabelled rooms: {len(u)} flat(s), highest confidence {top}"


@finding("A7", "Examiner decisions must change the ranking model")
def a7():
    h4 = compat.load("validation.triage").H4TopologyValidator()
    x = np.array([[4, 0.5, 0.05, 0.9, 1, 3, 3, 0.005, 1, 10, 0.8]], dtype=np.float32)
    if not hasattr(h4, "model"):
        return True, "the anomaly model was removed"
    before = h4.model.decision_function(x)[0]
    for i in range(h4.retrain_threshold):
        h4.record_decision(f"f{i}", "REJECT")
    after = h4.model.decision_function(x)[0]
    return before != after, f"score before and after {h4.retrain_threshold} rejections: {before:.6f}, {after:.6f}"


# ---------------------------------------------------------------- identity
def _key(mesh, **kw):
    return compat.load("identity.grammar").compute_nk(mesh, cls="U", **kw).digest


@finding("A8", "The natural key must depend on shape and place, not on triangulation")
def a8():
    a = box([10, 8, 3])
    f, n = a.faces.copy(), a.face_normals
    p = [i for i in range(12) if np.allclose(n[i], [0, 0, 1])]
    corners = sorted(set(f[p].ravel()))
    shared = [c for c in corners if sum(c in f[i] for i in p) == 2]
    other = [c for c in corners if c not in shared]
    f[p[0]], f[p[1]] = [other[0], shared[0], other[1]], [other[1], shared[1], other[0]]
    b = trimesh.Trimesh(a.vertices, f, process=False)
    b.fix_normals()
    same_solid = _key(a) == _key(b)
    params = inspect.signature(compat.load("identity.grammar").compute_nk).parameters
    anchored = "geo_anchor" in params and _key(a, geo_anchor=(72.8, 19.0, 0.0)) != _key(a, geo_anchor=(77.6, 13.0, 0.0))
    return same_solid and anchored, f"same solid with another diagonal, same key: {same_solid}. Key uses location: {anchored}"


@finding("A9", "The spatial address must cover the whole object or say it does not")
def a9():
    g = compat.load("identity.grammar")
    cover = g.compute_sa_cover(box([28, 24, 3.4]), levels=[1.0])
    complete = getattr(cover, "complete", None)
    need = 28 * 24 * 4
    ok = len(cover) >= need or complete is False
    return ok, f"{len(cover)} cells returned, {need} needed, flagged incomplete: {complete is False}"


@finding("A10", "The interior point must lie inside the object")
def a10():
    from shapely.geometry import Point, Polygon
    shape = Polygon([(0, 0), (12, 0), (12, 3), (3, 3), (3, 12), (0, 12)])
    p = compat.load("identity.grammar").compute_interior_point(trimesh.creation.extrude_polygon(shape, 3.0))
    inside = shape.contains(Point(p[0], p[1])) and 0 < p[2] < 3
    return inside, f"L-shaped flat: point ({p[0]:.2f}, {p[1]:.2f}) inside: {inside}"


@finding("A11", "The documented error detection of the check character must be true")
def a11():
    cs, size = compat.load("identity.grammar").ISO7064_CHARSET, 36
    step = lambda s, c: ((((s + cs.index(c)) % size) or size) * 2) % (size + 1)  # noqa: E731
    missed = sum(step(step(s, a), b) == step(step(s, b), a)
                 for s in range(1, 37) for a, b in itertools.permutations(cs, 2))
    docs = " ".join(compat.text(p) for p in ("docs/eval_results.md",) if (compat.ROOT / p).exists())
    src = inspect.getsource(compat.load("identity.grammar"))
    claim = bool(re.search(r"100\s*%[^.\n]{0,80}transposition", docs + src, re.I))
    return not claim, f"{missed} of 45,360 swapped pairs missed; text claims 100%: {claim}"


# ---------------------------------------------------------------- simulation and exports
@finding("A12", "Injected defects must have the size they claim")
def a12():
    tower = compat.load("simulation.building_gen").generate_mz1_hero_tower()
    inj = compat.load("simulation.defect_injector")
    top = tower.get_by_class("L")[-1]
    bad, _ = inj.DefectInjector.inject_height_error(tower, 0.10)
    moved = bad.get_by_class("L")[-1].mesh.bounds[1, 2] - top.mesh.bounds[1, 2]
    lacking = [t.name for t in inj.DefectType if not hasattr(inj.DefectInjector, f"inject_{t.name.lower()}")]
    return abs(moved - 0.10) < 0.01 and not lacking, f"a 0.10 m error moves the top by {moved:.2f} m; no generator for {lacking}"


@finding("A13", "Published numbers must have a benchmark behind them")
def a13():
    try:
        page = compat.text("docs/eval_results.md")
    except FileNotFoundError:
        return True, "the page was replaced by generated results"
    big = [c for c in (r"10^7", r"10^6") if c in page]
    generated = "generated by experiments" in page.lower()
    return generated or not big, f"scale claims on the page: {big}; generated from results: {generated}"


@finding("A14", "Exports must contain geometry, and imports must not invent it")
def a14():
    tower = compat.load("simulation.building_gen").generate_mz1_hero_tower()
    cj = compat.load("rights.export").CadastralExporter.export_cityjson(tower)
    geometry = bool(cj["vertices"]) and any(o.get("geometry") for o in cj["CityObjects"].values())
    try:
        plan = compat.load("evidence.plan_parser").IFCParser.parse_from_dict(
            {"Name": "x", "Site": {"Building": {"Spaces": [{"Name": "a", "Height": 3}]}}})
        invented = [r["area_sqm"] for r in plan["levels"][0]["rooms"]] == [100.0]
    except ValueError:
        invented = False
    return geometry and not invented, f"CityJSON has geometry: {geometry}; a room without a shape gets 100 m2: {invented}"


# ---------------------------------------------------------------- datum, law, data
@finding("A15", "Coordinate systems must match the places they are used for")
def a15():
    src = inspect.getsource(compat.load("evidence.datum_transform"))
    wrong_zone = bool(re.search(r"44N[^\n]*Bengaluru", src))
    north_only = "24378" in src and "24383" not in src
    return not wrong_zone and not north_only, f"Bengaluru in zone 44N: {wrong_zone}; only northern legacy zones listed: {north_only}"


@finding("A16", "Statutes must be current, and unproven bases must be ASSUMED")
def a16():
    g = compat.load("identity.grammar")
    ka, mh = g.get_statutory_anchor("U", "IN_KA"), g.get_statutory_anchor("T", "IN_MH")
    air = g.get_statutory_anchor("A", "IN_MH")
    ok = "1972" not in ka.act_name and mh.statutory_basis == "ASSUMED" and air.statutory_basis == "ASSUMED"
    return ok, f"Karnataka flats: {ka.act_name}; tunnel basis {mh.statutory_basis}; airspace basis {air.statutory_basis}"


@finding("A17", "Real buildings must not carry unsourced findings")
def a17():
    db = compat.load("api.demo.store").BUILDINGS_DB
    named, verified, examiners = [], 0, set()
    for b in itertools.chain.from_iterable(db.values()):
        verified += sum(bool(x.get("verified")) for x in b.get("legacy_ids", []))
        examiners.add(((b.get("binding_record") or {}).get("sign_off") or {}).get("examiner_id"))
        if b.get("data_label") != "SYNTHETIC" and any(t["status"] in ("FAIL", "WARN") for t in b.get("tier_results", [])):
            named.append(b["name"])
    examiners.discard(None)
    return not named and not verified and not examiners, \
        f"real buildings with findings: {named}; IDs marked verified: {verified}; examiner IDs: {len(examiners)}"


@finding("A18", "Hand-drawn data must not be labelled REAL")
def a18():
    index = json.loads(compat.text("data/PROVENANCE_INDEX.json"))
    drawn = [e["source_id"] for e in index if e["data_provenance"] == "REAL"
             and re.search(r"alignment|aqua_line|boundary|zones", e["source_id"])]
    return not drawn, f"hand-drawn files labelled REAL: {len(drawn)}"
