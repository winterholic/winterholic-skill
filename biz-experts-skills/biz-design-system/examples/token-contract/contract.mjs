// Original flat alias fixture, not full DTCG parser.
function resolve(sets){
  const map=Object.assign({},...sets),done={},visiting=new Set();
  function get(k){
    if(Object.prototype.hasOwnProperty.call(done,k))return done[k];
    if(!Object.prototype.hasOwnProperty.call(map,k))throw Error("missing "+k);
    if(visiting.has(k))throw Error("cycle "+k);
    visiting.add(k); const v=map[k],m=typeof v==="string"&&v.match(/^\{([^{}]+)\}$/);
    const result=m?get(m[1]):v;visiting.delete(k);done[k]=result;return result;
  }
  for(const k of Object.keys(map))get(k);return done;
}
function dsTests(){
  const assert=(x,m)=>{if(!x)throw Error(m);};
  const palette={"palette.teal":"#164e63","palette.plum":"#581c87","palette.white":"#ffffff","palette.slate":"#172033"};
  const light={"action.bg":"{palette.teal}","action.fg":"{palette.white}","brand.accent":"{palette.teal}"};
  const dark={"action.bg":"{palette.white}","action.fg":"{palette.slate}"};
  const brand={"action.bg":"{palette.plum}","brand.accent":"{palette.plum}"};
  const allowed={"action.bg":["#164e63","#581c87","#ffffff"],"brand.accent":["#164e63","#581c87"]};
  const lum=(h)=>{let x=h.slice(1).match(/../g).map(v=>parseInt(v,16)/255).map(v=>v<=.04045?v/12.92:((v+.055)/1.055)**2.4);return x[0]*.2126+x[1]*.7152+x[2]*.0722;};
  let combinations=0;for(const b of [{},brand])for(const m of [{},dark]){
    const v=resolve([palette,light,b,m]);
    for(const k of Object.keys(allowed))assert(allowed[k].includes(v[k]),"candidate "+k);
    const l=[lum(v["action.bg"]),lum(v["action.fg"])].sort((a,b)=>b-a);
    assert((l[0]+.05)/(l[1]+.05)>=4.5,"contrast");combinations++;
  }
  assert(resolve([palette,light,brand,dark])["action.bg"]==="#ffffff","precedence");
  for(const [v,reason] of [[{a:"{b}"},"missing"],[{a:"{b}",b:"{a}"},"cycle"]]){
    let caught=false;try{resolve([v]);}catch(e){caught=e.message.startsWith(reason);}assert(caught,reason);
  }
  return "4 theme/brand combinations PASS, precedence PASS, missing reference PASS, cycle PASS";
}
console.log(dsTests());
