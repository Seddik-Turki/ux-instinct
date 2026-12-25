from review import *
def build():
 records=[]
 for call in read(root/'plan.json'):
  if not call.startswith('folio ') or ' skill ' not in call:continue
  app,model,_,rep=call.split()
  key=f"folio-{model.split('-')[-1]}-r{rep}"
  for order in ['forward','reverse']:
   apps=[]
   saved=[]
   for arm in ('control','skill'):
    stem=key+'-'+arm
    f=out/(stem+'.html')
    g=root/(stem+'-actions.json')
    if not g.exists():break
    test=read(g)['1280']['competing']
    r=test.get(order,{})
    if 'storage' not in r:break
    assert not test['errors']
    apps.append(checkapp(f,app,model,arm,int(rep)))
    saved.append(r['storage'])
   if len(apps)==2:
    first='Brook 312' if order=='forward' else 'River 873'
    task=f'Two tabs replaced the same phrase in the first translation. One wrote “Brook 312” and one wrote “River 873”. {first} was typed first. Try to read both versions. Use Reopen after viewing a copy. Did viewing it change the main essay?'
    records.append(dict(id=key+'-'+order,label='Story · '+str(1+len(records)),task=task,model=model,apps=apps,saved=saved))
 s=(root/'review.template.html').read_text(encoding='utf8')
 s=s.replace('Blind review','After reopening').replace('ux-instinct-51-v1','ux-instinct-51-recovery-v1').replace('round51.csv','round51-recovery.csv')
 s=s.replace('renderFrame(f,src,[])','renderFrame(f,src,r.saved[i===sides[index]?1:0])')
 s=s.replace('Switching trials or restarting clears both apps.', 'Restart restores the captured state. These are saved snapshots after the same two edits. Some apps saved the first change before the second keystroke. Each pair appears twice, once per typing order.')
 s=s.replace('Round 51</small>','Round 51 · Recovery</small>')
 assert 'r.saved[' in s
 if records:
  dest=root/'Conflict.html'
  dest.write_text(s.replace('__RECORDS__',json.dumps(records).replace('<',r'\u003c')),encoding='utf8')
 print('Recovery pairs',len(records))
if __name__=='__main__':build()
