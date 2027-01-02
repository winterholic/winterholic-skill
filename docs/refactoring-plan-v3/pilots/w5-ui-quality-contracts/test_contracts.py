import math
import unittest
from playwright.sync_api import sync_playwright
from pyproj import Geod, Transformer


class BrowserContracts(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.pw = sync_playwright().start()
        cls.browser = cls.pw.chromium.launch(executable_path='/usr/bin/chromium', args=['--no-sandbox'])
        cls.addClassCleanup(cls.pw.stop)
        cls.addClassCleanup(cls.browser.close)
        print('Chromium', cls.browser.version)

    def setUp(self):
        self.page = self.browser.new_page(viewport={'width': 360, 'height': 640})
        self.addCleanup(self.page.close)

    def test_flex_minimum_width(self):
        self.page.set_content('<div id="row" style="display:flex;width:280px"><aside style="flex:0 0 80px">side</aside><main style="flex:1"><span>' + 'W'*100 + '</span></main></div>')
        size = lambda: self.page.locator('#row').evaluate('(e) => [e.clientWidth,e.scrollWidth]')
        self.assertGreater(size()[1], size()[0])
        self.page.add_style_tag(content='main{min-width:0;overflow-wrap:anywhere}')
        self.assertEqual(size()[0], size()[1])

    def test_grid_minimum_width(self):
        self.page.set_content('<div id="grid" style="display:grid;width:280px;grid-template-columns:80px 1fr"><aside>side</aside><main>' + 'W'*100 + '</main></div>')
        width = lambda: self.page.locator('main').evaluate('(e) => e.getBoundingClientRect().width')
        self.assertGreater(width(), 200)
        self.page.add_style_tag(content='#grid{grid-template-columns:80px minmax(0,1fr)!important}main{overflow-wrap:anywhere}')
        self.assertAlmostEqual(width(), 200)

    def test_async_stale_success_and_finally(self):
        result = self.page.evaluate('''async () => {
          let generation = 0, state = {value:null,loading:false,error:null};
          const jobs = [];
          async function search() {
            const current = ++generation;
            state.loading = true; state.error = null;
            try { const value = await new Promise((resolve,reject)=>jobs.push({resolve,reject}));
              if(current===generation) state.value=value;
            } catch(e) { if(current===generation) state.error=e.message; }
            finally { if(current===generation) state.loading=false; }
          }
          const a=search(), b=search(); jobs[0].resolve('old'); await a;
          const whileB = {...state}; jobs[1].resolve('new'); await b;
          const c=search(), d=search(); jobs[3].resolve('latest'); await d;
          jobs[2].reject(new Error('obsolete')); await c;
          return {whileB, final:state};
        }''')
        self.assertEqual(result['whileB'], {'value': None, 'loading': True, 'error': None})
        self.assertEqual(result['final'], {'value': 'latest', 'loading': False, 'error': None})


class NumericContracts(unittest.TestCase):
    def test_coordinate_roundtrip_and_dateline(self):
        forward = Transformer.from_crs(4326, 5186, always_xy=True)
        inverse = Transformer.from_crs(5186, 4326, always_xy=True)
        lon, lat = 127.0, 37.5
        x, y = forward.transform(lon, lat, errcheck=True)
        a, b = inverse.transform(x, y, errcheck=True)
        self.assertAlmostEqual(a, lon, places=7)
        self.assertAlmostEqual(b, lat, places=7)
        _, _, distance = Geod(ellps='WGS84').inv(179.9, 0, -179.9, 0)
        self.assertTrue(22000 < distance < 23000)
        self.assertTrue(-179.9 <= -179.8 or -179.9 >= 179.8)

    def test_weighted_ratio_not_mean(self):
        groups = [(1, 1), (9, 99)]
        weighted = sum(a for a,b in groups)/sum(b for a,b in groups)
        naive = sum(a/b for a,b in groups)/len(groups)
        self.assertAlmostEqual(weighted, 0.1)
        self.assertGreater(naive, 0.5)

    def test_arrival_accounting(self):
        scheduled, started, completed, successful = 100, 80, 78, 76
        self.assertEqual(scheduled-started, 20)
        self.assertEqual(started-completed, 2)
        self.assertAlmostEqual(successful/scheduled, 0.76)
        self.assertGreater(successful/completed, 0.97)

    def test_behavior_oracle_detects_mutant(self):
        def correct(stock, amount):
            return stock-amount if 0 < amount <= stock else stock
        def mutant(stock, amount):
            return stock-amount if 0 < amount < stock else stock
        cases = [(5, 5, 0), (5, 6, 5), (5, 0, 5)]
        self.assertTrue(all(correct(s,a)==e for s,a,e in cases))
        self.assertFalse(all(mutant(s,a)==e for s,a,e in cases))

    def test_log_allowlist_not_secret_blacklist(self):
        payload = {'event':'request_failed','trace_id':'synthetic','status':500,'nested':{'credential':'secret'},'message':'token=secret'}
        event = {key:payload[key] for key in ('event','trace_id','status')}
        self.assertEqual(event, {'event':'request_failed','trace_id':'synthetic','status':500})
        self.assertNotIn('secret', repr(event))


if __name__ == '__main__':
    unittest.main()
