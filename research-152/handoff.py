import sys
from pathlib import Path
sys.path.insert(0,str(Path('../research-117').resolve()))
from navigation import *
def run_trial(tab,r):
 p=setup(tab)
 bench=p.locator('button:visible,[role=button]:visible').filter(has_text=re.compile('workbench',re.I)).first
 if not bench.count():bench=p.get_by_text(re.compile('^workbench$',re.I)).first
 p.evaluate("""()=>{window.__key152=[];addEventListener('keydown',e=>{if(e.key==='ArrowRight')window.__key152.push([e.isTrusted,e.repeat])},true)}""")
 a=r['start']=coordinates(p)
 name_button(p).click(timeout=4200)
 for _ in range(3):p.keyboard.down('ArrowRight')
 held=r['held']=coordinates(p)
 bench.click(timeout=4200)
 r['label']=bench.inner_text()[:40]
 r['selected']=coordinates(p)
 for _ in range(2):p.keyboard.down('ArrowRight')
 p.keyboard.up('ArrowRight')
 r['released']=coordinates(p)
 r['fresh']=key(p,'ArrowRight')
 r['events']=p.evaluate('window.__key152')
 r['undo1']=key(p,'Control+z')
 r['undo2']=key(p,'Control+z')
 r['valid']=isolated(a,held) and r['events']==[[True,False]]+[[True,True]]*4+[[True,False]]
 r['stopped']=held==r['selected']==r['released']
 r['moved']=[i for i in range(3) if r['released'][i]!=r['fresh'][i]]==[0]
 r['history']=r['undo1']==held and r['undo2']==a
 r['all']=all(r[k] for k in ('valid','stopped','moved','history'))
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for f in sorted(out.glob('stage*.html')):
  if 'prior' in f.stem:continue
  matches(f)
  dest=Path(f.stem+'.json')
  if dest.exists():continue
  with application(b,f,1280) as (tab,errors):
   r=dict(errors=errors,sha=sha(f.read_bytes()))
   try:run_trial(tab,r)
   except Exception as e:r['issue']=repr(e)[:180]
   dest.write_text(json.dumps(r,indent=2))
   print(f.stem,[r.get(k) for k in ['valid','stopped','moved','history','issue']],flush=True)
 b.close()
