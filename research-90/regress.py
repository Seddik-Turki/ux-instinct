from pathlib import Path
import json,hashlib,sys,re,csv
root=Path.cwd()
sys.path.insert(0,str(root.parent/'research-63'))
from buildreview import render
from extra import application,sync_playwright
get=lambda p:p.read_text(encoding='utf8')
read=lambda p:json.loads(get(p))
sha=lambda b:hashlib.sha256(b).hexdigest()
out=root/'outputs'
out.mkdir(exist_ok=True)
selectors=read(root.parent/'research-84/selectors.json')
labels={'folio':['Salt Line','Low Light'],'radio':['Studio','Booth']}
marks=['Cobalt 481','Amber 269']
def source(app,m,arm):
 n=(82 if arm=='control' else 83) if app=='folio' else 84
 code='patched' if arm=='inline' and app=='radio' else arm
 f=root.parent/f'research-{n}/outputs/{app}-{m}-{code}.html'
 if arm=='recovery':f=out/f'{app}-{m}-recovery.html'
 meta=read(f.with_suffix('.json'))
 assert sha(f.read_bytes())==meta['output']
 assert sha(get(root.parent/f'research-{max(n,83)}/brief.txt').strip().encode())==meta['prompt']
 return f,meta
def field(p):return p.locator('textarea:visible').first
def pick(p,f,i):
 label=labels[f.stem.split('-')[0]][i]
 if f.stem.startswith('radio'):
  target=p.locator(selectors[f.stem]['room']).filter(has_text=re.compile(label,re.I)).first
 else:
  target=p.get_by_role('button',name=re.compile(label,re.I)).first
  if not target.count():target=p.get_by_text(re.compile(label,re.I)).first
 target.click(timeout=2400)
 p.wait_for_timeout(230)
def view(p,f):
 if f.stem.startswith('radio'):return p.locator(selectors[f.stem]['log']).first.inner_text()
 return field(p).input_value()
def counts(p,f):
 s=view(p,f)
 return [s.count(mark) for mark in marks]
def write(p,f,i):
 if f.stem.startswith('radio'):
  field(p).fill(marks[i])
  p.locator(selectors[f.stem]['send']).first.click()
  p.wait_for_timeout(680)
 else:
  before=field(p).input_value()
  assert before and not any(m in before for m in marks)
  field(p).fill(marks[i]+' '+before)
  p.wait_for_timeout(1400)
 return counts(p,f)
def snap(p):return p.evaluate('Object.entries(localStorage)')
def execute(tab,f,mode):
 r={}
 a=tab()
 pick(a,f,0)
 if mode!='serial':
  b=tab()
  pick(b,f,1)
  a.bring_to_front()
  if mode=='freeze':
   c=b.context.new_cdp_session(b)
   c.send('Page.setWebLifecycleState',dict(state='frozen'))
 r['firstLive']=write(a,f,0)
 r['firstSaved']=any(marks[0] in v for k,v in snap(a))
 if mode=='serial':
  b=a
  pick(b,f,1)
 else:
  if mode=='freeze':c.send('Page.setWebLifecycleState',dict(state='active'))
  b.bring_to_front()
  b.wait_for_timeout(600)
 r['nextBefore']=counts(b,f)
 r['secondLive']=write(b,f,1)
 r['afterWrite']=snap(b)
 r['olderVisible']=counts(a,f) if mode!='serial' else None
 if mode=='reverse':a.close()
 b.close()
 if mode not in ['serial','reverse']:a.close()
 q=tab()
 r['saved']=snap(q)
 r['restored']=[]
 for i in [0,1]:
  pick(q,f,i)
  r['restored'].append(counts(q,f))
 r['success']=r['restored']==[[1,0],[0,1]]
 return r
if __name__=='__main__':
 with sync_playwright() as pw:
  browser=pw.chromium.launch(channel='msedge')
  import time
  for m in ['astra','sol']:
   deadline=time.monotonic()+380
   while not (out/f'folio-{m}-recovery.json').exists():
    if time.monotonic()>deadline:raise TimeoutError
    time.sleep(3)
   for mode in ['normal','reverse','serial','freeze']:
    for app in ['folio']:
     for arm in ['recovery']:
      f,meta=source(app,m,arm)
      name=f'{app}-{m}-{arm}-{mode}'
      dest=out/(name+'.json')
      if dest.exists():continue
      with application(browser,f,1280) as (tab,errors):
       try:r=execute(tab,f,mode)
       except Exception as e:
        print(name,'ERROR',str(e)[:130],flush=True)
        continue
       r.update(model=meta['model'],app=app,arm=arm,mode=mode,errors=errors,sha=meta['output'])
       dest.write_text(json.dumps(r,indent=2))
       print(name,r['restored'],r['firstSaved'],errors,flush=True)
  browser.close()


