import os
import unittest
from playwright.sync_api import sync_playwright, expect

HTML = '''<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Motion and state</title><style>
body{font:16px system-ui;margin:16px}button{font:inherit;padding:12px}button:focus-visible{outline:3px solid #1357a6}#panel{transform:translateY(8px);opacity:.6;transition:transform 180ms ease,opacity 180ms ease}#panel.open{transform:none;opacity:1}@media(prefers-reduced-motion:reduce){#panel{transition:none;transform:none}}
</style><button aria-expanded="false" aria-controls="panel">Show details</button><p role="status">Collapsed</p><div id="panel" hidden>Order details</div><script>
const b=document.querySelector('button'),p=document.querySelector('#panel'),s=document.querySelector('[role=status]');b.onclick=()=>{const open=b.getAttribute('aria-expanded')==='false';b.setAttribute('aria-expanded',String(open));b.textContent=open?'Hide details':'Show details';p.hidden=!open;p.classList.toggle('open',open);s.textContent=open?'Expanded':'Collapsed'};
</script></html>'''

class Motion(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.pw = sync_playwright().start()
        cls.browser = cls.pw.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH','/usr/bin/chromium'),args=['--no-sandbox'])

    @classmethod
    def tearDownClass(cls):
        cls.browser.close()
        cls.pw.stop()

    def page(self, reduced):
        p = self.browser.new_page(viewport={'width':320,'height':640},reduced_motion=reduced)
        self.addCleanup(p.close)
        p.set_content(HTML)
        return p

    def test_reduced_motion(self):
        normal = self.page('no-preference')
        reduced = self.page('reduce')
        self.assertEqual(normal.locator('#panel').evaluate('e=>getComputedStyle(e).transitionDuration'),'0.18s, 0.18s')
        self.assertEqual(reduced.locator('#panel').evaluate('e=>getComputedStyle(e).transitionDuration'),'0s')
        for p in (normal,reduced):
            p.get_by_role('button',name='Show details').click()
            expect(p.get_by_role('status')).to_have_text('Expanded')
            expect(p.locator('#panel')).to_be_visible()
            expect(p.get_by_role('button')).to_have_attribute('aria-expanded','true')

    def test_keyboard_and_state_reversal(self):
        p = self.page('reduce')
        p.keyboard.press('Tab')
        expect(p.get_by_role('button')).to_be_focused()
        for key in ('Enter','Space','Enter','Space'):
            p.keyboard.press(key)
        expect(p.get_by_role('status')).to_have_text('Collapsed')
        expect(p.locator('#panel')).to_be_hidden()
        expect(p.get_by_role('button')).to_have_attribute('aria-expanded','false')
        expect(p.get_by_role('button')).to_be_focused()

    def test_negative_control(self):
        p = self.page('reduce')
        p.add_style_tag(content='#panel{transition:opacity 1s!important}')
        self.assertNotEqual(p.locator('#panel').evaluate('e=>getComputedStyle(e).transitionDuration'),'0s')

if __name__=='__main__':
    unittest.main(verbosity=2)
