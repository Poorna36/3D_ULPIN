/** What the plan shows of each room. The true flat stays here; the server never gets it. */
export function storeyRequest(storey, { labels, doors }) {
  return {
    rooms: storey.rooms.map(r => ({ room_id: r.room_id, polygon: r.polygon, ...(labels ? { label: r.label } : {}) })),
    ...(doors ? { doors: storey.doors } : {}),
  };
}

/** Is there a true flat with exactly these rooms? */
export function isRight(unit, storey) {
  const flat = storey.rooms.find(r => r.room_id === unit.rooms[0])?.flat;
  const rooms = storey.rooms.filter(r => r.flat === flat).map(r => r.room_id);
  return Boolean(flat) && rooms.length === unit.rooms.length && rooms.every(id => unit.rooms.includes(id));
}
