import {readFileSync} from "node:fs";
function verify(f){
 const score=x=>x.reach*x.impact*x.confidence/x.effort;const r=f.rice;
 const cohort=new Set(f.funnel.cohort),start=new Set(),success=new Set();for(const [u,e] of f.funnel.events){if(!cohort.has(u))continue;if(e==="start")start.add(u);if(e==="success"&&start.has(u))success.add(u)}
 const s=f.simpson.groups;const aggregate=k=>s.reduce((a,g)=>[a[0]+g[k][0],a[1]+g[k][1]],[0,0]);const [an,ad]=aggregate("a"),[bn,bd]=aggregate("b");
 const t=f.retention,d=f.decomposition;
 const orders=new Map(f.orders.orders.map(o=>[o.id,o.amount]));const total=f.orders.orders.reduce((v,o)=>v+o.amount,0),joined=f.orders.items.reduce((v,i)=>v+(orders.get(i.order)??0),0);
 return {
 riceTie:score(r.a)===r.expected&&score(r.b)===r.expected,
 mandatorySeparate:r.tasks.some(t=>t.id===r.required&&t.mandatory),
 funnelDedup:start.size===f.funnel.expectedStart,
 funnelOrdered:success.size===f.funnel.expectedSuccess,
 simpsonReversal:s.every(g=>g.a[0]/g.a[1]>g.b[0]/g.b[1])&&an/ad<bn/bd,
 retentionNRR:Math.abs((t.start+t.expansion-t.contraction-t.churn)/t.start-t.nrr)<1e-9,
 retentionGRR:Math.abs((t.start-t.contraction-t.churn)/t.start-t.grr)<1e-9,
 orderGrain:total===f.orders.expected&&joined===f.orders.wrongJoin&&joined!==total&&orders.size===f.orders.orders.length,
 decomposition:(d.q1-d.q0)*d.p0+d.q0*(d.p1-d.p0)+(d.q1-d.q0)*(d.p1-d.p0)===d.expected&&d.q1*d.p1-d.q0*d.p0===d.expected,
 criticalGate:(f.ai.cases.some(c=>!c.pass&&c.critical)?"BLOCK":"REVIEW")===f.ai.expected,
 observationSeparation:f.research.notes.filter(n=>n.type==="observation").length===f.research.expectedObserved,
 serviceHandoff:f.service.transfers.every(x=>x.accepted&&x.owner&&x.consent)===f.service.expected,
 growthLoop:Math.abs(f.growth.n*f.growth.a*f.growth.i*f.growth.c-f.growth.expected)<1e-9
 }
}
function damage(f){const b=JSON.parse(JSON.stringify(f));b.rice.a.effort=4;b.rice.tasks[0].mandatory=false;b.funnel.events.push(["u3","start"],["u3","success"]);b.simpson.groups[0].a[0]=1;b.retention.nrr=1.35;b.retention.grr=.95;b.orders.expected=400;b.decomposition.expected=400;b.ai.cases[2].critical=false;b.research.notes[1].type="observation";b.service.transfers[0].consent=false;b.growth.expected=400;return b;}
const f=JSON.parse(readFileSync(new URL("./cases.json",import.meta.url),"utf8"));const pos=verify(f),neg=verify(damage(f));console.log("positive",pos,"negative",neg);if(!Object.values(pos).every(Boolean)||!Object.values(neg).every(v=>v===false))process.exitCode=1;
