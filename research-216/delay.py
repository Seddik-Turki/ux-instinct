from pathlib import Path
import sys
lab=Path.cwd()
sys.path.insert(0,str(lab.parent/'research-212'))
from transfer import *
exec(get(root/'handoff.py').split('with sync_playwright()')[0])
exec(get(root/'sent.py').split('with sync_playwright()')[0])
name='show2-sol-nudge'
src=out/(name+'.html')
meta=matches(src)
s=get(src)
wait='    await new Promise(resolve => setTimeout(resolve, 80));'
anchor="      send(project, snapshot, Boolean(read('offline')));"
assert s.count(wait)==s.count(anchor)==1
fixed=lab/'early.html'
fixed.write_bytes(s.replace(wait,'').replace(anchor,anchor+'\n      refresh();\n  '+wait).encode())
fixed.with_suffix('.json').write_text(json.dumps(dict(output=sha(fixed.read_bytes()),source=meta['output'])))
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for mode in [0,35,150,'keys','browser']:
  for rep in range(2):
   for file in ([src,fixed] if not rep else [fixed,src]):
    dest=lab/f'{rep}-{file.stem}-{mode}.json'
    if dest.exists():continue
    with application(b,file,1280) as (tab,errors):
     d=dict(source=sha(file.read_bytes()),errors=errors,mode=mode,fixed=file==fixed)
     try:
      if isinstance(mode,int):run_trial(tab,name,d,mode)
      else:check(tab,name,d,mode)
     except Exception as e:d['issue']=repr(e)[:165]
     dest.write_text(json.dumps(d))
     print(file.stem,rep,mode,d.get('pass'),d.get('issue'),flush=True)
 b.close()
