from review import *
def build():
 records=[]
 for call in read(root/'plan.json'):
  if not call.startswith('margin ') or ' skill ' not in call:continue
  app,model,_,rep=call.split()
  key=f"margin-{model.split('-')[-1]}-r{rep}"
  for order in ['forward','reverse']:
   apps=[]
   saved=[]
   for arm in ('control','skill'):
    stem=key+'-'+arm
    f=out/(stem+'.html')
    g=root/(stem+'-'+order+'-snapshot.json')
    if not g.exists():break
    r=read(g)
    assert r['source']==pilot.sha(f.read_bytes()) and not r['errors']
    apps.append(checkapp(f,app,model,arm,int(rep)))
    saved.append(r['storage'])
   if len(apps)==2:
    first='Amber 236' if order=='forward' else 'Basil 574'
    task=f'Two tabs edited the first recipe, then both closed. One added “Amber 236” at the start, the other “Basil 574” at the end. {first} was typed first. Find both pieces of text through the app. Can you tell which version you are editing? Try Reopen after navigating.'
    records.append(dict(id=key+'-'+order,label='Recipe · '+str(1+len(records)),task=task,model=model,apps=apps,saved=saved))
 s=(root/'review.template.html').read_text(encoding='utf8')
 s=s.replace('Blind review','After reopening').replace('ux-instinct-40-v1','ux-instinct-40-recovery-v1').replace('round40.csv','round40-recovery.csv')
 s=s.replace('renderFrame(f,src,[])','renderFrame(f,src,r.saved[i===sides[index]?1:0])')
 s=s.replace('Switching trials or restarting clears both apps.', 'Restart restores the captured state. These are saved snapshots after the same two edits. Some apps saved the first change before the second keystroke. Each pair appears twice, once per typing order.')
 s=s.replace('Round 40</small>','Round 40 · Recovery</small>')
 assert 'r.saved[' in s
 if records:
  dest=root/'After-Reopen.html'
  dest.write_text(s.replace('__RECORDS__',json.dumps(records).replace('<',r'\u003c')),encoding='utf8')
 print('Recovery pairs',len(records))
if __name__=='__main__':build()
