import { test } from 'node:test';
import assert from 'node:assert/strict';
import { howSorted, inOrder, openFindings, orderRequest } from '../src/utils/lookFirst.js';

const tiers = [
  { tier: 'T0', findings: [] },
  { tier: 'T2', findings: [{ finding_id: 'a', severity: 'UNVERIFIABLE', rule_id: 'CHK_PARCEL_CONTAIN' }, { finding_id: 'b', severity: 'FAIL', rule_id: 'CHK_FLOOR_ORDER' }] },
  { tier: 'T3', findings: [{ finding_id: 'c', severity: 'WARN' }] },
];

test('without a server the most severe finding comes first', () => {
  const open = openFindings(tiers);
  assert.deepEqual(open.map((f) => [f.finding_id, f.tier]), [['b', 'T2'], ['c', 'T3'], ['a', 'T2']]);
  assert.equal(inOrder(open, null), open);
  assert.equal(howSorted(null), 'Sorted by severity.');
  assert.deepEqual(openFindings(null), []);
});

test('the server decides the order, and unknown findings stay at the end', () => {
  const open = openFindings(tiers);
  assert.deepEqual(inOrder(open, { finding_ids: ['a', 'b'] }).map((f) => f.finding_id), ['a', 'b', 'c']);
  assert.deepEqual(orderRequest(open).findings[0], { finding_id: 'b', tier: 'T2', predicate: 'CHK_FLOOR_ORDER', status: 'FAIL' });
});

test('the page says how many decisions are still missing', () => {
  assert.match(howSorted({ learned: false, decisions: 12, decisions_needed: 200 }), /After 200 decisions .* So far: 12\./);
  assert.match(howSorted({ learned: true, decisions: 230, decisions_needed: 200 }), /learned from 230 decisions/);
});
