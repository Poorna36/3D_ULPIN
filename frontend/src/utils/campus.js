// The other buildings of a campus, seen from one of them: their real outlines, turned and moved so that the building you are in lies
// on its own floor plate (x to the right along its long side, z towards you).
import { OUTLINES, default as BUILDINGS } from '../mock/dsce_buildings.js';

export function neighboursOf(building) {
  if (building?.city !== 'dsce' || !building.footprint || !building.plate) return [];
  const kx = 111320 * Math.cos((building.lat * Math.PI) / 180);
  const ky = 110574;
  const n = building.footprint.length;
  const lon0 = building.footprint.reduce((s, p) => s + p[0], 0) / n;
  const lat0 = building.footprint.reduce((s, p) => s + p[1], 0) / n;
  const turn = (building.plate.bearing * Math.PI) / 180;
  const [sin, cos] = [Math.sin(turn), Math.cos(turn)];
  const place = ([lon, lat]) => {
    const east = (lon - lon0) * kx;
    const north = (lat - lat0) * ky;
    return [east * sin + north * cos, east * cos - north * sin];
  };
  return [...OUTLINES, ...BUILDINGS.filter((b) => b.building_id !== building.building_id)]
    .map((b) => ({ name: b.name, height: b.height, ring: b.footprint.map(place) }));
}
