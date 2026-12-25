"""Replay an observed conflict state in an isolated local browser and exercise the app's explicit preview UI."""
from collision import *
def preview(p):
 if p.locator('#copies button').count():
  p.locator('#copies button').first.press('Enter')
  text=p.locator('dialog #sample').inner_text()
  p.locator('dialog #close').click()
  return flags(text)
 p.get_by_role('button',name=re.compile('saved copies',re.I)).first.press('Enter')
 select=p.locator('dialog select:visible').first
 select.wait_for()
 opts=select.locator('option').all()
 opt=next((x for x in opts if 'conflict' in x.inner_text().lower()),None)
 if opt is None:
  p.locator('dialog').press('Escape')
  return [False,False]
 select.select_option(label=opt.inner_text())
 text=p.locator('dialog pre').inner_text()
 p.locator('dialog').press('Escape')
 return flags(text)
def test(b,f,target):
 r=json.loads(target.read_text(encoding='utf8'))
 assert hashlib.sha256(f.read_bytes()).hexdigest()==r['source']
 with application(b,f,1280) as (tab,errors):
  start=tab()
  start.evaluate("pairs=>{localStorage.clear();for(const [k,v] of pairs)localStorage.setItem(k,v)}",r['storage'])
  start.close()
  current=tab()
  assert flags(value(edit(current)))==r['initial']
  before=current.evaluate('Object.entries(localStorage)')
  r['opened']=preview(current)
  current.wait_for_timeout(1450)
  r['opening_wrote']=current.evaluate("v=>JSON.stringify(v)!==JSON.stringify(Object.entries(localStorage))",before)
  current.close()
  r['control']='preview'
  r['available']=[x or y for x,y in zip(r['initial'],r['opened'])]
  r['reopened']=flags(value(edit(tab())))
  r['primary_changed']=r['initial']!=r['reopened']
  r['both_survive']=all(r['available']) and not r['primary_changed']
  assert not errors,errors
  print(target.name,r['available'],r['primary_changed'],r['opening_wrote'],flush=True)
  original=target.with_name('pre-dialog-'+target.name)
  if not original.exists():original.write_bytes(target.read_bytes())
  target.write_text(json.dumps(r,indent=2),encoding='utf8')
if __name__=='__main__':
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='msedge')
  for stem in sys.argv[1:]:
   for order in ['forward','reverse']:test(b,out/(stem+'.html'),root/(stem+'-'+order+'-collision.json'))
  b.close()
