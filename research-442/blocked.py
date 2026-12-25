from check import *
n='show2-astra-control'
f=out/(n+'.html')
with browser() as b, application(b,f,1280) as (tab,errors):
 p=tab();p.wait_for_timeout(850)
 d=dict(source=matches(f)['output'],errors=errors)
 d['duplicates']=p.evaluate("""()=>Object.fromEntries(['chat','history','send'].map(id=>[id,[...document.querySelectorAll('#'+id)].map(e=>e.localName)]))""")
 p.click('button#history');p.wait_for_timeout(650)
 d['dialog']=p.locator('#versionList').is_visible()
 p.click('[data-tab=chat]');p.wait_for_timeout(800)
 d['active']=p.locator('[data-tab=chat]').get_attribute('aria-pressed')
 d['hidden']=p.locator('section#chat').is_hidden()
 d['image']=sha(p.screenshot(path='unavailable.jpg',quality=80))
 assert not errors and d['active']=='true' and d['hidden'] and not d['dialog']
 print(d)
 Path('blocked.json').write_text(json.dumps(d,indent=2))
