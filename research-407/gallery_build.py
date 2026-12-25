from audit import *
import base64,compare
sections=[('Enter during composition',['Committed prefix','Compose しんちゅう','Enter during composition','Commit 真鍮','Explicit Send','Reload']),('Close mid-composition',['Committed prefix','Compose and close','Reopen'])]
def pair(f):
 n=f.stem;res={}
 for m,seq in modes.items():
  path=data/(n+'.'+m+'.json')
  r=read(path)
  audit(n,m)
  for k in seq:
   d=r[k];img=path.with_suffix('.'+k+'.jpg')
   text=json.dumps(d['values'][2],ensure_ascii=False)
   caption=f"Draft {text} · Messages {d['copies']} · With 真鍮 {d['final']} · "+('Notes unchanged' if d['values'][:2]==r['start']['values'][:2] else 'Notes changed')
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
   row=dict(id='type407-'+key,label='Knuckle · Typing '+str(len(rows)+1),model=model,apps=[],tests=[],samples=[],task='Test chat while editing notes. Replay shows Enter during Japanese composition and reopening after an interrupted draft.')
   for arm in ['control','nudge']:
    f=out/(key+'-'+arm+'.html');meta=matches(f)
    assert meta['arm']==arm and meta['model']==model
    pics=pair(f);row['apps'].append(compare.app(f));row['tests'].append({k:x[1] for k,x in pics.items()});row['samples'].append({k:base64.b64encode(x[0].read_bytes()).decode() for k,x in pics.items()})
   rows.append(row)
 import inspect
 source=inspect.getsource(compare.build).replace('404-Review-v1','407-Review-v1').replace('Round 404 · Knuckle','Round 407 · Knuckle typing').replace('round404.csv','round407.csv')
 exec(source,vars(compare))
 compare.build(rows)
