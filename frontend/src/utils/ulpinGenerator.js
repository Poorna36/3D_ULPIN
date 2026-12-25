/**
 * Prototype identifiers for buildings shown on the globe.
 *
 * Gives every building a well-formed prototype ID (with its check character) and a 3D grid address
 * computed from its position. These are proposals, not official ULPINs. The natural key is not
 * computed here: it belongs to a registered solid, so only the registry server can produce it.
 */

import {
  formatRID,
  verifyCheckSymbol,
  encodeMorton3D,
} from './grammar.js';

// City code mapping for ISO 3166-2 / Cadastral Prefix
export const CITY_PREFIXES = {
  bengaluru:   { code: 'IN-KA-BLR', name: 'Bengaluru',   state: 'KA', country: 'IN' },
  mumbai:      { code: 'IN-MH-MUM', name: 'Mumbai',      state: 'MH', country: 'IN' },
  netherlands: { code: 'NL-ZH-RTD', name: 'Rotterdam',   state: 'ZH', country: 'NL' },
  singapore:   { code: 'SG-SG-SIN', name: 'Singapore',   state: 'SG', country: 'SG' },
};

/**
 * Ensures any building object has a complete, valid 3D ULPIN identity.
 * Idempotent: preserves existing valid RIDs, generates canonical values where missing.
 */
export function ensureBuildingULPIN(building, fallbackIndex = 1) {
  if (!building) return building;

  const cityKey = (building.city || 'bengaluru').toLowerCase();
  const cityInfo = CITY_PREFIXES[cityKey] || {
    code: 'IN-GOI-CAD',
    name: 'Cadastre',
    state: 'IN',
    country: 'IN',
  };

  // 1. Parent parcel ULPIN (14 chars)
  let parentUlpin = building.parent_ulpin;
  if (!parentUlpin || typeof parentUlpin !== 'string' || parentUlpin.length < 8) {
    const parcelNum = String((fallbackIndex % 9000) + 100).padStart(4, '0');
    parentUlpin = `${cityInfo.code}-${parcelNum}`;
  }
  parentUlpin = parentUlpin.padEnd(14, '0').slice(0, 14).toUpperCase();

  // 2. Building sequence (5 chars: B0001, B0002...)
  let bldSeq = building.bld_seq;
  if (!bldSeq) {
    const rawNum = building.building_id?.match(/\d+/)?.[0] || String(fallbackIndex);
    bldSeq = `B${String(rawNum).slice(-4).padStart(4, '0')}`;
  }

  // 3. Object Class
  const isUnderground = Boolean(building.is_underground);
  const cls = isUnderground ? 'T' : (building.cls || 'B');

  // 4. Canonical 3D ULPIN (Layer 1 RID)
  let canonicalRid = building.canonical_rid;
  if (!canonicalRid || !verifyCheckSymbol(canonicalRid)) {
    canonicalRid = formatRID(parentUlpin, bldSeq, cls, '00001');
  }

  // 5. Centroid for spatial coordinates
  const lon = typeof building.lon === 'number' ? building.lon : 77.5946;
  const lat = typeof building.lat === 'number' ? building.lat : 12.9716;
  const height = Math.max(Math.abs(Number(building.height) || 30), 4);
  const groundElevation = Number(building.ground_elevation) || 0;

  // 6. 3D grid address of the building's middle point
  const sa = building.spatial_address || {
    morton_63: encodeMorton3D(lon, lat, groundElevation + height / 2),
    lod: building.lod || 'LOD2',
    epsg: 'EPSG:4979',
  };

  // 9. Floor Strata ULPINs
  const floors = (building.floors || []).map((f, fi) => {
    const floorSeq = String(fi + 1).padStart(5, '0');
    const floorUlpin = f.canonical_rid || f.ulpin || formatRID(parentUlpin, bldSeq, 'L', floorSeq);
    return {
      ...f,
      canonical_rid: floorUlpin,
      ulpin: floorUlpin,
      rid: floorUlpin,
      cls: 'L',
      level_index: f.level_index ?? fi,
      validation_status: f.status || 'NOT_ASSESSED',
    };
  });

  return {
    ...building,
    canonical_rid: canonicalRid,
    ulpin: canonicalRid,
    rid: canonicalRid,
    prototype_3d_id: building.prototype_3d_id || canonicalRid,
    parent_ulpin: parentUlpin,
    bld_seq: bldSeq,
    cls,
    natural_key: building.natural_key || null,
    spatial_address: sa,
    binding_record: building.binding_record || null,
    floors,
    height,
    floor_count: building.floor_count || Math.max(1, Math.round(height / 3.4)),
    validation_status: building.validation_status || 'NOT_ASSESSED',
  };
}

