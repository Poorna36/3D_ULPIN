"""Request and answer formats of the API (docs/specification/api.md on the branch papers-and-docs)."""
from typing import List, Optional, Dict, Any, Literal, Union
from pydantic import BaseModel, Field, model_validator


PropertyClass = Literal["S", "B", "L", "U", "C", "P", "A", "T", "E", "I"]
DataProvenance = Literal["REAL", "PROXY", "SYNTHETIC", "REAL-FOREIGN", "REAL-OWN"]
BoundaryConvention = Literal["INNER_FACE", "WALL_CENTRE", "OUTER_FACE"]
ICTResultType = Literal["NEW", "CONTINUE", "SPLIT", "MERGE", "AMBIGUOUS"]
ValidationStatus = Literal["PASS", "WARN", "FAIL", "UNVERIFIABLE"]
StoredStatus = Literal["PASS", "WARN", "FAIL", "UNVERIFIABLE", "NOT_ASSESSED"]
VerifyResultType = Literal["MATCH", "DRIFT", "NOT_SAME", "UNVERIFIABLE"]
EvidenceClass = Literal["E1", "E2", "E3", "E4", "E5"]
HeightReference = Literal["MSL", "ELLIPSOID", "GROUND", "UNKNOWN"]


class StatutoryAnchorModel(BaseModel):
    act_name: str
    section: str
    statutory_basis: str
    citation: str
    notes: Optional[str] = ""
    source: Optional[str] = ""
    checked_on: Optional[str] = ""


class GeometryModel(BaseModel):
    """A closed solid: either triangles (`vertices` and `faces`) or an axis-parallel box (`extents`).

    x and y are metres east and north of the map anchor; z is an absolute height in metres.
    """
    type: Literal["Solid"] = "Solid"
    vertices: Optional[List[List[float]]] = Field(None, description="Corner points [x, y, z] in metres")
    faces: Optional[List[List[int]]] = Field(None, description="Triangles as indices of three corner points")
    extents: Optional[List[float]] = Field(None, description="Size [x, y, z] of a box centred on the origin, in metres")

    @model_validator(mode="after")
    def _is_a_shape(self) -> "GeometryModel":
        if self.vertices is not None and self.faces is not None:
            if any(len(v) != 3 for v in self.vertices) or any(len(f) != 3 for f in self.faces):
                raise ValueError("every vertex needs three coordinates and every face three indices")
            if any(not 0 <= i < len(self.vertices) for f in self.faces for i in f):
                raise ValueError("a face refers to a vertex that does not exist")
            if len(self.faces) < 4:
                raise ValueError("a closed solid needs at least four triangles")
        elif self.extents is not None:
            if len(self.extents) != 3 or min(self.extents) <= 0:
                raise ValueError("extents must be three positive lengths")
        else:
            raise ValueError("give a solid as vertices and faces, or a box as extents")
        return self


class PositionErrorModel(BaseModel):
    """Standard errors in metres. Leave out what is not known: an unknown error never leads to a pass."""
    xy: Optional[float] = Field(None, ge=0, description="Error of a single wall")
    z: Optional[float] = Field(None, ge=0, description="Error of a single floor")
    datum_xy: Optional[float] = Field(None, ge=0, description="Error that shifts the whole survey sideways")
    datum_z: Optional[float] = Field(None, ge=0, description="Error of the height reference")
    source: str = Field("", max_length=200, description="Name of the survey. Objects of one survey share its shift")


class AllocateRequest(BaseModel):
    parent_ulpin: str = Field(..., description="14-char ULPIN, real or PROXY")
    building_seq: str = Field("B0000", description="B + 4 Crockford base-32 chars")
    cls: PropertyClass = Field(..., description="Property class enum: S|B|L|U|C|P|A|T|E|I")
    geometry: GeometryModel = Field(..., description="3D polyhedral surface or solid geometry")
    evidence_refs: List[str] = Field(default_factory=list)
    plan_version: str = Field("1.0")
    data_provenance: DataProvenance = Field("SYNTHETIC")
    position_error: Optional[PositionErrorModel] = Field(None, description="Error of the geometry. SYNTHETIC shapes are exact")
    height_reference: HeightReference = Field("UNKNOWN", description="What the heights refer to")
    boundary_convention: BoundaryConvention = Field("INNER_FACE")
    parent_rid: Optional[str] = None
    spans: Optional[List[str]] = None
    issuer_node_id: str = Field("MH")
    jurisdiction: Optional[str] = Field("IN_MH", description="IN_MH, IN_KA, SG, or SANDBOX")
    legacy_system: Optional[str] = Field(None, description="Legacy identifier system (CTS, e-PID, UPOR, e-Aasthi)")
    legacy_value: Optional[str] = Field(None, description="Legacy parcel or property card identifier value")
    sanctioned_carpet_area_sqm: Optional[float] = Field(None, gt=0, description="Approved carpet area (RERA Act, s. 2(k))")
    private_area_sqm: Optional[float] = Field(None, gt=0, description="Private area (Karnataka Act 45 of 2026, s. 2(cc))")
    geo_anchor: Optional[List[float]] = Field(
        None, min_length=3, max_length=3,
        description="Place on the map: [longitude, latitude, ground height]. Without it the object cannot be found "
                    "by a map search and is compared only with objects of its own building.")


    proposed_by: Literal["person", "plan", "model"] = Field("person", description="Where the shape comes from")
    approved_by: Optional[str] = Field(None, max_length=80, description="Who takes responsibility. Needed when a model proposed the shape")


