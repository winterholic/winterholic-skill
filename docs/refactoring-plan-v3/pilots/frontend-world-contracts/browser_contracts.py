"""Browser specimen: legacy React identity, Canvas2D fallback and fixed-step world."""
import os
from pathlib import Path
from playwright.sync_api import sync_playwright

REACT = Path(os.environ.get('REACT_UMD_DIR', '/opt/pyvenv/lib/python3.13/site-packages/nbclassic/static/components/react'))
WORLD = r"""
const STEP=1/60, MAX=5;
class World {
  constructor(){this.x=0;this.prev=0;this.acc=0;this.tick=0;this.dropped=0;this.held=false;this.seen=new Set();}
  step(){this.prev=this.x;if(this.held)this.x=Math.min(8,this.x+2*STEP);this.tick++;}
  advance(dt){if(!Number.isFinite(dt)||dt<0)throw Error('delta');this.acc+=dt;let n=0;while(this.acc+1e-9>=STEP&&n<MAX){this.step();this.acc=Math.max(0,this.acc-STEP);n++;}if(this.acc>=STEP){this.dropped+=this.acc;this.acc=0;}return n;}
  teleport(x){if(!Number.isFinite(x)||x<0||x>8)throw Error('position');this.x=this.prev=x;this.acc=0;}
  pause(){this.held=false;this.acc=0;this.prev=this.x;}
  record(id){if(typeof id!=='string'||!id)throw Error('id');this.seen.add(id);}
  save(){return JSON.stringify({version:1,x:this.x,seen:[...this.seen]});}
  restore(raw){const v=JSON.parse(raw);if(!v||v.version!==1||!Number.isFinite(v.x)||v.x<0||v.x>8||!Array.isArray(v.seen)||!v.seen.every(x=>typeof x==='string'&&x.length))throw Error('save');this.teleport(v.x);this.seen=new Set(v.seen);this.pause();}
  drawX(){return this.prev+(this.x-this.prev)*Math.min(1,this.acc/STEP);}
}
function renderer(forceFallback=false){
 const probe=document.createElement('canvas');let gl=null;
 if(!forceFallback){try{gl=probe.getContext('webgl2');}catch{}}
 // This fixture has no GPU scene implementation. Only probe availability.
 if(gl)gl.getExtension('WEBGL_lose_context')?.loseContext();
 const c=document.getElementById('world'),ctx=c.getContext('2d');
 if(!ctx)throw Error('no canvas fallback');
 return {gpuAvailable:!!gl,kind:'canvas2d',draw(w){ctx.fillStyle='#e0edf0';ctx.fillRect(0,0,c.width,c.height);ctx.fillStyle='#306e76';ctx.fillRect(20,85,240,4);ctx.fillStyle='#b64e26';ctx.fillRect(20+w.drawX()*30,65,12,20);},pixel(){return [...ctx.getImageData(20,85,1,1).data];}};
}
window.World=World;window.renderer=renderer;
"""
IDENTITY = r"""
const h=React.createElement;
class Row extends React.Component {
 constructor(p){super(p);this.state={count:0};}
 render(){return h('button',{'data-id':this.props.id,onClick:()=>this.setState(s=>({count:s.count+1}))},this.props.id+':'+this.state.count);}
}
window.mount=(ids,stable)=>ReactDOM.render(h('div',null,ids.map((id,i)=>h(Row,{id,key:stable?id:i}))),document.getElementById('root'));
"""
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH','/usr/bin/chromium'),args=['--no-sandbox','--enable-unsafe-swiftshader'])
    page=browser.new_page(viewport={'width':640,'height':480})
    errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
    page.set_content('<h1>World contract specimen</h1><div id="root"></div><canvas id="world" width="300" height="130"></canvas>')
    page.add_script_tag(path=str(REACT/'react.production.min.js'))
    page.add_script_tag(path=str(REACT/'react-dom.production.min.js'))
    page.add_script_tag(content=IDENTITY)
    print('React',page.evaluate('React.version'))
    for stable,expected in [(True,'a:1'),(False,'a:0')]:
        page.evaluate('ReactDOM.unmountComponentAtNode(document.getElementById("root"))')
        page.evaluate('stable=>mount(["a","b"],stable)',stable)
        page.locator('[data-id=a]').click()
        page.evaluate('stable=>mount(["b","a"],stable)',stable)
        assert page.locator('[data-id=a]').inner_text()==expected
    page.add_script_tag(content=WORLD)
    result=page.evaluate('''()=>{
      const check=(v)=>{if(!v)throw Error('contract');};
      const results=[];
      for(const dt of [1/30,1/60,1/120]){const w=new World();w.held=true;for(let i=0;i<Math.round(2/dt);i++)w.advance(dt);check(w.tick===120&&Math.abs(w.x-4)<1e-8);results.push(w.x);}
      const w=new World();w.held=true;for(let i=0;i<60;i++){w.advance(1/120);w.advance(1/40);}check(w.tick===120&&Math.abs(w.x-4)<1e-8);
      check(w.advance(3)===5&&w.dropped>2);w.pause();const x=w.x;w.advance(1/60);check(w.x===x);
      w.teleport(7);check(w.prev===7&&w.drawX()===7);w.record('lake');w.record('lake');check(w.seen.size===1);
      const saved=w.save(), restored=new World();restored.restore(saved);check(restored.x===7&&restored.seen.has('lake')&&!restored.held);
      for(const bad of ['{"version":2,"x":0,"seen":[]}','{"version":1,"x":99,"seen":[]}','not json']){let rejected=false;try{restored.restore(bad);}catch{rejected=true;}check(rejected&&restored.x===7&&restored.seen.has('lake'));}
      const r=renderer();r.draw(restored);check(r.kind==='canvas2d'&&r.pixel().join(',')==='48,110,118,255');
      const f=renderer(true);f.draw(restored);check(f.kind==='canvas2d'&&f.pixel().join(',')==='48,110,118,255');
      return {ticks:120,positions:results,variableCadence:w.tick,graphics:r.kind,webgl2:r.gpuAvailable,forcedFallback:f.kind};
    }''')
    assert not errors,errors
    page.screenshot(path=str(Path(__file__).with_name('specimen.png')))
    print(result)
    print('PASS: React keyed identity + index negative control; fixed/variable cadence; bounded catch-up; pause; teleport; duplicate; save/reject; actual Canvas2D pixels + fallback')
    browser.close()
