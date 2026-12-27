// Invented rooms of a college building, on a floor of any size. Nobody gave us a plan, and the 3D views say so.
//
// Rooms lie on both sides of a corridor along the building, with a staircase at each end. A narrow building gets rooms on one side
// only, a very deep one two corridors with large rooms between them.

const EDGE = 0.4;          // from the outer wall
const CORRIDOR = 2.4;
const STAIR = 2.6;
const LANDING = 1.8;       // open floor beside a staircase, so that you can step onto it

export const COLLEGE_COLORS = {
  classroom: '#d4d4d4', lab: '#a3a3a3', hall: '#8f8f8f', library: '#bdbdbd', office: '#c2c2c2',
  toilet: '#525252', service: '#404040', lobby: '#e5e5e5', corridor: '#404040', stair: '#525252',
};

// Name, type, usual width in metres.
const R = {
  classroom: ['Classroom', 'classroom', 8], computers: ['Computer Lab', 'lab', 9], project: ['Project Lab', 'lab', 8],
  hall: ['Seminar Hall', 'hall', 12], library: ['Library Corner', 'library', 7], office: ['Department Office', 'office', 5],
  staff: ['Staff Room', 'office', 6], head: ['Head of Department', 'office', 4.5], lobby: ['Entrance Lobby', 'lobby', 5],
  toilet: ['Toilets', 'toilet', 3], store: ['Store', 'service', 2.5],
};
const GROUND = [['classroom', 'classroom', 'computers', 'toilet'], ['office', 'lobby', 'staff', 'library', 'store']];
const UPPER = [
  [['computers', 'classroom', 'project', 'toilet'], ['hall', 'head', 'classroom']],
  [['classroom', 'project', 'classroom', 'toilet'], ['staff', 'classroom', 'library', 'store']],
];
const MIDDLE = ['hall', 'library', 'computers'];

export function collegeRooms(plate, level) {
  const { w: W, d: D } = plate;
  const rooms = [];
  const used = {};
  const put = (kind, x, z, w, d) => {
    const [name, type] = R[kind] || [];
    used[kind] = (used[kind] || 0) + 1;
    const letter = ['classroom', 'computers', 'project', 'hall'].includes(kind) ? ` ${String.fromCharCode(64 + used[kind])}` : '';
    rooms.push({ x, z, w, d, label: name + letter, area: Math.round(w * d), color: COLLEGE_COLORS[type], type });
  };
  const plain = (label, type, x, z, w, d) => rooms.push({ x, z, w, d, label, area: Math.round(w * d), color: COLLEGE_COLORS[type], type });

  // Rooms side by side between x0 and x1, stretched to fill the row.
  const row = (kinds, x0, x1, z, d) => {
    const list = [];
    const width = (l) => l.reduce((sum, k) => sum + R[k][2], 0);
    const extra = kinds.filter((k) => k !== 'lobby' && k !== 'toilet' && k !== 'store');
    for (const k of kinds) if (!list.length || width([...list, k]) < 1.25 * (x1 - x0)) list.push(k);
    for (let i = 0; width(list) < 0.85 * (x1 - x0); i += 1) list.push(extra[i % extra.length]);
    const stretch = (x1 - x0) / width(list);
    let x = x0;
    list.forEach((k) => { const w = R[k][2] * stretch; put(k, x, z, w, d); x += w; });
  };
  const stairs = (label, x, z, d, landingAt) => {
    plain(label, 'stair', x, z, STAIR, d);
    plain('Landing', 'corridor', landingAt, z, LANDING, d);
  };

  const [north, south] = level === 0 ? GROUND : UPPER[(level - 1) % UPPER.length];
  const left = EDGE + STAIR + LANDING;
  const right = W - left;

  if (D < 10) {                                            // rooms on one side
    const d = D - 2 * EDGE - 2;
    stairs('Staircase A', EDGE, EDGE, d, EDGE + STAIR);
    row(north, left, W - EDGE, EDGE, d);
    plain('Corridor', 'corridor', EDGE, EDGE + d, W - 2 * EDGE, 2);
    rooms.at(-1).start = true;
    return rooms;
  }
  const deep = D > 25;
  const d = deep ? 7.5 : (D - 2 * EDGE - CORRIDOR) / 2;
  const southZ = D - EDGE - d;
  stairs('Staircase A', EDGE, EDGE, d, EDGE + STAIR);
  row(north, left, W - EDGE, EDGE, d);
  row(south, EDGE, right, southZ, d);
  stairs('Staircase B', W - EDGE - STAIR, southZ, d, right);
  plain('Corridor', 'corridor', EDGE, EDGE + d, W - 2 * EDGE, CORRIDOR);
  rooms.at(-1).start = true;             // a walk begins here, looking along the corridor
  if (deep) {
    const z = EDGE + d + CORRIDOR;
    const depth = southZ - CORRIDOR - z;
    plain('South Corridor', 'corridor', EDGE, southZ - CORRIDOR, W - 2 * EDGE, CORRIDOR);
    plain('West Passage', 'corridor', EDGE, z, CORRIDOR, depth);
    plain('East Passage', 'corridor', W - EDGE - CORRIDOR, z, CORRIDOR, depth);
    row(MIDDLE, EDGE + CORRIDOR, W - EDGE - CORRIDOR, z, depth);
  }
  return rooms;
}
