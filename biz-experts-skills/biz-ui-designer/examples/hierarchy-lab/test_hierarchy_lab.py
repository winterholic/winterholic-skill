"""Original synthetic fixture: scoped browser and contrast contract, not aesthetic proof."""
import os
import re
from pathlib import Path
from playwright.sync_api import sync_playwright


def luminance(rgb):
    def lin(v):
        x = v / 255
        return x / 12.92 if x <= .04045 else ((x + .055) / 1.055) ** 2.4
    return sum(w * lin(v) for w, v in zip((.2126, .7152, .0722), rgb))


def contrast(fg, bg):
    a, b = sorted((luminance(fg), luminance(bg)), reverse=True)
    return (a + .05) / (b + .05)


def rgb(css):
    return tuple(map(int, re.findall(r'\d+', css)[:3]))


with sync_playwright() as p:
    args = {'headless': True}
    if os.environ.get('CHROMIUM_PATH'):
        args['executable_path'] = os.environ['CHROMIUM_PATH']
    browser = p.chromium.launch(**args)
    print('Chromium', browser.version)
    for width in (1440, 768, 390, 320):
        page = browser.new_page(viewport={'width': width, 'height': 1000})
        page.set_content(Path(__file__).with_name('hierarchy-lab.html').read_text(encoding='utf-8'))
        assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
        assert page.locator('table tbody tr').count() == 3
        assert page.locator('.item').count() == 3
        page.get_by_role('button', name='출력 형식 수정').focus()
        assert page.get_by_role('button', name='출력 형식 수정').evaluate("el => el.matches(':focus-visible')")
        page.keyboard.press('Enter')
        assert page.locator('#notice').inner_text() == '출력 형식 수정 선택됨'
        page.get_by_role('button', name='확정', exact=True).click()
        assert page.locator('#notice').inner_text() == '확정 선택됨'
        ratios = []
        for id in ('bad', 'good'):
            color = page.locator('#'+id).evaluate('el => getComputedStyle(el).color')
            bg = page.locator('#'+id).evaluate('el => getComputedStyle(el.parentElement).backgroundColor')
            ratios.append(contrast(rgb(color), rgb(bg)))
        assert ratios[0] < 4.5 <= ratios[1]
        page.screenshot(path=str(Path(__file__).with_name(f'lab-{width}.png')), full_page=True)
        print(f'{width}px: no page overflow; 3+3 items; keyboard/edit/confirm PASS; contrast {ratios[0]:.3f}/{ratios[1]:.3f}')
        page.close()
    browser.close()
