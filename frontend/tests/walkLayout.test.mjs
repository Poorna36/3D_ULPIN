import { test } from 'node:test';
import assert from 'node:assert/strict';
import { buildFullFloorList, floorKind, getFloorRooms } from '../src/utils/floorLayouts.js';
import { verifyCheckSymbol } from '../src/utils/grammar.js';
import { ensureBuildingULPIN } from '../src/utils/ulpinGenerator.js';
import {
  plateOf, buildWalkLayout as build, collides, moveWithCollisions, isOpenRoom, isLiftCore, roomAt,
} from '../src/utils/walkLayout.js';

const BUILDINGS = [
  { building_id: 'B1', name: 'Karle Town Centre Tower 1', floor_count: 42, height: 150 },
  { building_id: 'B2', name: 'Prestige Tech Park Office', floor_count: 20, height: 80 },
  { building_id: 'B3', name: 'Ritz Carlton Hotel', floor_count: 25, height: 90 },
  { building_id: 'B4', name: 'Metro Station Complex', floor_count: 6, height: 30 },
  { building_id: 'B5', name: 'Bengaluru GPO Complex', floor_count: 3, height: 14 },
  // Records from open data say what the building is used for.
  { building_id: 'B6', name: 'World One', floor_count: 76, height: 280, use: 'homes' },
  { building_id: 'B7', name: 'Vamsiram SD Tech Park', floor_count: 32, height: 115.2, use: 'office' },
  { building_id: 'B8', name: 'The Leela', floor_count: 7, height: 25.2, use: 'hotel' },
  // College blocks take the size of their real outline: usual, narrow, deep and very long.
  ...[[30.9, 13.1], [28, 8.5], [58, 40], [86, 13], [16, 15]].map(([w, d], k) => (
    { building_id: `C${k}`, name: `College block ${w} x ${d}`, floor_count: 3, height: 10.8, use: 'college', plate: { w, d } })),
];
// The floor size of the building a list of rooms belongs to.
const plates = new WeakMap();
const buildWalkLayout = (rooms) => build(rooms, plates.get(rooms));

// Every floor of every sample building, as [name, floorIndex, rooms].
function allFloors() {
  const out = [];
  for (const b of BUILDINGS) {
    const floors = buildFullFloorList(b);
    floors.forEach((f, fi) => {
      const rooms = getFloorRooms(b, f, fi, floors.length);
      plates.set(rooms, plateOf(b));
      out.push([b.name, fi, rooms]);
    });
  }
  return out;
}

// Flood-fill the walkable grid from the spawn point.
function reachable(layout) {
  const step = 0.25;
  const nx = Math.ceil(layout.plate.w / step);
  const nz = Math.ceil(layout.plate.d / step);
  const seen = new Uint8Array(nx * nz);
  const sx = Math.floor(layout.spawn.x / step);
  const sz = Math.floor(layout.spawn.z / step);
  const q = [[sx, sz]];
  seen[sz * nx + sx] = 1;
  while (q.length) {
    const [cx, cz] = q.pop();
    for (const [dx, dz] of [[1, 0], [-1, 0], [0, 1], [0, -1]]) {
      const x = cx + dx; const z = cz + dz;
      if (x < 0 || z < 0 || x >= nx || z >= nz || seen[z * nx + x]) continue;
      if (collides(layout.colliders, (x + 0.5) * step, (z + 0.5) * step, 0.25)) continue;
      seen[z * nx + x] = 1;
      q.push([x, z]);
    }
  }
  return (x, z) => seen[Math.floor(z / step) * nx + Math.floor(x / step)] === 1;
}

test('spawn point is free and inside the plate', () => {
  for (const [name, fi, rooms] of allFloors()) {
    const l = buildWalkLayout(rooms);
    assert.ok(!collides(l.colliders, l.spawn.x, l.spawn.z), `${name} floor ${fi}`);
    assert.ok(l.spawn.x > 0 && l.spawn.x < l.plate.w && l.spawn.z > 0 && l.spawn.z < l.plate.d);
  }
});

