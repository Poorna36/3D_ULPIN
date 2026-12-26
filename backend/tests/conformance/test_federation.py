"""Two state offices that survey the same flat compute the same natural key without talking to each other."""
import trimesh

from ulpin3d.identity.allocator import ULPIN3DAllocator
from ulpin3d.identity.registry import RegistryStore

FLAT = trimesh.creation.box(extents=[10.0, 12.0, 3.0])
MUMBAI, BENGALURU = (72.8250, 18.9925, 8.5), (77.5946, 12.9716, 920.5)


def office(tmp_path, name):
    return ULPIN3DAllocator(RegistryStore(str(tmp_path / f"{name}.db")))


def test_same_place_gives_the_same_key_in_every_office(tmp_path):
    a = office(tmp_path, "mh").allocate("MH2700010001AA", "U", FLAT, issuer_node_id="MH", geo_anchor=MUMBAI)
    b = office(tmp_path, "ka").allocate("KA2900010001BB", "U", FLAT, issuer_node_id="KA", geo_anchor=MUMBAI)
    assert a.rid[:14] == "MH2700010001AA" and b.rid[:14] == "KA2900010001BB"        # IDs are issued, so they differ
    assert (a.nk_digest, a.nk_locator) == (b.nk_digest, b.nk_locator)                # keys are computed, so they agree


def test_the_same_shape_in_another_place_gets_another_key(tmp_path):
    a = office(tmp_path, "mh").allocate("MH2700010001AA", "U", FLAT, geo_anchor=MUMBAI)
    b = office(tmp_path, "ka").allocate("KA2900010001BB", "U", FLAT, geo_anchor=BENGALURU)
    assert a.nk_digest != b.nk_digest and a.nk_locator != b.nk_locator


def test_a_shape_without_a_place_is_only_known_inside_its_building(tmp_path):
    allocator = office(tmp_path, "one")
    a = allocator.allocate("MH2700010001AA", "U", FLAT, bld_seq="B0001")
    b = allocator.allocate("MH2700010001AA", "U", FLAT, bld_seq="B0002")
    assert a.nk_digest != b.nk_digest
