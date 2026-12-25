"""Preserve Round 54 arms and insert only a validated model replacement."""
from feedback import *
from review import checkapp,tasks
from folio import immediate,interruption,competing
import dualtab
import preview
old=here.parent/'research-54'
def inspect_versions(p):
 if not p.locator('dialog #copylist').count():return preview.inspect(p)
 p.locator('#copies').press('Enter')
 p.locator('dialog[open]').wait_for()
 choices=p.locator('dialog[open] #copylist button:visible')
 events=['Conflict copies']
 if choices.count():
  events.append(choices.first.inner_text())
  choices.first.press('Enter')
  p.locator('dialog[open] pre:visible').first.wait_for()
 return events
dualtab.inspect=inspect_versions
def check_changed(f):
 dest=here/(f.stem+'-actions.json')
 if dest.exists():return read(dest)
 results={}
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='msedge')
  for w in [390,1280]:
   row=results[str(w)]={}
   for test in [immediate,interruption,competing]:
    with application(b,f,w) as (tab,errors):
     result=row[test.__name__]={'errors':errors}
     try:test(tab,result,w)
     except Exception as e:result['unclear']=str(e)[:140] or type(e).__name__
     print(w,test.__name__,result.get('success'),errors,result.get('unclear'),flush=True)
  b.close()
 save(dest,results)
 return results
def build():
 info={v['file']:v for v in read(here/'audit.json') if v['study']==54}
 assert len(info)==8
 data=[]
 saved=[]
 scores=[]
 for call in read(old/'plan.json'):
  app,model,arm,*rep=call.split()
  if arm!='control':continue
  key='folio-'+model.split('-')[-1]+'-r'+rep[0]
  apps=[]
  states=[]
  for group in ('control','skill'):
   f=old/'pilot'/f'{key}-{group}.html'
   record=info[f.name]
   assert sha(f.read_bytes())==record['original']
   wrapped=checkapp(f,app,model,group,int(rep[0]))
   obs=read(old/(f.stem+'-actions.json'))
   if record.get('recovered'):
    folder=here/record['original']
    corrected=folder/f.name
    diff=json.loads(read(folder/'reply.json')['answer'])
    assert wrapped.count(diff['old'])==1
    assert f.read_bytes().decode().replace(diff['old'],diff['new']).encode()==corrected.read_bytes()
    assert sha(corrected.read_bytes())==record['delivered']
    wrapped=wrapped.replace(diff['old'],diff['new'])
    obs=check_changed(corrected)
   for task in ['immediate','interruption','competing']:
    widths=['1280'] if task=='competing' else ['390','1280']
    cells=[obs[w][task] for w in widths]
    score='fail' if any(obs[w].get('startup_failure') for w in widths) else '?' if any('success' not in c or c.get('errors') for c in cells) else 'pass' if all(c['success'] for c in cells) else 'fail'
    scores.append([key,group,task,score])
   apps.append(wrapped)
   states.append(obs['1280']['competing'])
  data.append(dict(id=key,label='Translation · '+str(len(data)+1),model=model,apps=apps,task=tasks['folio']))
  for k in ('forward','reverse'):
   if not all('storage' in d.get(k,{}) for d in states):continue
   saved.append(dict(id=key+'-'+k,label='Saved story · '+str(len(saved)+1),model=model,apps=apps,saved=[v[k]['storage'] for v in states],task='Find both edits to the translation, Brook 312 and River 873. Open the alternate text and then use Reopen. Did the original stay unchanged?'))
 for name,records in [('Review',data),('Conflict',saved)]:
  s=(old/'review.template.html').read_text(encoding='utf8')
  s=s.replace('Round 54','Round 56').replace('ux-instinct-54-v1','ux-instinct-56-v1').replace('round54.csv','round56.csv')
  s=s.replace('These are unedited model outputs.','These are repeated examples from round 54. Both sides qualified for one model correction if a browser startup error occurred.')
  if name=='Conflict':
   s=s.replace('ux-instinct-56-v1','ux-instinct-56-recovery-v1').replace('round56.csv','round56-recovery.csv').replace('renderFrame(f,src,[])','renderFrame(f,src,r.saved[i===sides[index]?1:0])').replace('Switching trials or restarting clears both apps.','Restart restores the captured two-tab state. Each pair appears in both typing orders.')
  (here/(name+'.html')).write_text(s.replace('__RECORDS__',json.dumps(records).replace('<',r'\u003c')),encoding='utf8')
 import csv
 with (here/'scores.csv').open('w',newline='') as h:
  w=csv.writer(h)
  w.writerow(['trial','arm','task','score'])
  w.writerows(scores)
 print(len(data),len(saved),flush=True)
if __name__=='__main__':build()
