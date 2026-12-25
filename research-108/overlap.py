from pathlib import Path
import sys
work=Path.cwd()
sys.path.insert(0,str(work.parent/'research-97'))
from build import *
t.elem=elem
a='Saffron 681'
b='Opal 942'
cases=['one','rooms','split','drafts','send','reverse']
def snap(p):
 n,m=t.text(p)
 log=t.elem(p,'log').inner_text()
 return [n[:24],m,log.count(a),log.count(b)]
def passcase(mode,views):
 moon,glass=views
 if mode=='send':return moon[2:]==[1,1] and not moon[1] and glass[2:]==[0,0]
 if mode=='drafts':return moon[1]==a and glass[1]==b
 if mode in ['split','reverse','one']:return moon[0].startswith(a) and moon[1]==b
 return moon[0].startswith(a) and glass[0].startswith(b)
def test(tab,mode,r):
 p=t.start(tab)
 q=p if mode=='one' else t.start(tab)
 if mode in ['rooms','drafts']:t.go(q,1)
 def change(x,kind,val):
  t.prepend(x,kind,val)
  t.wait(x,810)
  assert t.elem(x,kind).input_value().startswith(val)
  if mode=='send':
   t.elem(x,'send').click()
   t.wait(x,580)
   assert t.elem(x,'log').inner_text().count(val)==1 and not t.msg(x).input_value()
 def flags(x):
  s=json.dumps(t.saved(x))
  return [a in s,b in s]
 change(p,'msg' if mode in ['drafts','send'] else 'note',a)
 r['first']=flags(p)
 assert r['first'][0]
 change(q,'note' if mode=='rooms' else 'msg',b)
 r['second']=flags(q)
 assert r['second'][1]
 if q!=p:
  if mode=='reverse':q,p=p,q
  p.close()
  t.wait(q,250)
  r['beforeLast']=flags(q)
 q.close()
 fresh=tab()
 t.wait(fresh,450)
 r['saved']=t.saved(fresh)
 r['views']=[]
 for i in [0,1]:
  t.go(fresh,i)
  r['views'].append(snap(fresh))
 r['passed']=passcase(mode,r['views'])
prior=work.parent/'research-99'
cfg.update(read(prior/'selectors.json'))
recent=work.parent/'research-100'
cfg.update(read(recent/'selectors.json'))
last=work.parent/'research-101'
cfg.update(read(last/'selectors.json'))
longform=work.parent/'research-106'
cfg.update(read(longform/'selectors.json'))
def item(name):
 if name.endswith('recoverable'):return longform/'outputs'/(name+'.html')
 if name.endswith('durable'):return last/'outputs'/(name+'.html')
 if name.endswith('bound'):return recent/'outputs'/(name+'.html')
 if name.endswith('delta'):return prior/'outputs'/(name+'.html')
 if name.endswith(('packaged','pinned')):return work/'outputs'/(name+'.html')
 if name.endswith('scoped'):return prev/'outputs'/(name+'.html')
 return files[name][1]
def verify(f):
 if not f.stem.endswith(('packaged','pinned','durable','recoverable')):return matches(f)
 meta=read(f.with_suffix('.json'))
 assert meta['prompt']==sha(prompt('cue').encode()) and meta['output']==sha(f.read_bytes())
 return meta
if (work/'selectors.json').exists():cfg.update(read(work/'selectors.json'))
if __name__=='__main__':
 with sync_playwright() as pw:
  browser=pw.chromium.launch(channel='msedge')
  for name in sorted(cfg,key=lambda k:'isolated' not in k):
   if sys.argv[1] not in name:continue
   t.cfg=cfg[name]
   f=item(name)
   verify(f)
   for mode in sys.argv[2:] or cases:
    d=work/'outputs'/(name+'.'+mode)
    if d.exists():continue
    with application(browser,f,1280) as (tab,errors):
     r=dict(errors=errors)
     try:test(tab,mode,r)
     except Exception as e:r['issue']=repr(e)[:130]
     print(name,mode,r.get('second'),r.get('passed'),r.get('issue'),flush=True)
     d.write_text(json.dumps(r))
  browser.close()
