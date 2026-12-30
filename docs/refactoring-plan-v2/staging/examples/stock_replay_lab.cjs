// Synthetic point-in-time accounting and evidence contracts only.
function run(){
  const checks=[],observations={};
  function test(id,actual,expected){if(JSON.stringify(actual)!==JSON.stringify(expected))throw Error(id+": "+JSON.stringify({actual,expected}));checks.push({id,actual,expected,status:"PASS"})}
  function rejected(fn){try{fn();return false}catch{return true}}
  const safe=n=>Number.isSafeInteger(n);
  // Integer cents and whole shares, all timestamps are invented UTC sequence units.
  function asOf(rows,asset,metric,t){
    const valid=rows.filter(r=>r.asset===asset&&r.metric===metric&&r.published<=t&&r.available<=t&&r.periodEnd<=t);
    if(valid.some(r=>r.available<r.published))throw Error("invalid timestamp contract");
    const dedup=new Map();
    for(const r of valid){
      const key=JSON.stringify([r.periodEnd,r.revision]);
      if(dedup.has(key)&&dedup.get(key).value!==r.value)throw Error("conflicting revision");
      dedup.set(key,r)
    }
    return [...dedup.values()].sort((a,b)=>b.periodEnd-a.periodEnd||b.revision-a.revision)[0]?.value??null;
  }
  const rows=[
    {asset:"A",metric:"eps",periodEnd:0,published:2,available:5,revision:2,value:90},
    {asset:"A",metric:"eps",periodEnd:0,published:1,available:2,revision:1,value:100},
    {asset:"A",metric:"eps",periodEnd:4,published:6,available:7,revision:1,value:0},
    {asset:"A",metric:"eps",periodEnd:-4,published:1,available:3,revision:7,value:120},
    {asset:"B",metric:"eps",periodEnd:0,published:1,available:2,revision:1,value:500}
  ];
  test("pit-before-first-availability",asOf(rows,"A","eps",1),null);
  test("pit-publication-not-availability",asOf(rows,"A","eps",4),100);
  test("pit-shuffled-revisions",asOf(rows,"A","eps",5),90);
  test("pit-new-period-zero-not-missing",asOf(rows,"A","eps",7),0);
  test("pit-order-invariant",asOf([...rows].reverse(),"A","eps",5),90);
  test("pit-conflicting-revision-rejected",rejected(()=>asOf([...rows,{...rows[1],value:999}],"A","eps",4)),true);
  test("pit-future-period-excluded",asOf([...rows,{...rows[1],periodEnd:20,value:999}], "A","eps",5),90);
  const membership=[{id:"A",listed:1,delisted:null},{id:"B",listed:1,delisted:4},{id:"C",listed:3,delisted:null}];
  const universe=t=>membership.filter(x=>x.listed<=t&&(x.delisted===null||t<x.delisted)).map(x=>x.id).sort();
  test("historical-universe-includes-later-delisting",universe(2),["A","B"]);
  test("historical-universe-excludes-not-yet-listed",universe(1),["A","B"]);
  test("current-universe-not-historical",universe(4),["A","C"]);
  // A deliberately small accounting replay. Raw prices only; no adjusted series.
  // Each event is externally specified, not an executable market strategy.
  function replay(events,startCash){
    let cash=startCash,qty={},mark={},active={},pending=new Map(),journal=[],last=-Infinity;
    let fees=0,dividends=0,settlements=0,buyNotional=0,sellNotional=0;
    const add=(e,status,extra={})=>journal.push({t:e.t,type:e.type,id:e.id,status,...extra});
    for(const e of events){
      if(!safe(e.t)||e.t<=last)throw Error("nonmonotone event clock");last=e.t;
      const id=e.id;
      switch(e.type){
        case "list":if(active[id]!==undefined)throw Error("duplicate listing");active[id]=true;qty[id]=0;add(e,"LISTED");break;
        case "signal":
          if(!active[id]||pending.has(e.order)||!safe(e.shares)||e.shares<=0||!["buy","sell"].includes(e.side))throw Error("invalid signal");
          pending.set(e.order,{id,side:e.side,remaining:e.shares,decision:e.t});
          add(e,"PENDING",{order:e.order});break;
        case "bar":
          // Quotes are not executable; require a later explicit synthetic liquidity event.
          if(!active[id]||!safe(e.price)||e.price<=0)throw Error("invalid quote");
          mark[id]=e.price;add(e,"MARK");break;
        case "liquidity":{
          const p=pending.get(e.order);
          if(!p||p.id!==id||!active[id]||e.t<=p.decision)throw Error("invalid fill clock or id");
          if(e.halted||e.price===null){add(e,"NO_FILL",{order:e.order,remaining:p.remaining});break}
          if(!safe(e.price)||e.price<=0||!safe(e.capacity)||e.capacity<0||!safe(e.fee)||e.fee<0)throw Error("invalid fill inputs");
          const n=Math.min(p.remaining,e.capacity);
          if(!n){add(e,"NO_FILL",{order:e.order,remaining:p.remaining});break}
          const notional=n*e.price;
          if(!safe(notional))throw Error("overflow");
          if(p.side==="buy"){
            if(cash<notional+e.fee)throw Error("insufficient cash");
            cash-=notional+e.fee;qty[id]+=n;buyNotional+=notional;
          }else{
            if(qty[id]<n)throw Error("insufficient holdings");
            cash+=notional-e.fee;qty[id]-=n;sellNotional+=notional;
          }
          fees+=e.fee;p.remaining-=n;
          add(e,p.remaining?"PARTIAL":"FILLED",{order:e.order,shares:n,price:e.price,fee:e.fee,remaining:p.remaining});
          if(!p.remaining)pending.delete(e.order);
          break;
        }
        case "cancel":
          if(!pending.has(e.order)||pending.get(e.order).id!==id)throw Error("missing order");
          add(e,"CANCELED",{order:e.order,remaining:pending.get(e.order).remaining});pending.delete(e.order);break;
        case "split":
          if(!active[id]||!safe(e.ratio)||e.ratio<2)throw Error("unsupported split");
          // Teaching fixture requires no open order across corporate actions.
          if([...pending.values()].some(o=>o.id===id))throw Error("unresolved corporate-action order");
          qty[id]*=e.ratio;delete mark[id];add(e,"SPLIT",{shares:qty[id]});break;
        case "dividend":
          if(!active[id]||!safe(e.cents)||e.cents<0)throw Error("invalid dividend");
          // Contract: entitlement is explicitly supplied, not inferred from pay-date shares.
          if(!safe(e.entitled)||e.entitled<0)throw Error("invalid entitlement");
          dividends+=e.entitled*e.cents;cash+=e.entitled*e.cents;add(e,"CREDIT",{amount:e.entitled*e.cents});break;
        case "delist":
          if(!active[id]||!safe(e.settlement)||e.settlement<0)throw Error("unknown delisting settlement");
          if([...pending.values()].some(o=>o.id===id))throw Error("unresolved delisting order");
          settlements+=qty[id]*e.settlement;cash+=qty[id]*e.settlement;qty[id]=0;active[id]=false;delete mark[id];add(e,"SETTLED");break;
        default:throw Error("unknown event")
      }
      if(!safe(cash)||cash<0||Object.values(qty).some(n=>!safe(n)||n<0))throw Error("ledger invariant");
    }
    const known=Object.keys(qty).every(id=>qty[id]===0||mark[id]!==undefined);
    const equity=known?cash+Object.entries(qty).reduce((s,[id,n])=>s+n*(mark[id]??0),0):null;
    if(cash!==startCash-buyNotional+sellNotional-fees+dividends+settlements)throw Error("cash reconciliation");
    return {cash,qty,equity,fees,dividends,settlements,buyNotional,sellNotional,pending:[...pending].map(([order,v])=>({order,...v})),journal};
  }
  const events=[
    {t:1,type:"list",id:"A"},{t:2,type:"list",id:"B"},
    {t:3,type:"signal",id:"A",order:"A1",side:"buy",shares:10},
    {t:4,type:"bar",id:"A",price:1000},
    {t:5,type:"liquidity",id:"A",order:"A1",price:1100,capacity:6,fee:25},
    {t:6,type:"liquidity",id:"A",order:"A1",price:null,capacity:4,fee:0,halted:true},
    {t:7,type:"cancel",id:"A",order:"A1"},
    {t:8,type:"bar",id:"A",price:1100},
    {t:9,type:"split",id:"A",ratio:2},
    {t:10,type:"bar",id:"A",price:550},
    {t:11,type:"signal",id:"A",order:"A2",side:"sell",shares:2},
    {t:12,type:"liquidity",id:"A",order:"A2",price:550,capacity:2,fee:10},
    {t:13,type:"dividend",id:"A",cents:10,entitled:12},
    {t:14,type:"signal",id:"B",order:"B1",side:"buy",shares:5},
    {t:15,type:"liquidity",id:"B",order:"B1",price:200,capacity:5,fee:5},
    {t:16,type:"bar",id:"B",price:200},
    {t:17,type:"delist",id:"B",settlement:40},
    {t:18,type:"bar",id:"A",price:600}
  ];
  const start=20000;
  const at=n=>replay(events.slice(0,n),start),final=at(events.length);
  test("bar-does-not-fill-close-signal",at(4).qty.A,0);
  test("partial-fill-actual-price",at(5).buyNotional,6600);
  test("halt-retains-unfilled",at(6).pending[0].remaining,4);
  test("cancel-releases-pending-not-cash",at(7).pending.length,0);
  test("split-invalidates-stale-mark",at(9).equity,null);
  test("split-preserves-equity-after-raw-repricing",at(8).equity,at(10).equity);
  test("split-doubles-shares",at(10).qty.A,12);
  test("dividend-entitlement-not-pay-date-position",[at(13).qty.A,at(13).dividends],[10,120]);
  test("delist-realized-settlement",final.settlements,200);
  test("delist-removes-position",final.qty.B,0);
  test("all-fees",[final.fees,final.buyNotional,final.sellNotional],[40,7600,1100]);
  // Independent hand-calculated oracle: 20000-6600-25+1100-10+120-1000-5+200=13780
  test("cash-independent-oracle",final.cash,13780);
  test("ending-equity-independent-oracle",final.equity,19780);
  test("gross-net-cost-difference",replay(events.map(e=>e.type==="liquidity"?{...e,fee:0}:e),start).equity-final.equity,40);
  test("reject-same-timestamp-fill",rejected(()=>replay([{t:1,type:"list",id:"A"},{t:2,type:"signal",id:"A",order:"x",side:"buy",shares:1},{t:2,type:"liquidity",id:"A",order:"x",price:100,capacity:1,fee:0}],start)),true);
  test("reject-unresolved-delisting",rejected(()=>replay(events.map(e=>e.type==="delist"?{...e,settlement:null}:e),start)),true);
  test("reject-open-order-across-split",rejected(()=>replay(events.filter(e=>e.type!=="cancel"),start)),true);
  const noDelistLoss=replay(events.map(e=>e.type==="delist"?{...e,settlement:200}:e),start);
  test("omitted-delisting-loss-inflation",noDelistLoss.equity-final.equity,800);
  const drawdown=xs=>{let high=-Infinity,dd=0;for(const x of xs){if(!safe(x)||x<0)throw Error("bad NAV");high=Math.max(high,x);if(high>0)dd=Math.max(dd,(high-x)/high)}return dd};
  const path=[10000,11000,8800,9900,12100];
  test("drawdown-peak-not-start",drawdown(path),0.2);
  const gross=(12100/10000)-1,net=(final.equity/start)-1;
  test("return-percent-v-percentage-points",Math.round(gross*100),21);
  test("replay-net-return-bps",Math.round(net*10000),-110);
  // Marking missing data must not be silently treated as zero or last known fill.
  const incomplete=replay(events.slice(0,5),start);
  test("prior-quote-explicit-mark-not-fill",[incomplete.qty.A,incomplete.equity],[6,19375]);
  const noMark=replay(events.filter(e=>!(e.type==="bar"&&e.id==="A"&&e.t>=10)),start);
  test("missing-post-split-mark-not-zero",noMark.equity,null);
  // Scorecard coverage and scoring of forecasts made before outcomes.
  const forecasts=[{p:.8,y:0,issued:1,outcome:2},{p:.6,y:1,issued:1,outcome:2},{p:.2,y:0,issued:1,outcome:2},{p:.9,y:null,issued:1,outcome:8},{p:1,y:1,issued:3,outcome:2}];
  const eligible=forecasts.filter(x=>x.issued<x.outcome&&x.outcome<=5&&[0,1].includes(x.y));
  const score=eligible.reduce((s,x)=>s+(x.p-x.y)**2,0)/eligible.length;
  test("scorecard-no-hindsight-or-unresolved",eligible.length,3);
  test("scorecard-brier-milli",Math.round(score*1000),280);
  observations.pointInTime={at1:asOf(rows,"A","eps",1),at4:asOf(rows,"A","eps",4),at5:asOf(rows,"A","eps",5),at7:asOf(rows,"A","eps",7)};
  observations.replay={startCash:start,final,withoutFeesEquity:final.equity+final.fees,omittedLossCounterfactualEquity:noDelistLoss.equity,netReturnBps:Math.round(net*10000)};
  observations.drawdown={path,maxDrawdown:drawdown(path)};
  return {checks,observations,limitations:["All timestamps, instruments, prices, quantities, events and settlements are invented. No market data or trading connection.","Externally specified event path, no strategy selection, exchange fill simulation, market impact, fractional shares, tax, FX or borrow.","Explicit integer-cent and whole-share contract; corporate-action entitlements supplied externally. Unknown settlement blocks; unresolved marks return null.","Local arithmetic/accounting test; no alpha, model effectiveness or investment recommendation."]};
}
console.log(JSON.stringify(run(),null,2));
