// Local synthetic behavior models. No API, database, Next.js or real agent execution.
function run(){
const results=[];const check=(id,ok)=>{if(!ok)throw Error(id);results.push(id)};
function resourceState(resource,execution){return resource==="unknown"?"VERIFY_RESOURCE":resource!=="ready"?"RESOURCE_NOT_READY":execution==="unknown"?"VERIFY_EXECUTION":execution==="failed"?"EXECUTION_FAILED":execution==="done"?"DONE":"WAIT"}
check("managed-resource-unknown",resourceState("unknown","done")==="VERIFY_RESOURCE");check("managed-execution-separate",resourceState("ready","failed")==="EXECUTION_FAILED");
function classify(raw,ids){let o;try{o=JSON.parse(raw)}catch{return "INVALID_JSON"};if(!o||!["known","unknown"].includes(o.category)||!Array.isArray(o.evidence)||!Number.isFinite(o.confidence)||o.confidence<0||o.confidence>1)return "INVALID_SHAPE";return o.evidence.every(x=>ids.includes(x))?"VALID_FIXTURE":"UNKNOWN_EVIDENCE"}
check("gemini-schema-valid-not-grounded",classify('{"category":"known","evidence":["fake"],"confidence":0.8}',["a"])==="UNKNOWN_EVIDENCE");check("gemini-invalid-shape",classify('{"category":"known","evidence":[],"confidence":2}',[])==="INVALID_SHAPE");check("gemini-valid-fixture",classify('{"category":"known","evidence":["a"],"confidence":0.8}',["a"])==="VALID_FIXTURE");
function observe(last,event){if(event.type==="disconnect")return {...last,connection:"lost"};return {...last,connection:"open",server:event.server}}
check("interactions-disconnect-not-terminal",observe({server:"running"},{type:"disconnect"}).server==="running");check("interactions-explicit-terminal",observe({server:"running"},{type:"status",server:"done"}).server==="done");
const cache=new Map();const lookup=(scope,owner,version,load)=>{const key=JSON.stringify([scope,owner,version]);if(!cache.has(key))cache.set(key,load());return cache.get(key)};
check("cache-isolated-explicit-model",lookup("private","a",1,()=>"A")==="A"&&lookup("private","b",1,()=>"B")==="B");check("cache-versioned-refresh-model",lookup("public",null,1,()=>10)===10&&lookup("public",null,2,()=>20)===20);
const project=row=>({name:row.name});check("next-explicit-public-projection",JSON.stringify(project({name:"item",internalNote:"synthetic-private"}))==='{"name":"item"}');
function store(persist){let v="old";return {save(s){if(!s.trim())return false;if(persist)v=s;return true},read(){return v}}}
const buggy=store(false),fixed=store(true);check("self-review-happy-path-false-green",buggy.save("new")===true&&buggy.read()!=="new");check("review-public-contract-fixed",fixed.save("new")&&fixed.read()==="new"&&!fixed.save(" ")&&fixed.read()==="new");
const events=[{session:"S1",cause:"approval"},{session:"S1",cause:"approval"},{session:"S2",cause:"approval"},{session:"S2",cause:"network"}];const count=c=>new Set(events.filter(e=>e.cause===c).map(e=>e.session)).size;check("distill-distinct-session-count",count("approval")===2&&count("network")===1);
const rows=[{owner:"a",total:1},{owner:"b",total:2},{owner:"a",total:3}];const view=user=>rows.filter(r=>r.owner===user).reduce((s,r)=>s+r.total,0);check("database-expected-role-fixture",view("a")===4&&view("b")===2&&view("c")===0);
function median(xs){const a=[...xs].sort((x,y)=>x-y);return a[Math.floor(a.length/2)]}
function compare(a,b){if(a.mode!==b.mode||a.commit!==b.commit||a.lock!==b.lock)return null;return median(b.seconds)-median(a.seconds)}
const A={mode:"cold",commit:"c",lock:"l",seconds:[20,22,24]};check("bundler-reject-incomparable",compare(A,{...A,mode:"warm",seconds:[5,6,7]})===null);check("bundler-matched-median",compare(A,{...A,seconds:[10,12,14]})===-10);
return results
}
console.log(JSON.stringify(run(),null,2));
