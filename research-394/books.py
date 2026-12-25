from results import *
base=root/'books'
base.mkdir(exist_ok=True)
books=['home','other']
markers=['Repair the blue slipcase. ','Retain the gilt label. ']
drafts=['Use linen thread for the atlas.','Save the orchard stamp.']
def test(tab,n,r):
 def openTab():
  p=tab();p.set_default_timeout(4200);p.wait_for_timeout(850)
  return p
 p=openTab()
 def pick(i):
  if 'closeChat' in cfg[n] and loc(p,n,'closeChat').is_visible():act(p,n,'closeChat')
  if 'closeEdit' in cfg[n] and loc(p,n,'closeEdit').is_visible():act(p,n,'closeEdit')
  act(p,n,books[i])
 def snap(k):
  t=field(p,n,'chat')
  p.wait_for_timeout(300)
  msg=value(t)
  log=loc(p,n,'log').inner_text()
  notes=value(loc(p,n,'note')) if loc(p,n,'note').count() else None
  t.evaluate("e=>e.scrollIntoView({block:'center'})")
  p.wait_for_timeout(180)
  r[k]=dict(draft=msg,counts=[log.count(x) for x in drafts],report=notes,sha=sha(p.screenshot(path=base/(n+'.'+k+'.jpg'),quality=74)))
 def writeNote(i):
  t=field(p,n,'note')
  write(p,t,markers[i]);save(p,n)
 def readNote():
  t=field(p,n,'note')
  return value(t)
 def inspect(i,tag):
  pick(i)
  note=readNote()
  snap(tag)
  r[tag]['report']=note
 def deliver(i,tag):
  state=r[tag]
  r[tag]['retype']=state['draft']!=drafts[i]
  t=field(p,n,'chat')
  if state['retype']:
   t.click();t.press('Control+a');p.keyboard.insert_text(drafts[i]);p.wait_for_timeout(450)
  t=loc(p,n,'send')
  state['enabled']=t.is_enabled()
  if state['enabled']:t.click()
  p.wait_for_timeout(740)
  snap('sent'+str(i))
 for i in range(2):
  pick(i)
  r['initial'+str(i)]=readNote()
  writeNote(i)
  t=field(p,n,'chat')
  r['before'+str(i)]=value(t)
  t.click();t.press('Control+a');p.keyboard.insert_text(drafts[i]);p.wait_for_timeout(550)
  snap('write'+str(i))
 inspect(0,'return0')
 p.close(run_before_unload=False)
 p=openTab()
 inspect(0,'fresh0');deliver(0,'fresh0')
 p.close(run_before_unload=False)
 p=openTab()
 inspect(1,'fresh1');deliver(1,'fresh1')
 p.close(run_before_unload=False)
 p=openTab()
 for i in range(2):inspect(i,'final'+str(i))
def one(n):
 f=out/(n+'.html');dest=base/(n+'.json')
 if dest.exists():return
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='msedge')
  with application(b,f,1280) as (tab,errors):
   r=dict(source=matches(f)['output'],errors=errors)
   try:test(tab,n,r)
   except Exception as e:r['issue']=repr(e)[:220]
   dest.with_suffix('.issue' if 'issue' in r else '.json').write_text(json.dumps(r))
   print(n,r.get('issue'),[r.get(k,{}).get('draft') for k in ['return0','fresh0','fresh1']],errors,flush=True)
  b.close()
if __name__=='__main__':
 with ThreadPoolExecutor(2) as pool:list(pool.map(one,[n for n in cfg if not sys.argv[1:] or n in sys.argv[1:]]))


