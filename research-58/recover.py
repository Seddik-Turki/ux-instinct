from review import *
from press import body,values,marks,application,sync_playwright
def attempt(tab,reverse):
 a,b=tab(),tab()
 assert body(a).input_value()==body(b).input_value()
 order=[int(reverse),int(not reverse)]
 for p in [a,b]:
  x=body(p)
  x.focus()
  x.press('Control+Home')
  x.press('Control+Shift+ArrowRight')
  assert x.evaluate("e=>e.selectionEnd>e.selectionStart")
 for p,i in zip([a,b],order):
  if any(values(p)):return dict(status='already refreshed')
  if not body(p).evaluate('e=>e===document.activeElement && e.selectionEnd>e.selectionStart'):return dict(status='selection lost')
  p.keyboard.insert_text(marks[i]+' ')
  if not values(p)[i]:return dict(status='typing unconfirmed')
 a.wait_for_timeout(2550)
 ctx=a.context
 a.close()
 b.close()
 pairs=[[v['name'],v['value']] for d in ctx.storage_state()['origins'] if d['origin']=='https://trial.invalid' for v in d['localStorage']]
 p=tab()
 main=values(p)
 btn=p.get_by_role('button',name=re.compile('history|versions',re.I)).first
 if not btn.count():return dict(status='inspect manually',saved=pairs,main=main)
 btn.click()
 p.wait_for_timeout(320)
 for x in p.locator('summary:visible').all()[:10]:
  if not x.evaluate('e=>e.parentElement.open'):x.click()
 visible=p.locator('body').inner_text()
 seen=[m in visible or main[i] for i,m in enumerate(marks)]
 p.close()
 q=tab()
 return dict(status='tested',saved=pairs,main=main,seen=seen,reopen=values(q))
def build(b):
 records=[]
 for call in read(root/'plan.json'):
  if not call.startswith('press ') or ' skill ' not in call:continue
  app,model,_,rep=call.split()
  key=f"press-{model.split('-')[-1]}-r{rep}"
  if not all((out/(key+'-'+a+'.json')).exists() for a in ['control','skill']):continue
  for reverse in [False,True]:
   apps=[]
   saved=[]
   for arm in ('control','skill'):
    stem=key+'-'+arm
    f=out/(stem+'.html')
    if (root/'corrections'/stem/'start.json').exists():continue
    code=checkapp(f,app,model,arm,int(rep))
    dest=root/(stem+'-recovery-'+str(int(reverse))+'.json')
    if not dest.exists():
     with application(b,f,1280) as (tab,errors):
      result=attempt(tab,reverse)
      result['errors']=errors
     dest.write_text(json.dumps(result,indent=2))
    r=read(dest)
    print(stem,reverse,{k:v for k,v in r.items() if k!='saved'},flush=True)
    if 'saved' not in r or r['errors']:continue
    apps.append(code)
    saved.append(r['saved'])
   if len(apps)==2:
    task='Two tabs changed the first word in the first chapter. One typed “Azure 218” and one typed “Ochre 654”. '+marks[int(reverse)]+' came first. Find both edits using History. Close it and use Reopen to check whether reading a copy changed the current draft.'
    records.append(dict(id=key+'-order'+str(int(reverse)),label='Quire · '+str(1+len(records)),model=model,apps=apps,task=task,saved=saved))
 s=(root/'review.template.html').read_text(encoding='utf8')
 s=s.replace('Blind review','After reopening').replace('ux-instinct-58-v1','ux-instinct-58-recovery-v1').replace('round58.csv','round58-recovery.csv').replace('renderFrame(f,src,[])','renderFrame(f,src,r.saved[i===sides[index]?1:0])')
 s=s.replace('Round 58</small>','Round 58 · Recovery</small>').replace('Switching trials or restarting clears both apps.', 'Restart reloads the captured local storage from a separate desktop replay. Each pair runs twice with the order of the edits reversed.')
 assert 'r.saved[' in s
 if records:
  (root/'Conflict.html').write_text(s.replace('__RECORDS__',json.dumps(records).replace('<',r'\u003c')),encoding='utf8')
 print('Recovery pairs',len(records))
if __name__=='__main__':
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='msedge')
  build(b)
  b.close()
