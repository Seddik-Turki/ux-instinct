from background import *
import base64,compare
from collections import Counter
modes={'return':stages['return'],'close':stages['close'],'sync':keys}
sections=[('Return during drag',['Start with notes','Drag upper arm','Return from hidden tab','Move and release','Reload']),('Close during drag',['Initial edits','Drag and hide','Reopen closed tab']),('Edit in another tab',labels)]
def pair(f):
 n=f.stem;res={}
 for m,steps in modes.items():
  path=data/(n+'.'+m+'.json')
  r=read(path)
  assert not r['errors'] and r['source']==matches(f)['output'] and r['app']==n
  if m=='sync':assert r['hidden'] and r['edited'] and r['local']
  else:
   assert r['moved'] and r['observed']
   assert r['hidden']['events'][0][:4]==['pointerdown',True,'visible',True]
   assert not any(e[0] in ['pointerup','pointercancel'] for e in r['hidden']['events'])
   if m=='return':assert any(e[:3]==['visibilitychange',True,'visible'] for e in r['events'])
  for k in steps:
   d=r[k];img=path.with_suffix('.'+k+'.jpg')
   assert sha(img.read_bytes())==d['sha']
   if m=='sync':
    a,b,c=d['values']
    note='Trial 37' if 'Trial 37.' in b else 'Trial 36' if 'Trial 36.' in b else 'Original fabrication'
    caption=note+' · Sent copies '+str(d['sent'])+' · '+('Draft present' if c else 'Draft empty')
    if k=='update' and not r['second']['values'][2]:caption+=' · Retyped missing draft'
   else:
    a,b=d['angles']
    changed=[field for field,x,y in zip(['Rationale','Fabrication','Chat'],d['values'],r['start']['values']) if x!=y]
    caption=f'Lower {a:g}° · Upper {b:g}° · '+(', '.join(changed)+' changed' if changed else 'All text unchanged')
    if k in ('back','reopen'):caption+=f" · Upper while hidden {r['hiddenAngles'][1]:g}°"
   res[m+'.'+k]=(img,caption)
 return res
if __name__=='__main__':
 assert not (here/'Review.html').exists()
 assert read(root/'freeze.json')==json.loads(json.dumps(sign()))
 html=get(root/'visual.html')
 tags=''.join('<optgroup label="'+label+'">'+''.join('<option value="'+m+'.'+k+'">'+tag+'</option>' for k,tag in zip(modes[m],steps,strict=True))+'</optgroup>' for m,(label,steps) in zip(modes,sections,strict=True))
 (here/'visual.html').write_text(html[:html.index('<optgroup')]+tags+html[html.index('</select>',html.index('<optgroup')):],encoding='utf8')
 rows=[]
 for i in [1,2]:
  for model in models:
   key='show'+str(i)+'-'+model.split('-')[-1]
   row=dict(id='hide405-'+key,label='Knuckle · Recovery '+str(len(rows)+1),model=model,apps=[],tests=[],samples=[],task='Replay a hidden tab during a drag, or choose Link tab to edit fabrication and send from a second tab. Check what the first tab keeps.')
   for arm in ['control','nudge']:
    f=out/(key+'-'+arm+'.html');meta=matches(f)
    assert meta['arm']==arm and meta['model']==model
    pics=pair(f);row['apps'].append(compare.app(f));row['tests'].append({k:x[1] for k,x in pics.items()});row['samples'].append({k:base64.b64encode(x[0].read_bytes()).decode() for k,x in pics.items()})
   rows.append(row)
 import inspect
 source=inspect.getsource(compare.build).replace('404-Review-v1','405-Review-v1').replace('Round 404 · Knuckle','Round 405 · Knuckle recovery').replace('round404.csv','round405.csv')
 exec(source,vars(compare))
 compare.build(rows)
