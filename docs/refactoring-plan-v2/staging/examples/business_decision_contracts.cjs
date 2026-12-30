// Synthetic arithmetic and bounded contract tests; no real business evidence.
function run(){
const results=[];const assert=(id,ok)=>{if(!ok)throw Error(id);results.push({id,status:"PASS"})};const eq=(a,b)=>Math.abs(a-b)<1e-9;
assert("ceo-runway",eq(120/(30-12),20/3));assert("ceo-buffer-trigger",(120-30)/18-2===3);
assert("strategy-market-bounds",50000*2000000===100000000000&&10000*2000000===20000000000&&200*2000000===400000000);
const build=m=>40+2*m,buy=m=>4+5*m;assert("cto-crossover",build(12)===buy(12));assert("cto-24-month",build(24)===88&&buy(24)===124);
const capacity=xs=>Math.min(...xs);assert("ops-bottleneck",capacity([50,30,45])===30&&capacity([70,30,45])===30);assert("ops-backlog",40-capacity([50,30,45])===10);assert("ops-improvement-demand-limited",Math.min(40,capacity([50,45,45]))===40);
const a=[2,1,2],b=[2,2,2];assert("hr-rater-exact-agreement",a.filter((x,i)=>x===b[i]).length===2);
assert("okr-distinct-denominators",Math.round(132/266*1000)/10===49.6&&0/266===0);
const breakeven=(fixed,p,v)=>p>v?fixed/(p-v):null;assert("fpa-break-even",breakeven(6000000,10000,4000)===1000);assert("fpa-nonpositive-contribution",breakeven(6000000,4000,4000)===null&&breakeven(6000000,3000,4000)===null);
const cash=receipts=>{let c=120;return receipts.map(r=>c+=r-30)};
assert("fpa-base-cash",JSON.stringify(cash([12,12,12,12,12,12]))==="[102,84,66,48,30,12]");assert("fpa-downside-cash",JSON.stringify(cash([12,12,0,12,12,12]))==="[102,84,54,36,18,0]");
assert("fpa-simple-payback",60000/6000===10);
assert("fundraising-priced-round",eq(20/(80+20),.2));assert("fundraising-follow-on",eq(.8*.75,.6)&&eq(.2*.75,.15)&&eq(.6+.15+.25,1));
const pref=exit=>Math.min(exit,Math.max(20,exit*.2));assert("fundraising-preference-cap",pref(10)===10&&pref(50)===20&&pref(200)===40);
const net=(v,c,m,cost)=>v*c*m-cost;assert("bd-comparable-options",net(3000,.02,10000,250000)===350000&&net(1000,.05,10000,100000)===400000);
assert("analytics-revenue-bridge",(90-100)*10+(12-10)*90===12*90-10*100);
return results;
}
console.log(JSON.stringify(run(),null,2));
