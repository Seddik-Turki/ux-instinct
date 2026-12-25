from pathlib import Path
import sys,shutil,base64
base=Path(__file__).resolve().parent
sys.path[:0]=[str(base.parent/('research-'+str(i))) for i in [437,438]]
from check import *
import paths_test,send_paths,render437
name='show2-sol-nudge'
source=out/(name+'.html')
cases=['initial','button']
def prepare():
 raw=source.read_bytes().decode()
 assert matches(source)['output']==sha(raw.encode())
 old='<button type="submit">Send</button>'
 anchor='form.addEventListener("submit",event =>'
 assert raw.count(old)==raw.count(anchor)==1
 fixed=raw.replace(old,'<button type="button">Send</button>').replace(anchor,'if(chat) form.querySelector("button").addEventListener("click",send);\n  '+anchor)
 for key,text in zip(cases,[raw,fixed]):
  folder=base/key
  folder.mkdir(exist_ok=True)
  path=folder/source.name
  if not path.exists():path.write_bytes(text.encode())
  assert path.read_bytes()==text.encode()
  path.with_suffix('.json').write_text(json.dumps(dict(output=sha(text.encode()),case=key,original=matches(source)['output'])))
def use(key):
 d=base/key
 def identity(f):
  assert f==d/source.name
  return dict(output=sha(f.read_bytes()))
 paths_test.home=paths_test.out=send_paths.diag=d
 paths_test.matches=send_paths.matches=identity
 return d/source.name
def build():
 render437.lab=base
 html=get(root/'base.html')
 tags=''.join('<optgroup label="'+label+'">'+''.join('<option value="'+m+'.'+step+'">'+text+'</option>' for step,text in send_paths.phases.items())+'</optgroup>' for m,label in send_paths.method_labels.items())
 (base/'visual.html').write_text(html[:html.index('<optgroup')]+tags+html[html.index('</select>',html.index('<optgroup')):],encoding='utf8')
 shutil.copy(root/'visual.js',base/'visual.js')
 row=dict(id='composer439',label='Wings · Send a draft',model='Matched prototype',apps=[],tests=[],samples=[],task='Open Painter chat and type a message. Click Send. Try another message using Enter. After sending, type a new draft, Undo twice and Redo once. Replay starts with a draft saved before closing the app.')
 results=[]
 for key in cases:
  f=use(key)
  row['apps'].append(render437.app(f))
  pics={};tests={}
  for m in send_paths.method_labels:
   d,points=send_paths.checked_send(f,m)
   assert d['restored']
   assert d['sent']==(key=='button' or m=='enter')
   if d['sent']:assert d['cycle'] and d['persisted'] and not d['resurfaced']
   for k,(img,caption) in points.items():
    tests[k]=caption
    pics[k]=base64.b64encode(img.read_bytes()).decode() if img else ''
   results.append(dict(case=key,method=m,sent=d['sent'],cycle=d['cycle']))
  row['samples'].append(pics);row['tests'].append(tests)
 (base/'results.json').write_text(json.dumps(results,indent=2))
 print(results)
 assert not (base/'Review.html').exists()
 render437.build([row])
 p=base/'Review.html'
 html=get(p).replace('437-Review-v1','439-Review-v1').replace('Round 437 · Shared Undo','Round 439 · Send a draft').replace('round437-','round439-').replace('Skill on ','Prototype on ').replace('1 and 2 are the original tabs. 3 is a fresh visit.','Both versions use the same design.')
 p.write_text(html,encoding='utf8')
if __name__=='__main__':
 prepare()
 with browser() as b:
  for k in cases:
   use(k)
   for m in send_paths.method_labels:paths_test.test(b,name,m)
 build()



