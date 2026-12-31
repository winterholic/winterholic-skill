"""Original browser specimen checks, not whole-product accessibility or taste evaluation."""
from pathlib import Path
from playwright.sync_api import sync_playwright
import os, re

ROOT=Path(__file__).resolve().parent

def luminance(s):
    values=list(map(int,re.findall(r'\d+',s)[:3]))
    def linear(v):
        x=v/255
        return x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4
    return sum(w*linear(v) for w,v in zip((.2126,.7152,.0722),values))

def contrast(a,b):
    x,y=sorted((luminance(a),luminance(b)),reverse=True)
    return (x+.05)/(y+.05)

with sync_playwright() as p:
    browser=p.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH','/usr/bin/chromium'),args=['--no-sandbox'])
    print('Chromium',browser.version)
    count=0
    min_ratio=100
    for width in (320,390,768,1440):
        page=browser.new_page(viewport={'width':width,'height':900})
        errors=[]
        page.on('pageerror',lambda e:errors.append(str(e)))
        page.set_content((ROOT/'scenes.html').read_text())
        for brand in (('teal',) if width in (320,1440) else ('plum',)):
            page.locator('#brand').select_option(brand)
            for mode in (('light',) if width in (390,1440) else ('dark',)):
                page.locator('#mode').select_option(mode)
                for density in (('comfortable',) if width in (390,1440) else ('compact',)):
                    page.locator('#density').select_option(density)
                    for scene in ('operations','catalog','editorial','studio'):
                        page.locator(f'[data-scene={scene}]').evaluate('e=>e.click()')
                        visible=page.locator(f'#{scene}')
                        assert visible.is_visible()
                        assert page.locator('main>section:visible').count()==1
                        assert page.evaluate('document.documentElement.scrollWidth <= innerWidth'),(width,scene,brand,mode,density)
                        colors=page.evaluate('''() => {const b=getComputedStyle(document.body);return [b.color,b.backgroundColor]}''')
                        ratios=[contrast(*colors)]
                        for button in visible.locator('button').all():
                            colors=button.evaluate('''e=>{const s=getComputedStyle(e);return [s.color,s.backgroundColor]}''')
                            ratios.append(contrast(*colors))
                        assert min(ratios)>=4.5,(width,scene,brand,mode,density,ratios)
                        min_ratio=min(min_ratio,*ratios)
                        trigger=visible.locator('[data-detail]').first
                        trigger.focus();page.keyboard.press('Enter')
                        assert page.locator('#detail').is_visible()
                        page.keyboard.press('Escape')
                        assert not page.locator('#detail').is_visible()
                        assert trigger.evaluate('e=>document.activeElement===e')
                        if scene=='studio':
                            page.locator('#angle').focus();page.keyboard.press('ArrowRight')
                            assert page.locator('#degrees').inner_text()=='1°'
                            page.locator('#reset').evaluate('e=>e.click()')
                            assert page.locator('#degrees').inner_text()=='0°'
                        if brand=='teal' and mode=='light' and density=='comfortable' and width in (390,1440):
                            page.screenshot(path=str(ROOT/f'{scene}-{width}.png'),full_page=True)
                        count+=1
        assert not errors,errors
        page.close()
    browser.close()
    print(f'{count} scene x viewport x brand x mode x density combinations PASS; min sampled text/button contrast {min_ratio:.3f}; modal keyboard/focus + studio reset PASS')
