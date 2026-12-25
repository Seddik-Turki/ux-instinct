from probe import *
import base64,compare
names=[['Desktop','Tablet','Phone'],['Edit intro','Undo','Redo'],['Edit all three','Undo in intro','Redo in intro'],['Night Ferry','Glasshouse','Night Ferry again','Close and reopen','Send','Reopen','Check Glasshouse'],['Start draft','Open second tab','Send in second tab','Return to first tab','Reopen']]
groups.update(retry=['second','sent','back','blur','reload','repeat'],newer=['second','changed','preview','after','back','reload'])
labels.extend(['Repeat delivery','Newer writing'])
names.extend([['Shared draft','Send from second tab','Return to first tab','Focus intro','After retry check','Retype and send'],['Second tab','Change draft in first tab','Second tab before Send','Check old Send','Return to new draft','Reopen']])
def pair(f):
 n=f.stem;res={}
 for m in groups:
  if m=='layout':
   for k in groups[m]:res[m+'.'+k]=(root/'survey'/(n+'.'+k+'.jpg'),k+' CSS pixels')
   continue
  file=dest/(n+'.'+m+'.json');data=read(file)
  assert data['source']==matches(f)['output'] and not data['errors']
  for k in groups[m]:
   rec=data[k];pic=file.with_suffix('.'+k+'.jpg')
   if m in ['retry','newer']:
    assert sha(pic.read_bytes())==rec['sha']
    notes=[]
    if not data['shared']:notes.append('Draft missing in tab two. Retyped for Send.')
    if m=='retry' and k=='reload':notes.append('Retried stale Send.' if data['retried'] else 'No stale retry.')
    if m=='retry' and k=='repeat':notes.append('Intentional new message.')
    if m=='newer' and k in ['after','back','reload']:notes.append('Click targeted old text.' if data['clicked']=='Hold for station ID.' else 'Text changed at click.' if data['clicked'] else 'Older Send skipped.')
    notes.extend(['Original copies '+str(rec['sent']),'Newer copies '+str(rec['other']),'Draft '+(rec['draft'] or 'empty')])
    res[m+'.'+k]=(pic,' · '.join(notes))
    continue
   a,b,c=rec['values']
   assert sha(pic.read_bytes())==rec['sha']
   msg='Intro '+('71' if 'Studio 71.' in a else '89' if 'Studio 89.' in a else 'unmarked')+' · Script '+('71' if 'Cue 71.' in b else '89' if 'Cue 89.' in b else 'unmarked')+' · Draft '+(c[:36] or 'empty')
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
   row=dict(id='desk402-'+key,label='Relay · Pair '+str(len(rows)+1),model=model,apps=[],tests=[],samples=[],task='Edit the intro and script. Start a chat draft. Try Undo in the intro, switch stories and return. Use Link tab to send from a second tab.')
   for arm in ['control','nudge']:
    f=out/(key+'-'+arm+'.html');meta=matches(f)
    assert meta['arm']==arm and meta['model']==model
    pics=pair(f);row['apps'].append(compare.app(f));row['tests'].append({k:x[1] for k,x in pics.items()});row['samples'].append({k:base64.b64encode(x[0].read_bytes()).decode() for k,x in pics.items()})
   rows.append(row)
 compare.build(rows)



