import assert from 'node:assert/strict';
import { mkdtempSync, mkdirSync, writeFileSync, rmSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join } from 'node:path';
import { execFileSync } from 'node:child_process';

const root = mkdtempSync(join(tmpdir(), 'sdk-contract-'));
const run = (cmd, args, cwd) => execFileSync(cmd, args, {cwd, encoding:'utf8', stdio:['ignore','pipe','pipe']});
const json = (path, value) => writeFileSync(path, JSON.stringify(value));
try {
  const packages = new Map();
  for (const [version, defaultAttempts] of [['1.0.0',2],['1.1.0',2],['2.0.0',1]]) {
    const dir=join(root,version);mkdirSync(dir);
    json(join(dir,'package.json'),{name:'local-reservation-sdk',version,type:'module',exports:'./index.mjs',files:['index.mjs']});
    writeFileSync(join(dir,'index.mjs'),`export class UnknownOutcome extends Error {}
export class Retryable extends Error {}
export async function reserve(transport, {key, quantity, attempts=${defaultAttempts}}) {
  if (!key || !Number.isSafeInteger(quantity) || quantity<=0 || !Number.isInteger(attempts) || attempts<1 || attempts>5) throw new TypeError('invalid request');
  for(let i=0;i<attempts;i++) {
    try { return await transport({key,quantity}); }
    catch(e) { if (!(e instanceof Retryable)) throw e; if(i===attempts-1) throw new UnknownOutcome('verify by key'); }
  }
}
${version==='1.0.0'?'':'export const supportsReceipt = true;'}\n`);
    const packed=JSON.parse(run('npm',['pack','--json','--offline','--ignore-scripts'],dir));
    packages.set(version,join(dir,packed[0].filename));
    assert(packed[0].files.some(x=>x.path==='index.mjs'));
  }
  const consumers=[
    `import assert from 'node:assert/strict'; import {reserve,Retryable} from 'local-reservation-sdk';
let calls=0; const state=new Map();
const r=await reserve(async p=>{calls++; state.set(p.key,p.quantity); if(calls===1)throw new Retryable(); return state.get(p.key);},{key:'r',quantity:2});
assert.equal(r,2);assert.equal(calls,2);assert.equal(state.size,1);`,
    `import assert from 'node:assert/strict'; import {reserve,Retryable,UnknownOutcome} from 'local-reservation-sdk';
let calls=0;await assert.rejects(reserve(async()=>{calls++;throw new Retryable()},{key:'r',quantity:1,attempts:1}),UnknownOutcome);assert.equal(calls,1);
await assert.rejects(reserve(async()=>{throw new Error('permanent')},{key:'r',quantity:1}),/permanent/);`
  ];
  let checks=0;
  for (const [version,tar] of packages) {
    for (const [i,code] of consumers.entries()) {
      const dir=join(root,`${version}-consumer-${i}`);mkdirSync(dir);
      json(join(dir,'package.json'),{name:`consumer-${i}`,version:'1.0.0',private:true,type:'module'});
      run('npm',['install','--offline','--ignore-scripts','--no-audit','--no-fund',tar],dir);
      writeFileSync(join(dir,'check.mjs'),code);
      let failed=false;
      try {run('node',['check.mjs'],dir);} catch(e) {failed=true; assert.match(e.stderr.toString(),/UnknownOutcome/);}
      assert.equal(failed,version==='2.0.0'&&i===0);
      checks++;
    }
  }
  console.log(`${checks}/6 actual packed installs + consumer expectations PASS; 2.0.0 default change breaks old consumer A intentionally`);
} finally {rmSync(root,{recursive:true,force:true});}
