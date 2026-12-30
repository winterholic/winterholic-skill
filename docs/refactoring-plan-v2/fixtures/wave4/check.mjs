import {readFileSync} from "node:fs";
function decide(gates,conditions){
 if(gates.some(g=>g.status==="FAIL"&&g.evidence===true&&(g.required||g.blocking)))return "NO_GO";
 if(!gates.some(g=>g.required)||gates.some(g=>g.required&&!(g.status==="PASS"&&g.evidence===true)&&!(g.status==="NOT_APPLICABLE"&&typeof g.reason==="string"&&g.reason.trim()&&g.evidence===true))||gates.some(g=>g.status==="FAIL"&&g.evidence!==true))return "INSUFFICIENT_EVIDENCE";
 if(gates.some(g=>g.status==="FAIL"))return ["scope","mitigation","owner","expiry","monitor","rollback"].every(k=>typeof conditions?.[k]==="string"&&conditions[k].trim())?"CONDITIONAL_GO":"INSUFFICIENT_EVIDENCE";
 return "GO";
}
function check(f){
 const applied=f.apple.responses.reduce((v,x)=>x.revision===f.apple.latest?x.value:v,null);
 const i=f.ai;
 const removed=f.sdk.old.filter(x=>!f.sdk.next.includes(x));
 const bump=removed.length?"major":f.sdk.next.some(x=>!f.sdk.old.includes(x))?"minor":"patch";
 const restored=f.android.storeIds.includes(f.android.saved.selectedId)?f.android.saved.selectedId:null;
 return {
 appleStaleRejected:applied==="current",
 aiKvBytes:2*i.layers*i.kvHeads*i.headDim*i.tokens*i.bytes*i.batch===i.expectedBytes,
 aiQualityGate:i.candidates.filter(x=>x.quality>=i.qualityMin).map(x=>x.name).join(",")==="good",
 graphicsBudget:f.graphics.frameMs<=1000/f.graphics.fps,
 graphicsLifetime:f.graphics.resources.every(x=>x.dispose===(x.refs===0)),
 gameTickInvariant:f.game.durations.every(ds=>Math.abs(ds.reduce((p,ticks)=>{for(let j=0;j<ticks;j++)p+=f.game.velocity/f.game.hz;return p},0)-f.game.expectedPosition)<1e-9),
 gameEventDedup:new Set(f.game.events).size===f.game.expectedUnique,
 sdkRemoved:JSON.stringify(removed)===JSON.stringify(f.sdk.expectedRemoved),
 sdkBump:bump===f.sdk.expectedBump,
 androidRestore:restored===f.android.expectedId&&Object.keys(f.android.saved).every(k=>f.android.allowedKeys.includes(k)),
 ...Object.fromEntries(f.release.map(x=>["release-"+x.case,decide(x.gates,x.conditions)===x.expected]))
 };
}
function damage(f){
 const b=JSON.parse(JSON.stringify(f));b.apple.responses[1].revision=2;b.ai.expectedBytes++;b.ai.candidates[0].quality=0.99;b.graphics.frameMs=20;b.graphics.resources[0].dispose=true;b.game.durations[0][0]++;b.game.events.push("greet-3");b.sdk.next.push("close");b.android.saved.selectedId="missing";b.release[0].gates[0].status="PASS";return b;
}
const f=JSON.parse(readFileSync(new URL("./cases.json",import.meta.url),"utf8"));
const p=check(f),n=check(damage(f));const bad=["appleStaleRejected","aiKvBytes","aiQualityGate","graphicsBudget","graphicsLifetime","gameTickInvariant","gameEventDedup","sdkRemoved","sdkBump","androidRestore","release-RA-01"];
console.log("positive",p,"negative controls",n);if(!Object.values(p).every(Boolean)||bad.some(k=>n[k]!==false))process.exitCode=1;
