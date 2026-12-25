from pathlib import Path
import sys,json,hashlib
lab=Path.cwd()
src=lab.parent/'research-264'
sys.path.insert(0,str(src))
import exercise as ex
ns={}
exec((src/'camera_focus.py').read_text().split('with sync_playwright() as pw:')[0],ns)
f=src/'outputs/show2-astra-nudge.html'
assert ex.matches(f)['output']=='c21b00726cfea529decaba9e1404a94a95347d6c82bd315717c8a628bafd41a1'
raw=f.read_bytes().decode()
assert raw.count('patch')>=2
import re
rendered,n=re.subn(r'\bpatch\b','lightSpot',raw)
assert n==2
old='if(sel<0||drag||p.ctrlKey'
assert rendered.count(old)==1
fixed=rendered.replace(old,'if(p.defaultPrevented || (p.target!==c && !p.target.matches("button.item")))return;\n  '+old)
assert fixed.count('/k+1.35*Math.cos(e)')==1
rendered=fixed
fixed=rendered.replace('/k+1.35*Math.cos(e)','/k-1.35*Math.cos(e)')
checks=[]
with ex.sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for stem,s in [('original',rendered),('adjusted',fixed)]:
  path=lab/(stem+'.html')
  path.write_bytes(s.encode())
  path.with_suffix('.json').write_text(json.dumps(dict(output=ex.sha(path.read_bytes()))))
  ex.out=ns['out']=lab/stem
  ex.out.mkdir(exist_ok=True)
  for mode in ['canvas','list','tab','name','camera','fixed','narrow']:
   with ex.application(b,path,1280) as (tab,errors):
    r=dict(errors=errors,mode=mode,version=stem)
    p=tab()
    p.wait_for_timeout(950)
    assert not p.locator('#fallback').is_visible()
    if mode=='camera':
     ns['scenario'](p,f.stem,r)
     r['pass']=r['history']
    else:ex.exercise(p,f,r,mode)
    print(stem,mode,r['pass'],errors,flush=True)
    checks.append(r)
 b.close()
(lab/'keys.json').write_text(json.dumps(checks,indent=2))
assert all(not r['errors'] and r['pass']==(r['version']=='adjusted' or r['mode'] not in ['canvas','fixed','narrow']) for r in checks)
