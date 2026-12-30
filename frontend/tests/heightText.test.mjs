import { test } from 'node:test';
import assert from 'node:assert/strict';
import { floorSpan, floorsText, heightText } from '../src/utils/heightText.js';
import bengaluru from '../src/mock/bengaluru_buildings.js';
import campus from '../src/mock/dsce_buildings.js';

test('an estimated floor count is never shown without its range', () => {
  assert.equal(floorsText({ floor_count: 9 }), '9F');
  assert.equal(floorsText({ floor_count: 5, floors_range: [3, 6] }, ' floors'), 'about 5 floors (3 to 6)');
  for (const b of campus) {
    assert.equal(b.floors_basis === 'estimated', Boolean(b.floors_range), b.name);
    assert.match(floorsText(b), b.floors_range ? /^about \d+F \(\d+ to \d+\)$/ : /^\d+F$/);
    assert.match(heightText(b), /^about /);
  }
});

test('a platform below the street has a height below zero', () => {
  const station = bengaluru.find((b) => b.name === 'Cubbon Park metro station');
  assert.deepEqual(station.floors.map((f, k) => floorSpan(station, f, k, 6)), [[-12, -6], [-6, 0]]);
  assert.deepEqual(floorSpan({}, { label: 'Floor 2' }, 2, 3.5), [7, 10.5]);
});
