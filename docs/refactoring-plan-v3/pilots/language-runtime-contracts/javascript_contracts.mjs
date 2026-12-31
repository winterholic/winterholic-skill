import assert from 'node:assert/strict';
let finish;
const gate = new Promise(resolve => { finish = resolve; });
let completed = false;
const sibling = gate.then(() => { completed = true; return 1; });
await assert.rejects(Promise.all([Promise.reject(new Error('fixture')), sibling]), /fixture/);
assert.equal(completed, false);
finish(); await sibling; assert.equal(completed, true);
const cache = new Map(); let calls = 0;
function get(key, build) {
  if (cache.has(key)) return cache.get(key);
  const task = Promise.resolve().then(build);
  cache.set(key, task);
  task.catch(() => { if (cache.get(key) === task) cache.delete(key); });
  return task;
}
const fail = () => { calls++; throw Error('transient'); };
const x = get('a', fail), y = get('a', fail);
assert.equal(x, y); await assert.rejects(x); assert.equal(calls, 1);
assert.equal(await get('a', () => { calls++; return 42; }), 42); assert.equal(calls, 2);
assert.equal(Number.isSafeInteger(Number.MAX_SAFE_INTEGER + 1), false);
assert.equal(9007199254740992 + 1, 9007199254740992);
assert.equal(0n + 1n, 1n);
console.log('JS PASS: fail-fast without cancellation, single-flight retry, integer limits');
