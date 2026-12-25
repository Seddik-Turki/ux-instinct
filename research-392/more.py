from results import *
from results import pair as basic
groups={m:list(zip(stages,['Start writing','Focus control','Check pose','Undo','Redo','Return to text','Reload'])) for m in modes}
groups['drag']=[('initial','Start'),('moving','Pull up'),('escape','Press Escape'),('release','Move and release'),('restored','Reload'),('fresh','Start fresh'),('committed','Drag and release'),('undo','Undo'),('redo','Redo')]
groups['message']=[('reopened','Reopen chat'),('plan','Check plan'),('sent','Send'),('undo','Undo after Send'),('final','Reload')]
groups['layout']=[(str(w),str(w)+' px') for w in [1280,680,390]]
@lru_cache(None)
def pair(f):
 pics=basic(f).copy()
 for m,d in [('drag','drags'),('layout','layout')]:
  base=root/d
  r=read(base/(f.stem+'.json'))
  assert r['source']==matches(f)['output']
  for k,label in groups[m]:
   image=base/(f.stem+'.'+k+'.jpg')
   if m=='drag':
    digest=r[k]['sha']
    msg='Cover '+str(r[k]['angle'])+'°. '+('Separate browser context for the committed drag.' if k=='fresh' else 'Escape during an active drag, then another 13 px before release.' if k in ['moving','escape','release'] else label+'.')
   else:
    digest=r['views'][k]['image']
    msg='Opening view at '+k+' × 860 CSS pixels.'
   assert sha(image.read_bytes())==digest
   pics[m+'.'+k]=(image,msg)
 if cfg[f.stem].get('blockedChat'):
  assert all(data(f,m)['blockedChat'] for m in modes)
  for k,(image,msg) in list(pics.items()):
   pics[k]=(image,msg.replace('Draft empty.','Chat unavailable.'))
  for k,label in groups['message']:
   pics['message.'+k]=(pics['held.writing'][0],'Chat could not open. This step was unavailable. Showing the failed attempt to open chat.')
  return pics
 r=read(root/'recovery'/(f.stem+'.json'))
 assert r['source']==matches(f)['output']
 for k,label in groups['message']:
  image=root/'recovery'/(f.stem+'.'+k+'.jpg')
  assert sha(image.read_bytes())==r['images'][k]
  if k=='reopened':msg='After closing the tab immediately, '+('the entire draft returned.' if r['restored'] else 'the new ending was missing.' if r['draft']==draft else 'the draft was empty.' if not r['draft'] else 'the draft changed.')
  elif k=='plan':msg='Condition report edit '+('present.' if r['plan'] else 'missing.')
  else:
   copies,composer=r[k]
   msg=('Retyped missing draft. ' if k=='sent' and not r['restored'] else '')+str(copies)+' matching '+('message.' if copies==1 else 'messages.')+(' Composer empty.' if not composer else ' Text in composer.')
   if k=='sent' and not r['enabled']:msg='Send disabled. '+msg
  pics['message.'+k]=(image,msg)
 return pics