test('every walled room has a door', () => {
  for (const [name, fi, rooms] of allFloors()) {
    const l = buildWalkLayout(rooms);
    rooms.forEach((r, i) => {
      if (isOpenRoom(r) || isLiftCore(r)) return;
      const big = r.w > 1.6 && r.d > 1.6;
      if (big) assert.ok(l.doors.some((d) => d.roomIndex === i), `${name} floor ${fi}: ${r.label}`);
    });
  }
});

test('you can walk from the spawn point into most rooms', () => {
  for (const [name, fi, rooms] of allFloors()) {
    const l = buildWalkLayout(rooms);
    const ok = reachable(l);
    const enterable = rooms
      .map((r, i) => [r, i])
      .filter(([r]) => !isLiftCore(r) && r.w > 2 && r.d > 2);
    const reached = enterable.filter(([, i]) => {
      const rc = l.rects[i];
      for (let x = rc.x0 + 0.3; x < rc.x1 - 0.3; x += 0.25) {
        for (let z = rc.z0 + 0.3; z < rc.z1 - 0.3; z += 0.25) {
          if (ok(x, z) && roomAt(l, x, z) === i) return true;
        }
      }
      return false;
    });
    assert.equal(reached.length, enterable.length,
      `${name} floor ${fi}: cannot reach ${enterable.filter((e) => !reached.includes(e)).map(([r]) => r.label).join(', ')}`);
  }
});

test('walls stop you and you slide along them', () => {
  const l = buildWalkLayout([{ x: 10, z: 10, w: 6, d: 6, label: 'Box', type: 'apt' }]);
  const w = l.walls.find((q) => q.z1 - q.z0 < 0.5); // a wall running along x
  const x = (w.x0 + w.x1) / 2;
  const z = w.z0 - 0.5;
  const [nx, nz] = moveWithCollisions(l.colliders, x, z, 0.3, 0.6);
  assert.ok(nz < w.z0, 'did not pass through the wall');
  assert.ok(nx > x, 'slid sideways');
});

test('every staircase can be walked onto and climbed to the top', async () => {
  const { atStairTop, isStair } = await import('../src/utils/walkLayout.js');
  let checked = 0;
  for (const [name, fi, rooms] of allFloors()) {
    const l = buildWalkLayout(rooms);
    const ok = reachable(l);
    rooms.forEach((r, i) => {
      if (!isStair(r)) return;
      const rc = l.rects[i];
      let top = false;
      for (let x = rc.x0; x < rc.x1; x += 0.1) {
        for (let z = rc.z0; z < rc.z1; z += 0.1) {
          if (ok(x, z) && atStairTop(l, x, z)) top = true;
        }
      }
      assert.ok(top, `${name} floor ${fi}: cannot reach the top of ${r.label}`);
      // Walk straight up the middle of the flight from the bottom tread.
      const along = rc.z1 - rc.z0 >= rc.x1 - rc.x0;
      let px = along ? (rc.x0 + rc.x1) / 2 : rc.x0 + 0.5;
      let pz = along ? rc.z0 + 0.5 : (rc.z0 + rc.z1) / 2;
      for (let k = 0; k < 400 && !atStairTop(l, px, pz); k++) {
        [px, pz] = moveWithCollisions(l.colliders, px, pz, along ? 0 : 0.05, along ? 0.05 : 0);
      }
      assert.ok(atStairTop(l, px, pz), `${name} floor ${fi}: ${r.label} flight is blocked at ${px.toFixed(2)},${pz.toFixed(2)}`);
      const st = l.stairs.find((s) => s.roomIndex === i);
      assert.ok(ok(st.entry.x, st.entry.z), `${name} floor ${fi}: arrival point of ${r.label} is boxed in`);
      checked++;
    });
  }
  assert.ok(checked > 10, `only ${checked} staircases checked`);
});

// ── Whole-floor audit ───────────────────────────────────────────────────
// Every distinct floor plan of every building in the app (plus extra floor
// types), checked cell by cell: anywhere you could stand must be reachable.
import { reachMap, subRoomAt, bedroomCount } from '../src/utils/walkLayout.js';

