// Synthetic arithmetic and event contracts, not actual business results.
function runFixtures(){
 const results=[];const check=(x,label)=>{if(!x)throw Error(label)};const test=(name,fn)=>{fn();results.push({name,status:"PASS"})};
 test("weighted_conversion_reversal",()=>{const before=[{n:100,success:40},{n:900,success:90}],after=[{n:900,success:315},{n:100,success:8}];const rate=a=>a.reduce((s,x)=>s+x.success,0)/a.reduce((s,x)=>s+x.n,0);check(after.every((x,i)=>x.success/x.n<before[i].success/before[i].n),"segment rates");check(rate(before)===.13&&rate(after)===.323,"overall");});
 test("unequal_group_incremental_estimate",()=>{const t={n:1000,converted:60},c={n:500,converted:25};check(Math.abs((t.converted/t.n-c.converted/c.n)*t.n-10)<1e-9,"rate adjusted count");check(t.converted-c.converted===35,"naive contrast");});
 test("cash_flow_vs_revenue",()=>{const opening=1000,recognized=600,collected=200,paid=450;check(opening+collected-paid===750,"closing cash");check(opening+recognized-paid===1150,"revenue contrast");});
 test("simplified_cap_table",()=>{const pre=80,newCash=20;check(newCash/(pre+newCash)===.2,"new investor");check(pre/(pre+newCash)===.8,"old shareholders");});
 test("pricing_and_contribution",()=>{for(const [units,expected] of [[0,5000],[100,5000],[300,9000]]){const bill=5000+Math.max(0,units-100)*20;check(bill===expected,"hybrid price");check(bill-units*10>=0,"toy contribution");}});
 test("completed_event_dedup",()=>{const events=[{id:"a",user:"u1",kind:"save_requested"},{id:"b",user:"u1",kind:"save_completed"},{id:"b",user:"u1",kind:"save_completed"},{id:"c",user:"u2",kind:"save_failed"},{id:"d",user:"u3",kind:"save_completed"}];const ids=new Set(events.filter(e=>e.kind==="save_completed").map(e=>e.id));check(ids.size===2,"completed distinct events");check(events.length===5,"raw records");});
 test("cohort_revenue_retention",()=>{const start=1000,expansion=200,contraction=100,churn=150,newRevenue=400;check((start+expansion-contraction-churn)/start===.95,"NRR");check((start-contraction-churn)/start===.75,"GRR");check(start+expansion-contraction-churn+newRevenue===1350,"closing recurring revenue");});
 return results;
}
console.log(JSON.stringify(runFixtures(),null,2));
