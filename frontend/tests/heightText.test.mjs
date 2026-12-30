import { test } from 'node:test';
import assert from 'node:assert/strict';
import { floorsText, heightText } from '../src/utils/heightText.js';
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
