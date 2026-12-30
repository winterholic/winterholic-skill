// Original synthetic decision examples; no external I/O or live operation.
function run(){
 const checks=[];const eq=(id,actual,expected)=>{if(JSON.stringify(actual)!==JSON.stringify(expected))throw Error(id+" "+JSON.stringify({actual,expected}));checks.push({id,actual,expected})};
 // Synthetic product contract: selection is a frozen set of identifiers, not a moving query.
 const records=[{id:"r1",group:"north",amount:50,eligible:true},{id:"r2",group:"north",amount:null,eligible:true},{id:"r3",group:"south",amount:0,eligible:true},{id:"r4",group:"north",amount:90,eligible:false}];
 function select(rows,filter){return rows.filter(r=>r.group===filter&&r.eligible).map(r=>r.id)}
 const frozen=select(records,"north"),later=[...records,{id:"r5",group:"north",amount:80,eligible:true}];
 eq("frozen-selection",frozen,["r1","r2"]);eq("live-filter-new-row",select(later,"north"),["r1","r2","r5"]);eq("new-row-not-confirmed",frozen.includes("r5"),false);
 function summary(rows,ids){const selected=ids.map(id=>rows.find(r=>r.id===id));if(selected.some(r=>!r))throw Error("missing selected record");const known=selected.filter(r=>r.amount!==null);return {count:selected.length,known:known.length,missing:selected.length-known.length,total:known.reduce((s,r)=>s+r.amount,0)}}
 eq("mixed-known-missing",summary(records,frozen),{count:2,known:1,missing:1,total:50});
 eq("observed-zero",summary(records,["r3"]),{count:1,known:1,missing:0,total:0});
 // Outcome projection uses authoritative per-target receipts; no request execution.
 function outcome(ids,receipts){if(new Set(ids).size!==ids.length||!ids.length)throw Error("invalid target set");const index=new Map();for(const r of receipts){if(!ids.includes(r.id)||index.has(r.id))throw Error("unexpected receipt");index.set(r.id,r.state)}const groups={done:[],rejected:[],unknown:[],pending:[]};for(const id of ids){const state=index.get(id)||"unknown";if(!Object.hasOwn(groups,state))throw Error("invalid state");groups[state].push(id)}return {groups,complete:groups.done.length===ids.length,canRetry:groups.rejected,checkStatus:[...groups.unknown,...groups.pending]}}
 const p=outcome(["r1","r2","r3","r4"],[{id:"r1",state:"done"},{id:"r2",state:"rejected"},{id:"r3",state:"pending"}]);
 eq("partial-result",p.complete,false);eq("already-done-excluded",p.canRetry,["r2"]);eq("missing-receipt-is-unknown",p.groups.unknown,["r4"]);eq("pending-unknown-status-first",p.checkStatus,["r4","r3"]);
 eq("full-success-only",outcome(["r1"],[{id:"r1",state:"done"}]).complete,true);
 let rejected=false;try{outcome(["r1"],[{id:"r1",state:"done"},{id:"r1",state:"rejected"}])}catch{rejected=true}eq("contradictory-receipt-rejected",rejected,true);
 // A filter result is not a network result. Cached rows are visibly stale if refresh fails.
 function display(x){if(x.request==="denied")return "access";if(x.request==="failed")return x.hasCache?"stale-with-error":"error";if(x.request==="loading")return x.hasCache?"refreshing":"loading";if(x.request!=="ok")return "unknown";if(x.total===0)return "empty-dataset";if(x.visible===0)return "no-match";return "ready"}
 eq("first-use-empty",display({request:"ok",total:0,visible:0}),"empty-dataset");eq("filtered-empty",display({request:"ok",total:20,visible:0}),"no-match");eq("refresh-failed-with-cache",display({request:"failed",hasCache:true}),"stale-with-error");eq("denied-does-not-show-cache",display({request:"denied",hasCache:true}),"access");
 // Proposed component policy, not universal design rules or a DTCG parser.
 const palette={navy:"#142C40",paper:"#FFFFFF",mist:"#E8EFF4",blue:"#245E9B",white:"#FFFFFF",teal:"#0F6158",sand:"#F3E9D5",amber:"#87500A",rose:"#A32838"};
 const themes={work:{surface:"paper",text:"navy",action:"blue",onAction:"white",warning:"amber",danger:"rose"},field:{surface:"sand",text:"navy",action:"teal",onAction:"white",warning:"amber",danger:"rose"}};
 const roles=["surface","text","action","onAction","warning","danger"];
 function compile(t){if(roles.some(k=>!Object.hasOwn(t,k)||!Object.hasOwn(palette,t[k])))throw Error("missing semantic role");return Object.fromEntries(roles.map(k=>[k,palette[t[k]]]))}
 const lum=hex=>{const ch=[1,3,5].map(i=>parseInt(hex.slice(i,i+2),16)/255).map(v=>v<=.04045?v/12.92:((v+.055)/1.055)**2.4);return ch[0]*.2126+ch[1]*.7152+ch[2]*.0722};
 const contrast=(a,b)=>(Math.max(lum(a),lum(b))+.05)/(Math.min(lum(a),lum(b))+.05);
 const pairs=[["text","surface"],["onAction","action"],["warning","surface"],["danger","surface"]];
 const contrastResult=Object.fromEntries(Object.entries(themes).map(([id,t])=>{const p=compile(t);return [id,pairs.map(([a,b])=>({a,b,ratio:Math.round(contrast(p[a],p[b])*100)/100}))]}));
 eq("all-eight-selected-text-pairs",Object.values(contrastResult).flat().every(p=>p.ratio>=4.5),true);
 eq("role-kept-when-palette-changes",compile(themes.work).action!==compile(themes.field).action,true);
 rejected=false;try{compile({...themes.work,onAction:"absent"})}catch{rejected=true}eq("missing-role-target-rejected",rejected,true);
 const wrong=compile({...themes.work,onAction:"blue"});eq("valid-palette-but-invalid-pair",contrast(wrong.action,wrong.onAction),1);
 // Example composition contract: independent axes constrained by real interaction semantics.
 function recipe({kind,interaction,selection,detail,destructive,confirmation}){const errors=[];if(kind==="table"&&interaction==="cell-navigation")errors.push("requires-composite-grid-contract");if(kind==="grid"&&interaction!=="cell-navigation")errors.push("grid-without-keyboard-contract");if(selection==="query-live"&&destructive)errors.push("unfrozen-destructive-target");if(destructive&&confirmation!=="review")errors.push("missing-review");if(detail==="modal"&&interaction==="cell-navigation")errors.push("nested-focus-management-needs-explicit-design");return errors}
 const simple={kind:"table",interaction:"native-controls",selection:"frozen",detail:"side",destructive:false,confirmation:"none"};
 eq("plain-table-native-controls",recipe(simple),[]);eq("table-cell-navigation-not-native",recipe({...simple,interaction:"cell-navigation"}),["requires-composite-grid-contract"]);eq("grid-no-keyboard-contract",recipe({...simple,kind:"grid"}),["grid-without-keyboard-contract"]);eq("unfrozen-dangerous-scope",recipe({...simple,selection:"query-live",destructive:true}),["unfrozen-destructive-target","missing-review"]);eq("reviewed-frozen-scope",recipe({...simple,destructive:true,confirmation:"review"}),[]);
 // A concrete layout budget is a planning example, not a browser measurement.
 const width=(viewport,margin,sidebar,gutter,columns)=>Math.floor((viewport-margin*2-sidebar-gutter*(columns-1))/columns);
 eq("desktop-12-column-example",width(1440,48,240,24,12),70);
 eq("mobile-4-column-example",width(390,20,0,12,4),78);
 return {checks,observations:{frozen,liveAfterInsert:select(later,"north"),partialOutcome:p,contrast:contrastResult,gridWidthExample:{desktop:70,mobile:78}},limits:["Synthetic data and manually authored decision contracts; no browser, backend action, accessibility audit, real customer research or independent evaluation.","Contrast pairs are selected opaque sRGB foreground/background values; no whole rendered screen certification.","Composition constraints are product-specific illustrative rules, not a general design standard or DTCG validation.","Retry classification assumes rejection is authoritative and retryable in this fictional contract; real error reasons and deduplication must be checked."]};
}
console.log(JSON.stringify(run(),null,2));
