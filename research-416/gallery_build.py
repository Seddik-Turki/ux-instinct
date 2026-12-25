from motion import *
import base64,compare
sections=[('Screen widths',['Desktop','Tablet','Phone']),('Focused Undo',['Edit three fields','Undo in label','Redo']),('Switch entries',['Salt Lines','Orchard','Return','Reopen after last edit','Orchard again']),('Restore edition',['Save edition','Later edits and chat','History','Restore','Reopen','History after restore','Recover newer text']),('Undo restoration',['Before restore','Restored edition','Undo in label','Redo'])]
allm={'layout':['1280','680','390'],**modes,'restore':modes['restore']+['recovered']}
sections=[('Screen widths',['Desktop','Tablet','Phone']),('Focused Undo',['Edit all fields','Undo cover copy','Redo']),('Switch products',['Ember','Cove','Return','Reopen after final edit','Cove again']),('Restore edition',['Save','Move left cover and edit both texts','History','Restore','Reopen','Available editions','Try to recover newer writing']),('Undo restoration',['Changed pose and texts','Restored copy','Undo from cover copy','Redo'])]
allm.update(groups)
for side in ['Left','Right']:sections.append((side+' cover',['Initial pose','Drag','Release','Undo','Redo']))
for action in ['Escape','Switch tabs']:sections.append((action,['Initial pose','Drag right cover',action,'Move again and release','Reload']))
sections.append(('Camera orbit',['Initial pose','Drag background','Reverse drag']))
sections[0]=('Screen widths',['Desktop','Split view','Tablet','Phone','Small phone'])
allm['layout']=['1280','720','680','390','320']
from restart import stages
allm['restart']=stages
sections.append(('Close while offline',['Send Reed 36','Type Clay 52','Reopen offline','Reconnect','Send remaining draft if present and reopen']))
allm={'layout':allm.pop('layout'),'smoke':['start','typed','send','reload'],**allm}
sections.insert(1,('Editing and Send',['Open','Type in all fields','Try Send','Reload']))
from arrows import strokes
allm['arrows']=strokes
sections.append(('Arrow keys',['Chat draft','Click left cover','Right arrow','Hold for four events','Undo held key','Undo tap','Redo tap']))
def smokePath(f):
 return f.parent.parent/'smoke'/'opened'/(f.stem+'.json')
def pair(f):
 n=f.stem;res={}
 base=f.parent.parent
 survey=read(base/'survey'/(n+'.json'))
 for m,seq in allm.items():
  if m=='smoke':
   path=smokePath(f);r=read(path)
   assert r['hash']==matches(f)['output']
  elif m!='layout':
   path=(base/'checks')/(n+'.'+m+'.json');r=read(path)
   assert r['source']==matches(f)['output']
  for k in seq:
   if m=='layout':
    img=base/'survey'/(n+'.'+k+'.jpg')
    if k in ['320','720']:
     name=base.name[-3:]+'-'+n
     stats=read(base/'layout'/(name+'.json'))
     assert stats['source']==matches(f)['output']
     survey[k]=next(a for a in stats['results'] if a['width']==int(k))
     img=base/'layout'/(name+'.'+k+'.jpg')
     assert sha(img.read_bytes())==survey[k]['sha']
    caption=k+' px · Page overflow '+str(survey[k]['overflow'])+' px'
   else:
    stage='versions' if k=='recovered' and k not in r else k
    d=r[stage];img=path.with_suffix('.'+stage+'.jpg')
    assert sha(img.read_bytes())==d['sha']
    if m=='smoke':
     caption=f"Cover {len(d['values'][0])} chars · Packing {len(d['values'][1])} chars · Draft {d['values'][2] or 'empty'} · Orbit 68 ×{d['copies']}"
    elif m=='restart':
     caption=('Online' if d['online'] else 'Offline')+f" · Reed 36 ×{d['first']} · Clay 52 ×{d['second']} · Draft {d['draft'] or 'empty'}"
    elif m in groups or m=='arrows':
     changed=[t for t,x,y in zip(['Cover','Packing','Chat'],d['values'],r['start']['values']) if x!=y]
     caption=', '.join(changed)+' changed' if changed else 'All text unchanged'
    elif 'values' in d:
     a,b,c=d['values']
     def marks(t):return ' + '.join(re.findall(r'(?:Label|Essay) (\d+)',t)) or 'original'
     caption=f"Cover {marks(a)} · Packing {marks(b)} · Draft {c or 'empty'} · Proof 83 in thread {d['sent']}"
     if m=='button' and k=='after' and not r['offered']:caption+=' · No matching Undo button'
    else:caption='No recovery recorded · history shown' if k=='recovered' else 'Review saved editions'
   if m in ('restore','undo') and k=='edition' and 'blocked' in r:caption='Saved only after reload · '+caption
   if m not in ['layout','smoke','restart'] and 'angles' in d:caption=f"L {d['angles'][0]:g}° · R {d['angles'][1]:g}° · "+caption
   res[m+'.'+k]=(img,caption)
 return res
def publish(page):
 assert not (here:=root/(page+'.html')).exists()
 assert read(root/'freeze.json')==json.loads(json.dumps(sign()))
 html=get(root.parent/'research-404'/'visual.html')
 tags=''.join('<optgroup label="'+label+'">'+''.join('<option value="'+m+'.'+k+'">'+tag+'</option>' for k,tag in zip(allm[m],steps,strict=True))+'</optgroup>' for m,(label,steps) in zip(allm,sections,strict=True))
 (root/'visual.html').write_text(html[:html.index('<optgroup')]+tags+html[html.index('</select>',html.index('<optgroup')):],encoding='utf8')
 rows=[]
 for i in [1,2]:
  for model in models:
   key='show'+str(i)+'-'+model.split('-')[-1]
   row=dict(id='fold416-'+key,label='Triptych · Folding case '+str(len(rows)+1),model=model,apps=[],tests=[],samples=[],task='Try both covers and orbit the case. Save a text edition, change the pose and the writing, then restore the text. Check what happens to chat.')
   for arm in ['control','nudge']:
    src=out
    if arm=='control':
     src=root.parent/'research-414/outputs'
     if page=='Revision':arm='nudge'

    f=src/(key+'-'+arm+'.html');meta=matches(f)
    assert meta['arm']==arm and meta['model']==model
    pics=pair(f);row['apps'].append(compare.app(f));row['tests'].append({k:x[1] for k,x in pics.items()});row['samples'].append({k:base64.b64encode(x[0].read_bytes()).decode() if x[0] else '' for k,x in pics.items()})
   rows.append(row)
 compare.build(rows,page)
if __name__=='__main__':
 for page in ['Review','Revision']:publish(page)






