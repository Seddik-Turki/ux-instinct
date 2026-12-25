from replay import *
import evidence,render449,base64,shutil
def samples(name):
 f=version(name)
 assert matches(f)['parent']==matches(origin)['output']
 assert f.read_bytes()==(origin.read_bytes() if name=='original' else patch(get(origin)).encode())
 evidence.source=lambda n:f
 evidence.folder=records(name)
 data={}
 for m in modes:
  for i in [1,2]:
   pics,row=evidence.inspect_case(key,m,i)
   assert row['shared'] and row['up'] and row['click'] and not row['errors']
   assert not row['early'] and row['returned']
   if m=='change':assert row['remote']
   data.update(pics)
 return data
def build():
 render449.lab=base
 html=get(root/'base.html')
 (base/'visual.html').write_text(html[:html.index('<optgroup')]+evidence.options()+html[html.index('</select>',html.index('<optgroup')):],encoding='utf8')
 shutil.copy(root/'visual.js',base/'visual.js')
 row=dict(id='send493',label='Leafpress · Retyped draft',model='Matched prototype',apps=[],tests=[],samples=[],task='Open Replay tests. The other tab replaces the draft, then types the original words again. Check which message reached the thread and which draft remains after reopening.')
 for name in ['original','guard']:
  data=samples(name)
  row['apps'].append(render449.app(version(name)))
  row['tests'].append({k:t for k,(img,t) in data.items()})
  row['samples'].append({k:base64.b64encode(img.read_bytes()).decode() for k,(img,t) in data.items()})
 p=base/'Review.html'
 assert not p.exists()
 render449.build([row])
 p.write_text(get(p).replace('488-Review-v1','493-Review-v1').replace('Round 488 · Print studio','Round 493 · Retyped draft').replace('round488-','round493-').replace('Skill on ','Prototype on '),encoding='utf8')
if __name__=='__main__':build()

