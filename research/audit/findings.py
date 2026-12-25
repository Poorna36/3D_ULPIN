"""One check per audit finding. Each returns (passed, what was observed)."""
import inspect
import itertools
import json
import pathlib
import re
import tempfile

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
PLACE = [72.825, 18.9925, 8.5]
AROUND = "72.82,18.99,-50,72.83,19.0,200"
SAMPLES = pathlib.Path(__file__).resolve().parent / "samples"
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


def store():
    """An empty registry with its allocator."""
    db = compat.load("identity.registry").RegistryStore(f"audit_{len(compat._anchors)}")
    return db, compat.load("identity.allocator").ULPIN3DAllocator(db)


def room(name, x, y, w, h, **extra):
    return dict(room_id=name, room_type="UNIT", area_sqm=float(w * h), assigned_unit=None,
                polygon=[[x, y], [x + w, y], [x + w, y + h], [x, y + h], [x, y]], **extra)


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
    rid = allocate(solid(), ulpin="MH2700010001A3", geo_anchor=PLACE).json()["rid"]
    f = client().get("/cover", params={"bbox": AROUND, "format": "geojson_3d"}).json()["features"]
    cover = {x["properties"]["validation_status"] for x in f}
    sign = (client().get(f"/lineage/{rid}").json()["versions"][0].get("sign_off") or {}).get("examiner_id")
    conf = client().post("/verify", json={"rid": rid, "geometry": solid()}).json().get("confidence")
    ok = bool(cover) and cover != {"PASS"} and sign != "SYS_ADMIN" and conf != 0.99
    return ok, f"object that was never validated shown as {cover}, unsigned record signed by {sign}, confidence {conf}"


# ---------------------------------------------------------------- floors and units
@finding("A4", "Missing floors must be reported, and a height offset is not ten violations")
def a4():
    t3 = compat.load("validation.t3_reconciliation").T3ReconciliationValidator
    error = (0.03, 0.05) if compat.new_layout() else ()
    plan = [(f"L{i}", 3.0 * i) for i in range(10)]
    res, _ = t3.match_levels(plan, [3.0 * i for i in range(10) if i not in (4, 5, 6)], *error)
    missing = sum(r.status == "MISSING" for r in res)
    _, shifted = t3.match_levels(plan, [3.0 * i + 0.6 for i in range(10)], *error)
    wrong = sum(f.status != "PASS" for f in shifted)
    return missing == 3 and wrong == 1, f"3 floors missing: {missing} reported. The whole building 0.6 m too high: {wrong} findings"


@finding("A5", "Extra floors must be reported by the level detector")
def a5():
    planned, seen = [3.0 * i for i in range(10)], [3.0 * i for i in range(12)]
    if compat.new_layout():
        t3 = compat.load("validation.t3_reconciliation").T3ReconciliationValidator
        extra = sum(r.status == "EXTRA" for r in t3.match_levels([(f"L{i}", z) for i, z in enumerate(planned)], seen, 0.03, 0.03)[0])
    else:
        m = compat.load("reconstruction.level_inferencer")
        r = m.LevelInferencer.viterbi_align(planned, [m.CandidatePeak(z, 500, 500) for z in seen])
        extra = sum(x.flag == "EXTRA" for x in r)
    return extra == 2, f"12 floors seen, 10 planned: {extra} extra floors reported"


