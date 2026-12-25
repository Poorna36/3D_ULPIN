import { test } from 'node:test';
import assert from 'node:assert/strict';
import { describeMachines, graphicsFor, resolveCompute, saveCompute } from '../src/utils/computeMode.js';

const memory = (start = {}) => ({ data: { ...start }, getItem(k) { return this.data[k] ?? null; }, setItem(k, v) { this.data[k] = v; } });

test('the address bar wins over the saved choice, and nonsense is ignored', () => {
  const store = memory();
  assert.deepEqual(resolveCompute('', store), { choice: 'auto', source: 'auto' });
  saveCompute('high', store);
  assert.deepEqual(resolveCompute('', store), { choice: 'high', source: 'saved' });
  assert.deepEqual(resolveCompute('?compute=normal', store), { choice: 'normal', source: 'url' });
  assert.deepEqual(resolveCompute('?compute=turbo', store), { choice: 'high', source: 'saved' });
});

test('a blocked storage does not break the page', () => {
  const blocked = { getItem() { throw new Error('denied'); }, setItem() { throw new Error('denied'); } };
  saveCompute('high', blocked);
  assert.equal(resolveCompute('', blocked).choice, 'auto');
});

test('only High-end asks for Ultra graphics, and only where the card can take it', () => {
  assert.deepEqual(['auto', 'normal', 'high'].map(c => graphicsFor(c, 'high')), ['auto', 'auto', 'ultra']);
  assert.deepEqual(['low', 'balanced'].map(d => graphicsFor('high', d)), ['auto', 'auto']);
});

test('both machines are described, and a wish that was not met is shown', () => {
  const server = { hardware: { gpus: [{ name: 'Arc 140V', memory_gb: null }] },
    choice: { label: 'Normal GPU', warning: 'High-end GPU not found, running Normal.' } };
  assert.deepEqual(describeMachines({ id: 'high', gpu: 'RTX 4070' }, server, 'high'), {
    screen: 'RTX 4070', screenWarning: '', server: 'Arc 140V → Normal GPU', warning: 'High-end GPU not found, running Normal.' });
  const weak = describeMachines({ id: 'low', gpu: '', reason: 'software rendering' }, null, 'high');
  assert.equal(weak.server, 'not reachable');
  assert.match(weak.screenWarning, /cannot run Ultra graphics \(software rendering\)/);
});
