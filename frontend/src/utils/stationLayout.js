// Invented rooms of a metro station, on a floor of any size. OpenStreetMap knows where the platforms lie, and those are drawn from it
// (see known_rooms.js). Nobody mapped the halls inside, so these rooms are made up, and the 3D views say so.
//
// Every level is one open hall with a strip of closed rooms, stairs and a lift along one side.

const EDGE = 0.4;          // from the outer wall
const FREE = 1.8;          // open floor beside a staircase, so that you can step onto it
const STAIR = 2.6;
const COLORS = { platform: '#bdbdbd', lobby: '#bdbdbd', stair: '#525252', core: '#737373', office: '#a3a3a3', toilet: '#525252', service: '#404040' };

const LEVELS = {
  platform: { hall: ['Platforms, place not known', 'platform'], rooms: [['Plant Room', 'service', 5]] },
  street: { hall: ['Street and Entrances', 'lobby'], rooms: [['Ticket Office', 'office', 5], ['Bicycle Store', 'service', 6]] },
  concourse: { hall: ['Concourse with Gates', 'lobby'],
    rooms: [['Station Control', 'office', 6], ['Ticket Office', 'office', 5], ['Toilets', 'toilet', 4], ['Plant Room', 'service', 5]] },
};

/** Which kind of level this is, from the label in the record. */
export const stationLevel = (label = '') => (/platform/i.test(label) ? 'platform' : /street/i.test(label) ? 'street' : 'concourse');

export function stationRooms({ w: W, d: D }, label) {
  const { hall, rooms: closed } = LEVELS[stationLevel(label)];
  const out = [];
  const put = (name, type, x, z, w, d) => out.push({ x, z, w, d, label: name, type, area: Math.round(w * d), color: COLORS[type] });
  const strip = Math.min(8, Math.max(4.5, D * 0.22));
  let x = EDGE;
  const next = (name, type, w, gap = 0) => {
    if (x + gap + w > W - EDGE) return;
    put(name, type, x + gap, EDGE, w, strip);
    x += gap + w + gap;
  };
  next('Stairs A', 'stair', STAIR, FREE);
  next('Lift', 'core', 3);
  closed.forEach(([name, type, w]) => next(name, type, w));
  next('Stairs B', 'stair', STAIR, FREE);
  put(hall[0], hall[1], EDGE, EDGE + strip, W - 2 * EDGE, D - 2 * EDGE - strip);
  return out;
}
