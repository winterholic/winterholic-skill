type State = { kind: 'loading' } | { kind: 'success'; data: string } | { kind: 'error'; message: string };
function label(state: State): string {
  switch (state.kind) {
    case 'loading': return 'Loading';
    case 'success': return state.data;
    case 'error': return state.message;
    default: { const unreachable: never = state; return unreachable; }
  }
}
function parse(value: unknown): string {
  if (typeof value !== 'string') throw new TypeError('expected string');
  return value;
}
label({kind:'success', data:parse('ok')});
// @ts-expect-error success needs data
label({kind:'success'});
// @ts-expect-error unknown cannot become string without narrowing
const unchecked: string = JSON.parse('0') as unknown;
