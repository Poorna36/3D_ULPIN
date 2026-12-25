import assert from 'node:assert/strict';
import { test } from 'node:test';
import { INVENTED, REAL } from '../src/data/exampleStoreys.js';
import { isRight, storeyRequest } from '../src/utils/storeyRequest.js';

test('the true flats never leave the browser', () => {
  for (const storey of [REAL, INVENTED]) {
    for (const labels of [true, false]) {
      for (const doors of [true, false]) {
        const sent = storeyRequest(storey, { labels, doors });
        assert.equal(JSON.stringify(sent).includes('flat'), false);
        assert.equal(sent.rooms.every(r => ('label' in r) === labels), true);
        assert.equal('doors' in sent, doors);
      }
    }
  }
});

test('a flat is right only when exactly its rooms are found', () => {
  const rooms = INVENTED.rooms.filter(r => r.flat === 1).map(r => r.room_id);
  const stairs = INVENTED.rooms.filter(r => r.flat === 0).map(r => r.room_id);
  assert.equal(isRight({ rooms }, INVENTED), true);
  assert.equal(isRight({ rooms: rooms.slice(1) }, INVENTED), false);
  assert.equal(isRight({ rooms: [...rooms, stairs[0]] }, INVENTED), false);
  assert.equal(isRight({ rooms: stairs }, INVENTED), false);
});

test('the example rooms are simple shapes with different names', () => {
  for (const storey of [REAL, INVENTED]) {
    assert.equal(new Set(storey.rooms.map(r => r.room_id)).size, storey.rooms.length);
    for (const r of storey.rooms) assert.ok(r.polygon.length >= 4 && r.label);
  }
});
