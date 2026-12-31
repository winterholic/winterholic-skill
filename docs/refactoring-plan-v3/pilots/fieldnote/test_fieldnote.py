from pathlib import Path
from playwright.sync_api import sync_playwright
import os
ROOT=Path(__file__).resolve().parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH','/usr/bin/chromium'),args=['--no-sandbox'])
    n=0
    for width in (320,390,768,1440):
        for direction in ('craft','signal'):
            for mode in ('success','lost','reject'):
                page=browser.new_page(viewport={'width':width,'height':900}); errors=[]
                page.on('pageerror',lambda e:errors.append(str(e)))
                page.set_content((ROOT/'fieldnote.html').read_text(encoding='utf-8'))
                page.locator('#direction').select_option(direction)
                page.locator('#simulation').select_option(mode)
                page.locator('#note').fill('겨울 호수의 빛 / Fieldnote 01')
                page.locator('#save').focus();page.keyboard.press('Enter')
                assert page.locator('#save').is_disabled()
                if mode=='lost':
                    assert page.locator('#result').is_hidden() and page.locator('#check').is_visible()
                    assert page.evaluate('ledger.size')==1
                    page.locator('#check').focus();page.keyboard.press('Enter')
                elif mode=='reject':
                    assert page.locator('#result').is_hidden() and page.locator('#retry').is_visible()
                    assert page.evaluate('ledger.size')==0
                    page.locator('#simulation').select_option('success')
                    page.locator('#retry').focus();page.keyboard.press('Enter')
                assert page.locator('#result').is_visible()
                assert page.locator('#saved').inner_text()=='겨울 호수의 빛 / Fieldnote 01'
                assert page.evaluate('ledger.size')==1
                assert page.locator('#share-state').is_hidden()
                page.locator('#share').focus();page.keyboard.press('Enter')
                assert page.locator('#share-state').is_visible()
                assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
                assert not errors,errors
                if mode=='lost' and width in (390,1440):page.screenshot(path=str(ROOT/f'{direction}-{width}.png'),full_page=True)
                n+=1;page.close()
    browser.close();print(f'{n}/24 browser scenarios PASS: 4 widths x 2 directions x 3 response modes; no duplicate simulated records; keyboard and width checks')
