const assert = require('node:assert/strict');
function check(name, condition) { assert.ok(condition, name); console.log(name, 'PASS'); }
(async () => {
  let finish;
  let completed = false;
  const slow = new Promise(resolve => { finish = resolve; }).then(() => { completed = true; return 1; });
  await assert.rejects(Promise.all([Promise.reject(new Error('fixture')), slow]), /fixture/);
  check('aggregate_failed_before_sibling', !completed);
  finish(); await slow;
  check('sibling_not_canceled', completed);
  let first;
  const a = new Promise(resolve => { first = resolve; });
  const aggregate = Promise.all([a, Promise.resolve('second')]); first('first');
  check('input_order_preserved', JSON.stringify(await aggregate) === '["first","second"]');
  let current = 0, value;
  const apply = (id, next) => { if (id === current) value = next; };
  const old = ++current, latest = ++current;
  apply(latest, 'new'); apply(old, 'old');
  check('stale_result_rejected', value === 'new');
  const listeners = new Set(); const handler = () => {};
  const setup = () => { listeners.add(handler); return () => listeners.delete(handler); };
  setup()(); const cleanup = setup();
  check('abstract_lifecycle_single_owner', listeners.size === 1); cleanup();
  check('abstract_lifecycle_cleanup', listeners.size === 0);
  const cache = new Map(); const key = (tenant, id) => JSON.stringify([tenant,id]);
  cache.set(key('A','1'), 'A record'); cache.set(key('B','1'), 'B record');
  check('abstract_cache_identity', cache.get(key('A','1')) === 'A record' && cache.get(key('B','1')) === 'B record');
  check('unsafe_integer_boundary', !Number.isSafeInteger(Number.MAX_SAFE_INTEGER + 1));
})().catch(e => { console.error(e); process.exitCode = 1; });
