from pathlib import Path
from playwright.sync_api import sync_playwright
import os
ROOT=Path(__file__).resolve().parent
html=Path(os.environ.get('SCENES_HTML',str(ROOT/'scenes.html'))).read_text(encoding='utf-8')
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH','/usr/bin/chromium'),args=['--no-sandbox'])
    print('Chromium',browser.version)
    total=0; lowest=21
    for width in (320,390,768,1440):
        page=browser.new_page(viewport={'width':width,'height':900})
        errors=[]
        page.on('pageerror',lambda e:errors.append(str(e)))
        page.set_content(html)
        result=page.evaluate('''() => {
          const body=document.body; let count=0,min=21;
          const set=(id,value)=>{const e=document.getElementById(id);e.value=value;e.dispatchEvent(new Event('change'))};
          const lum=s=>{const c=s.match(/[\\d.]+/g).slice(0,3).map(Number).map(v=>v/255).map(x=>x<=.04045?x/12.92:((x+.055)/1.055)**2.4);return c[0]*.2126+c[1]*.7152+c[2]*.0722};
          const contrast=e=>{const s=getComputedStyle(e),a=lum(s.color),b=lum(s.backgroundColor);return (Math.max(a,b)+.05)/(Math.min(a,b)+.05)};
          const check=(ok,msg)=>{if(!ok)throw Error(msg)};
          for(const brand of ['teal','plum'])for(const mode of ['light','dark'])for(const density of ['comfortable','compact'])for(const scene of ['operations','catalog','editorial','studio']){
            const name=[innerWidth,brand,mode,density,scene].join('/');
            set('brand',brand);set('mode',mode);set('density',density);document.querySelector(`[data-scene=${scene}]`).click();
            check(body.dataset.brand===brand&&body.dataset.mode===mode&&body.dataset.density===density,name+' context');
            const area=document.getElementById(scene);check(!area.hidden&&[...document.querySelectorAll('main>section')].filter(e=>!e.hidden).length===1,name+' visibility');
            check(document.documentElement.scrollWidth<=innerWidth,name+' overflow');
            const ratios=[contrast(body),...[...area.querySelectorAll('button')].map(contrast)];
            check(Math.min(...ratios)>=4.5,name+' contrast '+ratios);min=Math.min(min,...ratios);
            const trigger=area.querySelector('[data-detail]');trigger.focus();trigger.click();check(document.querySelector('#detail').open,name+' modal');document.querySelector('#detail').close();
            if(scene==='studio'){const a=document.querySelector('#angle');a.value='12';a.dispatchEvent(new Event('input'));check(document.querySelector('#degrees').textContent==='12°',name+' angle');document.querySelector('#reset').click();check(a.value==='0'&&document.querySelector('#degrees').textContent==='0°',name+' reset')}
            count++;
          }
          return {count,min};
        }''')
        assert not errors,errors
        total+=result['count'];lowest=min(lowest,result['min']);print(width,result)
        page.close()
    browser.close()
    print(f'{total}/128 sampled combinations PASS; min contrast {lowest:.6f}; DOM-triggered modal/reset, no page errors')
