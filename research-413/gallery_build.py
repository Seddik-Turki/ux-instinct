from audit import *
import base64,compare
sections=[('One finger',['Start','Drag upper arm','Cancel contact','Reload']),('Two fingers',['Start','Drag upper arm','Touch lower arm','Move second finger only','Cancel both','Reload'])]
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
   caption=f"Lower {a:g}° · Upper {b:g}° · "+(', '.join(changed)+' changed' if changed else 'All text unchanged')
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
   row=dict(id='hand413-'+key,label='Knuckle · Touch '+str(len(rows)+1),model=model,apps=[],tests=[],samples=[],task='Use Replay tests to compare one and two fingers. Watch both joint angles as the second finger moves and all contacts are cancelled.')
   for arm in ['control','nudge']:
    f=out/(key+'-'+arm+'.html');meta=matches(f)
    assert meta['arm']==arm and meta['model']==model
    pics=pair(f);row['apps'].append(compare.app(f));row['tests'].append({k:x[1] for k,x in pics.items()});row['samples'].append({k:base64.b64encode(x[0].read_bytes()).decode() for k,x in pics.items()})
   rows.append(row)
 import inspect
 source=inspect.getsource(compare.build).replace('404-Review-v1','413-Review-v1').replace('Round 404 · Knuckle','Round 413 · Knuckle touch').replace('round404.csv','round413.csv')
 exec(source,vars(compare))
 compare.build(rows)
