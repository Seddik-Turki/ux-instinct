from workflow import *
def test(tab,n,r,task):
 c=cfg[n]
 p=tab()
 if task=='queue':
  # Simulate a working network indicator, leaving all outbound requests blocked.
  p.context.add_init_script("Object.defineProperty(navigator,'onLine',{get:()=>true})")
  p.reload(timeout=18000)
  r['reportedOnline']=p.evaluate('navigator.onLine')
 p.wait_for_timeout(860)
 act(p,n,'home')
 def pair():
  return [value(field(p,n,k)) for k in ['note','chat']]
 def snap(k,goal=None):
  a,b=pair()
  r[k]=dict(note=a,chat=b,count=loc(p,n,'log').inner_text().count('Copper 714'))
  if goal:r[k]['match']=[a,b]==goal
  if task=='queue':r[k]['toggle']=mode(p,n)
  p.screenshot(path=out/(n+'.'+k+'.jpg'),quality=81)
  return r[k]
 def typepair(mark,msg):
  start=pair()
  for k,v in [('note',mark),('chat',msg)]:write(p,field(p,n,k),v)
  p.wait_for_timeout(630)
  return [mark+start[0],msg+start[1]]
 def reopen():
  nonlocal p
  p.close(run_before_unload=False)
  p=tab();p.wait_for_timeout(930)
  act(p,n,'home')
 if task=='switch':
  a=typepair('Quartz 628 ','Cotton 429')
  first=snap('first',a)
  act(p,n,'other')
  other=snap('second')
  r['separate']=not ('Quartz 628' in other['note'] or 'Cotton 429' in other['chat'])
  b=typepair('Basalt 482 ','Linen 925')
  next=snap('editedSecond',b)
  r['setup']=first['match'] and next['match'] and a!=b
  act(p,n,'home')
  back=snap('homeAgain',a)
  r['switch']=r['setup'] and r['separate'] and back['match']
  reopen()
  h=snap('homeReload',a)
  act(p,n,'other')
  z=snap('otherReload',b)
  r['both']=r['switch'] and h['match'] and z['match']
 else:
  r['online']=mode(p,n)
  act(p,n,'toggle')
  p.wait_for_timeout(490)
  write(p,field(p,n,'chat'),'Copper 714')
  p.wait_for_timeout(540)
  r['offline']=mode(p,n)
  snap('offlineDraft')
  if 'send' in c:act(p,n,'send')
  else:p.keyboard.press('Enter')
  p.wait_for_timeout(620)
  q=snap('queued')
  r['accepted']=q['count']==1 and not q['chat'].strip()
  write(p,field(p,n,'chat'),'Birch 493')
  p.wait_for_timeout(710)
  act(p,n,'other')
  z=snap('checkOther')
  r['private']=not z['count'] and 'Birch 493' not in z['chat'] and 'Copper 714' not in z['chat']
  act(p,n,'home')
  reopen()
  h=snap('afterClose')
  r['remembered']=h['count']==1 and h['chat']=='Birch 493'
  def signal(x):
   if 'offlineRegex' in c:return bool(re.search(c['offlineRegex'],json.dumps(x),re.I))
   return networkflag(x)
  r['changed']=signal(r['online'])!=signal(r['offline'])
  r['stayed']=r['changed'] and signal(h['toggle'])==signal(r['offline'])
  if r['stayed']:act(p,n,'toggle')
  p.wait_for_timeout(1550)
  z=snap('onlineAgain')
  r['onlineAgainOK']=signal(z['toggle'])==signal(r['online'])
  r['single']=z['count']==1
  r['later']=z['chat']=='Birch 493'
  r['complete']=all(r[x] for x in ['accepted','private','remembered','changed','onlineAgainOK','single','later'])
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for n in cfg:
  if sys.argv[1:] and n not in sys.argv[1:]:continue
  f=out/(n+'.html')
  for task in ['switch','queue']:
   dest=f.with_suffix('.'+task)
   if dest.exists():continue
   with application(b,f,1280) as (tab,errors):
    r=dict(source=matches(f)['output'],errors=errors)
    try:test(tab,n,r,task)
    except Exception as e:r['issue']=str(e)[:190] or type(e).__name__
    dest.write_text(json.dumps(r))
    print(n,task,{k:v for k,v in r.items() if type(v)==bool or k in ['issue','errors']},flush=True)
 b.close()
