from motion import *
import base64,compare
names=[['Desktop','Tablet','Phone'],['Edit rationale','Undo','Redo'],['Edit all three','Undo in rationale','Redo in rationale'],['Finch','Heron','Finch again','Close and reopen','Send','Reopen','Check Heron'],['Start draft','Open second tab','Send in second tab','Return to first tab','Reopen']]
groups.update(retry=['second','sent','back','blur','reload','repeat'],newer=['second','changed','preview','after','back','reload'])
labels.extend(['Repeat delivery','Newer writing'])
names.extend([['Shared draft','Send from second tab','Return to first tab','Focus rationale','After retry check','Retype and send'],['Second tab','Change draft in first tab','Second tab before Send','Check old Send','Return to new draft','Reopen']])
groups.update(motion)
labels.extend(['Lower arm','Upper arm','Keyboard'])
armLabels=['Starting pose','Drag','Escape','Move and release','Reload','Fresh context','Commit drag','Undo','Redo']
names.extend([armLabels,armLabels,['Starting pose','Arrow tap','Hold arrow','Undo','Redo']])
from blur import sequence
groups['blur']=sequence
labels.append('Focus loss and Redo')
names.append(['Initial pose','Lower arm drag','Undo','Upper arm drag','Return to tab','Late release','Redo lower arm','Reload'])
groups['orbit']=['side','turned','back']
labels.append('Camera orbit')
names.append(['Starting view','Orbit drag','Reverse drag'])
groups['oblique']=['aim','pivot','cancel']
labels.append('Angled view')
names.append(['Orbit and select','Drag upper arm','Escape and release'])
def pair(f):
 n=f.stem;res={}
 for m in groups:
  if m=='layout':
   for k in groups[m]:res[m+'.'+k]=(root/'survey'/(n+'.'+k+'.jpg'),k+' CSS pixels')
   continue
  file=dest/(n+'.'+m+'.json');data=read(file)
  assert data['source']==matches(f)['output'] and not data['errors']
  for k in groups[m]:
   if m=='blur' and k not in data:
    assert not data['setup']
    img=file.with_suffix('.undo.jpg')
    res[m+'.'+k]=(img,'Skipped because Undo did not restore the initial pose. Showing last tested step.')
    continue
   rec=data[k];pic=file.with_suffix('.'+k+'.jpg')
   if m in ['orbit','oblique']:
    assert sha(pic.read_bytes())==rec['sha']
    a,b=rec['angles']
    res[m+'.'+k]=(pic,f'Lower {a:g}° · Upper {b:g}° · Compare the model against the starting view.')
    continue
   if m in motion or m=='blur':
    assert sha(pic.read_bytes())==rec['sha']
    first,second=rec['angles']
    msg='Base '+format(first,'.2f').rstrip('0').rstrip('.')+'° · Elbow '+format(second,'.2f').rstrip('0').rstrip('.')+'°'
    edits=['Rationale','Notes','Draft']
    changed=[edits[i] for i,(x,y) in enumerate(zip(data['start']['values'],rec['values'])) if x!=y]
    msg+=' · '+(', '.join(changed)+' changed' if changed else 'All text unchanged')
    res[m+'.'+k]=(pic,msg)
    continue
   if m in ['retry','newer']:
    assert sha(pic.read_bytes())==rec['sha']
    notes=[]
    if not data['shared']:notes.append('Draft missing in tab two. Retyped for Send.')
    if m=='retry' and k=='reload':notes.append('Retried stale Send.' if data['retried'] else 'No stale retry.')
    if m=='retry' and k=='repeat':notes.append('Intentional new message.')
    if m=='newer' and k in ['after','back','reload']:notes.append('Click targeted old text.' if data['clicked']=='Check the swivel.' else 'Text changed at click.' if data['clicked'] else 'Older Send skipped.')
    notes.extend(['Original copies '+str(rec['sent']),'Newer copies '+str(rec['other']),'Draft '+(rec['draft'] or 'empty')])
    res[m+'.'+k]=(pic,' · '.join(notes))
    continue
   a,b,c=rec['values']
   assert sha(pic.read_bytes())==rec['sha']
   msg='Rationale '+('71' if 'Studio 71.' in a else '89' if 'Studio 89.' in a else 'unmarked')+' · Notes '+('71' if 'Cue 71.' in b else '89' if 'Cue 89.' in b else 'unmarked')+' · Draft '+(c[:36] or 'empty')
   res[m+'.'+k]=(pic,msg)
 return res
if __name__=='__main__':
 assert not Path('Review.html').exists()
 assert read(root/'freeze.json')==json.loads(json.dumps(sign()))
 html=get(root/'visual.html')
 tags=''.join('<optgroup label="'+label+'">'+''.join('<option value="'+m+'.'+k+'">'+tag+'</option>' for k,tag in zip(groups[m],steps,strict=True))+'</optgroup>' for m,label,steps in zip(groups,labels,names,strict=True))
 Path('visual.html').write_text(html[:html.index('<optgroup')]+tags+html[html.index('</select>',html.index('<optgroup')):],encoding='utf8')
 rows=[]
 for i in [1,2]:
  for model in models:
   key='show'+str(i)+'-'+model.split('-')[-1]
   row=dict(id='lamp404-'+key,label='Knuckle · Pair '+str(len(rows)+1),model=model,apps=[],tests=[],samples=[],task='Drag either arm, press Escape and release. Try Undo after a move. Edit both fields and chat, then switch prototypes and return.')
   for arm in ['control','nudge']:
    f=out/(key+'-'+arm+'.html');meta=matches(f)
    assert meta['arm']==arm and meta['model']==model
    pics=pair(f);row['apps'].append(compare.app(f));row['tests'].append({k:x[1] for k,x in pics.items()});row['samples'].append({k:base64.b64encode(x[0].read_bytes()).decode() for k,x in pics.items()})
   rows.append(row)
 compare.build(rows)