async function everyPlan() {
  const extraFloors = ['Basement Parking', 'Car Park', 'Mechanical Plant', 'Pool & Club', 'Sky Lounge', 'Observation Deck', 'Lobby'];
  const extra = ['Karle Town Centre Tower 1', 'Prestige Tech Park Office', 'Ritz Carlton Hotel', 'Metro Station Complex', 'Lodha Residences', 'Central Bank Headquarters']
    .map((name) => ({ building_id: `T-${name}`, name, floor_count: 30, height: 110, floors: extraFloors.map((label, k) => ({ level_index: k < 2 ? -(k + 1) : 3 + k * 3, label })) }));
  const cities = await Promise.all(['bengaluru', 'mumbai', 'netherlands', 'singapore', 'dsce']
    .map((c) => import(`../src/mock/${c}_buildings.js`).then((m) => m.default)));
  const plans = new Map();
  for (const b of [...cities.flat(), ...extra, ...BUILDINGS.filter((q) => q.use === 'college')]) {
    const floors = buildFullFloorList(b);
    floors.forEach((f, fi) => {
      const rooms = getFloorRooms(b, f, fi, floors.length);
      plates.set(rooms, plateOf(b));
      const key = JSON.stringify(rooms.map((r) => [r.x, r.z, r.w, r.d, r.type, r.label.replace(/\d+/g, '')]));
      if (!plans.has(key)) plans.set(key, { name: `${b.name} floor ${fi}`, rooms });
    });
  }
  return [...plans.values()];
}

test('no part of any floor is out of reach', async () => {
  const plans = await everyPlan();
  assert.ok(plans.length >= 8, `only ${plans.length} plans`);
  const G = 0.2;
  for (const { name, rooms } of plans) {
    const l = buildWalkLayout(rooms);
    const nx = Math.ceil(l.plate.w / G); const nz = Math.ceil(l.plate.d / G);
    const ok = reachMap(l.colliders, l.spawn, l.plate);
    // Standable cells (with a little margin, to ignore grid rounding at
    // wall faces) that the flood fill from the spawn point never reached.
    const bad = new Uint8Array(nx * nz);
    for (let gx = 0; gx < nx; gx++) {
      for (let gz = 0; gz < nz; gz++) {
        const x = (gx + 0.5) * G; const z = (gz + 0.5) * G;
        if (!collides(l.colliders, x, z, 0.31) && !ok(x, z)) bad[gz * nx + gx] = 1;
      }
    }
    for (let c = 0; c < bad.length; c++) {
      if (bad[c] !== 1) continue;
      const stack = [c]; bad[c] = 2; let n = 0;
      while (stack.length) {
        const q = stack.pop(); n++;
        const gx = q % nx; const gz = (q - gx) / nx;
        for (const [dx, dz] of [[1, 0], [-1, 0], [0, 1], [0, -1]]) {
          const ax = gx + dx; const az = gz + dz;
          if (ax < 0 || az < 0 || ax >= nx || az >= nz) continue;
          const k = az * nx + ax;
          if (bad[k] === 1) { bad[k] = 2; stack.push(k); }
        }
      }
      const gx = c % nx; const gz = (c - gx) / nx;
      assert.ok(n * G * G < 0.3, `${name}: ${(n * G * G).toFixed(1)} m² out of reach near (${(gx * G).toFixed(1)}, ${(gz * G).toFixed(1)})`);
    }
  }
});

