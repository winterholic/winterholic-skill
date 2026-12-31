import os
import unittest
from playwright.sync_api import sync_playwright, expect

HTML = '''<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Review receipt</title>
<style>
*{box-sizing:border-box}body{margin:0;font:16px system-ui;color:#20252b}main{max-width:960px;margin:auto;padding:16px}h1{font-size:24px}svg{width:100%;height:auto}section{margin-block:24px}.table-scroll{overflow-x:auto;max-width:100%}table{border-collapse:collapse;min-width:620px;width:100%}th,td{text-align:left;padding:12px;border-bottom:1px solid #ccc}button{font:inherit;padding:8px 16px}:focus-visible{outline:3px solid #1249c2;outline-offset:3px}@media print{button{display:none}main{max-width:none}table{min-width:0}}
</style><main><h1>Review receipt</h1><p>One finding, one verified result.</p><section><h2>Evidence flow</h2><svg role="img" aria-label="Finding leads to verification" viewBox="0 0 320 100"><rect x="8" y="25" width="112" height="50" rx="5" fill="#e7edf3"/><text x="64" y="55" text-anchor="middle" font-size="13">Finding</text><path d="M120 50H190l-7 -5m7 5l-7 5" fill="none" stroke="#20252b"/><rect x="196" y="25" width="116" height="50" rx="5" fill="#e7edf3"/><text x="254" y="55" text-anchor="middle" font-size="13">Verification</text></svg></section><section><h2>Findings</h2><div class="table-scroll" tabindex="0" aria-label="Findings table"><table><thead><tr><th scope="col">ID</th><th scope="col">Status</th><th scope="col">Evidence</th></tr></thead><tbody><tr><td>F1</td><td id="state">Pending</td><td id="proof">Not run</td></tr></tbody></table></div><p role="status" id="message">Ready</p><button id="run">Verify</button></section></main><script>
let attempts=0;const button=document.querySelector('#run');button.onclick=()=>{button.disabled=true;document.querySelector('#message').textContent='Checking';setTimeout(()=>{attempts++;button.disabled=false;if(attempts===1){document.querySelector('#message').textContent='Check failed. Retry.';button.textContent='Retry';return;}document.querySelector('#state').textContent='Verified';document.querySelector('#proof').textContent='Fixture result';document.querySelector('#message').textContent='Check passed';button.textContent='Verify';},50)};
</script></html>'''


class BrowserEvidence(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.pw=sync_playwright().start()
        cls.browser=cls.pw.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH','/usr/bin/chromium'),args=['--no-sandbox'])

    @classmethod
    def tearDownClass(cls):
        cls.browser.close()
        cls.pw.stop()

    def page(self,width):
        p=self.browser.new_page(viewport={'width':width,'height':900})
        self.addCleanup(p.close)
        p.set_content(HTML)
        return p

    def test_reflow_and_local_table_scroll(self):
        for width in (320,768,1440):
            with self.subTest(width=width):
                p=self.page(width)
                self.assertTrue(p.evaluate('document.documentElement.scrollWidth <= innerWidth'))
                expect(p.get_by_role('img',name='Finding leads to verification')).to_be_visible()
                expect(p.get_by_role('columnheader',name='Evidence')).to_be_visible()
                if width==320:
                    self.assertTrue(p.locator('.table-scroll').evaluate('e=>e.scrollWidth>e.clientWidth'))
                p.add_style_tag(content='table{min-width:1800px}.table-scroll{overflow:visible}')
                self.assertFalse(p.evaluate('document.documentElement.scrollWidth <= innerWidth'))

    def test_user_visible_failure_and_retry(self):
        p=self.page(320)
        p.get_by_role('button',name='Verify').click()
        expect(p.get_by_role('status')).to_have_text('Check failed. Retry.')
        expect(p.get_by_role('cell',name='Pending')).to_be_visible()
        expect(p.get_by_role('cell',name='Not run')).to_be_visible()
        p.get_by_role('button',name='Retry').click()
        expect(p.get_by_role('status')).to_have_text('Check passed')
        expect(p.get_by_role('cell',name='Verified')).to_be_visible()
        expect(p.get_by_role('cell',name='Fixture result')).to_be_visible()

    def test_keyboard_and_print(self):
        p=self.page(768)
        p.keyboard.press('Tab')
        self.assertTrue(p.locator('.table-scroll').evaluate('e=>e===document.activeElement'))
        p.keyboard.press('Tab')
        self.assertTrue(p.get_by_role('button').evaluate('e=>e===document.activeElement'))
        self.assertEqual(p.get_by_role('button').evaluate('e=>getComputedStyle(e).outlineStyle'),'solid')
        p.emulate_media(media='print')
        expect(p.get_by_role('button',name='Verify')).to_be_hidden()
        expect(p.get_by_role('heading',name='Review receipt')).to_be_visible()


class ContractExamples(unittest.TestCase):
    def test_receipt_scope(self):
        def verified(claim,receipt):
            return claim['revision']==receipt['revision'] and claim['surface']==receipt['surface'] and receipt['result']=='pass'
        claim={'revision':'r2','surface':'runtime'}
        self.assertFalse(verified(claim,{'revision':'r2','surface':'diff','result':'pass'}))
        self.assertFalse(verified(claim,{'revision':'r1','surface':'runtime','result':'pass'}))
        self.assertTrue(verified(claim,{'revision':'r2','surface':'runtime','result':'pass'}))

    def test_active_candidate_boundary(self):
        def eligible(active,exists,pending): return active and exists and not pending
        self.assertTrue(eligible(True,True,False))
        self.assertFalse(eligible(True,True,True))
        self.assertFalse(eligible(True,False,False))

    def test_review_and_source_boundaries(self):
        def close(valid_fix,verification): return 'verified' if valid_fix and verification=='pass' else 'unverified'
        self.assertEqual(close(True,'fail'),'unverified')
        self.assertEqual(close(True,'pass'),'verified')
        refs=[{'origin':'release-a'},{'origin':'release-a'},{'origin':'independent-b'}]
        self.assertEqual(len({r['origin'] for r in refs}),2)


if __name__=='__main__':
    unittest.main(verbosity=2)
