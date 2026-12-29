// Synthetic examples only: not a runtime router, model evaluation, or workflow integration.
function runFixtures(){
 const route=(q)=>q.imminent?'emergency':q.output==='code'?'dev':q.output==='rendered-ui-audit'?'ui-refine':q.output==='investment-decision'?'stock':q.output==='quote'?'direct':q.output==='product-plan'?'biz':'direct';
 const adjudicate=(x)=>!x.evidence?'needs-review':x.a==='invalid'&&x.b==='invalid'?'dismiss':x.a==='valid'&&x.b==='valid'?'valid':'needs-review';
 const completion=(x)=>x.changed&&x.sameConditionTest&&!x.unresolved?'verified':'pending';
 const cases=[
 ['emergency_precedence',route({imminent:true,output:'product-plan'}),'emergency'],
 ['stock_api_code',route({output:'code'}),'dev'],
 ['ui_existing',route({output:'rendered-ui-audit'}),'ui-refine'],
 ['price_lookup',route({output:'quote'}),'direct'],
 ['product_plan',route({output:'product-plan'}),'biz'],
 ['investment_decision',route({output:'investment-decision'}),'stock'],
 ['unanimous_without_evidence',adjudicate({a:'invalid',b:'invalid',evidence:false}),'needs-review'],
 ['contradictory_verdict',adjudicate({a:'valid',b:'invalid',evidence:true}),'needs-review'],
 ['supported_dismissal',adjudicate({a:'invalid',b:'invalid',evidence:true}),'dismiss'],
 ['unverified_fix',completion({changed:true,sameConditionTest:false,unresolved:false}),'pending'],
 ['actual_verified_fix',completion({changed:true,sameConditionTest:true,unresolved:false}),'verified'],
 ['remaining_blocker',completion({changed:true,sameConditionTest:true,unresolved:true}),'pending']
 ];return cases.map(([name,actual,expected])=>({name,actual,expected,pass:actual===expected}));
}
if(typeof module!=='undefined')module.exports={runFixtures};
if(typeof require!=='undefined'&&require.main===module){const r=runFixtures();console.log(JSON.stringify(r,null,2));if(r.some(x=>!x.pass))process.exitCode=1;}
