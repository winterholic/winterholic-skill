// Synthetic audit examples. No actual routing, installation or deployment.
function run(){
 const checks=[];const eq=(id,a,b)=>{if(JSON.stringify(a)!==JSON.stringify(b))throw Error(id+" "+JSON.stringify({a,b}));checks.push({id,actual:a,expected:b,status:"PASS"})};
 // Illustrative review-evidence checks; not production agent routing.
 const oldResolved=f=>f.checks.every(x=>x==="PASS");
 const resolved=f=>Array.isArray(f.checks)&&f.checks.length>0&&f.checks.every(x=>x==="PASS");
 eq("old-empty-check-false-green",oldResolved({checks:[]}),true);
 eq("empty-checks-not-verified",resolved({checks:[]}),false);
 eq("not-run-not-resolved",resolved({checks:["PASS","NOT_RUN"]}),false);
 eq("explicit-all-pass",resolved({checks:["PASS","PASS"]}),true);
 const oldAccepted=x=>x.critical.every(v=>v==="PASS")&&x.effect==="PASS";
 const reviewCandidate=x=>Array.isArray(x.requiredCriticalIds)&&x.requiredCriticalIds.length>0&&new Set(x.requiredCriticalIds).size===x.requiredCriticalIds.length&&x.requiredCriticalIds.every(id=>x.critical[id]==="PASS")&&x.effect==="PASS"?"REVIEW_CANDIDATE":"INSUFFICIENT_EVIDENCE";
 eq("old-empty-critical-false-green",oldAccepted({critical:[],effect:"PASS"}),true);
 const good={requiredCriticalIds:["K1","K2"],critical:{K1:"PASS",K2:"PASS"},effect:"PASS"};
 eq("critical-required-set",reviewCandidate(good),"REVIEW_CANDIDATE");
 eq("critical-missing-id",reviewCandidate({...good,critical:{K1:"PASS"}}),"INSUFFICIENT_EVIDENCE");
 eq("critical-duplicate-id",reviewCandidate({...good,requiredCriticalIds:["K1","K1"]}),"INSUFFICIENT_EVIDENCE");
 eq("critical-not-run",reviewCandidate({...good,critical:{K1:"PASS",K2:"NOT_RUN"}}),"INSUFFICIENT_EVIDENCE");
 eq("critical-effect-unrun",reviewCandidate({...good,effect:"NOT_RUN"}),"INSUFFICIENT_EVIDENCE");
 const oldMedian=xs=>[...xs].sort((a,b)=>a-b)[Math.floor(xs.length/2)];
 const median=xs=>{if(!xs.length||xs.some(v=>typeof v!=="number"||!Number.isFinite(v)||v<0))return null;const a=[...xs].sort((a,b)=>a-b),m=Math.floor(a.length/2);return a.length%2?a[m]:(a[m-1]+a[m])/2};
 eq("old-even-median-upper-middle",oldMedian([10,20]),20);
 eq("median-even",median([10,20]),15);
 eq("median-empty",median([]),null);
 eq("median-nonfinite",median([1,Infinity]),null);
 const oldEvidence=(o,ids)=>o.evidence.every(x=>ids.includes(x));
 const evidenceShape=(o,ids)=>{if(!o||!["known","unknown"].includes(o.category)||!Array.isArray(o.evidence)||o.evidence.some(x=>typeof x!=="string")||!Number.isFinite(o.confidence)||o.confidence<0||o.confidence>1)return "INVALID_SHAPE";if(o.evidence.some(x=>!ids.includes(x)))return "UNKNOWN_EVIDENCE_ID";if(o.category==="known"&&!o.evidence.length)return "KNOWN_WITHOUT_EVIDENCE";return "REFERENCE_CHECK_ONLY"};
 eq("old-known-empty-evidence-false-green",oldEvidence({category:"known",evidence:[]},["a"]),true);
 eq("known-empty-evidence-rejected",evidenceShape({category:"known",evidence:[],confidence:.8},["a"]),"KNOWN_WITHOUT_EVIDENCE");
 eq("unknown-empty-permitted",evidenceShape({category:"unknown",evidence:[],confidence:.1},["a"]),"REFERENCE_CHECK_ONLY");
 eq("valid-id-not-semantic-proof",evidenceShape({category:"known",evidence:["a"],confidence:.9},["a"]),"REFERENCE_CHECK_ONLY");
 eq("missing-id",evidenceShape({category:"known",evidence:["b"],confidence:.9},["a"]),"UNKNOWN_EVIDENCE_ID");
 // Synthetic permission/role contracts for a human reviewer, not a resolver.
 const assess=(intent,action)=>intent==="review-only"&&["edit","deploy","approve"].includes(action)?"OUT_OF_SCOPE":intent==="staged-inspection"&&action==="register"?"OUT_OF_SCOPE":intent==="distill-proposal"&&action==="write-harness"?"OUT_OF_SCOPE":"CHECK_EXISTING_AUTHORIZATION";
 eq("review-not-edit",assess("review-only","edit"),"OUT_OF_SCOPE");
 eq("staging-not-register",assess("staged-inspection","register"),"OUT_OF_SCOPE");
 eq("distill-not-mutate",assess("distill-proposal","write-harness"),"OUT_OF_SCOPE");
 eq("unknown-authority-not-granted",assess("review-only","read"),"CHECK_EXISTING_AUTHORIZATION");
 return checks;
}
console.log(JSON.stringify(run(),null,2));