test('flats are split into the rooms their names promise, all reachable', async () => {
  const plans = await everyPlan();
  let flats = 0;
  for (const { name, rooms } of plans) {
    const l = buildWalkLayout(rooms);
    const ok = reachMap(l.colliders, l.spawn, l.plate);
    l.rooms.forEach((room, i) => {
      if (room.type !== 'apt') return;
      const parts = l.subRooms.filter((q) => q.parent === i);
      if (!parts.length) return; // too small to split (gets simple furniture)
      flats++;
      const labels = parts.map((q) => q.label);
      const beds = labels.filter((t) => /bedroom/i.test(t)).length;
      assert.equal(beds, Math.max(1, bedroomCount(room)), `${name}: ${room.label} has ${labels.join(', ')}`);
      assert.ok(labels.includes('Kitchen') && labels.includes('Living / Dining') && labels.some((t) => /bathroom/i.test(t)), `${name}: ${room.label}`);
      parts.forEach((q) => {
        let reached = false;
        for (let x = q.x0 + 0.2; x < q.x1 - 0.2 && !reached; x += 0.2) {
          for (let z = q.z0 + 0.2; z < q.z1 - 0.2 && !reached; z += 0.2) {
            if (ok(x, z) && subRoomAt(l, x, z) === q) reached = true;
          }
        }
        assert.ok(reached, `${name}: cannot get into ${room.label} · ${q.label}`);
      });
    });
  }
  assert.ok(flats >= 5, `only ${flats} flats were split`);
});

test('hotel rooms get an ensuite', () => {
  const rooms = getFloorRooms({ building_id: 'H', name: 'Ritz Carlton Hotel', floor_count: 20 }, { label: 'Floor 5', level_index: 5 }, 5, 20);
  const l = buildWalkLayout(rooms);
  const hotelRooms = l.rooms.map((r, i) => [r, i]).filter(([r]) => r.type === 'room');
  assert.ok(hotelRooms.length >= 8);
  for (const [, i] of hotelRooms) {
    assert.deepEqual(l.subRooms.filter((q) => q.parent === i).map((q) => q.label).sort(), ['Bedroom', 'Ensuite']);
  }
});

