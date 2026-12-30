// Executed synthetic narrow contract assertions; not a router/model/MCP/browser test.
function run(){const out=[];const a=(id,ok)=>{if(!ok)throw Error(id);out.push(id)};
const receipt={code:"PASS",static:"PASS",production:"NOT_RUN"};a("verification-no-claim-without-matching-proof",receipt.code==="PASS"&&receipt.production!=="PASS");
const accepted=x=>x.critical.every(v=>v==="PASS")&&x.effect==="PASS";a("estimate-static-cannot-offset-critical",!accepted({critical:["FAIL"],effect:"PASS",static:95}));a("creator-staged-not-accepted",!accepted({critical:["PASS"],effect:"NOT_RUN"}));
a("agent-cost-tie",17/20===17/20&&65<140);
const safeLookup=(catalog,name)=>catalog.some(x=>x.name===name&&x.active&&x.file);const catalog=[{name:"existing",active:true,file:true},{name:"staged",active:false,file:true},{name:"missing",active:true,file:false}];a("router-active-file-both-required",safeLookup(catalog,"existing")&&!safeLookup(catalog,"staged")&&!safeLookup(catalog,"missing"));
a("diagram-conservation",80+15+5===100);a("report-denominator-distinct",80/100!==80/95);
const mockList=allowed=>allowed?{status:"OK",items:[]}:{status:"PERMISSION_REQUIRED"};a("tool-empty-distinct-permission",mockList(true).status==="OK"&&mockList(true).items.length===0&&mockList(false).status!=="OK");
const source={implemented:true,productionVerified:false};a("writer-no-invented-verification",source.implemented&&!source.productionVerified);
const handoff={head:"A",next:"reproduce",production:"NOT_RUN"};a("handoff-next-and-pending",handoff.next==="reproduce"&&handoff.production==="NOT_RUN");
return out}
console.log(JSON.stringify(run(),null,2));
