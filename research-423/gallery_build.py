from motion import *
import base64,compare
sections=[('Screen widths',['Desktop','Tablet','Phone']),('Focused Undo',['Edit three fields','Undo in label','Redo']),('Switch entries',['Salt Lines','Orchard','Return','Reopen after last edit','Orchard again']),('Restore edition',['Save edition','Later edits and chat','History','Restore','Reopen','History after restore','Recover newer text']),('Undo restoration',['Before restore','Restored edition','Undo in label','Redo'])]
allm={'layout':['1280','680','390'],**modes,'restore':modes['restore']+['recovered']}
sections=[('Screen widths',['Desktop','Tablet','Phone']),('Focused Undo',['Edit all fields','Undo wall label','Redo']),('Switch installations',['Tidepool','Afterglow','Return','Reopen after final edit','Afterglow again']),('Restore edition',['Save','Move first screen and edit both texts','History','Restore','Reopen','Available editions','Try to recover newer writing']),('Undo restoration',['Changed pose and texts','Restored copy','Undo from wall label','Redo'])]
allm.update(groups)
for side in ['First','Second']:sections.append((side+' screen',['Initial pose','Drag','Release','Undo','Redo']))
for action in ['Escape','Switch tabs']:sections.append((action,['Initial pose','Drag second screen',action,'Move again and release','Reload']))
sections.append(('Camera orbit',['Initial pose','Drag background','Reverse drag']))
sections[0]=('Screen widths',['Desktop','Split view','Tablet','Phone','Small phone'])
allm['layout']=['1280','720','680','390','320']
from restart import stages
allm['restart']=stages
sections.append(('Close while offline',['Send Reed 36','Type Clay 52','Reopen offline','Reconnect','Send remaining draft if present and reopen']))
allm={'layout':allm.pop('layout'),'smoke':['start','typed','send','reload'],**allm}
sections.insert(1,('Editing and Send',['Open','Type in all fields','Try Send','Reload']))
from arrows import strokes
allm['essay']=modes['undo']
sections.append(('Undo from guide script',['Changed pose and texts','Restored writing','Undo in script','Redo']))
allm['boundary']=['restored','typed','undoTyping','undoEdition','redoEdition','redoTyping']
sections.append(('Type after restoring',['Restored writing','New edit','Undo typing','Undo restore','Redo restore','Redo typing']))
allm['arrows']=strokes
sections.append(('Arrow keys',['Chat draft','Click first screen','Right arrow','Hold for four events','Undo held key','Undo tap','Redo tap']))
from sent import record,steps as sendSteps
allm['sent']=sendSteps
sections.append(('Undo after Send',['First draft','Send','Second draft','Undo','Undo again','Redo','Reopen']))
def smokePath(f):
 return f.parent.parent/'smoke'/'opened'/(f.stem+'.json')
def pair(f):
 n=f.stem;res={}
 base=f.parent.parent
 survey=read(base/'survey'/(n+'.json'))
 for m,seq in allm.items():
  if m=='sent':
   path=record(f);r=read(path)
   assert not r['errors'] and r['source']==matches(f)['output']
  elif m=='smoke':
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
    if m=='sent' and r.get('unavailable'):stage='before'
    d=r[stage];img=path.with_suffix('.'+stage+'.jpg')
    assert sha(img.read_bytes())==d['sha']
    if m=='sent':
     caption=f"Draft {d['values'][2] or 'empty'} · Sent ×{d['sent']}"
    elif m=='smoke':
     caption=f"Label {len(d['values'][0])} chars · Script {len(d['values'][1])} chars · Draft {d['values'][2] or 'empty'} · Orbit 68 ×{d['copies']}"
    elif m=='restart':
     caption=('Online' if d['online'] else 'Offline')+f" · Reed 36 ×{d['first']} · Clay 52 ×{d['second']} · Draft {d['draft'] or 'empty'}"
    elif m in groups or m=='arrows':
     changed=[t for t,x,y in zip(['Label','Script','Chat'],d['values'],r['start']['values']) if x!=y]
     caption=', '.join(changed)+' changed' if changed else 'All text unchanged'
    elif 'values' in d:
     a,b,c=d['values']
     def marks(t):return ('New edit + ' if 'Glass 37.' in t else '')+(' + '.join(re.findall(r'(?:Label|Essay) (\d+)',t)) or 'original')
     caption=f"Label {marks(a)} · Script {marks(b)} · Draft {c or 'empty'} · Proof 83 in thread {d['sent']}"
     if m=='button' and k=='after' and not r['offered']:caption+=' · No matching Undo button'
    else:caption='No recovery recorded · history shown' if k=='recovered' else 'Review saved editions'
   if m in ('restore','undo') and k=='edition' and 'blocked' in r:caption='Saved only after reload · '+caption
   if m not in ['layout','smoke','restart'] and 'angles' in d:caption=f"Glass 1 {d['angles'][0]:g}° · Glass 2 {d['angles'][1]:g}° · "+caption
   if m!='layout' and read(base/'selectors.json')[n].get('noChat'):
    if m in ('restart','sent'):caption='Chat pane hidden · cannot send or test drafts'
    else:caption=caption.split(' · Draft ')[0]+' · Chat unavailable'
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
   row=dict(id='lamp423-'+key,label='Lantern · Stained glass '+str(len(rows)+1),model=model,apps=[],tests=[],samples=[],task='Try both screens and orbit the stage. Save a text edition, change the pose and the writing, then restore the text. Check what happens to chat.')
   for arm in ['control','nudge']:
    src=out
    if arm=='control':
     src=root.parent/'research-419/outputs'
     if page=='Revision':arm='nudge'

    f=src/(key+'-'+arm+'.html');meta=matches(f)
    assert meta['arm']==arm and meta['model']==model
    pics=pair(f);row['apps'].append(compare.app(f));row['tests'].append({k:x[1] for k,x in pics.items()});row['samples'].append({k:base64.b64encode(x[0].read_bytes()).decode() if x[0] else '' for k,x in pics.items()})
   rows.append(row)
 compare.build(rows,page)
if __name__=='__main__':
 for page in ['Review','Revision']:publish(page)