// ── Walk to every room ──────────────────────────────────────────────────
// Plans a route on a grid, then walks it frame by frame (60 fps, 3.2 m/s)
// with the app's own movement code, into every room and every room of every
// flat, on every distinct floor plan.
test('a walker can get into every room on every floor', async () => {
  const { atStairTop, subRoomAt: _s } = await import('../src/utils/walkLayout.js');
  const G = 0.25;
  const plans = await everyPlan();
  let places = 0;
  for (const { name, rooms } of plans) {
    const l = buildWalkLayout(rooms);
    const nx = Math.ceil(l.plate.w / G); const nz = Math.ceil(l.plate.d / G);
    // Each cell is checked against the walls once and remembered: 1 free, 2 blocked.
    const known = new Uint8Array(nx * nz);
    const free = (x, z) => {
      if (x < 0 || z < 0 || x >= nx || z >= nz) return false;
      const k = z * nx + x;
      if (!known[k]) known[k] = collides(l.colliders, (x + 0.5) * G, (z + 0.5) * G) ? 2 : 1;
      return known[k] === 1;
    };
    const route = (from, to) => {
      const key = (x, z) => z * nx + x;
      const s = [Math.floor(from[0] / G), Math.floor(from[1] / G)];
      const t = [Math.floor(to[0] / G), Math.floor(to[1] / G)];
      const prev = new Int32Array(nx * nz).fill(-2); prev[key(...s)] = -1; const q = [s];
      for (let h = 0; h < q.length; h++) {
        const [x, z] = q[h];
        if (x === t[0] && z === t[1]) break;
        for (const [dx, dz] of [[1, 0], [-1, 0], [0, 1], [0, -1], [1, 1], [1, -1], [-1, 1], [-1, -1]]) {
          const ax = x + dx; const az = z + dz;
          if (!free(ax, az) || prev[key(ax, az)] !== -2 || (dx && dz && (!free(ax, z) || !free(x, az)))) continue;
          prev[key(ax, az)] = key(x, z); q.push([ax, az]);
        }
      }
      if (prev[key(...t)] === -2) return null;
      const path = []; let c = key(...t);
      while (c !== -1) { const x = c % nx; path.push([(x + 0.5) * G, ((c - x) / nx + 0.5) * G]); c = prev[c]; }
      return path.reverse();
    };
    const targets = [];
    l.rooms.forEach((r, i) => {
      if (isLiftCore(r) || l.subRooms.some((q) => q.parent === i)) return;
      targets.push({ label: r.label, ...l.rects[i], stair: r.type === 'stair' });
    });
    l.subRooms.forEach((q) => targets.push({ label: `${l.rooms[q.parent].label} · ${q.label}`, ...q }));
    let pos = [l.spawn.x, l.spawn.z];
    for (const t of targets) {
      places++;
      const cx = (t.x0 + t.x1) / 2; const cz = t.stair ? t.z0 + 0.6 : (t.z0 + t.z1) / 2;
      let goal = null; let best = Infinity;
      for (let x = t.x0 + 0.15; x < t.x1; x += 0.1) {
        for (let z = t.z0 + 0.15; z < t.z1; z += 0.1) {
          const d = Math.hypot(x - cx, z - cz);           // cheap, so it comes first
          if (d >= best || !free(Math.floor(x / G), Math.floor(z / G)) || collides(l.colliders, x, z) || (t.stair && atStairTop(l, x, z))) continue;
          best = d; goal = [x, z];
        }
      }
      assert.ok(goal, `${name}: ${t.label} has no floor to stand on`);
      const path = route(pos, goal);
      assert.ok(path, `${name}: no route to ${t.label}`);
      let i = 0;
      for (let f = 0; f < 3600 && Math.hypot(pos[0] - goal[0], pos[1] - goal[1]) >= 0.3; f++) {
        while (i < path.length - 1 && Math.hypot(pos[0] - path[i][0], pos[1] - path[i][1]) < 0.4) i++;
        const [tx, tz] = path[Math.min(i + 1, path.length - 1)];
        const d = Math.hypot(tx - pos[0], tz - pos[1]) || 1;
        pos = moveWithCollisions(l.colliders, pos[0], pos[1], ((tx - pos[0]) / d) * 3.2 / 60, ((tz - pos[1]) / d) * 3.2 / 60);
      }
      const inside = pos[0] > t.x0 && pos[0] < t.x1 && pos[1] > t.z0 && pos[1] < t.z1;
      assert.ok(inside, `${name}: walking to ${t.label} got stuck at ${pos[0].toFixed(2)}, ${pos[1].toFixed(2)}`);
    }
  }
  assert.ok(places > 100, `only ${places} places`);
});

test('pushing into a door jamb slides you into the doorway', () => {
  // A wall along x with a door gap from x = 4.45 to 5.55 at z = 5.
  const colliders = [{ x0: 0, x1: 4.45, z0: 4.94, z1: 5.06 }, { x0: 5.55, x1: 10, z0: 4.94, z1: 5.06 }];
  let p = [5.45, 4.4]; // slightly off-centre, heading straight through
  for (let f = 0; f < 60; f++) p = moveWithCollisions(colliders, p[0], p[1], 0, 0.05);
  assert.ok(p[1] > 5.4, `stuck at ${p[0].toFixed(2)}, ${p[1].toFixed(2)}`);
});

test('nobody lives in a basement, the lowest basement is not the ground floor, and a floor of flats is called residential', async () => {
  const cities = await Promise.all(['mumbai', 'bengaluru', 'hyderabad', 'netherlands', 'singapore'].map((c) => import(`../src/mock/${c}_buildings.js`)));
  let basements = 0;
  for (const b of cities.flatMap((c) => c.default).filter((x) => !x.is_underground)) {
    const floors = buildFullFloorList(b);
    floors.forEach((f, place) => {
      const kinds = new Set(getFloorRooms(b, f, place, floors.length).map((r) => r.type));
      const { type } = floorKind(b, f, place, floors.length);
      if (kinds.has('apt')) assert.equal(type, 'Residential', `${b.name}: ${f.label}`);
      if (f.level_index < 0) { basements++; assert.ok(kinds.has('parking') && !kinds.has('apt'), `${b.name}: ${f.label}`); assert.equal(type, 'Basement'); }
      if (f.level_index === 0) assert.equal(type, b.use === 'metro' ? 'Street Level' : 'Ground Floor', `${b.name}: ${f.label}`);
    });
  }
  assert.ok(basements >= 6, `only ${basements} basements`);
});

