"""Local demo regression checks. No external requests, account or model."""
from pathlib import Path
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parent
with sync_playwright() as pw:
    browser=pw.chromium.launch(channel='msedge')
    for w,h in [(390,844),(1280,850)]:
        p=browser.new_page(viewport={'width':w,'height':h},has_touch=True)
        p.set_default_timeout(4000)
        errors=[]
        p.on("pageerror",lambda e:errors.append(str(e)))
        p.route('**/*',lambda r:r.abort())
        p.set_content((root/'Compare.html').read_text(encoding='utf8'))
        card=p.locator("article")
        first=card.screenshot()
        p.click('#a')
        assert first==card.screenshot()
        p.click('#sort')
        p.locator('#point1').press('Enter')
        assert p.inner_text('tr.active th')=='Aster'
        p.click('#b')
        assert p.inner_text('tr.active th')=='Birch'
        p.click('#sort')
        assert p.inner_text('tr.active th')=='Birch'
        p.locator('#point2').tap()
        assert p.inner_text('tr.active th')=='Cedar'
        assert p.locator('#point2:focus').count()==1
        p.select_option('#set',label='Mixed')
        assert p.inner_text('#mean')=='6 kWh'
        assert p.locator('tbody tr').filter(has_text='Birch').inner_text().endswith('—')
        assert p.locator('tbody tr').filter(has_text='Aster').inner_text().endswith('0')
        assert p.locator('tbody tr').filter(has_text='Delta').inner_text().find('Estimate')>=0
        p.click('#a')
        assert p.inner_text('#mean')=='10.5 kWh'
        p.click('#b')
        p.select_option('#set',label='Offline')
        assert p.inner_text('#mean')=='No measurements'
        p.click('#clear')
        assert p.locator('tr.active').count()==0
        assert p.input_value('#set')=='Offline'
        assert p.evaluate('document.documentElement.scrollWidth<=innerWidth')
        assert not errors,errors
        print(w,'PASS identical resting card, linked ID, keyboard, touch, mixed readings, empty result, scoped clear, no overflow')
        p.close()
    browser.close()
