import sys
from pathlib import Path
sys.path.insert(0,str(Path('../research-135').resolve()))
from exercise import *
exec(get(root/'layout.py').split('with sync_playwright()')[0])
def test(p,name,kind,r):
 p.set_default_timeout(4500)
 p.wait_for_timeout(600)
 interact(p,'toggle',name)
 write(p,fields(p,name)[1],draft)
 if name.endswith('astra-control'):p.click('#editTitle')
 t=p.locator('input:visible').filter().evaluate_all("els=>els.map(e=>[e.id,e.type,e.value])")
 i=next(i for i,v in enumerate(t) if v[1]=='text' and 'Tide Pool' in v[2])
 field=p.locator('input:visible').nth(i)
 text='Tide Pool Evening Edition on Natural Cotton Paper' if kind=='words' else 'TidePoolEveningEditionOnNaturalCottonPaper2026'
 field.fill(text)
 r['accepted']=field.input_value()
 field.press('Enter' if name.endswith('astra-control') else 'Tab')
 p.wait_for_timeout(640)
 if name.endswith('astra-control') and p.locator('#titleInput').is_visible():
  p.locator('#titleInput').fill(text)
  p.locator('#titleInput').press('Enter')
  p.wait_for_timeout(500)
 r['draft']=fields(p,name)[1].input_value()==draft
 r['title']=r['accepted'].lower() in p.locator('body').inner_text().lower()
 for w in [1280,900,390,320]:
  p.set_viewport_size(dict(width=w,height=720))
  p.evaluate('window.scrollTo(0,0)')
  p.wait_for_timeout(330)
  row=r[str(w)]=p.evaluate(check)
  row['extra']=p.evaluate('document.documentElement.scrollWidth-innerWidth')
  if row['overflow'] or row['hits'] or w==320:p.screenshot(path=f'{name}.{kind}.{w}.jpg')
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for name in cfg:
  if sys.argv[1] not in name:continue
  f=out/(name+'.html')
  matches(f)
  for kind in ['words','code']:
   target=Path(f'{name}.{kind}.json')
   if target.exists():continue
   with application(b,f,1280) as (tab,errors):
    r=dict(name=name,kind=kind,sha=sha(f.read_bytes()),errors=errors)
    try:test(tab(),name,kind,r)
    except Exception as e:r['issue']=repr(e)[:160]
    target.write_text(json.dumps(r))
    print(name,kind,r.get('title'),r.get('draft'),r.get('issue'),flush=True)
 b.close()

