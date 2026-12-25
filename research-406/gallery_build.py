from audit import *
import base64,compare
sections=[(j+' · '+w,['Initial edits','Hold joint',tag,'Same pointer position','Move right 2 px','Escape','Late release','Reload']) for j in ['Upper arm','Lower arm'] for w,tag in [('Fixed','Wait at 1280 px'),('Widen','Resize to 1600 px')]]
def pair(f):
 n=f.stem;res={}
 for m,seq in modes.items():
  path=data/(n+'.'+m+'.json')
  r=read(path)
  audit(n,m)
  for k in seq:
   d=r[k];img=path.with_suffix('.'+k+'.jpg')
   a,b=d['angles']
   changed=[field for field,x,y in zip(['Rationale','Fabrication','Chat'],d['values'],r['start']['values']) if x!=y]
   caption=f"{d['width']} px · Lower {a:g}° · Upper {b:g}° · "+(', '.join(changed)+' changed' if changed else 'All text unchanged')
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
   row=dict(id='size406-'+key,label='Knuckle · Resize '+str(len(rows)+1),model=model,apps=[],tests=[],samples=[],task='Try dragging each joint. In Replay, compare a fixed window with widening it while holding the joint. Look for jumps and check Escape.')
   for arm in ['control','nudge']:
    f=out/(key+'-'+arm+'.html');meta=matches(f)
    assert meta['arm']==arm and meta['model']==model
    pics=pair(f);row['apps'].append(compare.app(f));row['tests'].append({k:x[1] for k,x in pics.items()});row['samples'].append({k:base64.b64encode(x[0].read_bytes()).decode() for k,x in pics.items()})
   rows.append(row)
 import inspect
 source=inspect.getsource(compare.build).replace('404-Review-v1','406-Review-v1').replace('Round 404 · Knuckle','Round 406 · Knuckle resize').replace('round404.csv','round406.csv')
 exec(source,vars(compare))
 compare.build(rows)
