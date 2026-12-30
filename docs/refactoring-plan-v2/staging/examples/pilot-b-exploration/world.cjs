/* Original synthetic exploration slice. Shared state and SVG renderer; no GPU engine. */
const World=(()=>{
 const places=[{id:'grove',name:'Pine shelter',x:5,z:5,color:'#40695c'},{id:'lake',name:'Frozen lake',x:17,z:5,color:'#608eab'},{id:'ridge',name:'Lantern ridge',x:17,z:17,color:'#a06b55'}];
 const rocks=[{x:10,z:4,r:1.15},{x:11,z:7,r:1.2},{x:15,z:11,r:1.1},{x:19,z:12,r:1.3},{x:8,z:16,r:1.1}];
 const trees=[[2,2],[4,3],[7,2],[2,7],[6,9],[9,2],[3,12],[5,15],[9,19],[13,19],[20,20],[21,15]];
 const distance=(a,b)=>Math.hypot(a.x-b.x,a.z-b.z);
 const blocked=(x,z)=>x<.6||x>23.4||z<.6||z>23.4||rocks.some(o=>Math.hypot(x-o.x,z-o.z)<o.r+.32);
 function start(){return {x:2,z:5,npc:{x:5,z:5,following:false},seen:[],note:'Find the three landmarks.',time:0}}
 function move(p,dx,dz){let x=p.x+dx,z=p.z+dz;if(!blocked(x,p.z))p.x=x;if(!blocked(p.x,z))p.z=z;}
 function tick(s,input={},dt=.05){if(!Number.isFinite(dt)||dt<=0||dt>.05)throw Error('fixed step required');let x=Number(!!input.right)-Number(!!input.left),z=Number(!!input.down)-Number(!!input.up),len=Math.hypot(x,z)||1;const speed=input.run?4.8:2.8;move(s,x/len*speed*dt,z/len*speed*dt);s.time+=dt;
  if(s.npc.following){const d=distance(s,s.npc);if(d>1.4){const n=Math.min(d-1.4,2.4*dt);move(s.npc,(s.x-s.npc.x)/d*n,(s.z-s.npc.z)/d*n);}}
  for(const p of places)if(distance(s,p)<2&&!s.seen.includes(p.id)){s.seen.push(p.id);s.note='Discovered '+p.name+(s.seen.length===3?' / Return shortcut ready.':'');}
  if(input.interact&&distance(s,s.npc)<2.1){s.npc.following=!s.npc.following;s.note=s.npc.following?'Fox joined you. E to say goodbye nearby.':'Fox is resting.';}
  if(input.home){if(s.seen.length===3){s.x=2;s.z=5;if(s.npc.following){s.npc.x=3;s.npc.z=5;}s.note='Back at the shelter.';}else s.note='Discover every landmark first.';}
  return s;
 }
 function render(s,w=960,h=640){const scale=Math.min(w/25,h/16),cx=w/2,cy=h*.53;const project=(x,z,y=0)=>[cx+(x-z-s.x+s.z)*scale*.87,cy+(x+z-s.x-s.z)*scale*.43-y*scale];const out=[],objects=[];
 const poly=(ps,fill,stroke='none')=>out.push('<polygon points="'+ps.map(p=>project(...p).map(n=>n.toFixed(1)).join(',')).join(' ')+'" fill="'+fill+'" stroke="'+stroke+'" stroke-width=".6"/>');
 const label=(x,y,t,size=14,color='#203d45',weight=400)=>out.push(`<text x="${x}" y="${y}" font-family="DejaVu Sans,sans-serif" font-size="${size}" font-weight="${weight}" fill="${color}">${String(t).replace(/&/g,'&amp;').replace(/</g,'&lt;')}</text>`);
 function box(x,z,y,a,b,c,col){const X=x+a,Z=z+b,Y=y+c;poly([[x,z,y],[X,z,y],[X,Z,y],[x,Z,y]],col[0]);poly([[X,z,y],[X,Z,y],[X,Z,Y],[X,z,Y]],col[1]);poly([[x,Z,y],[X,Z,y],[X,Z,Y],[x,Z,Y]],col[2]);poly([[x,z,Y],[X,z,Y],[X,Z,Y],[x,Z,Y]],col[0]);}
 function peak(x,z,y,r,height,col){const p=[x,z,y+height];poly([[x-r,z-r,y],[x+r,z-r,y],p],col[0]);poly([[x+r,z-r,y],[x+r,z+r,y],p],col[1]);poly([[x+r,z+r,y],[x-r,z+r,y],p],col[2]);}
 const shadow=(x,z,r)=>poly([[x-r,z-.4],[x+.7,z-.4],[x+r,z+.5],[x-.6,z+.5]],'#afc4c6');
 out.push(`<svg xmlns="http://www.w3.org/2000/svg" width="${w}" height="${h}" viewBox="0 0 ${w} ${h}"><rect width="100%" height="100%" fill="#dce8ec"/>`);
 poly([[0,0],[24,0],[24,24],[0,24]],'#edf3ef','#a9c3c3');poly([[12,1],[23,1],[23,10],[12,10]],'#c3dce4');poly([[12,13],[23,13],[23,23],[12,23]],'#e6d0bc');
 for(let i=0;i<24;i+=3){poly([[i,10],[i+1.5,10],[i+1.5,11],[i,11]],'#d6e1da');}
 for(const [x,z] of trees)objects.push({x,z,draw:()=>{shadow(x,z,.9);box(x-.12,z-.12,0,.24,.24,.65,['#846a55','#685544','#76614d']);peak(x,z,.45,.8,1.5,['#648d72','#315c4d','#47735d']);peak(x,z,1.05,.58,1.2,['#c5dad0','#3d6855','#547f67']);}});
 for(const o of rocks)objects.push({...o,draw:()=>{shadow(o.x,o.z,o.r);box(o.x-o.r*.6,o.z-o.r*.6,0,o.r*1.2,o.r*1.2,.7,['#b5c3c6','#82989f','#9baeb3']);}});
 for(const p of places)objects.push({...p,draw:()=>{shadow(p.x,p.z,1.1);box(p.x-.9,p.z-.8,0,1.8,1.6,.3,['#fff9e7','#a4a69a','#c0c1ae']);if(p.id==='grove'){box(p.x-.65,p.z-.6,.3,1.3,1.2,.9,['#c4a486','#6d5142','#94735d']);peak(p.x,p.z,1.2,1,1,['#d8e9e2','#57776c','#78998d']);}else if(p.id==='lake'){peak(p.x,p.z,.3,.8,1.7,['#c5e9ef','#6094b1','#94c3d6']);}else{box(p.x-.22,p.z-.22,.3,.44,.44,1.7,['#f9cf80','#b96d4d','#dfa367']);peak(p.x,p.z,2,.55,.5,['#f4e4c3','#8b5848','#be8061']);}const [a,b]=project(p.x,p.z,2.5);label(a-42,b,p.name,13,'#203d45',700);}});
 const animal=(p,fox)=>{shadow(p.x,p.z,.45);box(p.x-.25,p.z-.25,0,.5,.5,.55,fox?['#dc9260','#a85b39','#c67746']:['#f3c879','#9e7741','#cda254']);box(p.x-.18,p.z-.18,.55,.36,.36,.36,fox?['#e6aa7d','#a85b39','#c67746']:['#f9eee0','#a46c51','#dbac8b']);if(fox){peak(p.x-.16,p.z,.88,.12,.25,['#dc9260','#a85b39','#c67746']);peak(p.x+.16,p.z,.88,.12,.25,['#dc9260','#a85b39','#c67746']);}};
 objects.push({x:s.x,z:s.z,draw:()=>animal(s,false)},{x:s.npc.x,z:s.npc.z,draw:()=>animal(s.npc,true)});objects.sort((a,b)=>a.x+a.z-b.x-b.z).forEach(o=>o.draw());
 const [px,py]=project(s.x,s.z,1.35);out.push('<path d="M'+(px-6)+' '+(py-7)+'L'+(px+6)+' '+(py-7)+'L'+px+' '+py+'Z" fill="#203d45" stroke="#fff7e9" stroke-width="1.5"/>');
 out.push(`<rect width="${w}" height="78" fill="#203d45"/><rect y="${h-57}" width="${w}" height="57" fill="#203d45"/>`);label(22,27,'FROST / FIELD NOTES',13,'#c0ddd3',700);label(22,55,'A little winter expedition',22,'#fff7e9',700);label(w-190,45,`${s.seen.length}/3 discovered`,15,'#fff7e9',700);label(22,h-32,s.note,14,'#fff7e9');label(22,h-12,'WASD / arrows: move   Shift: run   E: fox   H: return',11,'#c0ddd3');out.push('</svg>');return out.join('');}
 return {start,tick,render,places,rocks,blocked,distance};
})();
if(typeof module!=='undefined')module.exports=World;
