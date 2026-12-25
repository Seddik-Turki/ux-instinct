import sys
from pathlib import Path
sys.path.append(str(Path('../research-495').resolve()))
from trial import *
lab=Path.cwd()
sys.path.insert(0,str(lab))
import chat,typed,evidence,front_evidence,render449,base64
def gallery_pair(f,page):
 n=f.stem
 data=evidence.pair(n)|front_evidence.pair(n)|chat.inspect_case(f)[0]|typed.inspect_case(f)[0]
 for w in [390,680,1280]:
  pic=root/'survey'/f'{n}.{w}.jpg'
  assert sha(pic.read_bytes())==read(root/'survey'/f'{n}.json')[str(w)]['image']
  data['layout.'+str(w)]=pic,f'Opening view · {w} px'
  if w==1280:continue
  rec=read(root/'narrow'/f'{n}.{w}.json')
  for method,label in [('draft','Draft'),('result','Sent')]:
   pic=root/'narrow'/f'{n}.{w}.{method}.jpg'
   assert rec['source']==matches(f)['output'] and sha(pic.read_bytes())==rec[method]['image']
   data[f'long.{w}.{method}']=pic,f'Long message · {label} · {w} px'
 for k,label in [('Space','Space'),('Enter','Enter')]:
  rec=read(root/'keys'/f'{n}.{k}.json')
  pic=root/'keys'/f'{n}.{k}.jpg'
  assert rec['source']==matches(f)['output'] and sha(pic.read_bytes())==rec['image']
  data['key.'+k]=pic,f"{label} on Send · Copies {rec['count']}"
 return data
def extras():
 return '<optgroup label="Opening layouts">'+''.join(f'<option value="layout.{w}">{w} px</option>' for w in [390,680,1280])+'</optgroup><optgroup label="Long message">'+''.join(f'<option value="long.{w}.{stage}">{w} px · {stage}</option>' for w in [390,680] for stage in ['draft','result'])+'</optgroup><optgroup label="Send button">'+''.join(f'<option value="key.{k}">{k}</option>' for k in ['Space','Enter'])+'</optgroup>'
def arms(page):
 return ['control','prior']
def build(page):
 render449.lab=lab
 html=get(root/'base.html')
 (lab/'visual.html').write_text(html[:html.index('<optgroup')]+evidence.options()+front_evidence.options()+chat.options()+typed.options()+extras()+html[html.index('</select>',html.index('<optgroup')):],encoding='utf8')
 rows=[]
 for i in [1,2]:
  for model in models:
   key='show'+str(i)+'-'+model.split('-')[-1]
   row=dict(id='fold499-'+key,label='Switchboard · Pair '+str(len(rows)+1),model=model,apps=[],tests=[],samples=[],task='Judge the design first. Try sending a message, switching rooms and returning to a draft. Open Replay tests to see what happens when a second tab changes the draft during Send.')
   for arm in arms(page):
    f=out/(key+'-'+arm+'.html')
    assert matches(f)['arm']==arm
    pics=gallery_pair(f,page)
    row['apps'].append(render449.app(f))
    row['tests'].append({k:t for k,(img,t) in pics.items()})
    row['samples'].append({k:base64.b64encode(img.read_bytes()).decode() if img else '' for k,(img,t) in pics.items()})
   rows.append(row)
 assert not (lab/(page+'.html')).exists()
 render449.build(rows,page)
if __name__=='__main__':
 build('Review')
