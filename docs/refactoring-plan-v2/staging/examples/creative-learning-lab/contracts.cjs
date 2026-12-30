// Executed in a JS isolate; synthetic narrow contracts only.
function run(){
const out=[];const assert=(id,ok)=>{if(!ok)throw Error(id);out.push({id,status:"PASS"})};const eq=(a,b)=>Math.abs(a-b)<1e-8;
const frame=hz=>1000/hz;assert("motion-frame-budget",eq(frame(60),16.666666666666668)&&eq(frame(120),8.333333333333334));
const travel=(t,reduced)=>reduced?240:240*(1-Math.pow(1-t,3));assert("motion-final-state",travel(1,false)===240&&travel(0,true)===240);assert("motion-ease-spacing",travel(.25,false)>60);
const base=2048*2048*4/1048576;assert("3d-texture-base",base===16);assert("3d-mip-approx",eq(base*4/3,64/3));
const srgb=c=>c<=.04045?c/12.92:Math.pow((c+.055)/1.055,2.4);assert("3d-color-v-data",srgb(.5)<.25&&.5!==srgb(.5));
assert("character-speed",eq(1.2/.8,1.5));assert("character-stride-mismatch",eq(2*.8-1.2,.4));
const proof=p=>p.verified&&p.scopeMatch&&p.current;assert("copy-proof-gate",proof({verified:true,scopeMatch:true,current:true})&&!proof({verified:true,scopeMatch:false,current:true}));
const state=(s,saved)=>s==="SUCCEEDED"?"success":s==="PENDING"?"check-status":s==="FAILED"&&saved?"retry-preserved":"recover-unknown";
assert("ux-pending-not-retry",state("PENDING",false)==="check-status");assert("ux-no-false-preservation",state("FAILED",false)==="recover-unknown");assert("ux-confirmed-success",state("SUCCEEDED",false)==="success");
const sum=xs=>xs.filter(x=>x.kind==="A").reduce((s,x)=>s+x.value,0),a=[{kind:"A",value:10},{kind:"B",value:90},{kind:"A",value:20}],b=[{kind:"A",value:40},{kind:"B",value:90},{kind:"A",value:30}];
assert("learning-new-data",sum(a)===30&&sum(b)===70);const grade=(v,expected,systemOk=true)=>!systemOk?"UNSCORED":typeof v==="number"&&Number.isFinite(v)&&eq(v,expected)?"PASS":"FAIL";
assert("learning-hardcode-rejected",grade(30,sum(a))==="PASS"&&grade(30,sum(b))==="FAIL");assert("learning-system-error-not-wrong-answer",grade(0,70,false)==="UNSCORED");assert("learning-nonnumeric",grade("70",70)==="FAIL"&&grade(NaN,70)==="FAIL");
return out;
}
console.log(JSON.stringify(run(),null,2));