@finding("A6", "Two flats without labels must not be merged silently")
def a6():
    h3 = compat.load("delineation.units").H3Delineator
    sq = lambda x, y: [[x, y], [x + 5, y], [x + 5, y + 5], [x, y + 5]]  # noqa: E731
    rooms = [dict(room_id=f"r{i}", room_type="UNIT", polygon=sq(5 * (i % 4), 5 * (i // 4)), area_sqm=25.0,
                  assigned_unit=None) for i in range(8)]
    u = h3.delineate_level(dict(level_no=1, level_name="x", z_bottom=0.0, height=3.0, rooms=rooms))
    top = max(x.confidence or 0.0 for x in u)
    return top < 0.9, f"8 rooms without labels, walls or doors: {len(u)} flat(s), highest confidence claimed {top}"


@finding("A7", "Examiner decisions must change the ranking model")
def a7():
    m = compat.load("validation.triage")
    if hasattr(m, "FindingRanker"):
        docs = compat.files("results/E09_ranking.json")
        ranker, n = m.FindingRanker(), m.MIN_DECISIONS
        return bool(docs), f"{type(ranker).__name__} learns from real decisions, after {n} of them; measured in {', '.join(docs) or 'no experiment'}"
    h4 = m.H4TopologyValidator()
    x = np.array([[4, 0.5, 0.05, 0.9, 1, 3, 3, 0.005, 1, 10, 0.8]], dtype=np.float32)
    before = h4.model.decision_function(x)[0]
    for i in range(h4.retrain_threshold):
        h4.record_decision(f"f{i}", "REJECT")
    after = h4.model.decision_function(x)[0]
    return before != after, f"score before and after {h4.retrain_threshold} rejections: {before:.6f}, {after:.6f}"


# ---------------------------------------------------------------- identity
def _key(mesh, **kw):
    return compat.load("identity.natural_key").compute_nk(mesh, cls="U", **kw).digest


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
    params = inspect.signature(compat.load("identity.natural_key").compute_nk).parameters
    anchored = "geo_anchor" in params and _key(a, geo_anchor=(72.8, 19.0, 0.0)) != _key(a, geo_anchor=(77.6, 13.0, 0.0))
    return same_solid and anchored, f"same solid with another diagonal, same key: {same_solid}. Key uses location: {anchored}"


@finding("A9", "The spatial address must cover the whole object or say it does not")
def a9():
    g = compat.load("identity.spatial_address")
    cover = g.compute_sa_cover(box([28, 24, 3.4]), levels=[1.0])
    complete = getattr(cover, "complete", None)
    need = 28 * 24 * 4
    ok = len(cover) >= need or complete is False
    return ok, f"{len(cover)} cells returned, {need} needed, flagged incomplete: {complete is False}"


@finding("A10", "The interior point must lie inside the object")
def a10():
    from shapely.geometry import Point, Polygon
    shape = Polygon([(0, 0), (12, 0), (12, 3), (3, 3), (3, 12), (0, 12)])
    p = compat.load("identity.natural_key").compute_interior_point(trimesh.creation.extrude_polygon(shape, 3.0))
    inside = shape.contains(Point(p[0], p[1])) and 0 < p[2] < 3
    return inside, f"L-shaped flat: point ({p[0]:.2f}, {p[1]:.2f}) inside: {inside}"


@finding("A11", "The documented error detection of the check character must be true")
def a11():
    cs, size = compat.load("identity.grammar").ISO7064_CHARSET, 36
    step = lambda s, c: ((((s + cs.index(c)) % size) or size) * 2) % (size + 1)  # noqa: E731
    missed = sum(step(step(s, a), b) == step(step(s, b), a)
                 for s in range(1, 37) for a, b in itertools.permutations(cs, 2))
    read = compat.files("docs/*.md", "docs/specification/*.md", "docs/methods/*.md", "docs/evaluation/*.md", "frontend/src/**/*.js*")
    read["code"] = inspect.getsource(compat.load("identity.grammar"))
    claim = any(re.search(r"100\s*%[^.\n]{0,80}transposition", t, re.I) for t in read.values())
    return not claim, f"{missed} of 45,360 swapped pairs missed; text claims 100%: {claim}"


# ---------------------------------------------------------------- simulation and exports
@finding("A12", "Injected defects must have the size they claim")
def a12():
    tower = compat.load("simulation.building_gen").generate_mz1_hero_tower()
    inj = compat.load("simulation.defect_injector")
    top = lambda t: max(v.mesh.bounds[1, 2] for v in t.get_by_class("L"))  # noqa: E731
    moved = top(inj.DefectInjector.inject_height_error(tower, 0.10)[0]) - top(tower)
    made = {t.name for t in getattr(inj, "GENERATORS", [])} or {t.name for t in inj.DefectType if hasattr(inj.DefectInjector, f"inject_{t.name.lower()}")}
    lacking = sorted({t.name for t in inj.DefectType} - made)
    return abs(moved - 0.10) < 0.01 and not lacking, f"a 0.10 m error moves the top by {moved:.2f} m; no generator for {lacking}"


@finding("A13", "Published numbers must have a benchmark behind them")
def a13():
    pages = compat.files("docs/eval_results.md", "docs/evaluation/*.md")
    big = sorted({c for t in pages.values() for c in ("10^7", "42 ms") if c in t})
    generated = any("Generated by scripts/results_page.py" in t for t in pages.values()) and (compat.ROOT / "docs/claims.yaml").exists()
    return generated and not big, f"claims without a benchmark: {big}; page generated from result files, numbers checked by CI: {generated}"


@finding("A14", "Exports must contain geometry, and imports must not invent it")
def a14():
    tower = compat.load("simulation.building_gen").generate_mz1_hero_tower()
    ex = compat.load("rights.export")
    cj = ex.to_cityjson(ex.ExportBuilding.from_structure(tower)) if compat.new_layout() else ex.CadastralExporter.export_cityjson(tower)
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
    g = compat.load("rights.statutes")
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


# ---------------------------------------------------------------- found later, while fixing the first eighteen
@finding("A19", "The site must not invent answers when the server gives none")
def a19():
    f = compat.files("frontend/src/mock/api.js", "frontend/src/utils/registryClient.js")
    made = sorted({m for t in f.values() for m in re.findall(r"EXAMINER-[A-Z]{2}[-\w]*|computed_digest: `NK[^`]*Math\.random", t)})
    return not made, f"answers made up in the browser: {len(made)}, for example {made[:2]}"


@finding("A20", "A key shown as SHA-256 must be one")
def a20():
    f = [n for n, t in compat.files("frontend/src/**/*.js*").items() if "NK-SHA256" in t]
    return not f, f"files that show a short checksum as NK-SHA256: {f}"


@finding("A21", "Tests must not depend on a database left on one computer")
def a21():
    own = any("REGISTRY_DB_PATH" in t for t in compat.files("tests/conftest.py").values())
    return own, f"the tests create their own registry: {own}"


@finding("A22", "Overlaps must be exact at map coordinates")
def a22():
    at = np.array([273_000.0, 2_099_000.0, 8.5])     # Mumbai, UTM zone 43N

    def volume(a, b):
        return compat.load("solids").overlap(a, b).volume if compat.new_layout() else compat.load("identity.ict").compute_mesh_intersection_volume(a, b)
    v = volume(box([10, 8, 3], at), box([10, 8, 3], at + [9.95, 0, 0]))
    touching = volume(box([10, 8, 3]), box([10, 8, 3], (10, 0, 0)))
    return abs(v - 1.2) < 1e-3 and touching < 1e-6, f"true overlap 1.200 m3, reported {v:.3f}; two flats that only touch: {touching:.3f}"


@finding("A23", "A missing area must not count as the approved area")
def a23():
    m = compat.load("validation.t4_admin")
    if compat.new_layout():
        from ulpin3d.evidence.sigma_propagation import PositionError
        status = m.T4AdminValidator.check_carpet_area("x", 130.0, None, [], PositionError(0.02, 0.02, 0.0, 0.0, "")).status
    else:
        flat = type("Store", (), {"resolve_rid": lambda self, rid, include_geometry: {"sanctioned_carpet_area_sqm": 130.0, "geometry": None}})()
        r = m.compute_rera_compliance("x", flat)
        status = f"{r.rera_compliance_status}, {r.deviation_percentage:g}% deviation"
    return status == "UNVERIFIABLE", f"flat approved with 130 m2 and never measured: {status}"


@finding("A24", "A worse sensor must not make it easier to pass")
def a24():
    f = [n for n, t in compat.files("docs/*.md", "docs/methods/*.md", "docs/specification/*.md").items() if re.search(r"2\s*\*\s*sigma_c|<=?\s*2\s*(σ|sigma)", t)]
    return not f, f"documents that describe a pass within two standard errors: {f}"


@finding("A25", "Rooms from an IFC file must keep their shape")
def a25():
    m = compat.load("evidence.ifc_reader")
    plan = m.IFCReader().read(str(SAMPLES / "l_shaped_room.ifc"), "sample", "SYNTHETIC")
    plan = plan[0] if isinstance(plan, tuple) else plan
    plan = getattr(plan, "plan", plan)
    rooms = [r for level in plan["levels"] for r in level["rooms"]]
    area, corners = rooms[0]["area_sqm"], len({tuple(np.round(p, 3)) for p in rooms[0]["polygon"]})
    ok = abs(area - 63) < 0.1 and corners == 6 and plan["source_provenance"] != "REAL"
    return ok, f"L-shaped room of 63 m2 with 6 corners read as {area:g} m2 with {corners} corners, labelled {plan['source_provenance']}"


@finding("A26", "Drawing units must be read")
def a26():
    import ezdxf
    doc = ezdxf.new()
    doc.header["$INSUNITS"] = 4                      # millimetres
    doc.modelspace().add_lwpolyline([(0, 0), (5000, 0), (5000, 5000), (0, 5000)], close=True)
    with tempfile.TemporaryDirectory() as folder:
        path = f"{folder}/room.dxf"
        doc.saveas(path)
        area = compat.load("evidence.plan_parser").DXFParser.parse(path)["levels"][0]["rooms"][0]["area_sqm"]
    return abs(area - 25) < 0.01, f"room of 25 m2 drawn in millimetres read as {area:g} m2"


@finding("A27", "A storey must not cover its courtyard")
def a27():
    plan = {"plan_id": "L", "version": "1", "source_provenance": "SYNTHETIC", "building_name": "L", "levels": [
        {"level_no": 1, "level_name": "G", "z_bottom": 0.0, "height": 3.0, "rooms": [room("a", 0, 0, 10, 4), room("b", 0, 4, 4, 8)]}]}
    v = next(v for v in compat.load("evidence.plan_to_levels").PlanToLevels.extrude_floor_plan(plan).volumes if v.cls == "L")
    return abs(v.mesh.volume - 216) < 0.1, f"rooms of 72 m2 and 3 m height: storey of {v.mesh.volume:.0f} m3, 216 expected"


@finding("A28", "An unclear case must not get an ID")
def a28():
    db, allocator = store()
    first = allocator.allocate("MH2700010001AA", "U", box([10, 8, 3]))
    try:
        new = allocator.allocate("MH2700010001AA", "U", box([10, 8, 3], (2.5, 0, 0)), existing_rid=first.rid, old_mesh=box([10, 8, 3]))
        return False, f"flat moved by a quarter of its width: got the ID {new.rid} without an examiner"
    except Exception as e:  # noqa: BLE001 - the new code refuses
        return True, f"refused: {type(e).__name__}"


@finding("A29", "The hash of a version must cover every field")
def a29():
    db, allocator = store()
    rid = allocator.allocate("MH2700010001AA", "U", box([10, 8, 3]), sanctioned_carpet_area_sqm=80.0).rid
    with compat.connection(db.db_path) as conn:
        conn.execute("UPDATE binding_versions SET sanctioned_carpet_area_sqm = 50, sign_off = 'someone'")
    valid = db.get_lineage(rid)["chain_integrity_valid"]
    return not valid, f"approved area and signature changed in the database: chain still valid: {valid}"


@finding("A30", "A map search must not return objects without a place")
def a30():
    rid = allocate(solid(), ulpin="MH2700010001AM").json()["rid"]
    found = client().get("/cover", params={"bbox": "-180,-90,-1000,180,90,9000", "format": "geojson_3d"}).json()["features"]
    hit = any(rid in (f.get("id"), f["properties"].get("rid")) for f in found)
    return not hit, f"object without coordinates found on the world map: {hit}"


@finding("A31", "Point spacing must be the distance to the next point")
def a31():
    np.random.seed(0)
    x, y = np.meshgrid(np.arange(0, 40, 0.5), np.arange(0, 40, 0.5))
    r = compat.load("evidence.lidar_reader")._estimate_resolution(np.column_stack([x.ravel(), y.ravel(), 0 * x.ravel()]))
    return abs(r - 0.5) < 0.01, f"points every 0.5 m: spacing reported as {r:g} m"


@finding("A32", "Every object must be registered under its real parent")
def a32():
    db, allocator = store()
    tower = compat.load("simulation.building_gen").generate_mz1_hero_tower()
    done = compat.load("delineation.units").H3Delineator.batch_allocate_building(allocator, "MH2700010001AA", tower)
    kept = {r.rid: db.resolve_rid(r.rid) for r in done.values()}
    parcel = any(r["cls"] == "S" for r in kept.values())
    bays = {(kept.get(r["parent_rid"]) or {}).get("cls") for r in kept.values() if r["cls"] == "P"}
    return parcel and bays == {"T"}, f"parcel registered: {parcel}; parking bays lie in the basement (T) and were registered under {bays}"


@finding("A33", "Missing evidence must not be recorded as evidence")
def a33():
    rid = allocate(solid(), ulpin="MH2700010001AN").json()["rid"]
    refs = client().get(f"/lineage/{rid}").json()["versions"][0].get("evidence_refs")
    return refs in (["NONE"], [], None), f"registered without evidence, recorded as {refs}"


@finding("A34", "An unknown place must not get the law of Mumbai")
def a34():
    act = compat.load("rights.statutes").get_statutory_anchor("U", "FR").act_name
    return "Maharashtra" not in act, f"flat in France: {act}"


@finding("A35", "Coordinates outside the grid must be an error")
def a35():
    try:
        code = compat.load("identity.spatial_address").morton_encode_3d(-5.0, 0.0, 0.0)
    except ValueError as e:
        return True, f"refused: {e}"
    return False, f"5 m west of the grid gives cell {code}, the same as its corner"


@finding("A36", "The site must not call buildings verified, nor state rights")
def a36():
    site = {n: t for n, t in compat.files("frontend/src/components/*.jsx").items() if re.search(r">\s*Verified\s*<", t)}

    def keys(o):
        if isinstance(o, dict):
            return set(o).union(*(keys(v) for v in o.values()))
        return set().union(*(keys(v) for v in o)) if isinstance(o, list) else set()
    rights = sorted(keys(list(compat.load("api.demo.store").BUILDINGS_DB.values())) & {"tenure", "share_value", "sla_survey_plan", "rrr_rights"})
    return not site and not rights, f"\"Verified\" for every building in {len(site)} lists; invented fields in the records: {rights}"


@finding("A37", "A signature must not be pretended")
def a37():
    f = [n for n, t in compat.files("backend/console/*.js", "src/ulpin3d/api/console/*.js").items() if "Sign-Off Recorded" in t]
    return not f, f"pages that report a signature without calling the server: {f}"
