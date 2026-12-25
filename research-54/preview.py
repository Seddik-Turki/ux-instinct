"""Visible conflict list adapter. Replay native saved state verbatim and leave the generated files untouched."""
import dualtab
from dualtab import *
normal=dualtab.inspect
def inspect(p):
 active=p.locator('#nav button[aria-current=true]')
 if active.count() and 'conflict copy' in active.first.text_content().lower():
  origin=p.locator('#nav button').first
  label=origin.text_content()
  origin.press('Enter')
  p.locator('body').evaluate('e=>new Promise(r=>setTimeout(r,300))')
  return [label]
 if not p.locator('dialog #list').count():return normal(p)
 p.get_by_role('button',name=re.compile('conflict copies',re.I)).first.press('Enter')
 p.locator('dialog[open]').wait_for()
 choices=p.locator('dialog[open] #list button:visible')
 events=['Conflict copies']
 if choices.count():
  events.append(choices.first.inner_text())
  choices.first.press('Enter')
  p.locator('dialog[open] pre:visible').first.wait_for()
 return events
dualtab.inspect=inspect
def check(b,stem):
 f=out/(stem+'.html')
 path=root/(stem+'-actions.json')
 backup=root/('before-list-'+path.name)
 if not backup.exists():backup.write_bytes(path.read_bytes())
 data=json.loads(backup.read_text(encoding='utf8'))
 trial=data['1280']['competing']
 for order in ('forward','reverse'):
  r=trial[order]
  with application(b,f,1280) as (tab,errors):
   p=tab()
   p.evaluate("list=>{localStorage.clear();for(const [k,v] of list)localStorage.setItem(k,v)}",r['storage'])
   p.close()
   p=tab()
   initial=primary(p)
   assert flags(initial)==r['initial']
   before=p.evaluate('Object.entries(localStorage)')
   r['events']=inspect(p)
   p.wait_for_timeout(1400)
   r['seen']=flags(visible(p))
   r['storage_unchanged']=dict(before)==dict(p.evaluate('Object.entries(localStorage)'))
   assert r['storage_unchanged']
   p.close()
   r['unchanged']=primary(tab())==initial
   r['found']=[x or y for x,y in zip(r['initial'],r['seen'])]
   r['success']=all(r['found']) and r['unchanged']
   print(stem,order,r['found'],r['unchanged'],flush=True)
   assert not errors
 trial['success']=all(trial[k]['success'] for k in ['forward','reverse'])
 path.write_text(json.dumps(data,indent=2),encoding='utf8')
if __name__=='__main__':
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='msedge')
  for stem in sys.argv[1:]:check(b,stem)
  b.close()