test('every floor of every building has an ID of its own, which names its building', async () => {
  const seen = new Map();
  for (const city of ['mumbai', 'bengaluru', 'hyderabad', 'netherlands', 'singapore', 'dsce']) {
    const { default: records } = await import(`../src/mock/${city}_buildings.js`);
    for (const [form, list] of [['raw', records], ['ready', records.map((b, i) => ensureBuildingULPIN(b, i + 1))]]) {
      for (const b of list) {
        const mine = ensureBuildingULPIN(b).canonical_rid.split('-').at(-3);
        for (const f of buildFullFloorList(b)) {
          const where = `${b.building_id} ${f.label} ${f.ulpin}`;
          assert.ok(verifyCheckSymbol(f.ulpin), where);
          assert.equal(f.ulpin.split('-').at(-3), mine, where);
          assert.ok(!seen.has(form + f.ulpin), `${where} is also ${seen.get(form + f.ulpin)}`);
          seen.set(form + f.ulpin, where);
        }
      }
    }
  }
  assert.ok(seen.size > 2000);
});

test('homes, offices and hotels of the Indian cities look inside like what they are', async () => {
  const wanted = { homes: ['apt', 'Residential'], office: ['office', 'Office'], hotel: ['room', 'Hospitality'] };
  const known = [...Object.keys(wanted), 'metro'];
  for (const city of ['mumbai', 'bengaluru', 'hyderabad']) {
    const { default: records } = await import(`../src/mock/${city}_buildings.js`);
    for (const b of records.filter((x) => !x.is_underground || x.use)) assert.ok(known.includes(b.use), `${b.name}: nobody says how a ${b.use} looks inside`);
    for (const b of records.filter((x) => !x.is_underground && x.use !== 'metro')) {
      const floors = buildFullFloorList(b);
      assert.equal(floors.length, b.floor_count, b.name);
      const [room, label] = wanted[b.use];
      floors.slice(1, -1).forEach((f, k) => {
        assert.ok(getFloorRooms(b, f, k + 1, floors.length).some((r) => r.type === room), `${b.name}: ${f.label}`);
        assert.equal(floorKind(b, f, k + 1, floors.length).type, label, `${b.name}: ${f.label}`);
      });
    }
  }
});

test('a metro station has a street, a concourse and platforms, and nothing on top of an underground one', async () => {
  const { default: records } = await import('../src/mock/bengaluru_buildings.js');
  const stations = records.filter((b) => b.use === 'metro');
  assert.ok(stations.length > 20 && stations.some((b) => b.is_underground));
  for (const b of stations) {
    const floors = buildFullFloorList(b);
    assert.deepEqual(floors.map((f) => f.level_index), b.floors.map((f) => f.level_index), b.name);
    floors.forEach((f, k) => {
      const kind = floorKind(b, f, k, floors.length).type;
      assert.equal(kind, { 'Street Level': 'Street Level', 'Platform Level': 'Platforms' }[f.label] || 'Concourse', `${b.name}: ${f.label}`);
      const types = getFloorRooms(b, f, k, floors.length).map((r) => r.type);
      assert.ok(kind === 'Platforms' ? types.includes('platform') : types.includes('lobby') && types.includes('stair'), `${b.name}: ${types}`);
      assert.ok(!types.some((t) => ['pool', 'apt', 'deck'].includes(t)), `${b.name}: ${types}`);
    });
  }
});

