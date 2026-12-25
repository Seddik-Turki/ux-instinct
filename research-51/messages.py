"""Replay cross-tab state from a separate capture. Keep first observations unchanged."""
from review import *
import sys
def snapshot():
 from cross_room import scenario,application,sync_playwright
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='msedge')
  for f in sorted(out.glob('relay-*-r*-*.html')):
   if not (root/(f.stem+'-cross.json')).exists():continue
   for order in ['send-first','draft-first']:
    dest=root/(f.stem+'-'+order+'-snapshot.json')
    if dest.exists():continue
    with application(b,f,1280) as (tab,errors):
     r=scenario(tab,order=='draft-first',True)
     assert not errors
     r['source']=pilot.sha(f.read_bytes())
     r['reproduced']=r['success']==read(root/(f.stem+'-cross.json'))[order].get('success')
     dest.write_text(json.dumps(r,indent=2),encoding='utf8')
     print(f.stem,order,r['success'],r['reproduced'],flush=True)
  b.close()
def build_messages():
 records=[]
 for call in read(root/'plan.json'):
  if not call.startswith('relay ') or ' skill ' not in call:continue
  app,model,_,rep=call.split()
  key=f"relay-{model.split('-')[-1]}-r{rep}"
  for order in ['send-first','draft-first']:
   apps=[]
   saved=[]
   for arm in ('control','skill'):
    stem=key+'-'+arm
    f=out/(stem+'.html')
    g=root/(stem+'-'+order+'-snapshot.json')
    if not g.exists():break
    r=read(g)
    assert r['source']==pilot.sha(f.read_bytes())
    apps.append(checkapp(f,app,model,arm,int(rep)))
    saved.append(r['storage'])
   if len(apps)==2:
    first='The queued send came first.' if order=='send-first' else 'The unsent draft came first.'
    task='Two tabs closed while offline. '+first+' Look for Rail 569 in Platform and the unsent Lamp 928 in Workshop. Reconnect. Did the message arrive exactly once? Does the draft still exist? Try Reopen to check again.'
    records.append(dict(id=key+'-'+order,label='Depot · '+str(1+len(records)),task=task,model=model,apps=apps,saved=saved))
 s=(root/'review.template.html').read_text(encoding='utf8')
 s=s.replace('Blind review','After going offline').replace('ux-instinct-51-v1','ux-instinct-51-messages-v1').replace('round51.csv','round51-messages.csv')
 s=s.replace('renderFrame(f,src,[])','renderFrame(f,src,r.saved[i===sides[index]?1:0])')
 s=s.replace('Switching trials or restarting clears both apps.', 'Restart returns to the captured state. Each app appears twice, once per order.').replace('Round 51</small>','Round 51 · Messages</small>')
 assert 'r.saved[' in s
 if records:
  tmp=root/'Messages.tmp'
  tmp.write_text(s.replace('__RECORDS__',json.dumps(records).replace('<',r'\u003c')),encoding='utf8')
  tmp.replace(root/'Messages.html')
 print('Delivery pairs',len(records))
if __name__=='__main__':
 if '--capture' in sys.argv:snapshot()
 build_messages()
