import os
import unittest
from playwright.sync_api import sync_playwright

HTML = '''<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>Layout contract</title>
<style>
* { box-sizing: border-box; }
body { margin: 0; font: 16px system-ui; }
main { padding: 16px; max-width: 920px; margin: auto; }
.panel { display: grid; grid-template-columns: minmax(0,1fr) auto; gap: 12px; align-items: start; }
.content { min-width: 0; overflow-wrap: anywhere; }
input { max-width: 100%; width: 100%; font: inherit; }
button { font: inherit; }
:focus-visible { outline: 3px solid blue; outline-offset: 2px; }
@media(max-width: 480px) { .panel { grid-template-columns: minmax(0,1fr); } }
</style>
<main><h1>Record editor</h1><div class="panel"><div class="content"><p id="long"></p><div id="rows"></div></div><button id="sort">Reverse order</button></div><p role="status" id="status"></p></main>
<script>
const records = [{id:'a',value:'Alpha'},{id:'b',value:'Beta'},{id:'c',value:'Gamma'}];
const rows = document.querySelector('#rows');
document.querySelector('#long').textContent = 'long'.repeat(100);
function render() {
  rows.replaceChildren();
  for (const r of records) {
    const div = document.createElement('div');
    const label = document.createElement('label');
    label.textContent = 'Record '+r.id;
    const input = document.createElement('input');
    input.id = 'record-'+r.id; label.htmlFor = input.id;
    input.value = r.value; input.oninput = () => { r.value = input.value; };
    const button = document.createElement('button');
    button.textContent = 'Remove '+r.id;
    button.onclick = () => { records.splice(records.indexOf(r),1); render(); document.querySelector('#status').textContent = 'Removed '+r.id; };
    div.append(label,input,button); rows.append(div);
  }
}
document.querySelector('#sort').onclick = () => { records.reverse(); render(); };
render();
</script></html>'''

class BrowserContracts(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.pw = sync_playwright().start()
        cls.browser = cls.pw.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH', '/usr/bin/chromium'), args=['--no-sandbox'])

    @classmethod
    def tearDownClass(cls):
        cls.browser.close()
        cls.pw.stop()

    def page(self, width):
        page = self.browser.new_page(viewport={'width': width, 'height': 900})
        self.addCleanup(page.close)
        page.set_content(HTML)
        return page

    def test_layout_and_negative_control(self):
        for width in (390, 768, 1440):
            with self.subTest(width=width):
                page = self.page(width)
                self.assertTrue(page.evaluate('document.documentElement.scrollWidth <= innerWidth'))
                page.add_style_tag(content='.content { min-width: 1800px !important; overflow-wrap: normal !important; }')
                self.assertFalse(page.evaluate('document.documentElement.scrollWidth <= innerWidth'))

    def test_record_identity_and_status(self):
        page = self.page(390)
        page.get_by_role('textbox', name='Record b').fill('Edited beta')
        page.get_by_role('button', name='Reverse order').click()
        self.assertEqual(page.get_by_role('textbox', name='Record b').input_value(), 'Edited beta')
        page.get_by_role('button', name='Remove a').click()
        self.assertEqual(page.get_by_role('textbox', name='Record b').input_value(), 'Edited beta')
        self.assertEqual(page.get_by_role('status').inner_text(), 'Removed a')
        self.assertEqual(page.get_by_role('textbox').count(), 2)

    def test_keyboard(self):
        page = self.page(390)
        page.keyboard.press('Tab')
        self.assertEqual(page.evaluate('document.activeElement.id'), 'record-a')
        self.assertEqual(page.evaluate('getComputedStyle(document.activeElement).outlineStyle'), 'solid')
        page.keyboard.press('Tab')
        self.assertEqual(page.evaluate('document.activeElement.textContent'), 'Remove a')
        page.keyboard.press('Enter')
        self.assertEqual(page.get_by_role('status').inner_text(), 'Removed a')

class QualityContracts(unittest.TestCase):
    def test_independent_oracle(self):
        def good(items): return sorted(items)
        def bad(items): return sorted(set(items))
        def valid(items, output):
            from collections import Counter
            return Counter(items) == Counter(output) and all(a <= b for a,b in zip(output,output[1:]))
        for items in ([], [3], [2,1,2], [-1,0,-1]):
            self.assertTrue(valid(items, good(items)))
        self.assertFalse(valid([2,1,2], bad([2,1,2])))

    def test_load_accounting(self):
        target, started, success = 1000, 800, 760
        self.assertEqual((started-success)/started, .05)
        self.assertEqual(target-started, 200)
        self.assertNotEqual(success/started, success/target)

    def test_log_allowlist(self):
        event = {'event':'saved','trace_id':'synthetic','secret':'fixture-only'}
        allowed = {k:v for k,v in event.items() if k in {'event','trace_id'}}
        self.assertEqual(allowed, {'event':'saved','trace_id':'synthetic'})
        self.assertNotIn('secret', allowed)

if __name__ == '__main__':
    unittest.main(verbosity=2)
