from pathlib import Path
from playwright.sync_api import sync_playwright
import os
ROOT=Path(__file__).resolve().parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH','/usr/bin/chromium'),args=['--no-sandbox'])
    count=0
    for width in (320,390,768,1440):
        for mode in ('branch','linear'):
            page=browser.new_page(viewport={'width':width,'height':900});errors=[]
            page.on('pageerror',lambda e:errors.append(str(e)))
            page.set_content((ROOT/'trail.html').read_text())
            page.locator('#mode').select_option(mode)
            page.locator('#assist').check()
            def move(to):
                b=page.locator('[data-to='+to+']');b.focus();page.keyboard.press('Enter')
                assert page.evaluate('pos')==to
            move('grove');page.locator('#greet').click();assert page.locator('#greet').is_disabled()
            move('ridge')
            if mode=='linear':move('lake')
            move('lookout');page.locator('#record').click();assert page.locator('#record').is_disabled()
            assert page.evaluate('journal.size')==1
            page.locator('#return').click();assert page.evaluate("pos==='lodge' && energy===10 && journal.size===1")
            # Spend energy without a discovery; guaranteed recovery is separate.
            for _ in range(2):move('grove');move('lodge')
            move('grove');assert page.evaluate('energy===0');assert page.locator('#routes button:enabled').count()==0
            page.locator('#return').click();assert page.evaluate('energy===10 && journal.size===1')
            page.locator('#submit').click();assert page.evaluate('attempts===0')
            page.locator('#answer').fill('3');page.locator('#safe').select_option('no');page.locator('#submit').click();assert not page.evaluate('solved')
            page.locator('#hint').click();page.locator('#safe').select_option('yes');page.locator('#submit').click();assert page.evaluate('solved && firstPass===0 && hints===1')
            for amount,choice in [('1','no'),('7','yes'),('-2','no')]:
                page.locator('#next').click();page.locator('#answer').fill(amount);page.locator('#safe').select_option(choice);page.locator('#submit').click();assert page.evaluate('solved')
            assert page.evaluate('firstPass===3 && index===3');assert page.locator('#next').is_disabled()
            assert page.evaluate('journal.size===1');assert page.evaluate('document.documentElement.scrollWidth<=innerWidth');assert not errors,errors
            if width in (390,1440) and mode=='branch':page.screenshot(path=str(ROOT/f'trail-{width}.png'),full_page=True)
            count+=1;page.close()
    browser.close();print(f'{count}/8 browser scenarios PASS: route/energy, recovery, unique record, optional NPC, reserve boundary, negative remainder, hint/independent solve, width, keyboard movement')
