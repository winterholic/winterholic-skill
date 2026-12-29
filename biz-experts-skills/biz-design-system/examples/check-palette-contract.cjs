// Limited educational fixture, not a general DTCG validator. Run: node check-palette-contract.cjs
function runFixture(f){
 const index=new Map(),errors=[];
 function visit(node,path=[],inherited){
   if(!node||typeof node!=="object"||Array.isArray(node)){errors.push("invalid node:"+path.join("."));return;}
   const type=node.$type||inherited;
   if(Object.hasOwn(node,"$value")){
     if(Object.keys(node).some(k=>!k.startsWith("$")))errors.push("mixed group/token:"+path.join("."));
     index.set(path.join("."),{value:node.$value,explicit:node.$type,inherited});
     return;
   }
   for(const [k,v] of Object.entries(node)){if(k.startsWith("$"))continue;if(/[{}.]/.test(k))errors.push("invalid name:"+k);visit(v,[...path,k],type);}
 }
 visit(f.tokens);
 const resolve=(key,stack=[])=>{if(stack.includes(key))throw Error("cycle:"+key);const x=index.get(key);if(!x)throw Error("missing:"+key);if(typeof x.value==="string"&&/^\{[^{}]+\}$/.test(x.value)){const resolved=resolve(x.value.slice(1,-1),[...stack,key]);if(x.explicit&&x.explicit!==resolved.type)throw Error("alias type:"+key);return resolved;}const t=x.explicit||x.inherited;if(!t)throw Error("missing type:"+key);if(t==="color"&&!(x.value?.colorSpace==="srgb"&&x.value.components?.length===3&&x.value.components.every(v=>typeof v==="number"&&v>=0&&v<=1)))throw Error("bad color:"+key);if(t==="dimension"&&!(typeof x.value?.value==="number"&&["px","rem"].includes(x.value.unit)))throw Error("bad dimension:"+key);return{type:t,value:x.value};};
 const luminance=v=>v.components.map(x=>x<=.04045?x/12.92:((x+.055)/1.055)**2.4).reduce((s,x,i)=>s+x*[.2126,.7152,.0722][i],0);
 const ratio=(x,y)=>{const a=luminance(resolve(x.slice(1,-1)).value),b=luminance(resolve(y.slice(1,-1)).value);return (Math.max(a,b)+.05)/(Math.min(a,b)+.05);};
 const results=[];const record=(name,pass,detail)=>results.push({name,pass,detail});
 for(const k of index.keys())try{resolve(k);}catch(e){errors.push(e.message);}
 record("base_document_subset",errors.length===0,errors);
 record("independent_palette_cardinality",f.main.length===3&&f.support.length===6&&new Set([...f.main,...f.support]).size===9,{main:f.main.length,support:f.support.length});
 record("alias_resolves_type",resolve("semantic.action").type==="color"&&resolve("semantic.spacing").type==="dimension",null);
 for(const [mode,r] of Object.entries(f.roles))for(const [name,x,y] of [["body",r.text,r.surface],["action",r.onAction,r.action],["warning",r.warning,r.surface]]){let v=ratio(x,y);record(mode+"_"+name,v>=4.5,Number(v.toFixed(3)));}
 const rejects=(name,fn,pattern)=>{try{fn();record(name,false,"unexpected accept");}catch(e){record(name,pattern.test(e.message),e.message);}};
 index.set("missing.alias",{value:"{unknown}"});rejects("missing_alias_rejected",()=>resolve("missing.alias"),/missing/);
 index.set("loop.a",{value:"{loop.b}"});index.set("loop.b",{value:"{loop.a}"});rejects("cycle_rejected",()=>resolve("loop.a"),/cycle/);
 index.set("old.color",{explicit:"color",value:"#fff"});rejects("legacy_hex_rejected",()=>resolve("old.color"),/bad color/);
 index.set("old.dimension",{explicit:"dimension",value:"16px"});rejects("legacy_dimension_rejected",()=>resolve("old.dimension"),/bad dimension/);
 return results;
}
const f=require('./palette-contract.json');const result=runFixture(f);console.log(JSON.stringify(result,null,2));if(result.some(x=>!x.pass))process.exitCode=1;
