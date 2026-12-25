from probe import *
import compare,base64
sections=[('Undo after Send with inserted text',['First draft','Send','Second draft','Undo draft','Undo again','Redo','Reopen']),('Edit after restore',['Restored copy','New typing','Undo typing','Undo restore','Redo restore','Redo typing'])]
allm={'chat':['before','sent','draft','undo','again','redo','reopen'],'boundary':['restored','typed','undoTyping','undoEdition','redoEdition','redoTyping']}
sections.append(('Undo after Send with individual keystrokes',sections[0][1]))
allm['typed']=allm['chat']
sections.append(('Undo until empty',['First draft','Send','Type another draft','Undo until empty','One more Undo','Try to redo draft','Reopen']))
allm['exhaust']=allm['chat']
def pair(f):
 result={}
 for m,keys in allm.items():
  run='equal' if m=='exhaust' and f.stem.endswith('control') else m
  path=dest/(f.stem+'.'+run+'.json')
  z=read(path)
  assert z['source']==matches(f)['output'] and not z['errors']
  for k in keys:
   d=z[k];img=path.with_suffix('.'+k+'.jpg')
   assert sha(img.read_bytes())==d['sha']
   a,b,c=d['values']
   def marks(t):return ' + '.join(re.findall(r'(?:Label|Glass|Essay|Gold|Leaf) (\d+)',t)) or 'original'
   caption=f"Cover {marks(a)} · Packing {marks(b)} · Draft {c or 'empty'} · Sent ×{d['sent']}"
   if m=='exhaust' and k in ['undo','redo']:caption+=f" · {len(z[k+'Steps'])} presses"
   if m=='boundary':caption+=' · Angles '+', '.join(str(x)+'°' for x in d['angles'])
   result[m+'.'+k]=(img,caption)
 return result
if __name__=='__main__':
 assert not (root/'Review.html').exists()
 html=get(root.parent/'research-414/visual.html')
 tags=''.join('<optgroup label="'+label+'">'+''.join('<option value="'+m+'.'+k+'">'+tag+'</option>' for k,tag in zip(allm[m],steps,strict=True))+'</optgroup>' for m,(label,steps) in zip(allm,sections,strict=True))
 (root/'visual.html').write_text(html[:html.index('<optgroup')]+tags+html[html.index('</select>',html.index('<optgroup')):],encoding='utf8')
 rows=[]
 for i in [1,2]:
  for model in models:
   key='show'+str(i)+'-'+model.split('-')[-1]
   row=dict(id='edit421-'+key,label='Triptych · Undo '+str(len(rows)+1),model=model,apps=[],tests=[],samples=[],task='Send a message, type another and undo twice. Can you recover the unsent draft? Try typing after restoring an edition, then Undo twice and Redo twice.')
   for arm in ['control','nudge']:
    f=out/(key+'-'+arm+'.html');meta=matches(f)
    assert meta['arm']==arm and meta['model']==model
    pics=pair(f);row['apps'].append(compare.app(f));row['tests'].append({k:x[1] for k,x in pics.items()});row['samples'].append({k:base64.b64encode(x[0].read_bytes()).decode() for k,x in pics.items()})
   rows.append(row)
 compare.build(rows)



