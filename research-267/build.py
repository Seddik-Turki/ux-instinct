from pathlib import Path
import sys,json,hashlib
lab=Path.cwd()
src=lab.parent/'research-264'
sys.path.insert(0,str(src))
import exercise as ex
ns={}
exec((src/'camera_focus.py').read_text().split('with sync_playwright() as pw:')[0],ns)
f=src/'outputs/show1-astra-control.html'
assert ex.matches(f)['output']=='9799aea540f4b7ded2d04641e5ca33a176d39d73e4792cc6aeed738b1501c694'
raw=f.read_bytes().decode()
old='if(selected>=0&&["ArrowUp","ArrowDown","ArrowLeft","ArrowRight"].includes(e.key)){'
new="""if(["ArrowUp","ArrowDown","ArrowLeft","ArrowRight"].includes(e.key)){
    if(e.altKey||e.metaKey||e.ctrlKey||drag||e.defaultPrevented)return;
    if(e.target.matches?.('.card[data-index]'))select(Number(e.target.dataset.index));
    else if(e.target!==canvas||selected<0)return;"""
assert raw.count(old)==1
checks=[]
with ex.sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for stem,s in [('original',raw),('adjusted',raw.replace(old,new))]:
  path=lab/(stem+'.html')
  path.write_bytes(s.encode())
  path.with_suffix('.json').write_text(json.dumps(dict(output=ex.sha(path.read_bytes()))))
  ex.out=ns['out']=lab/stem
  ex.out.mkdir(exist_ok=True)
  for mode in ['canvas','list','tab','name','camera']:
   with ex.application(b,path,1280) as (tab,errors):
    r=dict(errors=errors,mode=mode,version=stem)
    if mode=='camera':
     ns['scenario'](tab(),f.stem,r)
     r['pass']=r['history']
    else:ex.exercise(tab(),f,r,mode)
    print(stem,mode,r['pass'],errors,flush=True)
    checks.append(r)
 b.close()
(lab/'keys.json').write_text(json.dumps(checks,indent=2))
assert all(not r['errors'] and r['pass']==(r['version']=='adjusted' or r['mode'] not in ['camera','tab']) for r in checks)
