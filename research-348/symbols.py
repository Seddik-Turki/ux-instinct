from pathlib import Path
import sys
sys.path.insert(0,str(Path('../research-347').resolve()))
from workflow import *
from text_test import recovery
n='show1-astra-nudge'
f=out/(n+'.html')
md=matches(f)
results=[]
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for ids in [[],['brief'],['send'],['brief','send']]:
  html=get(f)
  for name in ids:
   for pre in ['<symbol id="','href="#']:
    assert html.count(pre+name+'"')==1
    html=html.replace(pre+name+'"',pre+'icon-'+name+'"')
  target=Path('variant-'+('-'.join(ids) or 'raw')+'.html').resolve()
  target.write_bytes(html.encode())
  target.with_suffix('.json').write_text(json.dumps(dict(output=sha(target.read_bytes()),diagnostic=True,parent=md['output'])))
  r=dict(original=md['output'],changes=ids)
  with application(b,target,1280) as (tab,errors):
   recovery(tab,n,r)
   r['errors']=errors
  with application(b,target,1280) as (tab,errors):
   p=tab()
   p.wait_for_timeout(700)
   write(p,field(p,n,'chat'),'Emerald 532')
   t=p.locator('button#send')
   r['enabled']=t.is_enabled()
   if r['enabled']:t.click()
   p.wait_for_timeout(520)
   r['sent']=loc(p,n,'log').inner_text().count('Emerald 532')==1 and not value(field(p,n,'chat'))
   r['errors']+=errors
  print(ids,r,flush=True)
  results.append(r)
 b.close()
Path('symbols.json').write_text(json.dumps(results,indent=2))
