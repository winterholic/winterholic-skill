const assert = require('node:assert/strict');
(async () => {
  const shared = { id: null };
  let release;
  const gate = new Promise(r => { release = r; });
  async function first() { shared.id = 'A'; await gate; return shared.id; }
  const pending = first(); shared.id = 'B'; release();
  assert.equal(await pending, 'B');
  console.log('shared_request_state_counterexample PASS');
  async function isolated(id) { await Promise.resolve(); return id; }
  assert.deepEqual(await Promise.all([isolated('A'), isolated('B')]), ['A','B']);
  console.log('explicit_request_context PASS');
  let generation = 0, result;
  const a = ++generation, b = ++generation;
  function apply(id, value) { if (id === generation) result = value; }
  apply(b, 'new'); apply(a, 'old');
  assert.equal(result, 'new');
  console.log('stale_result_guard PASS');
})().catch(e => { console.error(e); process.exitCode = 1; });
