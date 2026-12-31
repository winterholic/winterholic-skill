// Original synthetic state contract; not server or UI proof.
function reducer(s,e){
  switch(e.type){
    case "EDIT": return ["draft","failed","succeeded"].includes(s.phase)?{...s,phase:"draft",draft:e.value}:s;
    case "SUBMIT": return ["draft","failed"].includes(s.phase)&&e.id&&e.id!==s.id?{...s,phase:"pending",id:e.id}:s;
    case "TIMEOUT": return s.phase==="pending"&&s.id===e.id?{...s,phase:"unknown"}:s;
    case "RESOLVE": return ["pending","unknown"].includes(s.phase)&&s.id===e.id?{...s,phase:e.ok?"succeeded":"failed"}:s;
    default:return s;
  }
}
function uxTests(){
  const eq=(a,b)=>{if(JSON.stringify(a)!==JSON.stringify(b))throw Error(JSON.stringify({a,b}));};
  let s={phase:"draft",draft:"draft value",id:null};
  s=reducer(s,{type:"SUBMIT",id:"r1"});eq(s.phase,"pending");
  eq(reducer(s,{type:"SUBMIT",id:"r2"}),s);
  s=reducer(s,{type:"TIMEOUT",id:"r1"});eq(s.phase,"unknown");
  eq(reducer(s,{type:"SUBMIT",id:"r2"}),s);
  s=reducer(s,{type:"RESOLVE",id:"r1",ok:false});eq([s.phase,s.draft],["failed","draft value"]);
  s=reducer(s,{type:"SUBMIT",id:"r2"});eq(s.phase,"pending");
  eq(reducer(s,{type:"RESOLVE",id:"r1",ok:true}),s);
  s=reducer(s,{type:"RESOLVE",id:"r2",ok:true});eq(s.phase,"succeeded");
  eq(reducer(s,{type:"TIMEOUT",id:"r2"}),s);
  return "9 assertions PASS: accept, duplicate, timeout, uncertain retry, draft preserved, retry, stale reply, success, late timeout";
}
console.log(uxTests());
