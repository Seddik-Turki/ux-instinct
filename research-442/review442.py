from score import *
import redo
import send_paths as follow
import base64,render442,replays
titles=dict(label='Proposal',chat='Chat draft',pose='Solar panel')
widths=[1280,680,390]
def first_view(f):
 data=read(here/'survey'/(f.stem+'.json'))
 views={}
 for w in widths:
  shot=here/'survey'/(f.stem+'.'+str(w)+'.jpg')
  assert data[str(w)]['image']==sha(shot.read_bytes())
  views['layout.'+str(w)]=shot,'Initial view · '+str(w)+' × 860'
 return views
def pair(f):
 result=first_view(f)
 if f.stem in read(here/'failures.json'):
  matches(f)
  keys=[m+'.'+u+'.'+k for m in modes for u in ['undo','wait'] for k in steps]
  keys.extend(m+'.'+k for m in replays.labels for k in (groups|replays.seqs)[m])
  keys.extend(m+'.'+k for m in follow.method_labels for k in follow.phases)
  return result|{k:(here/'survey'/(f.stem+'.1280.jpg') if k.endswith(('.start','.typed')) else None,'The app did not start in this test. This action could not be tested.') for k in keys}
 blocked=cfg[f.stem].get('blockedChat')
 if blocked:
  evidence=read(here/'blocked.json')
  assert evidence['source']==matches(f)['output'] and evidence['hidden'] and evidence['image']==sha((here/'unavailable.jpg').read_bytes())
 for m in modes:
  if blocked and m=='chat':
   for u in ['undo','wait']:
    for step in steps:result[m+'.'+u+'.'+step]=(None,'Chat stayed hidden after the tab was selected.')
   continue
  for u in ['undo','wait']:
   r=trace(f.stem,m,u)
   for step in steps:
    key='.'.join([m,u,step]);value=r[step]['value']
    if m=='pose':caption=f'Angle controls {value[0]:g}° · {value[1]:g}°'
    elif m=='label':
     caption=' · '.join(s+(' present' if s in value else ' absent') for s in ['Mint 71','Amber 82'])
    else:caption='Draft · '+(value or 'empty')
    result[key]=folder/(f.stem+'.'+key+'.jpg'),caption
 result.update(replays.pair(f))
 if blocked:
  for method in follow.method_labels:
   for k in follow.phases:result[method+'.'+k]=(here/'unavailable.jpg' if k=='typed' else None,'Chat stayed hidden after the tab was selected.')
  return result
 for method in follow.method_labels:result.update(follow.checked_send(f,method)[1])
 return result
def gallery_pair(f,page):
 batch=pair(f)
 if page=='Revision':batch.update(redo.pair(f,f.stem in read(here/'failures.json')))
 return batch
def controls(page='Review'):
 html=get(root/'base.html')
 tags='<optgroup label="First impression">'+''.join('<option value="layout.'+str(w)+'">'+label+'</option>' for w,label in zip(widths,['Desktop','Split view','Phone']))+'</optgroup>'
 for m,label in follow.method_labels.items():
  tags+='<optgroup label="'+label+'">'+''.join('<option value="'+m+'.'+k+'">'+v+'</option>' for k,v in follow.phases.items())+'</optgroup>'
 for m in modes:
  for u in ['undo','wait']:
   labels=['1 · Start','1 · First change','2 · Open','2 · Later change','1 · Return','1 · '+u.title(),'2 · Check','3 · Reopen']
   tags+='<optgroup label="'+titles[m]+' · '+u.title()+'">'+''.join('<option value="'+'.'.join([m,u,key])+'">'+tag+'</option>' for key,tag in zip(steps,labels,strict=True))+'</optgroup>'
 for m,(label,keys) in replays.labels.items():
  tags+='<optgroup label="'+label+'">'+''.join('<option value="'+m+'.'+k+'">'+tag+'</option>' for k,tag in zip((groups|replays.seqs)[m],keys,strict=True))+'</optgroup>'
 if page=='Revision':tags+=redo.options()
 (here/'visual.html').write_text(html[:html.index('<optgroup')]+tags+html[html.index('</select>',html.index('<optgroup')):],encoding='utf8')
def build(page):
 controls(page)
 assert not (here/(page+'.html')).exists()
 rows=[]
 for i in [1,2]:
  for model in models:
   key='show'+str(i)+'-'+model.split('-')[-1]
   row=dict(id='undo442-'+key,label='Sunyard · Shared edits '+str(len(rows)+1),model=model,apps=[],tests=[],samples=[],task='Open chat and type a draft. Choose Reopen A or Reopen B above the app, then click Send. Try Enter separately. After sending, type something new, Undo twice and Redo. In Replay tests, compare both send methods after reopening. Also try moving one solar panel while editing the other in Link tab.')
   for arm in [('control' if page=='Review' else 'prior'),'nudge']:
    f=out/(key+'-'+arm+'.html')
    meta=matches(f)
    assert meta['arm']==arm and meta['model']==model
    pics=gallery_pair(f,page);row['apps'].append(render442.app(f))
    row['tests'].append({k:x[1] for k,x in pics.items()});row['samples'].append({k:base64.b64encode(x[0].read_bytes()).decode() if x[0] else "" for k,x in pics.items()})
   rows.append(row)
 render442.build(rows,page)
if __name__=='__main__':
 assert all(grade(n,m) for n in cfg for m in modes if not (m=='chat' and cfg[n].get('blockedChat')))
 controls();build('Review');build('Revision')

