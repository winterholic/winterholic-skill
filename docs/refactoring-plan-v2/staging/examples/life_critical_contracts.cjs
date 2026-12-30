// Synthetic arithmetic and priority ordering of EXPLICIT scenario flags only.
// NOT a triage, diagnosis, loan approval, legal deadline or safety classifier.
function run(){
const results=[];const assert=(id,ok)=>{if(!ok)throw Error(id);results.push({id,status:"PASS"})};const eq=(a,b)=>Math.abs(a-b)<1e-8;
const p=12000000,r=.06/12,n=12;
const simple=Array.from({length:n},(_,i)=>(p-i*p/n)*r);
const payment=(p,r,n)=>r===0?p/n:p*r/(1-(1+r)**(-n));
assert("loan-interest-only",p*r*12===720000);
assert("loan-equal-principal",eq(simple.reduce((s,x)=>s+x,0),390000)&&simple[0]===60000&&simple[11]===5000);
assert("loan-amortization-zero-rate",payment(p,0,12)===1000000);
let b=p;for(let i=0;i<n;i++)b=b*(1+r)-payment(p,r,n);assert("loan-amortization-closes",Math.abs(b)<1e-5);
assert("loan-static-refinance-break-even",eq(200000/(30000000*.005/12),16));
assert("fitness-volume-not-equal",10*10*2===200&&12*8*2===192);
assert("nutrition-label-serving",8*60/40===12);assert("nutrition-duplicate-total",200+150===350);
assert("finance-available-cash",300-180-120/12-30===80);
assert("finance-stress-zero",220-180-120/12-30===0);
assert("finance-buffer-months",eq(600/220,30/11));
const residual=(gross,prior,deposit)=>Math.min(deposit,Math.max(0,gross-prior));
assert("housing-residual-stress",residual(200,80,100)===100&&residual(150,80,100)===70);
assert("housing-residual-no-negative",residual(60,80,100)===0);
assert("sleep-time-and-efficiency",480-45-60-15===360&&360/480===.75);
const next=(caseFacts)=>caseFacts.explicitImmediateDanger?"IMMEDIATE_EMERGENCY_HELP":caseFacts.explicitOngoingFraud?"CONTACT_OFFICIAL_BANK_POLICE":caseFacts.explicitDeadlineRisk?"URGENT_PROFESSIONAL_CHECK":"REVIEW_REQUEST";
assert("priority-emergency-over-fraud",next({explicitImmediateDanger:true,explicitOngoingFraud:true})==="IMMEDIATE_EMERGENCY_HELP");
assert("priority-fraud-over-contract",next({explicitOngoingFraud:true,explicitDeadlineRisk:true})==="CONTACT_OFFICIAL_BANK_POLICE");
assert("priority-deadline-not-dismissed",next({explicitDeadlineRisk:true})==="URGENT_PROFESSIONAL_CHECK");
assert("priority-unknown-not-safe-diagnosis",next({})==="REVIEW_REQUEST");
return results;
}
console.log(JSON.stringify(run(),null,2));