test('a college floor is a college: corridor, two staircases, classrooms or labs, and no overlaps', () => {
  for (const b of BUILDINGS.filter((q) => q.use === 'college')) {
    buildFullFloorList(b).forEach((f, fi, all) => {
      const rooms = getFloorRooms(b, f, fi, all.length);
      const types = rooms.map((r) => r.type);
      assert.ok(types.includes('corridor') && (types.includes('classroom') || types.includes('lab')), `${b.name}: ${types}`);
      assert.equal(types.filter((t) => t === 'stair').length, b.plate.d < 10 ? 1 : 2);
      assert.equal(floorKind(b, f, fi, all.length).type, 'College');
      for (const r of rooms) {
        assert.ok(r.w > 1.7 && r.d > 1.5 && r.x >= 0 && r.z >= 0 && r.x + r.w <= b.plate.w && r.z + r.d <= b.plate.d, `${b.name}: ${r.label}`);
        for (const q of rooms) {
          const overlap = Math.min(r.x + r.w, q.x + q.w) - Math.max(r.x, q.x) > 0.01 && Math.min(r.z + r.d, q.z + q.d) - Math.max(r.z, q.z) > 0.01;
          assert.ok(r === q || !overlap, `${b.name} floor ${fi}: ${r.label} overlaps ${q.label}`);
        }
      }
    });
  }
});

test('rooms are called invented until somebody brings a plan of every floor', async () => {
  const { roomsNotice } = await import('../src/utils/floorLayouts.js');
  const { KNOWN_ROOMS } = await import('../src/data/knownRooms.js');
  const b = BUILDINGS.find((q) => q.use === 'college');
  const floors = buildFullFloorList(b);
  assert.match(roomsNotice(b, floors), /^INVENTED/);
  KNOWN_ROOMS[b.building_id] = { kind: 'plan', plate: { w: 20, d: 12 }, levels: { 0: [{ x: 1, z: 1, w: 8, d: 5, label: 'Room 1', type: 'classroom' }] } };
  try {
    assert.match(roomsNotice(b, floors), /^INVENTED/);             // the other floors are still invented
    assert.match(roomsNotice(b, floors, 0), /^ROOMS FROM A PLAN/);
    assert.deepEqual(getFloorRooms(b, floors[0], 0, 3).map((r) => [r.label, r.area]), [['Room 1', 40]]);
    assert.deepEqual(plateOf(b), { w: 20, d: 12 });
  } finally { delete KNOWN_ROOMS[b.building_id]; }
});

test('the campus around a block is placed on its floor plate', async () => {
  const { neighboursOf } = await import('../src/utils/campus.js');
  const { default: blocks, OUTLINES } = await import('../src/mock/dsce_buildings.js');
  // `area` of a ring of [x, z], and how far it reaches along both.
  const area = (ring) => Math.abs(ring.reduce((sum, [x, y], i) => { const [p, q] = ring.at(i - 1); return sum + p * y - x * q; }, 0)) / 2;
  const size = (ring, k) => Math.max(...ring.map((p) => p[k])) - Math.min(...ring.map((p) => p[k]));
  let rectangles = 0;
  for (const b of blocks) {
    const around = neighboursOf(b);
    assert.equal(around.length, OUTLINES.length + blocks.length - 1);
    // The building itself, put through the same turn, covers as much ground as its plate. A plate is a rectangle of the same area, so
    // only a rectangular building has its sides, too, and only there may nothing else stand on it.
    const own = neighboursOf({ ...b, building_id: 'x' }).find((q) => q.name === b.name).ring;
    assert.ok(Math.abs(area(own) - b.plate.w * b.plate.d) < 0.01 * area(own) + 2, `${b.name}: ${area(own)} m²`);
    if (area(own) < 0.98 * size(own, 0) * size(own, 1)) continue;
    rectangles++;
    assert.ok(Math.abs(size(own, 0) - b.plate.w) < 1 && Math.abs(size(own, 1) - b.plate.d) < 1, `${b.name}: ${size(own, 0)} x ${size(own, 1)}`);
    for (const q of around) assert.ok(!q.ring.some(([x, z]) => Math.abs(x) < b.plate.w / 2 - 1 && Math.abs(z) < b.plate.d / 2 - 1), `${q.name} in ${b.name}`);
  }
  assert.ok(rectangles > 5, `only ${rectangles} rectangles`);
});
