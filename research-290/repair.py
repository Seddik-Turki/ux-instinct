from pathlib import Path
import sys
lab=Path.cwd()
src=lab.parent/'research-289'
sys.argv=['choose.py','280','show2-astra-nudge']
code=(src/'choose.py').read_text().split("folder=lab/'selection'")[0]
exec(code.replace("code=Path('probe.py')","code=(src/'probe.py')"))
folder=lab
name='show2-astra-nudge'
f=out/(name+'.html')
original=matches(f)['output']
assert original==read(src/'selection'/(name+'.note.json'))['source']
raw=get(f)
assert raw.count('if(!write(!chat))return;')==1
raw=raw.replace('if(!write(!chat))return;', 'if(!write(false))return;')
raw=raw.replace("status.textContent='Briefing saved';","if(rev)storage.setItem(base+'Selected',rev);status.textContent='Briefing saved';")
raw=raw.replace("load(db.heads().find(x=>!x.sent)||db.heads()[0]);","const active=db.heads(), selected=!chat&&storage.getItem(base+'Selected'); load(active.find(x=>!x.sent&&x.id===selected)||active.find(x=>!x.sent)||active[0]);")
patch=lab/'preserve.html'
patch.write_text(raw,encoding='utf8')
meta=dict(output=sha(patch.read_bytes()),original=original,manual=True)
patch.with_suffix('.json').write_text(json.dumps(meta))
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for k in ['note','chat']:
  with application(b,patch,1280) as (tab,errors):
   r=dict(source=meta['output'],errors=errors)
   exercise(tab,name,k,r)
   (lab/(k+'.json')).write_text(json.dumps(r))
   print(k,r['outcome'],r['chosen'],r['stored'],errors,flush=True)
   assert r['outcome']=='applied' and r['chosen'] and not errors
 b.close()
