from pathlib import Path
import sys
lab=Path.cwd()
n=int(sys.argv[1])
sys.path.insert(0,str(lab.parent/f'research-{n}'))
from workflow import *
folder=lab/str(n)
folder.mkdir(exist_ok=True)
def contains(p,needle):
 def has(s):
  if isinstance(s,list):return any(has(v) for v in s)
  if isinstance(s,dict):return any(has(v) for v in s.values())
  if not isinstance(s,str):return False
  if needle in s:return True
  try:return has(json.loads(s))
  except (ValueError,RecursionError):return False
 return has(saved(p))
def exercise(tab,name,r):
 p=start(tab,name)
 c=p.context.new_cdp_session(p)
 def compose(t,k,pre,done):
  t.click()
  t.press('Control+Home')
  old=value(t)
  t.evaluate("""e=>{window.lifecycle=[];for(const type of ['compositionstart','compositionend'])e.addEventListener(type,v=>window.lifecycle.push([type,v.isTrusted]))}""")
  c.send('Input.imeSetComposition',dict(text=pre,selectionStart=len(pre),selectionEnd=len(pre)))
  p.wait_for_timeout(1040)
  item=r[k]=dict(preedit=value(t)==pre+old,exposed=contains(p,pre))
  c.send('Input.insertText',dict(text=done))
  p.wait_for_timeout(930)
  item['events']=t.evaluate('e=>window.lifecycle')
  item['confirmed']=value(t)==done+old
  item['setup']=item['preedit'] and item['events']==[['compositionstart',True],['compositionend',True]]
  return done+old
 note=compose(field(p,name,'note'),'note','あさひ','朝日')
 save(p,name)
 compose(field(p,name,'chat'),'sent','みなと','港')
 act(p,name,'send')
 p.wait_for_timeout(730)
 r['cleared']=not value(field(p,name,'chat'))
 compose(field(p,name,'chat'),'draft','うみべ','海辺')
 p.close()
 p=start(tab,name)
 q=start(tab,name)
 r['briefing']=value(field(q,name,'note'))==note
 r['drafted']=value(field(p,name,'chat'))=='海辺'
 log=loc(p,name,'log').inner_text()
 r['copies']=log.count('港')
 r['leak']='海辺' in log
 fields=[r[k] for k in ['note','sent','draft']]
 r['setup']=all(d['setup'] for d in fields)
 r['private']=not any(d['exposed'] for d in fields)
 r['commit']=all(d['confirmed'] for d in fields)
 r['restored']=r['briefing'] and r['drafted'] and r['copies']==1 and not r['leak']
 r['ok']=all(r[k] for k in ['setup','private','commit','cleared','restored'])
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for name in sorted(cfg):
  if n==280 and name.endswith('control'):continue
  f=out/(name+'.html')
  dest=folder/(name+'.json')
  if dest.exists():continue
  with application(b,f,1280) as (tab,errors):
   r=dict(source=matches(f)['output'],errors=errors)
   try:exercise(tab,name,r)
   except Exception as e:r['issue']=repr(e)[:190]
   dest.write_text(json.dumps(r,ensure_ascii=False),encoding='utf8')
   print(n,name,r.get('setup'),r.get('private'),r.get('restored'),r.get('issue'),flush=True)
 b.close()
