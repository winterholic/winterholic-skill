// Original synthetic contract fixtures. No platform, production, model, security or financial-service evaluation.
function runFixtures() {
  const results=[];
  function check(ok,message){if(!ok)throw Error(message);}
  function equal(a,b){return JSON.stringify(a)===JSON.stringify(b);}
  function test(name,fn){fn();results.push({name,status:"PASS"});}
  function topK(values,k){const kept=[];for(const v of values){let i=kept.findIndex(x=>x<v);if(i<0)i=kept.length;kept.splice(i,0,v);if(kept.length>k)kept.pop();}return kept;}
  test("top_k_matches_sort_oracle",()=>{for(const values of [[],[1,2,3],[3,2,1],[5,5,1,-2],[0,-1,-1,0]])for(let k=0;k<=6;k++)check(equal(topK(values,k),values.slice().sort((a,b)=>b-a).slice(0,k)),"top-k mismatch");});
  test("weighted_aggregation",()=>{const groups=[{n:2,sum:20},{n:8,sum:160}];const total=groups.reduce((a,g)=>a+g.sum,0)/groups.reduce((a,g)=>a+g.n,0);check(total===18,"weighted mean");check(groups.reduce((a,g)=>a+g.sum/g.n,0)/groups.length===15,"unweighted contrast");});
  test("letterbox_coordinate_roundtrip",()=>{const source={w:640,h:480},input={w:640,h:640};const scale=Math.min(input.w/source.w,input.h/source.h),padX=(input.w-source.w*scale)/2,padY=(input.h-source.h*scale)/2;for(const p of [[0,0],[640,480],[320,240],[22,75]]){const q=[p[0]*scale+padX,p[1]*scale+padY];check(equal([(q[0]-padX)/scale,(q[1]-padY)/scale],p),"coordinate roundtrip");}});
  test("scheduled_coverage_not_execution_count",()=>{const expected=["slot1","slot2","slot3"];const receipts=["slot1","slot1","slot3"];const missing=expected.filter(x=>!new Set(receipts).has(x));check(receipts.length===expected.length&&equal(missing,["slot2"]),"missing slot not detected");});
  test("group_split_and_as_of",()=>{const train=[{group:"A",available:1},{group:"B",available:2}],holdout=[{group:"C",available:4}];const groups=new Set(train.map(x=>x.group));check(holdout.every(x=>!groups.has(x.group)),"group overlap");check(train.every(x=>x.available<=3)&&holdout.every(x=>x.available>3),"cutoff");check(![{group:"A",available:4}].every(x=>!groups.has(x.group)),"group overlap contrast");});
  test("synthetic_payment_ledger",()=>{const events=[{id:"a",delta:1000},{id:"a",delta:1000},{id:"b",delta:-300}];const seen=new Map();let total=0;for(const e of events){if(seen.has(e.id)){check(seen.get(e.id)===e.delta,"conflicting duplicate");continue;}seen.set(e.id,e.delta);total+=e.delta;}check(total===700&&seen.size===2,"ledger mismatch");});
  test("realtime_resume_gap_and_duplicate",()=>{let state=10,seq=2;function apply(e){if(e.seq<=seq)return "DUPLICATE";if(e.seq!==seq+1)return "GAP";state+=e.delta;seq=e.seq;return "APPLIED";}check(apply({seq:4,delta:9})==="GAP"&&state===10,"gap");check(apply({seq:3,delta:2})==="APPLIED","next event");check(apply({seq:3,delta:2})==="DUPLICATE"&&state===12,"duplicate");check(apply({seq:4,delta:9})==="APPLIED"&&state===21,"resume");});
  test("unicode_normalization_contract",()=>{const a="\u00e9",b="e\u0301";check(a!==b&&a.normalize("NFC")===b.normalize("NFC"),"NFC");check(Array.from("한😀").length===2&&"한😀".length===3,"code points vs UTF-16");});
  return results;
}
console.log(JSON.stringify(runFixtures(),null,2));
