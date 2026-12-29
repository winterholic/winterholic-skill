// Original synthetic checks; not native OS, GPU, model, engine or package tests.
function check(){
 const r=[];const test=(id,actual,expected)=>r.push({id,pass:JSON.stringify(actual)===JSON.stringify(expected),actual,expected});
 // Synthetic benchmark records: do not compare different workload identity or phases.
 const base={device:"synthetic-device",os:"synthetic-os",runtime:"demo-1",model:"model-A",quant:"Q8",backend:"cpu",phase:"warm",input:256,output:32,concurrency:1};
 const key=x=>JSON.stringify(["device","os","runtime","model","quant","backend","phase","input","output","concurrency"].map(k=>x[k]));
 const rows=[{...base,ok:true,ttft:100},{...base,ok:true,ttft:140},{...base,ok:false,ttft:null}];
 const percentile=(v,p)=>{let x=[...v].sort((a,b)=>a-b);return x[Math.ceil(p*x.length)-1]};
 const summarize=x=>({success:x.filter(a=>a.ok).length,failed:x.filter(a=>!a.ok).length,p95:percentile(x.filter(a=>a.ok).map(a=>a.ttft),.95)});
 test("benchmark_context_separation",key(base)!==key({...base,input:4096}),true);
 test("benchmark_cold_separation",key(base)!==key({...base,phase:"cold"}),true);
 test("benchmark_concurrency_separation",key(base)!==key({...base,concurrency:2}),true);
 test("benchmark_failed_not_hidden",summarize(rows),{success:2,failed:1,p95:140});
 const kv=(l,h,d,n,b,batch)=>2*l*h*d*n*b*batch/1048576;
 test("kv_approx_mib",kv(24,8,128,4096,2,1),384);
 test("kv_batch_scaling",kv(24,8,128,4096,2,2),768);
 // One application-owner gate; no claim about actual Swift actors.
 function gate(){let id=0,active=null,value=null;return{start(){active=++id;return active},cancel(){active=null},complete(token,v){if(active!==token)return false;value=v;active=null;return true},value(){return value}}}
 let g=gate(),old=g.start(),latest=g.start();test("new_response_applied",g.complete(latest,"new"),true);test("stale_response_rejected",g.complete(old,"old"),false);test("current_value_preserved",g.value(),"new");let canceled=g.start();g.cancel();test("canceled_response_rejected",g.complete(canceled,"bad"),false);
 // Saved selection is not durable data. Authorization checked on rehydration.
 function restore(saved,account,records){const s=saved.account===account?saved:{query:"",id:null};return{query:s.query,selected:records.find(x=>x.account===account&&x.id===s.id)?.id??null}}
 let saved={account:"A",id:"x",query:"snow"},records=[{account:"A",id:"x"},{account:"B",id:"x"}];
 test("restore_selection",restore(saved,"A",records),{query:"snow",selected:"x"});
 test("restore_deleted",restore(saved,"A",[]),{query:"snow",selected:null});
 test("restore_account_boundary",restore(saved,"B",records),{query:"",selected:null});
 // Abstract resource ownership, not actual GPU disposal.
 const owners=new Map(),disposed=[];function acquire(res,owner){let s=owners.get(res)||new Set();s.add(owner);owners.set(res,s)}function release(res,owner){let s=owners.get(res);if(!s||!s.delete(owner))return false;if(!s.size){owners.delete(res);disposed.push(res)}return true}
 acquire("texture","A");acquire("texture","A");acquire("texture","B");release("texture","A");test("shared_resource_retained",disposed.length,0);test("duplicate_release_rejected",release("texture","A"),false);release("texture","B");test("last_owner_disposal",disposed,["texture"]);
 let sceneGeneration=1;const loadGeneration=sceneGeneration;sceneGeneration++;test("late_scene_load_rejected",loadGeneration===sceneGeneration,false);
 // Integer tick time avoids floating-point partition ambiguity in this limited fixture.
 function run(partitions){let acc=0,x=0,ticks=0,edge=1,actions=0;for(const dt of partitions){acc+=dt;while(acc>=10){acc-=10;x+=2;ticks++;if(edge){edge--;actions++}}}return{x,ticks,actions,acc}}
 test("tick_partition_invariant",run([17,23,60]),run([10,10,10,10,10,10,10,10,10,10]));
 test("edge_consumed_once",run([100]).actions,1);
 let state={prev:3,current:4};function teleport(s,x){return{prev:x,current:x}}function interp(s,a){return s.prev+(s.current-s.prev)*a}
 test("teleport_reset",interp(teleport(state,99),.5),99);
 const catchup=(dt,max)=>({ticks:Math.min(Math.floor(dt/10),max),dropped:Math.max(0,Math.floor(dt/10)-max)*10});
 test("hitch_policy_explicit",catchup(1000,5),{ticks:5,dropped:950});
 // Synthetic SDK consumers: additive signature can change semantics.
 const data=["a","b","c"];const v1={list:()=>data.slice()},safe={list:({limit}={})=>limit===undefined?data.slice():data.slice(0,limit)},bad={list:({limit=2}={})=>data.slice(0,limit)};
 const consumer=x=>x.list().join(",");
 test("old_consumer_baseline",consumer(v1),"a,b,c");
 test("opt_in_preserves_old_consumer",consumer(safe),consumer(v1));
 test("default_change_detected",consumer(bad)!==consumer(v1),true);
 test("new_consumer_opt_in",safe.list({limit:2}),["a","b"]);
 return r;
}
const results=check();console.log(JSON.stringify(results,null,2));if(results.some(x=>!x.pass))process.exitCode=1;
