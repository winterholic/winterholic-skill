from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(executable_path='/usr/bin/chromium', args=['--no-sandbox'])
    page = browser.new_page(viewport={'width': 320, 'height': 300})
    page.set_content('<style>body{margin:0}.row{display:flex;width:320px}.main{flex:1}.aside{flex:0 0 100px}</style><div class="row"><div class="main">' + 'X'*100 + '</div><div class="aside">Menu</div></div>')
    measure = lambda: page.locator('.row').evaluate('(e) => ({client:e.clientWidth, scroll:e.scrollWidth})')
    before = measure()
    assert before['scroll'] > before['client'], before
    print('intrinsic_overflow PASS', before)
    page.add_style_tag(content='.main{min-width:0;overflow-wrap:anywhere}')
    after = measure()
    assert after['scroll'] == after['client'], after
    print('reflow_without_hidden_content PASS', after)
    print('chromium', browser.version)
    browser.close()
