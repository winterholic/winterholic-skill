"""Run browser regression on the contrast functions extracted from the actual probe."""
from pathlib import Path
from playwright.sync_api import sync_playwright
import os
source=Path(os.environ.get('PROBE_SOURCE',str(Path(__file__).with_name('ui_probe.js')))).read_text()
start=source.index('  function parseRGB(s) {')
end=source.index('  // ── 9.',start) if '  // ── 9.' in source[start:] else len(source)
core=source[start:end]
html='''<style>html{background:white}body{background:transparent}p{font:16px sans-serif;margin:4px}#low{color:#aaa}#high{color:#333}#alpha{color:rgba(0,0,0,.4)}#opacity{opacity:.5}#gradient{background:linear-gradient(white,black)}#translucent{background:rgba(255,255,255,.5)}#modern{color:color(display-p3 0.2 0.3 0.4)}#nested{color:#aaa}#child{color:#333}#bold{font-size:18.66px;font-weight:700;color:#888}#large{font-size:24px;color:#888}</style><p id=low>Low</p><p id=high>High</p><p id=alpha>Alpha</p><div id=opacity><p id=opaque style="background:white;color:black">Opaque in opacity group</p></div><p id=gradient>Gradient</p><p id=translucent>Translucent</p><p id=modern>Modern</p><div id=nested><span id=child>Child</span></div><p id=bold>Not quite large</p><p id=large>Large</p>'''
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH','/usr/bin/chromium'),args=['--no-sandbox'])
    page=browser.new_page();page.set_content(html)
    results=page.evaluate('''(core)=>{const shortSelector=e=>e.id||e.tagName;const cap=(a,n)=>a.slice(0,n);const isVisible=(el,cs)=>cs.display!=='none'&&cs.visibility!=='hidden'&&Number(cs.opacity)!==0&&el.getClientRects().length>0;return Function('shortSelector','cap','isVisible',core+';return {report:contrast(document.body),near:ratio({r:119,g:119,b:119},{r:255,g:255,b:255}),boundary:ratio({r:118.67,g:118.67,b:118.67},{r:255,g:255,b:255})}')(shortSelector,cap,isVisible)}''',core)
    r=results['report'];failed={x['selector'] for x in r['fails']};unknown={x['selector'] for x in r['unmeasured']}
    assert {'low','bold'}<=failed, r
    assert not {'high','large','nested','child'}&failed,r
    assert {'alpha','opaque','gradient','translucent','modern'}<=unknown,r
    assert results['near']<4.5 and 4.495<results['boundary']<4.5,results
    print('Browser',browser.version, 'fails', sorted(failed),'unmeasured',sorted(unknown),'ratios',results['near'],results['boundary'])
    browser.close()
