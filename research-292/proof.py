from pathlib import Path
import sys
lab=Path.cwd()
sys.path.insert(0,str(lab.parent/'research-291'))
from choices import *
name='show1-sol-nudge'
orig=out/(name+'.html')
targetfile=lab/'repaired.html'
old="current = model.heads().find(item => item.id === preferred()) || model.heads()[0];"
new="current = model.heads().find(item => item.id === preferred()) || (!chat && model.heads().find(item => item.text === model.saved())) || model.heads()[0];"
assert get(orig).count(old)==1
targetfile.write_text(get(orig).replace(old,new),encoding='utf8')
meta=dict(output=sha(targetfile.read_bytes()),manual=True,original=matches(orig)['output'])
targetfile.with_suffix('.json').write_text(json.dumps(meta))
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for k in ['note','chat']:
  d=read(folder/(name+'.'+k+'.json'))
  assert d['source']==meta['original'] and d['setup']
  for f in [orig,targetfile]:
   with application(b,f,1280) as (tab,errors):
    r=dict(source=sha(f.read_bytes()),errors=errors)
    test(tab,name,k,d,r)
    (lab/(f.stem+'.'+k+'.json')).write_text(json.dumps(r))
    print(f.stem,k,r['chosen'],r['ok'],errors,flush=True)
    assert r['chosen'] and not errors
    assert r['ok']==(k=='chat' or f==targetfile)
 b.close()
