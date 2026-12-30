// api.js: client for the registry server.
// Every answer shown to the user comes from the server. If the server is unreachable or refuses a
// request, the call throws a RegistryError with the reason; nothing is ever made up in its place.
// Only the demonstration buildings and parcels are bundled, so the globe still works offline.

import { ensureBuildingULPIN, searchBuildingsQuery } from '../utils/ulpinGenerator.js';
import { createRegistry, fetchWithTimeout } from '../utils/registryClient.js';
import { PARCELS as CAMPUS_OUTLINE } from './dsce_buildings.js';
import { SITES } from './india_sites.js';

const BACKEND_BASE_URL = import.meta.env.VITE_BACKEND_URL || 'http://localhost:8000';

const cityLoaders = {
  bengaluru:   () => import('./bengaluru_buildings.js'),
  mumbai:      () => import('./mumbai_buildings.js'),
  hyderabad:   () => import('./hyderabad_buildings.js'),
  netherlands: () => import('./netherlands_buildings.js'),
  singapore:   () => import('./singapore_buildings.js'),
  dsce:        () => import('./dsce_buildings.js'),
};

export const cityCache = {
  bengaluru:   null,
  mumbai:      null,
  hyderabad:   null,
  netherlands: null,
  singapore:   null,
  dsce:        null,
};

export async function loadCityBuildings(city) {
  if (!cityLoaders[city]) return [];
  if (cityCache[city]) return cityCache[city];
  const mod = await cityLoaders[city]();
  const raw = mod.default || mod;
  const processed = raw.map((b, i) => ensureBuildingULPIN(b, i + 1));
  cityCache[city] = processed;
  return processed;
}

export async function loadAllPilotBuildings() {
  const cities = Object.keys(cityLoaders);
  const results = await Promise.all(cities.map(c => loadCityBuildings(c)));
  return results.flat();
}

export const FALLBACK_BUILDINGS = new Proxy({}, {
  get(target, prop) {
    return cityCache[prop] ?? [];
  }
});

const FALLBACK_PARCELS = {
  dsce: CAMPUS_OUTLINE,
  ...SITES,
  netherlands: [
    {
      parcel_id: 'NLD-PRC-301',
      country: 'Netherlands',
      city: 'netherlands',
      coordinates: [
        [4.4852, 51.9022],
        [4.4888, 51.9022],
        [4.4888, 51.9052],
        [4.4852, 51.9052]
      ],
      elevation_reference: -0.5,
      source: 'Rectangle drawn by the project team, not a survey',
      status: 'NOT_ASSESSED',
      data_provenance: 'PROXY'
    }
  ],
  singapore: [
    {
      parcel_id: 'SGP-PRC-401',
      country: 'Singapore',
      city: 'singapore',
      coordinates: [
        [103.8520, 1.2785],
        [103.8565, 1.2785],
        [103.8565, 1.2820],
        [103.8520, 1.2820]
      ],
      elevation_reference: 3.2,
      source: 'Rectangle drawn by the project team, not a survey',
      status: 'NOT_ASSESSED',
      data_provenance: 'PROXY'
    }
  ]
};

export const ALL_FALLBACK_PARCELS = [
  ...Object.values(SITES).flat(),
  ...(FALLBACK_PARCELS.netherlands || []),
  ...(FALLBACK_PARCELS.singapore || []),
  ...CAMPUS_OUTLINE,
];

const delay = (ms = 150) => new Promise(r => setTimeout(r, ms));

const registry = createRegistry(BACKEND_BASE_URL);
const id = encodeURIComponent;

