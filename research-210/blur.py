from pathlib import Path
import sys
lab=Path.cwd()
sys.path.insert(0,str(lab.parent/'research-206'))
from transfer import *
exec(get(root/'handoff.py').split('with sync_playwright()')[0])
exec(get(root/'sent.py').split('with sync_playwright()')[0])
exec(get(root/'departure.py').split('with sync_playwright()')[0])
name='show1-astra-nudge'
src=out/(name+'.html')
original=get(src)
meta=matches(src)
a="box.addEventListener('blur',()=>{"
b='box.replaceWith(fresh);\n    box=fresh;'
assert original.count(a)==original.count(b)==1
s=original.replace(a,"box.addEventListener('blur',event=>{\n      if(event.currentTarget!==box)return;").replace(b,'const previous=box;\n    box=fresh;\n    previous.replaceWith(fresh);')
fixed=lab/'retired.html'
fixed.write_bytes(s.encode())
fixed.with_suffix('.json').write_text(json.dumps(dict(output=sha(fixed.read_bytes()),source=meta['output'])))
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for mode in ['handoff','keys','browser','departure']:
  for file in [src,fixed]:
   for rep in range(2):
    dest=lab/f'{rep}-{file.stem}-{mode}.json'
    if dest.exists():continue
    with application(b,file,1280) as (tab,errors):
     d=dict(source=sha(file.read_bytes()),errors=errors,mode=mode,fixed=file==fixed)
     try:
      if mode=='handoff':run_trial(tab,name,d)
      elif mode=='departure':departure(tab,name,d)
      else:check(tab,name,d,mode)
     except Exception as err:d['issue']=repr(err)[:190]
     dest.write_text(json.dumps(d))
     print(file.stem,rep,mode,d.get('pass'),d.get('issue'),flush=True)
 b.close()
