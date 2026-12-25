from assess import *
import base64,render442
labels={
 'mixed':('Different edits',['1 · Start','1 · Edit proposal','2 · Edit notes','1 · Move first panel','2 · Send Order 84','1 · Return to proposal','3 · Reopen writing','3 · Check thread']),
 'draft':('Send from another tab',['1 · Draft Order 84','2 · Open same draft','2 · Send','1 · Return to composer','1 · Type Next 95','1 · Undo','1 · Undo again','1 · Redo','3 · Reopen']),
 'fold':('Two panel edits',['1 · Start','1 · Move first panel','2 · Observe','2 · Move second panel','1 · Return','1 · Undo','1 · Redo','3 · Reopen'])}
from secondary import seqs,inspect_trial
labels['vertical']=('Up arrow',['Start','Select first','Tap Up','Hold Up','Undo','Undo again','Redo'])
labels.update(arrows=('Right arrow',['Start','Select first','Tap Right','Hold Right','Undo','Undo again','Redo']),escape=('Escape during drag',['Start','Drag','Escape','Late release','Reload']),blur=('Leave during drag',['Start','Drag','Leave and return','Late release','Reload']),boundary=('Undo across editions',['Save edition','Change both','Restore','Keep typing','Undo typing','Undo restore','Redo restore','Redo typing']))
def pair(f):
 n=f.stem;res={}
 for m,seq in groups.items():
  if cfg[n].get('blockedChat') and m in ['mixed','draft']:
   for k in seq:res[m+'.'+k]=(None,'This sequence needs the unavailable chat panel.')
   continue
  r=result(f,m)
  for k in seq:
   id=m+'.'+k
   if k not in r:
    assert r.get('unavailable')
    res[id]=(None,'Second tab did not load the draft. This step was unavailable.')
    continue
   d=r[k];a,b,c=d['texts'];x,y=d['angles']
   caption=f'Panel 1 {x:g}° · Panel 2 {y:g}°'
   if m=='mixed':
    for tag,text in [('Copy 71',a),('Notes 82',b)]:
     state='present' if tag+'.' in text else 'hidden' if not text and cfg[n].get('lazy') and k!='reopen' else 'absent'
     caption+=f' · {tag} {state}'
    if k in ('send','thread'):caption+=' · Order 84 ×'+str(d['sent'])
   if m=='draft':caption=f"Draft {c or 'empty'} · Order 84 in thread ×{d['sent']}"
   if m in ('draft','mixed') and k in ('send','sent') and cfg[n].get('enterFallback'):caption+=' · Enter used'
   img=store/(n+'.'+id+'.jpg')
   res[id]=img,caption
 for m,steps in seqs.items():
  r=inspect_trial(f,m)
  for step in steps:
   id=m+'.'+step
   if not r:
    res[id]=(None,'This step was not measured for this build.')
    continue
   d=r[step];x,y=d['angles']
   caption=f'Panel 1 {x:g}° · Panel 2 {y:g}°'
   if m=='boundary':
    a,b,c=d['values']
    marks=lambda t:', '.join(k for k in ('71.','83.','37.') if k in t) or ('hidden' if not t and cfg[n].get('lazy') else 'original')
    caption+=f" · Proposal {marks(a)} · Notes {marks(b)} · Draft {c or 'empty'}"
   res[id]=dest/(n+'.'+id+'.jpg'),caption
 return res