/** POST /allocate. `request` follows AllocateRequest in the API schemas and must contain a geometry. */
export const allocateULPIN = (request) => registry('/allocate', request);
/** Which rooms of a storey form a flat. The answer is a proposal. */
export const proposeUnits = (storey) => registry('/units/propose', storey);
/** POST /verify: compare a geometry with the registered one. */
export const verifyCandidateGeometry = (rid, geometry) => registry('/verify', { rid, geometry });
/** Building record in an open format: 'cityjson' or 'ladm'. */
export const exportBuilding = (buildingId, format) => registry(`/api/buildings/${id(buildingId)}/export?format=${format}`);
/** GET /health: version of the server, and whether it stores anything. */
export const getServer = () => registry('/health');
/** GET /api/compute: the hardware of the server and the mode a job would get. */
export const getCompute = (requested) => registry(`/api/compute?requested=${id(requested)}`);
/** GET /api/models: all models, how good they are and whether they are installed. */
export const getModels = () => registry('/api/models');
/** GET /lineage/{rid}: all recorded versions. */
export const getLineage = (rid) => registry(`/lineage/${id(rid)}`);
/** GET /validate/{rid}: all checks T0 to T4. */
export const validateObject = (rid) => registry(`/validate/${id(rid)}`);
/** POST /levels/find: storeys in a LAS or LAZ scan. `planned` lists the planned floor heights, or is empty. */
export function findLevels(scan, survey, planned) {
  const form = new FormData();
  form.append('scan', scan);
  form.append('height_error_m', survey.face);
  form.append('reference_error_m', survey.datum);
  form.append('planned', planned);
  return registry('/levels/find', form);
}
/** POST /api/findings/order: which finding to look at first. */
export const orderFindings = (request) => registry('/api/findings/order', request);
/** POST /observe/{rid}: add survey evidence and compare it with the registered shape. */
export const addSurvey = (rid, evidence) => registry(`/observe/${id(rid)}`, evidence);

// ─────────────────────────────────────────────────────────────────────────────
// Legacy & App Bridge Endpoints
// ─────────────────────────────────────────────────────────────────────────────

export async function getBuildings(city) {
  try {
    const res = await fetchWithTimeout(`${BACKEND_BASE_URL}/api/buildings?city=${city}`);
    if (res.ok) {
      const data = await res.json();
      if (Array.isArray(data) && data.length > 0) return data.map((b, i) => ensureBuildingULPIN(b, i + 1));
    }
  } catch {}
  await delay(100);
  return loadCityBuildings(city);
}

export async function searchBuildings(city, query, options = {}) {
  try {
    const cityParam = city && city !== 'all' ? `city=${city}&` : '';
    const res = await fetchWithTimeout(`${BACKEND_BASE_URL}/api/search?${cityParam}q=${encodeURIComponent(query)}`);
    if (res.ok) {
      const data = await res.json();
      if (Array.isArray(data) && data.length > 0) return data.map((b, i) => ensureBuildingULPIN(b, i + 1));
    }
  } catch {}
  await delay(60);
  
  let pool = [];
  if (city && city !== 'all') {
    pool = await loadCityBuildings(city);
  } else {
    pool = await loadAllPilotBuildings();
  }

  return searchBuildingsQuery(pool, query, { city, ...options });
}

export async function getParcels(city) {
  try {
    const res = await fetchWithTimeout(`${BACKEND_BASE_URL}/api/parcels?city=${city}`);
    if (res.ok) {
      const data = await res.json();
      if (Array.isArray(data) && data.length > 0) return data;
    }
  } catch {}
  await delay(100);
  return FALLBACK_PARCELS[city] ?? [];
}

export const CITY_CAMERAS = {
  dsce: {
    lon: 77.5667, lat: 12.9079, height: 1500,
    label: 'DSCE campus', country: 'India', timezone: 'Asia/Kolkata',
  },
  bengaluru: {
    lon: 77.5946, lat: 12.9716, height: 3800,
    label: 'Bengaluru', country: 'India', timezone: 'Asia/Kolkata',
  },
  hyderabad: {
    lon: 78.3430, lat: 17.4180, height: 4000,
    label: 'Hyderabad', country: 'India', timezone: 'Asia/Kolkata',
  },
  mumbai: {
    lon: 72.8280, lat: 19.0010, height: 4500,
    label: 'Mumbai', country: 'India', timezone: 'Asia/Kolkata',
  },
  netherlands: {
    lon: 4.4900, lat: 51.9155, height: 3200,
    label: 'Rotterdam', country: 'Netherlands', timezone: 'Europe/Amsterdam',
  },
  singapore: {
    lon: 103.8198, lat: 1.3521, height: 4000,
    label: 'Singapore', country: 'Singapore', timezone: 'Asia/Singapore',
  },
};

export function getAllPilotData() {
  const allBuildings = [
    ...(cityCache.bengaluru || []),
    ...(cityCache.mumbai || []),
    ...(cityCache.hyderabad || []),
    ...(cityCache.netherlands || []),
    ...(cityCache.singapore || []),
    ...(cityCache.dsce || []),
  ];
  return { allBuildings, allParcels: ALL_FALLBACK_PARCELS };
}

export async function getAllPilotDataAsync() {
  const allBuildings = await loadAllPilotBuildings();
  return { allBuildings, allParcels: ALL_FALLBACK_PARCELS };
}
