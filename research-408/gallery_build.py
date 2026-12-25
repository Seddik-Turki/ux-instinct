from probe import *
import base64,compare
sections=[('Screen widths',['Desktop','Tablet','Phone']),('Focused Undo',['Edit three fields','Undo in label','Redo']),('Switch entries',['Salt Lines','Orchard','Return','Reopen after last edit','Orchard again']),('Restore edition',['Save edition','Later edits and chat','History','Restore','Reopen','History after restore','Recover newer text']),('Undo restoration',['Before restore','Restored edition','Undo in label','Redo'])]
allm={'layout':['1280','680','390'],**modes,'restore':modes['restore']+['recovered']}
from supplement import extraModes,extraSections,evidence
allm.update(extraModes)
sections.extend(extraSections)
from compose import seq
for m,title in [('connected','Two messages online'),('queued','Two messages across reconnect')]:
 allm[m]=seq
 sections.append((title,['Type Brick 42','Send first message','Type Slate 77','Online','Send again','Reopen']))
def pair(f):
 n=f.stem;res={}
 survey=read(root/'survey'/(n+'.json'))
 for m,seq in allm.items():
  if m!='layout':
   path=dest/(n+'.'+m+'.json');r=read(path)
   assert r['source']==matches(f)['output']
  for k in seq:
   if m=='layout':
    img=root/'survey'/(n+'.'+k+'.jpg')
    caption=k+' px · Page overflow '+str(survey[k]['overflow'])+' px'
   else:
    stage='versions' if k=='recovered' and k not in r else k
    d=r[stage];img=path.with_suffix('.'+stage+'.jpg')
    assert sha(img.read_bytes())==d['sha']
    if m in ['queued','connected']:
     caption=('Online' if d['online'] else 'Offline')+f" · Brick 42 ×{d['first']} · Slate 77 ×{d['second']} · Draft {d['draft'] or 'empty'}"
    elif m=='network':
     caption=('Online' if d['online'] else 'Offline')+f" · Gem 64 copies {d['copies']} · Draft {d['draft'] or 'empty'}"
    elif 'values' in d:
     a,b,c=d['values']
     def marks(t):return ' + '.join(re.findall(r'(?:Label|Essay) (\d+)',t)) or 'original'
     caption=f"Label {marks(a)} · Essay {marks(b)} · Draft {c or 'empty'} · Proof 83 in thread {d['sent']}"
     if m=='button' and k=='after' and not r['offered']:caption+=' · No matching Undo button'
    else:caption='No recovery recorded · history shown' if k=='recovered' else 'Review saved editions'
   res[m+'.'+k]=(img,caption)
 return res
if __name__=='__main__':
 assert not (here:=root/'Review.html').exists()
 assert read(root/'freeze.json')==json.loads(json.dumps(sign()))
 html=get(root.parent/'research-404'/'visual.html')
 tags=''.join('<optgroup label="'+label+'">'+''.join('<option value="'+m+'.'+k+'">'+tag+'</option>' for k,tag in zip(allm[m],steps,strict=True))+'</optgroup>' for m,(label,steps) in zip(allm,sections,strict=True))
 (root/'visual.html').write_text(html[:html.index('<optgroup')]+tags+html[html.index('</select>',html.index('<optgroup')):],encoding='utf8')
 rows=[]
 for i in [1,2]:
  for model in models:
   key='show'+str(i)+'-'+model.split('-')[-1]
   row=dict(id='edit408-'+key,label='Folio · Editorial desk '+str(len(rows)+1),model=model,apps=[],tests=[],samples=[],task='Save an edition. Change both texts and start a message. Restore the edition, then try to recover the later writing. Check your draft.')
   for arm in ['control','nudge']:
    f=out/(key+'-'+arm+'.html');meta=matches(f)
    assert meta['arm']==arm and meta['model']==model
    pics=pair(f);row['apps'].append(compare.app(f));row['tests'].append({k:x[1] for k,x in pics.items()});row['samples'].append({k:base64.b64encode(x[0].read_bytes()).decode() for k,x in pics.items()})
   rows.append(row)
 compare.build(rows)



