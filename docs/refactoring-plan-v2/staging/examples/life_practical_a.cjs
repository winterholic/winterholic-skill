// Synthetic arithmetic only. No clinical, legal, linguistic, or security validation.
function run(){let out=[];const a=(id,ok)=>{if(!ok)throw Error(id);out.push(id)};const eq=(x,y)=>Math.abs(x-y)<1e-9;a("learning-distinct-denominators",9/10!==6/10&&6/10===3/5);a("career-stage-rates",8/40===.2&&4/8===.5);a("cooking-concentration",eq(4/300,1/75)&&4/300>4/400);a("insurance-hypothetical-cap",Math.min(10-2,6)===6);a("moving-same-scope",60+20+5>75);a("ceremony-future-cost",150-80===70);return out}
console.log(JSON.stringify(run(),null,2));
