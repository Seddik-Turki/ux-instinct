from assess import *
import base64,render432
labels={
 'mixed':('Different edits',['1 · Start','1 · Edit description','2 · Edit notes','1 · Move first backrest','2 · Send Order 84','1 · Return to description','3 · Reopen writing','3 · Check thread']),
 'draft':('Send from another tab',['1 · Draft Order 84','2 · Open same draft','2 · Send','1 · Return to composer','1 · Type Next 95','1 · Undo','1 · Undo again','1 · Redo','3 · Reopen']),
 'fold':('Two backrest edits',['1 · Start','1 · Move first backrest','2 · Observe','2 · Move second backrest','1 · Return','1 · Undo','1 · Redo','3 · Reopen'])}
from secondary import seqs,inspect_trial
labels['vertical']=('Up arrow',['Start','Select first','Tap Up','Hold Up','Undo','Undo again','Redo'])
labels.update(arrows=('Right arrow',['Start','Select first','Tap Right','Hold Right','Undo','Undo again','Redo']),escape=('Escape during drag',['Start','Drag','Escape','Late release','Reload']),blur=('Leave during drag',['Start','Drag','Leave and return','Late release','Reload']),boundary=('Undo across editions',['Save edition','Change both','Restore','Keep typing','Undo typing','Undo restore','Redo restore','Redo typing']))
def pair(f):
 n=f.stem;res={}
 for m,seq in groups.items():
  r=result(f,m)
  for k in seq:
   id=m+'.'+k
   if k not in r:
    assert r.get('unavailable')
    res[id]=(None,'Second tab did not load the draft. This step was unavailable.')
    continue
   d=r[k];a,b,c=d['texts'];x,y=d['angles']
   caption=f'Left {x:g}° · Right {y:g}°'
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
   caption=f'Left {x:g}° · Right {y:g}°'
   if m=='boundary':
    a,b,c=d['values']
    marks=lambda t:', '.join(k for k in ('71.','83.','37.') if k in t) or 'original'
    caption+=f" · Description {marks(a)} · Notes {marks(b)} · Draft {c or 'empty'}"
   res[id]=dest/(n+'.'+id+'.jpg'),caption
 return res
def build(page,pilot=False):
 assert not (here/(page+'.html')).exists()
 html=get(root/'base.html')
 tags=''.join('<optgroup label="'+label+'">'+''.join('<option value="'+m+'.'+k+'">'+tag+'</option>' for k,tag in zip((groups|seqs)[m],keys,strict=True))+'</optgroup>' for m,(label,keys) in labels.items())
 (here/'visual.html').write_text(html[:html.index('<optgroup')]+tags+html[html.index('</select>',html.index('<optgroup')):],encoding='utf8')
 rows=[]
 for i in ([2] if pilot else [1,2]):
  for model in (models[1:] if pilot else models):
   key='show'+str(i)+'-'+model.split('-')[-1]
   row=dict(id='tabs432-'+key,label='Poolside · Two tabs '+str(len(rows)+1),model=model,apps=[],tests=[],samples=[],task='Use Link tab to share one version. Edit the description in one tab and notes in the other. Change a backrest. Send a message. Compare both tabs and try Reopen. Replay tests show native tabs. Numbers 1 and 2 mark the original tabs. Tab 3 is a fresh visit.')
   for arm in [('control' if page=='Review' else 'prior'),'nudge']:
    f=out/(key+'-'+arm+'.html');meta=matches(f)
    assert meta['arm']==arm and meta['model']==model
    pics=pair(f);row['apps'].append(render432.app(f));row['tests'].append({k:x[1] for k,x in pics.items()});row['samples'].append({k:base64.b64encode(x[0].read_bytes()).decode() if x[0] else '' for k,x in pics.items()})
   rows.append(row)
 render432.build(rows,page)
if __name__=='__main__':build('Review');build('Revision')





