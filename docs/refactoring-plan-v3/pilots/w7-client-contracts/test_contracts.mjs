import { test } from 'node:test';
import assert from 'node:assert/strict';
import { webcrypto } from 'node:crypto';

const deferred = () => {
  let resolve, reject;
  const promise = new Promise((yes, no) => { resolve = yes; reject = no; });
  return { promise, resolve, reject };
};

test('Promise.all rejection does not cancel sibling effects', async () => {
  const gate = deferred();
  let applied = false;
  const sibling = gate.promise.then(() => { applied = true; });
  await assert.rejects(Promise.all([Promise.reject(new Error('failed')), sibling]), /failed/);
  assert.equal(applied, false);
  gate.resolve();
  await sibling;
  assert.equal(applied, true);
});

test('latest request generation rejects late result', async () => {
  const old = deferred(), fresh = deferred();
  let generation = 0, displayed;
  async function query(promise) {
    const mine = ++generation;
    const result = await promise;
    if (mine === generation) displayed = result;
  }
  const a = query(old.promise), b = query(fresh.promise);
  fresh.resolve('new'); await b;
  old.resolve('old'); await a;
  assert.equal(displayed, 'new');
});

test('delta gap must not advance cursor; replay restores convergence', () => {
  let seq = 5, total = 100;
  function apply(event) {
    if (event.seq <= seq) return 'duplicate';
    if (event.seq !== seq + 1) return 'gap';
    total += event.delta; seq = event.seq; return 'applied';
  }
  assert.equal(apply({seq:6,delta:2}), 'applied');
  assert.equal(apply({seq:8,delta:7}), 'gap');
  assert.equal(seq, 6);
  assert.equal(apply({seq:7,delta:3}), 'applied');
  assert.equal(apply({seq:8,delta:7}), 'applied');
  assert.equal(apply({seq:8,delta:7}), 'duplicate');
  assert.equal(total, 112);
});

test('parsed exact origin versus URL prefix', () => {
  const allowed = 'https://app.example.test';
  const other = 'https://app.example.test.invalid';
  assert.equal(other.startsWith(allowed), true);
  assert.notEqual(new URL(other).origin, allowed);
  assert.equal(new URL(allowed + '/settings').origin, allowed);
  assert.notEqual(new URL('http://app.example.test').origin, allowed);
});

test('UTF-8 byte length differs from character count', () => {
  const password = '가'.repeat(25);
  assert.equal(password.length, 25);
  assert.equal(Buffer.byteLength(password, 'utf8'), 75);
});

test('actual AES-GCM rejects changed associated data', async () => {
  const { subtle } = webcrypto;
  const key = await subtle.generateKey({name:'AES-GCM',length:256}, false, ['encrypt','decrypt']);
  const iv = webcrypto.getRandomValues(new Uint8Array(12));
  const aad = Buffer.from('tenant-a');
  const data = Buffer.from('fixture');
  const ciphertext = await subtle.encrypt({name:'AES-GCM',iv,additionalData:aad}, key, data);
  assert.deepEqual(Buffer.from(await subtle.decrypt({name:'AES-GCM',iv,additionalData:aad}, key, ciphertext)), data);
  await assert.rejects(subtle.decrypt({name:'AES-GCM',iv,additionalData:Buffer.from('tenant-b')}, key, ciphertext));
});

test('operation identity distinguishes distinct partial refunds', () => {
  const keys = new Map();
  function record(operation, amount) {
    if (keys.has(operation)) {
      assert.equal(keys.get(operation), amount);
      return 'duplicate';
    }
    keys.set(operation, amount); return 'new';
  }
  assert.equal(record('merchant:order:refund:r1', 200), 'new');
  assert.equal(record('merchant:order:refund:r1', 200), 'duplicate');
  assert.equal(record('merchant:order:refund:r2', 200), 'new');
  assert.throws(() => record('merchant:order:refund:r1', 300));
  assert.equal(keys.size, 2);
});
