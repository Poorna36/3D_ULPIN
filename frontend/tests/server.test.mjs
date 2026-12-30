import { test } from 'node:test';
import assert from 'node:assert/strict';
import { createRegistry, failureName } from '../src/utils/registryClient.js';
import { serverAddress } from '../src/utils/server.js';

test('the address of the server comes from the setting', () => {
  assert.equal(serverAddress(undefined), 'http://localhost:8000');
  assert.equal(serverAddress(''), 'http://localhost:8000');
  assert.equal(serverAddress('https://example.org'), 'https://example.org');
  assert.equal(serverAddress('same'), '');
  assert.equal(serverAddress('none'), null);
});

test('a site without a server sends nothing and says why', async () => {
  const before = globalThis.fetch;
  let asked = 0;
  globalThis.fetch = async () => { asked++; throw new Error('must not happen'); };
  try {
    await assert.rejects(createRegistry(serverAddress('none'))('/allocate', {}), (e) => failureName(e) === 'NO SERVER' && /no server/.test(e.message));
    assert.equal(asked, 0);
  } finally { globalThis.fetch = before; }
});