class AllocateResponse(BaseModel):
    rid: str
    public_id: str = Field(..., description="The name to show in public. It says nothing about the parcel or the place")
    nk_digest: str
    nk_locator: str
    ict_result: ICTResultType
    binding_record_hash: str
    version: int = 1


class CurrentNK(BaseModel):
    digest: Optional[str] = None
    locator: Optional[str] = None
    version: int = 1


class LegacyId(BaseModel):
    id_system: str
    legacy_value: str


class PublicResponse(BaseModel):
    public_id: str
    kind: str
    status: str
    issued_by: str
    issued_on: str
    data_provenance: str
    note: str = "A proposed ID, not an official ULPIN. It says nothing about ownership."


class ResolveResponse(BaseModel):
    rid: str
    public_id: Optional[str] = None
    cls: str
    status: str
    parent_rid: Optional[str] = None
    parent_ulpin: Optional[str] = None
    current_nk: CurrentNK
    current_parcel_ulpin: Optional[str] = None
    data_provenance: str
    legal_basis_status: str
    jurisdiction: str = "IN_MH"
    statutory_anchor: Optional[StatutoryAnchorModel] = None
    sanctioned_carpet_area_sqm: Optional[float] = None
    legacy_ids: List[LegacyId] = Field(default_factory=list)
    spans: List[str] = Field(default_factory=list)
    geometry: Optional[Dict[str, Any]] = None
    issuer_node_id: str


class VerifyRequest(BaseModel):
    rid: str
    geometry: GeometryModel
    geo_anchor: Optional[List[float]] = Field(None, min_length=3, max_length=3,
                                              description="Anchor of the candidate. Default: the registered anchor")


class VerifyResponse(BaseModel):
    result: VerifyResultType
    reason: str
    computed_digest: Optional[str] = None
    registered_digest: Optional[str] = None
    iou3d: Optional[float] = Field(None, description="Shared volume divided by joint volume")
    centroid_shift_m: Optional[float] = None
    key_margin_m: Optional[float] = Field(None, description="How far each corner may move before the key changes, as long as the survey finds the same corners")


class ObserveRequest(BaseModel):
    """What a survey saw of a registered object."""
    evidence_class: EvidenceClass = Field(..., description="E1 aerial, E2 facade, E3 indoor or street scan, E4 as-built drawing, E5 underground")
    source: str = Field(..., min_length=3, max_length=200, description="Which survey, by whom and when")
    geometry: GeometryModel
    position_error: PositionErrorModel
    data_provenance: DataProvenance
    geo_anchor: Optional[List[float]] = Field(None, min_length=3, max_length=3,
                                              description="Anchor of the survey. Default: the registered anchor")


class ObserveResponse(BaseModel):
    observation_id: int
    rid: str
    tier_result: "TierResult"


class VersionRecord(BaseModel):
    version: int
    nk_digest: str
    timestamp: str
    evidence_refs: List[str] = Field(default_factory=list)
    plan_version: str
    prev_hash: str
    record_hash: str
    sign_off: Optional[Dict[str, str]] = None


class LineageEdge(BaseModel):
    type: str  # SUPERSEDES|SPLIT_FROM|MERGED_FROM|DEMOLISHED
    from_rid: str
    to_rid: str
    timestamp: str


class LineageResponse(BaseModel):
    rid: str
    chain_valid: bool = Field(..., description="Every stored version still matches its hash")
    versions: List[VersionRecord]
    lineage_edges: List[LineageEdge] = Field(default_factory=list)


class CoverFeature(BaseModel):
    rid: str
    cls: str
    data_provenance: str
    validation_status: StoredStatus
    legal_basis_status: str


