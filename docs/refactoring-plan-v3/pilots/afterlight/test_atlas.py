from pathlib import Path
from playwright.sync_api import sync_playwright
import os
ROOT=Path(__file__).resolve().parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH','/usr/bin/chromium'),args=['--no-sandbox'])
    n=0
    for width in (320,390,768,1440):
        page=browser.new_page(viewport={'width':width,'height':1000}); errors=[]
        page.on('pageerror',lambda e:errors.append(str(e)))
        page.set_content((ROOT/'atlas.html').read_text())
        for mono in (False,True):
            if mono:
                page.locator('#toggle').focus();page.keyboard.press('Enter')
            assert page.locator('#toggle').get_attribute('aria-pressed')==str(mono).lower()
            assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
            for board in page.locator('.artboard').all():
                assert all(word in board.inner_text() for word in ('Night','greenhouse','18–20 March','18:00–22:00','Glass Hall','Free entry'))
                assert board.evaluate('''b=>{const r=b.getBoundingClientRect();return [...b.querySelectorAll('.title,.facts,.lockup,.image')].every(e=>{const x=e.getBoundingClientRect();return x.left>=r.left-1&&x.right<=r.right+1&&x.top>=r.top-1&&x.bottom<=r.bottom+1&&e.scrollWidth<=e.clientWidth+1})}'''), (width,mono,board.get_attribute('data-format'))
                n+=1
            assert page.locator('.figures svg').count()==3
            assert page.locator('.swatch svg').evaluate_all('els=>els.map(e=>e.getBoundingClientRect().width)')==[16,24,48]
            if width in (390,1440):page.screenshot(path=str(ROOT/f'atlas-{width}-{int(mono)}.png'),full_page=True)
        assert not errors, errors
        page.close()
    browser.close();print(f'{n}/24 format x viewport x color-mode geometry/facts checks PASS; keyboard toggle, mark sizes, 3 illustrations, no page errors')
