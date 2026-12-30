// Original numerical teaching cases, not a visual quality scorer.
function run(){
const checks=[];const eq=(id,a,b)=>{if(JSON.stringify(a)!==JSON.stringify(b))throw Error(id+JSON.stringify({a,b}));checks.push({id,actual:a,expected:b})};const r=(x,d=4)=>+x.toFixed(d);
const dec=x=>x<=.04045?x/12.92:((x+.055)/1.055)**2.4,enc=x=>x<=.0031308?12.92*x:1.055*x**(1/2.4)-.055;
eq("srgb-half",r(dec(.5)),.214);eq("linear-half",r(enc(.5)),.7354);eq("roundtrip",r(enc(dec(.5))),.5);eq("linear-average-byte",Math.round(enc(.5)*255),188);eq("encoded-average-byte",Math.round(.5*255),128);
eq("small-original-gap",2*16/64,.5);eq("small-optical-variant-gap",8*16/64,2);
eq("ppi-small",r(1200*25.4/101.6),300);eq("ppi-large",r(1200*25.4/203.2),150);
function mip(w,h){let b=0;while(true){b+=w*h*4;if(w===1&&h===1)return b;w=Math.max(1,Math.floor(w/2));h=Math.max(1,Math.floor(h/2))}}
eq("base-rgba8",2048*2048*4,16777216);eq("square-mip",mip(2048,2048),22369620);eq("rectangular-mip",mip(8,2),92);
function blend(ps,ws){if(ps.length!==ws.length||ws.some(w=>w<0)||Math.abs(ws.reduce((s,w)=>s+w,0)-1)>1e-8)throw Error("weights");return ps[0].map((_,i)=>ps.reduce((s,p,j)=>s+p[i]*ws[j],0))}
eq("lbs-collapse",blend([[1,0,0],[-1,0,0]],[.5,.5]),[0,0,0]);eq("rigid",blend([[1,0,0],[-1,0,0]],[1,0]),[1,0,0]);let bad=false;try{blend([[1,0,0],[-1,0,0]],[.4,.4])}catch{bad=true}eq("bad-weights",bad,true);
eq("naive-u8",Math.round(.5*255)*2,256);eq("balanced-u8",128+127,255);eq("walk-speed",r(1.2/.8),1.5);eq("cycle-mismatch",r(2*.8-1.2),.4);
const coord=(u,a,b)=>3*(1-u)**2*u*a+3*(1-u)*u*u*b+u**3;
function ease(x,x1,y1,x2,y2){if(x<0||x>1||x1<0||x1>1||x2<0||x2>1)throw Error("domain");if(x===0||x===1)return x;let lo=0,hi=1;for(let i=0;i<60;i++){const m=(lo+hi)/2;if(coord(m,x1,x2)<x)lo=m;else hi=m}return coord((lo+hi)/2,y1,y2)}
const mid=Object.fromEntries(Object.entries({linear:[0,0,1,1],in:[.42,0,1,1],out:[0,0,.58,1],both:[.42,0,.58,1]}).map(([k,v])=>[k,r(ease(.5,...v))]));eq("linear-mid",mid.linear,.5);eq("ease-in-mid",mid.in,.3154);eq("ease-out-mid",mid.out,.6846);eq("ease-in-out-mid",mid.both,.5);eq("naive-parameter-y",coord(.5,0,1),.5);eq("naive-parameter-x",r(coord(.5,0,.58)),.3425);const p=240*ease(.5,0,0,.58,1);eq("retarget-position",r(p-p*ease(0,0,0,.58,1),2),r(p,2));eq("restart-jump",r(p,2),164.31);eq("60hz",r(1000/60,2),16.67);eq("120hz",r(1000/120,2),8.33);
return {checks,observations:{mid,retargetPx:r(p,2),mipBytes:mip(2048,2048),rectMipBytes:mip(8,2)},limits:["Numerical examples only; no rendering, actual glTF import, font/print proof, browser animation, recognition study or independent ABC.","Bezier evaluation limited to input [0,1]; not a CSS parser.","LBS example uses already transformed points, not a full skinning implementation."]}}
console.log(JSON.stringify(run(),null,2));
