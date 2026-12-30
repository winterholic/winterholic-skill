from pathlib import Path
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent

def test_pilot():
    with sync_playwright() as p:
        browser = p.chromium.launch(executable_path='/usr/bin/chromium', args=['--no-sandbox'])
        for width in (390, 768, 1440):
            page = browser.new_page(viewport={'width': width, 'height': 900})
            errors = []
            page.on('pageerror', lambda e: errors.append(str(e)))
            page.set_content((ROOT / 'design-comparison.html').read_text(encoding='utf-8'))
            assert page.locator('tbody tr').count() == 20
            page.locator('tbody input').first.check()
            assert page.locator('#feedback').inner_text().endswith('1개 선택')
            page.locator('#cardView').click()
            assert page.locator('.tile').count() == 20
            assert page.locator('.tile input:checked').count() == 1
            page.locator('#filter').fill('07')
            assert page.locator('.tile').count() == 1
            page.locator('#filter').fill('없는 검색어')
            assert '일치하는 상품이 없습니다' in page.locator('#results').inner_text()
            page.locator('#filter').fill('')
            page.locator('#tableView').click()
            page.locator('#sort').click()
            values = [int(x) for x in page.locator('tbody td.numeric').all_inner_texts()]
            assert values == sorted(values, reverse=True)
            page.locator('#review').click()
            assert '실제 처리 없음' in page.locator('#feedback').inner_text()
            assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
            page.screenshot(path=str(ROOT / f'ops-{width}.png'))
            page.locator('#brandNav').click()
            assert page.locator('#brand').is_visible()
            assert not page.locator('#ops').is_visible()
            assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
            page.screenshot(path=str(ROOT / f'brand-{width}.png'))
            page.locator('#collection').click()
            assert page.evaluate('document.activeElement.id') == 'collectionProof'
            assert not errors, errors
            page.close()
        browser.close()

if __name__ == '__main__':
    test_pilot()
    print('PASS: 3 viewport sizes; data, selection, filter/empty, sort, simulated review, layout width, focus, no JS errors')
