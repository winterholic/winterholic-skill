type Item = { id: string; count: number };
type Result = { kind: 'ok'; item: Item } | { kind: 'error'; reason: string };
function parse(input: unknown): Result {
  if (typeof input !== 'object' || input === null || !('id' in input) || !('count' in input) ||
      typeof input.id !== 'string' || typeof input.count !== 'number' || !Number.isSafeInteger(input.count) || input.count < 0) {
    return { kind: 'error', reason: 'invalid' };
  }
  return { kind: 'ok', item: { id: input.id, count: input.count } };
}
function compileCases() {
  const opts: { flag?: boolean } = {};
  // @ts-expect-error explicit undefined is not permitted by this contract
  opts.flag = undefined;
  const items: Item[] = [];
  // @ts-expect-error unchecked index may be undefined
  const item: Item = items[0];
  return item;
}
function check(name: string, ok: boolean) { if (!ok) throw new Error(name); console.log(name, 'PASS'); }
check('validated_input', parse({ id: 'a', count: 0 }).kind === 'ok');
check('invalid_external_shape', parse({ id: 'a', count: '1' }).kind === 'error');
check('invalid_domain_value', parse({ id: 'a', count: -1 }).kind === 'error');
