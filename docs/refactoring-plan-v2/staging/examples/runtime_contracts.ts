// Synthetic language contracts. Not a Next.js/Vue/NestJS application test.
type RecordValue = { id: string; amount: number };
function decode(value: unknown): RecordValue {
  if (typeof value !== "object" || value === null) throw Error("object required");
  const row = value as Record<string, unknown>;
  if (typeof row.id !== "string" || row.id.length === 0 || typeof row.amount !== "number" || !Number.isFinite(row.amount)) throw Error("invalid row");
  return { id: row.id, amount: row.amount };
}
function check(condition: boolean, label: string): void {
  if (!condition) throw Error(label);
}
function deferred<T>() {
  let resolve!: (value: T) => void;
  const promise = new Promise<T>(r => { resolve = r; });
  return {promise, resolve};
}
async function main() {
  const row = decode(JSON.parse('{"id":"A","amount":3}'));
  check(row.id === "A" && row.amount === 3, "valid input");
  for (const invalid of [null, {id:"A",amount:"3"}, {id:"",amount:3}, {id:"A",amount:Infinity}]) {
    let rejected = false;
    try { decode(invalid); } catch { rejected = true; }
    check(rejected, "invalid input accepted");
  }
  // @ts-expect-error intentional compile-time negative case
  const invalidType: RecordValue = {id:"A",amount:"3"};
  void invalidType;
  let generation = 0, visible = "";
  async function request(promise: Promise<string>) {
    const token = ++generation;
    const result = await promise;
    if (token === generation) visible = result;
  }
  const old = deferred<string>(), fresh = deferred<string>();
  const a = request(old.promise), b = request(fresh.promise);
  fresh.resolve("new"); await b;
  old.resolve("old"); await a;
  check(visible === "new", "stale response applied");
  const sibling = deferred<string>();
  let siblingCompleted = false;
  const work = sibling.promise.then(() => { siblingCompleted = true; });
  try { await Promise.all([Promise.reject(Error("failure")), work]); } catch { /* expected */ }
  check(!siblingCompleted, "unexpected completion");
  sibling.resolve("done"); await work;
  check(siblingCompleted, "sibling unexpectedly cancelled");
  console.log("PASS TS/JS: input decoder, negative type check, stale response, Promise.all sibling lifetime");
}
void main();
