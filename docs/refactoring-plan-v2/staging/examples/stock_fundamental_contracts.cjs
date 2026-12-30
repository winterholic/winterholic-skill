// Synthetic research contracts only. No market data or trading integration.
function run(){const out=[];const a=(id,ok)=>{if(!ok)throw Error(id);out.push(id)},eq=(x,y)=>Math.abs(x-y)<1e-9;
a("behavioral-relative-v-difference",eq(.2-.1,.1)&&eq(120/110-1,1/11));a("cio-shared-evidence",new Set(["filing-1","filing-1"]).size===1);
a("deepvalue-ncav",50+80+70-120===80);a("deepvalue-stressed-residual",40+80*.75+70*.4-120-12===-4&&40+80*.9+70*.8-120-8===40);
a("dividend-total-return",eq((85+5-100)/100,-.1));a("dividend-funding",30-18-8-15===-11&&30-10-8-15===-3);
a("garp-eps",eq((99/90)/(100/100)-1,.1));const peg=(pe,g)=>pe>0&&g>0?pe/g:null;a("garp-undefined",peg(20,10)===2&&peg(20,0)===null&&peg(20,-2)===null);
a("growth-customer-bridge",(1000-100+300)*1000===1200000);a("growth-reinvestment",eq(.6*.15,.09)&&eq(.6*.05,.03)&&100-60===40);
const vintages=[{available:"2026-04-30",value:.5},{available:"2026-05-30",value:-.1}];const asof=d=>vintages.filter(x=>x.available<=d).at(-1)?.value;a("macro-no-future-revision",asof("2026-05-10")===.5&&asof("2026-05-31")===-.1&&asof("2026-04-01")===undefined);a("macro-duration",eq(-6*.01,-.06));
a("quality-incremental",eq((28-20)/(200-100),.08)&&eq(28/200,.14));
a("sector-weighting",eq(.7*.12+.2*(-.04)+.1*(-.08),.068)&&eq((.12-.04-.08)/3,0));
a("event-cost-aware",eq((92+1-70)/(100-70),23/30)&&eq(.7*100+.3*70-92-1,-2));
const variance=rho=>.25*.2**2+.25*.3**2+2*.5*.5*.2*.3*rho;a("risk-correlation",eq(variance(.2),.0385)&&eq(Math.sqrt(variance(1)),.25));
const losses=[-3,-2,0,1,2,3,4,6,10,25];a("risk-var-es",losses[Math.ceil(.8*losses.length)-1]===6&&(losses[8]+losses[9])/2===17.5);a("risk-recovery",eq(100/80-1,.25));return out}
console.log(JSON.stringify(run(),null,2));