class GeoJSON3DProperties(BaseModel):
    rid: str
    cls: str
    data_provenance: str
    validation_status: StoredStatus = Field(..., description="Last stored result, or NOT_ASSESSED")
    height: float = Field(..., description="Bottom of the object in metres, in its own height reference")
    extrudedHeight: float = Field(..., description="Top of the object in metres, in its own height reference")
    fill_color: str
    outline_color: str = "#FFFFFF"
    fill_opacity: float = 0.85
    jurisdiction: str
    legal_basis_status: str


class GeoJSON3DFeature(BaseModel):
    type: Literal["Feature"] = "Feature"
    properties: GeoJSON3DProperties
    geometry: Dict[str, Any]


class CoverResponse(BaseModel):
    type: str = "FeatureCollection"
    features: List[Union[CoverFeature, GeoJSON3DFeature]]
    total_count: int


class TierResult(BaseModel):
    tier: str
    status: ValidationStatus
    findings: List[Dict[str, Any]] = Field(default_factory=list)


class EvidenceSufficiency(BaseModel):
    available: List[str] = Field(default_factory=list)
    required_for_full_pass: List[str] = Field(default_factory=list)
    unverifiable_checks: List[str] = Field(default_factory=list)


class FindingFacts(BaseModel):
    """What the order of findings depends on, and what a decision is stored with."""
    tier: Literal["T0", "T1", "T2", "T3", "T4"]
    predicate: str = Field("", max_length=80)
    status: ValidationStatus
    magnitude: float = 0.0
    limit: Optional[float] = None
    sigma: Optional[float] = Field(None, ge=0)
    probability: Optional[float] = Field(None, ge=0, le=1)


class OpenFinding(FindingFacts):
    finding_id: str = Field(..., min_length=1, max_length=200)


class OrderRequest(BaseModel):
    findings: List[OpenFinding] = Field(..., max_length=2000)


class OrderResponse(BaseModel):
    """A suggestion where to look first. It changes no verdict."""
    finding_ids: List[str]
    learned: bool = Field(..., description="False: sorted by severity. True: learned from the decisions of examiners")
    decisions: int = Field(..., description="Decisions that can be learned from")
    decisions_needed: int


class FoundLevel(BaseModel):
    z: float = Field(..., description="Height in the coordinates of the scan, in metres")
    sigma: Optional[float] = Field(None, description="Standard error in metres. Empty when it is not known, and then nothing can be proven")
    n_points: int
    coverage: float = Field(..., description="Share of the scanned area, seen from above")
    kind: Literal["floor", "other"] = Field(..., description="other: a ceiling, tables or the roof")


class LevelsResponse(BaseModel):
    """Storeys found in a scan. Nothing is stored."""
    floors: Optional[int] = Field(None, description="Empty when the scan cannot tell")
    levels: List[FoundLevel]
    note: str
    tier_result: Optional[TierResult] = Field(None, description="Comparison with the planned floor heights (T3)")


class ValidateResponse(BaseModel):
    rid: str
    overall_status: ValidationStatus
    tier_results: List[TierResult]
    evidence_sufficiency: EvidenceSufficiency
    look_first: OrderResponse


# ------------------------------------------------------------------ rooms to flats
class RoomModel(BaseModel):
    room_id: str = Field(..., max_length=80)
    polygon: List[List[float]] = Field(..., min_length=3, max_length=500, description="Corners in metres, along the inner faces of the walls")
    label: Optional[str] = Field(None, max_length=80, description="What the plan calls the room, for example Kitchen")
    assigned_unit: Optional[str] = Field(None, max_length=80, description="Flat of the room, when the plan names it")


class StoreyRequest(BaseModel):
    rooms: List[RoomModel] = Field(..., min_length=1, max_length=500)
    doors: Optional[List[List[List[float]]]] = Field(None, max_length=2000, description="Outlines of the door openings. Leave out when the plan shows none")
    level_no: int = 1
    z_bottom: float = 0.0
    height: float = Field(3.0, gt=0, le=30)


class ProposedUnitModel(BaseModel):
    unit_id: str
    kind: Literal["U", "C"] = Field(..., description="U: flat. C: common area")
    rooms: List[str]
    outline: List[List[float]]
    floor_area_m2: float
    proposed_by: Literal["plan", "model"]
    confidence: Optional[float] = Field(None, description="How often such a proposal was exactly right. Empty when the plan names the flat, or when this kind of plan was never measured")
    geometry: GeometryModel


class ProposeResponse(BaseModel):
    units: List[ProposedUnitModel]
    needs_approval: bool
    note: str
