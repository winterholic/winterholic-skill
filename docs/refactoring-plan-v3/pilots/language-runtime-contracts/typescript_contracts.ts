export {};
type Payload = { count: number };
type Patch = { label?: string | null };
function parse(value: unknown): Payload {
    if (typeof value !== 'object' || value === null || !('count' in value)) throw Error('shape');
    if (typeof value.count !== 'number' || !Number.isSafeInteger(value.count) || value.count < 0) throw Error('count');
    return {count: value.count};
}
function check(b: boolean): void { if (!b) throw Error('assertion'); }
const falseGuard = (_: unknown): _ is Payload => true;
const wrong: unknown = {count: 'not a number'};
if (falseGuard(wrong)) check(typeof wrong.count === 'string');
for (const input of [null, {}, {count: '3'}, {count: -1}, {count: Infinity}]) {
    let rejected = false;
    try { parse(input); } catch { rejected = true; }
    check(rejected);
}
check(parse({count: 0}).count === 0);
const patch: Patch = {};
// @ts-expect-error exactOptionalPropertyTypes: absent differs from explicit undefined
patch.label = undefined;
check(Object.hasOwn(patch, 'label'));
check(!Object.hasOwn({}, 'label'));
const names: string[] = [];
// @ts-expect-error noUncheckedIndexedAccess: index may be absent
const name: string = names[0];
check(name === undefined);
console.log('TS PASS: untrusted type predicate, runtime parser, exact optional, indexed access');
