from preview import *
rows=[]
for k in tasks:
 for m in models:
  apps=[]
  name=k+'-'+m.split('-')[-1]
  for arm in ['control','nudge']:
   f=out/(name+'-'+arm+'.html')
   meta=matches(f)
   assert meta['model']==m and meta['arm']==arm
   assert meta['hint']==('' if arm=='control' else get(root/'revised.txt').strip())
   apps.append(preview(f))
  task='Edit the notes, then type an unsent message. Click back into notes and undo once. Which field changed? Try redo. Switch episodes and come back. Use Reopen to check both texts. Now go offline, send the draft, reconnect twice and check for duplicates.'
  rows.append(dict(id=name+'-control-nudge',model=m,label='Folklore · '+str(len(rows)+1),task=task,apps=apps))
s=get(root.parent/'research-58/review.template.html')
s=s.replace('58-v1','119-Review-v1').replace('snapshot-58','snapshot-63').replace('storage-58','storage-63').replace('Round 58','Round 119 · Folklore').replace('round58.csv','round119.csv')
s=re.sub(r'<small>Both revisions.*?</small>','<small>Rate the design first. Then expand the task to test editing, chat and recovery. One preview uses an adapter for nested text fields. Reopen uses the current panel’s simulated local storage. Restart pair clears both panels. Use Solo for more room.</small>',s)
s=s.replace('f.isConnected&&f.offsetWidth&&f.offsetHeight','f.isConnected').replace('__RECORDS__',json.dumps(rows).replace('<',r'\u003c'))
Path('Review.html').write_text(s,encoding='utf8')


