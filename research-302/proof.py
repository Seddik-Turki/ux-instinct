from pathlib import Path
import sys,inspect as getsource
lab=Path.cwd()
sys.path.insert(0,str(lab.parent/'research-297'))
from choices import *
import choices
def patch(name):
 orig=out/(name+'.html')
 raw=get(orig)
 def swap(a,b):
  nonlocal raw
  assert raw.count(a)==1,(name,a)
  raw=raw.replace(a,b)
 if name=='show1-sol-nudge':
  swap('if (state.saved === branch.text) return false;', 'if (state.saved === branch.text && state.preferred===branch.rev) return false; state.preferred=branch.rev;')
  swap('let active = db.read(kind).branches[0];','const first=db.read(kind); let active=(copy && first.branches.find(x=>x.rev===first.preferred)) || first.branches[0];')
  swap('const changed = active.text !== copyBaseline && db.save(active);','const changed = db.save(active);')
 elif name=='show2-astra-nudge':
  swap("if(op==='write'){","""if(op==='choose'&&kind==='copy'){
    if(!heads(p,b.copy).some(h=>h.id===args[0]))return false;
    db.setItem(p+'chosen',args[0]);return true;
  }
  if(op==='write'){""")
  swap("heads:heads(p,kind==='chat'?'':b.copy),","""heads:heads(p,kind==='chat'?'':b.copy),
      chosen:kind==='copy'?db.getItem(p+'chosen'):null,""")
  swap("mount(heads[0],Boolean(focused));","mount(heads.find(h=>h.id===state.chosen)||heads[0],Boolean(focused));")
  swap("if(save()){\n      sync();","if(save()){\n      if(!call('choose',base)){note('Choice unavailable');return}\n      sync();")
 elif name=='show1-astra-nudge':
  swap('put(k+"/save/"+base.id,true);','put(k+"/save/"+base.id,true); put(k+"/preferred",base.id);')
  swap('||a.at(-1)||{value:initial,id:"root"};', '||(!chat&&a.find(r=>r.id===read(k+"/preferred")))||a.at(-1)||{value:initial,id:"root"};')
 else:
  assert name=='show2-sol-nudge'
  swap("if (commit(true)) status.textContent = 'Copy saved';","if (commit(true)) { put(prefix+'choice',revision(active)); status.textContent = 'Copy saved'; }")
  swap('adopt(latest()[0]);',"const start=latest();adopt((!chat && start.find(r=>revision(r)===get(prefix+'choice'))) || start[0]);")
 path=lab/(name+'.html')
 path.write_text(raw,encoding='utf8')
 path.with_suffix('.json').write_text(json.dumps(dict(original=matches(orig)['output'],manual=True,output=sha(path.read_bytes()))))
 return path
def check(tab,name,d,trace):
 p=tab()
 p.add_init_script("(()=>{if(window!==top)return;localStorage.clear();for(const [key,v] of "+json.dumps(d['pairs'])+")localStorage.setItem(key,v)})()")
 p.reload(timeout=19000)
 p.wait_for_timeout(940)
 p.set_default_timeout(5000)
 act(p,name,'home')
 a,b='Hazel 527 ','Birch 416 '
 x=value(field(p,name,'note'))
 assert x in [a+d['initial'],b+d['initial']]
 if x.startswith(a):a,b=b,a
 for target in [a,b]:
  chosen={}
  code=getsource.getsource(recover).replace('Hazel 527',target.strip())
  ctx={**vars(choices),'target':target}
  exec(code,ctx)
  ctx['recover'](p,name,'note',chosen)
  assert chosen['before']==x and chosen['selected']==target+d['initial']
  save(p,name)
  p.wait_for_timeout(720)
  p.close()
  p=start(tab,name)
  x=value(field(p,name,'note'))
  trace.append(dict(want=target,exact=x==chosen['selected'],method=chosen['method']))
  if x!=chosen['selected']:break
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for name in sorted(cfg):
  if not name.endswith('nudge'):continue
  f=patch(name)
  dest=f.with_suffix('.checks')
  if dest.exists():
   assert read(dest)['source']==sha(f.read_bytes())
   continue
  d=read(folder/(name+'.note.json'))
  assert d['source']==read(f.with_suffix('.json'))['original'] and d['setup']
  with application(b,f,1280) as (tab,errors):
   r=dict(source=sha(f.read_bytes()),errors=errors,trace=[])
   try:check(tab,name,d,r['trace'])
   except Exception as e:r['issue']=repr(e)[:180]
   dest.write_text(json.dumps(r))
   print(name,r['trace'],r.get('issue'),errors[:1],flush=True)
 b.close()
