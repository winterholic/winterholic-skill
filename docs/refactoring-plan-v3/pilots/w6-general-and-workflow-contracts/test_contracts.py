import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path
from playwright.sync_api import sync_playwright, expect


class Contracts(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.p = sync_playwright().start()
        system = shutil.which('chromium') or shutil.which('google-chrome')
        cls.browser = cls.p.chromium.launch(headless=True, **({'executable_path': system} if system else {}))
        print('Chromium', cls.browser.version, flush=True)

    @classmethod
    def tearDownClass(cls):
        cls.browser.close()
        cls.p.stop()

    def setUp(self):
        self.page = self.browser.new_page(viewport={'width': 320, 'height': 240})

    def tearDown(self):
        self.page.close()

    def test_table_scroll_not_page_overflow(self):
        self.page.set_content('<style>body{margin:0}.table{overflow:auto}table{width:700px}</style><div class="table"><table><tr><td>Data</td></tr></table></div>')
        self.assertTrue(self.page.locator('.table').evaluate('(e)=>e.scrollWidth>e.clientWidth'))
        self.assertEqual(self.page.evaluate('document.documentElement.scrollWidth'), 320)
        self.page.add_style_tag(content='.table{overflow:visible}')
        self.assertGreater(self.page.evaluate('document.documentElement.scrollWidth'), 320)

    def test_focus_can_be_obscured(self):
        self.page.set_content('<style>button{position:absolute;top:200px;left:20px;height:25px}footer{position:fixed;bottom:0;height:60px;background:white;width:100%;z-index:5}</style><button>Save</button><footer>Banner</footer>')
        self.page.get_by_role('button', name='Save').focus()
        expect(self.page.get_by_role('button', name='Save')).to_be_focused()
        self.assertEqual(self.page.evaluate('document.elementFromPoint(25,210).tagName'), 'FOOTER')
        self.page.locator('footer').evaluate('(e)=>e.remove()')
        self.assertEqual(self.page.evaluate('document.elementFromPoint(25,210).tagName'), 'BUTTON')

    def test_toast_is_not_persistence(self):
        html = '<input aria-label="Name"><button onclick="document.querySelector(\'output\').textContent=\'Saved\'">Save</button><output></output>'
        self.page.set_content(html)
        self.page.get_by_label('Name').fill('Example')
        self.page.get_by_role('button', name='Save').click()
        expect(self.page.get_by_text('Saved', exact=True)).to_be_visible()
        self.page.set_content(html)
        expect(self.page.get_by_label('Name')).to_have_value('')

    def test_wait_for_content_not_shell(self):
        self.page.set_content('<main>Loading</main><script>setTimeout(()=>document.querySelector("main").textContent="Ready",100)</script>')
        expect(self.page.get_by_role('main')).to_have_text('Ready', timeout=2000)

    def test_git_expected_ref(self):
        with tempfile.TemporaryDirectory() as tmp:
            def git(*args, check=True):
                return subprocess.run(['git','-C',tmp,*args], check=check, capture_output=True, text=True)
            git('init','-b','main')
            git('config','user.name','Fixture'); git('config','user.email','fixture@example.invalid')
            Path(tmp,'a').write_text('one'); git('add','a'); git('commit','-m','one')
            old = git('rev-parse','HEAD').stdout.strip()
            Path(tmp,'a').write_text('two'); git('commit','-am','two')
            new = git('rev-parse','HEAD').stdout.strip()
            self.assertNotEqual(git('update-ref','refs/heads/main',old,old,check=False).returncode,0)
            self.assertEqual(git('rev-parse','HEAD').stdout.strip(),new)

    def test_evidence_denominators(self):
        outcomes = ['PASS']*8 + ['NOT_RUN']*2
        executed = [v for v in outcomes if v in ('PASS','FAIL')]
        self.assertEqual(executed.count('PASS')/len(executed),1)
        self.assertEqual(len(executed)/len(outcomes),.8)


if __name__ == '__main__':
    unittest.main(verbosity=2)
