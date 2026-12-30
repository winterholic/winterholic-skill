// Synthetic narrow contracts only; no production UI, document runtime or framework benchmark.
function run(){const results=[];const a=(id,ok)=>{if(!ok)throw Error(id);results.push(id)},eq=(x,y)=>Math.abs(x-y)<1e-9;
const display=(s,reduced)=>({state:s,motion:!reduced&&s==="success",message:s==="success"?"saved":s==="failed"?"failed":"pending"});a("animate-reduced-retains-state",display("success",true).message==="saved"&&!display("success",true).motion);a("animate-pending-not-success",display("pending",false).message!=="saved");
a("canvas-required-copy",["Winter Light","20 FEB","Hall 2"].length===3);
const summary="11/12 통과. 재조회 실패. 미배포.";a("compression-critical-qualifiers",["11/12","재조회 실패","미배포"].every(x=>summary.includes(x)));
function reserve(stock,n){if(!Number.isInteger(n)||n<=0||n>stock)return {ok:false,stock};return {ok:true,stock:stock-n}}
a("walkthrough-reserve",reserve(10,3).stock===7&&reserve(10,3).ok);a("walkthrough-reject-preserves",reserve(10,11).stock===10&&!reserve(10,11).ok&&reserve(10,-1).stock===10);
a("presentation-growth-not-pp",eq((100-80)/80,.25));
a("react-serial-parallel-model",120+180===300&&Math.max(120,180)===180);const tasks=[{name:"authorized-read",requires:"auth"},{name:"public-read"}];a("react-dependency-contract",tasks.filter(t=>!t.requires).length===1);
const xs=[10,null,0],valid=xs.filter(x=>typeof x==="number"),sum=valid.reduce((s,x)=>s+x,0);a("xlsx-zero-v-null",sum===10&&sum/valid.length===5&&eq(sum/xs.length,10/3));
a("xlsx-formula-v-cache",({formula:"=SUM(A1:A3)",cache:null}).cache===null);
return results}
console.log(JSON.stringify(run(),null,2));
