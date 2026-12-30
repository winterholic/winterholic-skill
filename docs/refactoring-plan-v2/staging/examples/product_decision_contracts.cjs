// Synthetic product contracts, not market/user/production evidence.
function run(){
 const results=[];const assert=(id,ok)=>{if(!ok)throw Error(id);results.push({id,status:"PASS"})};
 const state={work:"READY",visibility:"PRIVATE",notification:"FAILED"};assert("P1-save-not-public",state.work==="READY"&&state.visibility==="PRIVATE");assert("P2-notification-failure-not-work-failure",state.notification==="FAILED"&&state.work==="READY");
 const total=10,mandatory=2,discovery=1;assert("PM-budget-feasible",mandatory+discovery+7===total);assert("PM-budget-all-features-infeasible",mandatory+discovery+7+4+5>total);
 const models=[{correct:90,critical:2},{correct:85,critical:0}];assert("AI-mean-does-not-pass-critical-gate",models[0].correct>models[1].correct&&models[0].critical>0);
 const mrr=100,exp=30,down=5,churn=10;assert("B2B-NRR",(mrr+exp-down-churn)/mrr===1.15);assert("B2B-GRR",(mrr-down-churn)/mrr===.85);
 assert("growth-one-generation",100*.4*3*.25===30);
 const outcomes=["independent","independent","independent","assisted","assisted","failed"];assert("UX-independent-v-assisted",outcomes.filter(x=>x==="independent").length===3&&outcomes.filter(x=>x==="assisted").length===2);
 assert("service-backlog",60-2*20===20);
 assert("analytics-mix-paradox",24/40>10/20&&57/60>72/80&&(24+57)/100<(10+72)/100);
 const usages=[100,300,1000],cost=u=>3000+30*u,flat=u=>15000-cost(u),hybrid=u=>10000+50*Math.max(0,u-200)-cost(u);
 assert("pricing-flat",JSON.stringify(usages.map(flat))==="[9000,3000,-18000]");assert("pricing-hybrid",JSON.stringify(usages.map(hybrid))==="[4000,3000,17000]");
 return results;
}
console.log(JSON.stringify(run(),null,2));
