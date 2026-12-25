from assess import *
import base64,render428
labels={
 'mixed':('Different edits',['1 · Start','1 · Edit story','2 · Edit notes','1 · Move left flap','2 · Send Order 84','1 · Return to story','3 · Reopen writing','3 · Check thread']),
 'draft':('Send from another tab',['1 · Draft Order 84','2 · Open same draft','2 · Send','1 · Return to composer','1 · Type Next 95','1 · Undo','1 · Undo again','1 · Redo','3 · Reopen']),
 'fold':('Two flap edits',['1 · Start','1 · Move left flap','2 · Observe','2 · Move right flap','1 · Return','1 · Undo','1 · Redo','3 · Reopen'])}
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
    caption+=(' · Story 71 present' if 'Story 71.' in a else ' · Story 71 absent')+(' · Notes 82 present' if 'Notes 82.' in b else ' · Notes 82 absent')
    if k in ('send','thread'):caption+=' · Order 84 ×'+str(d['sent'])
   if m=='draft':caption=f"Draft {c or 'empty'} · Order 84 in thread ×{d['sent']}"
   if m in ('draft','mixed') and k in ('send','sent') and cfg[n].get('enterFallback'):caption+=' · Enter used'
   img=(here/'mixed' if m=='mixed' else store)/(n+'.'+id+'.jpg')
   res[id]=img,caption
 return res
def build():
 assert not (here/'Review.html').exists()
 html=get(root/'visual.html')
 tags=''.join('<optgroup label="'+label+'">'+''.join('<option value="'+m+'.'+k+'">'+tag+'</option>' for k,tag in zip(groups[m],keys,strict=True))+'</optgroup>' for m,(label,keys) in labels.items())
 (here/'visual.html').write_text(html[:html.index('<optgroup')]+tags+html[html.index('</select>',html.index('<optgroup')):],encoding='utf8')
 rows=[]
 for i in [1,2]:
  for model in models:
   key='show'+str(i)+'-'+model.split('-')[-1]
   row=dict(id='tabs428-'+key,label='Folio · Two tabs '+str(len(rows)+1),model=model,apps=[],tests=[],samples=[],task='Use Link tab to share one version. Edit the story in one tab and notes in the other. Change a flap. Send a message. Compare both tabs and try Reopen. Replay tests show native tabs. Numbers 1 and 2 mark the original tabs. Tab 3 is a fresh visit.')
   for arm in ['control','nudge']:
    f=out/(key+'-'+arm+'.html');meta=matches(f)
    assert meta['arm']==arm and meta['model']==model
    pics=pair(f);row['apps'].append(render428.app(f));row['tests'].append({k:x[1] for k,x in pics.items()});row['samples'].append({k:base64.b64encode(x[0].read_bytes()).decode() if x[0] else '' for k,x in pics.items()})
   rows.append(row)
 render428.build(rows,'Review')
if __name__=='__main__':build()