/**
 * Prototype ID, with check character, for one floor (class L)
 */
export function getFloorULPIN(building, floorIndex = 0) {
  if (!building) return 'IN-KA-BLR-0000-B0001-L00001-K';
  const cityKey = (building.city || 'bengaluru').toLowerCase();
  const cityInfo = CITY_PREFIXES[cityKey] || CITY_PREFIXES.bengaluru;

  let parentUlpin = building.parent_ulpin;
  if (!parentUlpin || typeof parentUlpin !== 'string' || parentUlpin.length < 8) {
    const rawNum = building.building_id?.match(/\d+/)?.[0] || '1';
    const parcelNum = String((Number(rawNum) % 9000) + 100).padStart(4, '0');
    parentUlpin = `${cityInfo.code}-${parcelNum}`;
  }
  parentUlpin = parentUlpin.padEnd(14, '0').slice(0, 14).toUpperCase();

  let bldSeq = building.bld_seq;
  if (!bldSeq) {
    const rawNum = building.building_id?.match(/\d+/)?.[0] || '1';
    bldSeq = `B${String(rawNum).slice(-4).padStart(4, '0')}`;
  }

  const floorSeq = String(Math.max(0, floorIndex) + 1).padStart(5, '0');
  return formatRID(parentUlpin, bldSeq, 'L', floorSeq);
}

/**
 * Searches a list of buildings using multi-field matching with scoring and filter chips.
 */
export function searchBuildingsQuery(buildings = [], query = '', options = {}) {
  if (!buildings || !buildings.length) return [];

  const {
    city = null,
    category = 'all',
    status = 'all',
    limit = 40,
  } = options;

  const rawQ = (query || '').trim().toLowerCase();

  return buildings
    .filter(b => {
      // 1. City filter
      if (city && city !== 'all' && b.city?.toLowerCase() !== city.toLowerCase()) {
        return false;
      }

      // 2. Status filter
      if (status && status !== 'all' && b.validation_status !== status) {
        return false;
      }

      // 3. Category filter
      if (category && category !== 'all') {
        const name = (b.name || '').toLowerCase();
        if (category === 'supertall' && !(b.height >= 100 || b.floor_count >= 30)) return false;
        if (category === 'underground' && !b.is_underground) return false;
        if (category === 'commercial' && !/commercial|office|tower|center|centre|trade/.test(name)) return false;
        if (category === 'tech' && !/tech|infosys|wipro|tcs|campus|park|ecospace|it/.test(name)) return false;
        if (category === 'financial' && !/bank|financial|capital|exchange|bkc|rbi|nse/.test(name)) return false;
      }

      // 4. Text query matching
      if (!rawQ) return true;

      // Numeric height/floor query syntax e.g. ">50m" or ">20f"
      const heightMatch = rawQ.match(/^>(\d+)(?:m)?$/);
      if (heightMatch) {
        return (b.height || 0) >= Number(heightMatch[1]);
      }
      const floorMatch = rawQ.match(/^>(\d+)(?:f)?$/);
      if (floorMatch) {
        return (b.floor_count || 0) >= Number(floorMatch[1]);
      }

      const name = (b.name || '').toLowerCase();
      const rid = (b.canonical_rid || '').toLowerCase();
      const parentUlpin = (b.parent_ulpin || '').toLowerCase();
      const bldId = (b.building_id || '').toLowerCase();
      const protoId = (b.prototype_3d_id || '').toLowerCase();
      const bCity = (b.city || '').toLowerCase();

      return (
        name.includes(rawQ) ||
        rid.includes(rawQ) ||
        parentUlpin.includes(rawQ) ||
        bldId.includes(rawQ) ||
        protoId.includes(rawQ) ||
        bCity.includes(rawQ)
      );
    })
    .sort((a, b) => {
      if (!rawQ) return (b.height || 0) - (a.height || 0);

      // Exact RID or name prefix matches sort highest
      const aName = (a.name || '').toLowerCase();
      const bName = (b.name || '').toLowerCase();
      const aRid = (a.canonical_rid || '').toLowerCase();
      const bRid = (b.canonical_rid || '').toLowerCase();

      const aExact = aName.startsWith(rawQ) || aRid.includes(rawQ);
      const bExact = bName.startsWith(rawQ) || bRid.includes(rawQ);

      if (aExact && !bExact) return -1;
      if (!aExact && bExact) return 1;

      return (b.height || 0) - (a.height || 0);
    })
    .slice(0, limit);
}
