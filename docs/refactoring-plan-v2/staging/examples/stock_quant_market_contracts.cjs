// Synthetic arithmetic and timestamp contracts only. No real trading or backtest.
function run(){const out=[];const a=(id,ok)=>{if(!ok)throw Error(id);out.push(id)},eq=(x,y)=>Math.abs(x-y)<1e-9;
const cost=40*(101-100)+30*(102-100)+30*(104-100)+3;a("execution-shortfall-with-unfilled",cost===223&&cost/10000*10000===223);a("execution-vwap-filled-only",eq((40*101+30*102)/70,7100/70));
a("factor-single-observation-residual",eq(.02-.002-(1.2*.01+.4*(-.005)),.008));a("factor-uncertainty-crosses-zero",.2-1.96*.3<0&&.2+1.96*.3>0);
const firstHit=p=>p.find(x=>x>=104||x<=98);const pathA=[100,105,97,101],pathB=[100,97,105,101];const ohlc=p=>[p[0],Math.max(...p),Math.min(...p),p.at(-1)];a("intraday-same-ohlc-opposite-outcome",JSON.stringify(ohlc(pathA))===JSON.stringify(ohlc(pathB))&&firstHit(pathA)===105&&firstHit(pathB)===97);
a("intraday-net-negative",eq(.45*3-.55*2-.5,-.25));
const available=(row,t)=>row.available<=t;a("ml-no-future-feature",!available({event:1,available:4},3)&&available({event:1,available:4},4));const overlaps=(a,b)=>a.start<=b.end&&b.start<=a.end;a("ml-label-overlap",overlaps({start:1,end:7},{start:6,end:9})&&!overlaps({start:1,end:5},{start:6,end:9}));
a("runner-registered-v-issued",1000000+100000===1100000&&1000000+500000!==1100000);a("runner-volume-not-unique",4000000/800000===5);
a("pattern-confirmation-lag",5+2===7&&6<7);a("pattern-agreement",7/10===.7);
const brier=xs=>xs.reduce((sum,[p,y])=>sum+(p-y)**2,0)/xs.length;a("scorecard-completed-only",eq(brier([[.8,0],[.6,1],[.2,0]]),.28)&&eq(brier([[.5,0],[.5,1],[.5,0]]),.25));a("scorecard-coverage",3/4===.75);
a("statarb-z",eq((100-1.2*80-1)/2,1.5));const half=phi=>phi>0&&phi<1?Math.log(.5)/Math.log(phi):null;a("statarb-half-life-domain",eq(half(.8),3.1062837195053903)&&half(1)===null&&half(-.8)===null);
a("swing-relative-v-pp",eq(115/110-1,1/22)&&eq(.15-.10,.05));a("swing-gap",eq(84/100-1,-.16));
const payoff=s=>s+Math.max(90-s,0)-103;a("tail-whole-portfolio",payoff(60)===-13&&payoff(110)===7);a("tail-roll-cost",3*4===12);
a("trend-complete-bars",([90,92,94,96].reduce((s,x)=>s+x,0)/4)===93);a("trend-next-available-price",eq(120/108-1,1/9)&&eq(120/100-1,.2));a("trend-simple-turnover-cost",eq(6*.005,.03));
return out}
console.log(JSON.stringify(run(),null,2));
