// Synthetic arithmetic and narrow contract assertions only; no platform/customer performance proof.
function run(){
const results=[];const assert=(id,ok)=>{if(!ok)throw Error(id);results.push({id,status:"PASS"})};const eq=(a,b)=>Math.abs(a-b)<1e-9;
assert("aso-install-v-activation",240/1000>200/1000&&96/1000<100/1000);
assert("brand-recognition-v-confusion",45+20+35===100&&45/100===.45&&20/100===.2);
assert("community-answer-rate",24/30>30/40&&6/24<25/30);
assert("content-throughput",20/10===2&&5/2===2.5);
const eligible=u=>u.state==="STARTED"&&u.consent&&!u.suppressed&&u.sent<1;
const base={state:"STARTED",consent:true,suppressed:false,sent:0};
assert("crm-current-consent",eligible(base)&&!eligible({...base,consent:false}));
assert("crm-completion-and-cap",!eligible({...base,state:"COMPLETED"})&&!eligible({...base,sent:1})&&!eligible({...base,suppressed:true}));
const delta=(96/800-20/200)*800;assert("crm-holdout-normalized",eq(delta,16)&&eq(800*30/delta,1500));
assert("cs-revenue-retention",eq((100+20-5-15)/100,1)&&eq((100-5-15)/100,.8));
assert("support-reopen-denominator",eq(15/90,1/6)&&90-15===75);
assert("gtm-segment-economics",400000/10===40000&&2000000/4===500000&&10*80000-400000===400000&&4*800000-2000000===1200000);
assert("growth-funnel-counterexample",1500>1000&&120>100&&30<40&&30/120<40/100);
const lift=.07-.05,se=Math.sqrt(.07*.93/1000+.05*.95/500);
assert("analytics-incremental-v-attributed",eq(lift*1000,20)&&eq(200000/(lift*1000),10000)&&200000/80===2500);
assert("analytics-uncertain-lift",lift-1.96*se<0&&lift+1.96*se>0);
assert("performance-marginal-v-average",300000/30===10000&&500000/40===12500&&(500000-300000)/(40-30)===20000);
assert("performance-negative-marginal",40*15000-500000===100000&&10*15000-200000===-50000);
const facts={F1:{known:true,approved:true},U1:{known:false,approved:true},A1:{known:true,approved:true},F2:{known:true,approved:false}};
const mayAssert=id=>facts[id]?.known===true&&facts[id]?.approved===true;
assert("pr-fact-not-unknown-or-unapproved",mayAssert("F1")&&mayAssert("A1")&&!mayAssert("U1")&&!mayAssert("F2"));
const proof={current:true,verified:true};const present=p=>p.current&&p.verified;
assert("pmm-current-evidence-only",present(proof)&&!present({...proof,current:false})&&!present({...proof,verified:false}));
assert("sales-forecast-v-commit",eq(100*.6+80*.3+40*.1,88)&&0===0);
assert("seo-click-v-outcome",400/8000>400/10000&&60/400>40/400);
assert("social-watch-v-participation",600/1000>200/500&&12>6&&12/40>6/30);
return results;
}
console.log(JSON.stringify(run(),null,2));
