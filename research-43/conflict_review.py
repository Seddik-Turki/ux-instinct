from review import *
def build():
 records=[]
 for call in read(root/'plan.json'):
  if not call.startswith('liner ') or ' skill ' not in call:continue
  app,model,_,rep=call.split()
  key=f"liner-{model.split('-')[-1]}-r{rep}"
  for order in ['forward','reverse']:
   apps=[]
   saved=[]
   for arm in ('control','skill'):
    stem=key+'-'+arm
    f=out/(stem+'.html')
    g=root/(stem+'-'+order+'-collision.json')
    if not g.exists():break
    r=read(g)
    if 'storage' not in r:break
    assert r['source']==pilot.sha(f.read_bytes()) and not r['errors']
    apps.append(checkapp(f,app,model,arm,int(rep)))
    saved.append(r['storage'])
   if len(apps)==2:
    first='Interval 314' if order=='forward' else 'Reprise 928'
    task=f'Two tabs replaced the same phrase in the first essay. One wrote “Interval 314” and one wrote “Reprise 928”. {first} was typed first. Try to read both versions. Use Reopen after viewing a copy. Did viewing it change the main essay?'
    records.append(dict(id=key+'-'+order,label='Essay · '+str(1+len(records)),task=task,model=model,apps=apps,saved=saved))
 s=(root/'review.template.html').read_text(encoding='utf8')
 s=s.replace('Blind review','After reopening').replace('ux-instinct-43-v1','ux-instinct-43-recovery-v1').replace('round43.csv','round43-recovery.csv')
 s=s.replace('renderFrame(f,src,[])','renderFrame(f,src,r.saved[i===sides[index]?1:0])')
 s=s.replace('Switching trials or restarting clears both apps.', 'Restart restores the captured state. These are saved snapshots after the same two edits. Some apps saved the first change before the second keystroke. Each pair appears twice, once per typing order.')
 s=s.replace('Round 43</small>','Round 43 · Recovery</small>')
 assert 'r.saved[' in s
 if records:
  dest=root/'Conflict.html'
  dest.write_text(s.replace('__RECORDS__',json.dumps(records).replace('<',r'\u003c')),encoding='utf8')
 print('Recovery pairs',len(records))
if __name__=='__main__':build()
