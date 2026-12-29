function runFixtures(){
  const near=(a,b)=>Math.abs(a-b)<1e-8;
  const check=(name,pass)=>({name,status:pass?'PASS':'FAIL'});
  return [
    check('asset_recovery',near(40+60*.7+80*.3-90-15,1)),
    check('dividend_cash_gap',near(8-5-4,-1)),
    check('implementation_shortfall',near(60*(101-100)+40*(103-100)+2,182)),
    check('eps_dilution_denominator',near((100/80)/(100/100)-1,.25)),
    check('correlation_stress',near(Math.sqrt(.5**2*.2**2+.5**2*.2**2+2*.5*.5*.2*.2),.2)),
    check('merger_break_even',near((95-70)/(100-70),5/6)&&near(.8*100+.2*70,94)),
    check('option_payoff',near(Math.max(80-60,0)-2,18)&&near(Math.max(80-90,0)-2,-2)),
    check('sector_concentration',near(.8*.1+.2*(-.05),.07)),
    check('brier',near(((.8-0)**2+(.6-1)**2)/2,.4)),
    check('point_in_time',!([{published:12}].filter(x=>x.published<=11).length)),
    check('ambiguous_bar',105>=104&&97<=98)
  ];
}

if (typeof module !== 'undefined') module.exports = {runFixtures};
if (typeof require !== 'undefined' && require.main === module) {const r=runFixtures(); console.log(JSON.stringify(r,null,2)); if(r.some(x=>x.status==='FAIL')) process.exitCode=1;}
