// Synthetic arithmetic checks only.
function runFixtures(){
const cases=[["refinance_break_even_months",200000/(30000000*.005/12),16],["career_screening",8/40,.2],["moving_quote_A",60+20,80],["moving_quote_B",75,75],["monthly_cash_available",300-180-120/12,110],["resell_net",30-1-.5,28.5],["business_break_even",100/(5-3),50],["product_A_lifetime",20+6*3,38],["product_B_lifetime",28+2*3,34],["telecom_promo",2*6+4*6,36],["telecom_flat",3*12,36]];
return cases.map(([name,value,expected])=>({name,value,expected,pass:Math.abs(value-expected)<1e-8}));
}
if(typeof module!=='undefined')module.exports={runFixtures};
if(typeof require!=='undefined'&&require.main===module){const r=runFixtures();console.log(JSON.stringify(r,null,2));if(r.some(x=>!x.pass))process.exitCode=1;}
