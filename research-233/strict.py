from pathlib import Path
import sys
lab=Path.cwd()
sys.path.insert(0,str(lab.parent/'research-232'))
from transfer import *
exec(get(root/'handoff.py').split('with sync_playwright()')[0])
exec(get(root/'revisit.py').split('with sync_playwright()')[0])
name='show1-astra-nudge'
src=out/(name+'.html')
raw=get(src)
a='function editor({prefix,chat,initial,host}){'
assert raw.count(a)==1
dst=lab/'editor.html'
dst.write_bytes(raw.replace(a,'function editor(config){').replace("function editor(config){\n  'use strict';","function editor(config){\n  'use strict';\n  const {prefix,chat,initial,host}=config;").encode())
assert 'initial,host}=config;' in get(dst)
dst.with_suffix('.json').write_text(json.dumps(dict(output=sha(dst.read_bytes()),source=matches(src)['output'])))
cfg[name]=dict(home='#projects button >> nth=0',other='#projects button >> nth=1',note='frame:iframe[title*="sound brief"]',chat='frame:iframe[title*="message to"]',log='#messages',send='#send',toggle='#offline')
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for source in (src,dst):
  with application(b,source,1280) as (tab,errors):
   p=tab()
   p.wait_for_timeout(1400)
   r=dict(source=sha(source.read_bytes()),errors=errors,projects=p.locator('#projects button').count(),editors=p.locator('iframe:visible').count())
   print(r,flush=True)
   (lab/(source.stem+'.startup.json')).write_text(json.dumps(r))
   if source==src:assert any('non-simple' in e for e in errors)
   else:assert r['projects']==3 and r['editors']==2 and not errors
 for mode in ['handoff',*modes]:
  d=lab/(mode+'.json')
  if d.exists():continue
  with application(b,dst,1280) as (tab,errors):
   r=dict(source=sha(dst.read_bytes()),errors=errors)
   try:
    if mode=='handoff':run_trial(tab,name,r)
    else:examine(tab,name,r,mode)
   except Exception as e:r['issue']=repr(e)[:180]
   d.write_text(json.dumps(r))
   print(mode,r.get('pass'),r.get('issue'),flush=True)
 b.close()
