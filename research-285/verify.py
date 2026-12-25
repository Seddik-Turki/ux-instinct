from summary import *
from playwright.sync_api import sync_playwright
import base64
sys.path.insert(0,str(lab.parent/'research-280'))
from workflow import *
src=lab.parent/'research-280'
exec((src/'live.py').read_text().split('with sync_playwright()')[0])
configs={k:json.loads((lab.parent/f'research-{k}/selectors.json').read_text()) for k in [278,280]}
page=sys.argv[1]
checks=[]
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for width in [390,1280]:
  p=b.new_page(viewport=dict(width=width,height=860))
  p.set_default_timeout(7500)
  errors=[]
  p.on('pageerror',lambda e:errors.append(str(e)[:120]))
  assert p.goto('http://127.0.0.1:48731/285/'+page).ok
  for i in range(4):
   p.select_option('#trial',str(i))
   p.click('summary')
   assert not p.locator('#result').inner_text().strip()
   key='show'+str(1+i//2)+'-'+('astra' if i%2==0 else 'sol')
   side=p.evaluate('sides[index]')
   for j in range(2):
    n=280 if j==side else 278
    name=key+('-nudge' if n==280 or page=='Revision' else '-control')
    f=lab.parent/f'research-{n}/outputs'/(name+'.html')
    r=json.loads((lab.parent/f'research-281/focus-{n}'/(name+'.json')).read_text())
    cells=lambda id:p.locator(id+' tr').nth(j).locator('td').all_text_contents()
    assert cells('#typeAfter')==['AB'[j]]+['Yes' if r[k] else 'No' for k in ('typedOK','selection','restored')]
    for k,row in enumerate(extract(n,name)):
     p.select_option('#editFirst',str(k//2))
     p.select_option('#closeFirst',str(k%2))
     assert cells('#after')==['AB'[j],'Kept' if row['briefing'] else 'Lost',str(row['copies']),'Kept' if row['draft'] else 'Lost']
     assert p.evaluate('document.documentElement.scrollWidth<=innerWidth+1')
    p.click('#solo'+'AB'[j])
    p.click('#compareSize')
    p.click('#look'+'AB'[j])
    for w in [1280,768,600,390,320]:
     p.select_option('#lookWidth',str(w))
     assert base64.b64decode(p.locator('#photo').get_attribute('src').split(',')[1])==f.with_suffix(f'.{w}.jpg').read_bytes()
    p.keyboard.press('Escape')
    fr=p.locator('#panels>section>iframe').nth(j).content_frame
    cfg[name]=configs[n][name]
    t=dict(width=width,name=name,n=n)
    live(p,fr,name,width,t)
    assert t['ok'] and not errors,(t,errors)
    checks.append(t)
   print(page,width,i,len(checks),flush=True)
  p.close()
 b.close()
assert len(checks)==16
(lab/(page+'.checks.json')).write_text(json.dumps(checks))
