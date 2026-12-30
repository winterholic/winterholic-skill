// Synthetic isolated storage model and explicit decision fixtures. NOT real browser or release evaluation.
function run(){
 const out=[];const a=(id,ok)=>{if(!ok)throw Error(id);out.push(id)};
 function storage(bug){const durable=new Map(),cache=new Map();return {save:(key,value)=>{cache.set(key,value);if(!bug)durable.set(key,value);return {status:"OK"}},read:key=>cache.get(key),restart:()=>cache.clear(),reopen:key=>durable.get(key)}}
 const broken=storage(true),fixed=storage(false);
 const immediate=s=>s.save("draft","hello").status==="OK"&&s.read("draft")==="hello";
 a("debug-bug-misses-shallow-check",immediate(broken)&&immediate(fixed));
 const contract=s=>{s.restart();return s.reopen("draft")==="hello"};
 a("tdd-same-contract-red-and-green",!contract(broken)&&contract(fixed));
 const states={ready:{status:"OK",items:["doc"]},empty:{status:"OK",items:[]},error:{status:"ERROR"},denied:{status:"ACCESS_REQUIRED"}};
 a("browse-empty-v-error",states.empty.status==="OK"&&states.error.status!=="OK"&&states.denied.status!=="OK");
 a("research-deduplicate-origin",new Set(["release-1","release-1","release-2"]).size===2);
 const adjudicate=x=>x.reproduced&&x.violates?"VALID":x.allPathsVerified&&x.invariantPreserved?"FALSE_POSITIVE":"UNKNOWN";
 a("review-valid-finding",adjudicate({reproduced:true,violates:true})==="VALID");
 a("review-proven-false-positive",adjudicate({allPathsVerified:true,invariantPreserved:true})==="FALSE_POSITIVE");
 a("review-missing-caller-not-dismissed",adjudicate({allPathsVerified:false,invariantPreserved:true})==="UNKNOWN");
 const findings=[{id:"A",root:"persist"},{id:"B",root:"persist"},{id:"C",root:"label"}];const roots=new Set(findings.map(x=>x.root));
 a("loop-group-by-root-retain-findings",roots.size===2&&findings.length===3);
 const resolved=f=>f.checks.every(x=>x==="PASS");a("loop-verification-pending",!resolved({checks:["PASS","NOT_RUN"]}));
 const release=x=>x.required.includes("FAIL")?"NO_GO":x.required.some(s=>s!=="PASS")?"INSUFFICIENT_EVIDENCE":x.conditions?(x.approved?"CONDITIONAL_GO":"INSUFFICIENT_EVIDENCE"):"GO";
 a("release-failed-blocker",release({required:["PASS","FAIL"]})==="NO_GO");
 a("release-unrun-is-not-go",release({required:["PASS","NOT_RUN"]})==="INSUFFICIENT_EVIDENCE");
 a("release-unapproved-condition",release({required:["PASS"],conditions:true,approved:false})==="INSUFFICIENT_EVIDENCE");
 a("release-conditional",release({required:["PASS"],conditions:true,approved:true})==="CONDITIONAL_GO");
 a("release-synthetic-go",release({required:["PASS","PASS"]})==="GO");
 return out
}
console.log(JSON.stringify(run(),null,2));
