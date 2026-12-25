import sys
from pathlib import Path
sys.path.append(str(Path(__file__).resolve().parents[1]/'research-488'))
from check import *
from scoring import *
import render449,base64
def gallery_pair(f,page):
 return inspect(f,'escape')[0]|inspect(f,'away')[0]
def arms(page):
 return ['control','prior']
def build(page):
 render449.lab=Path(__file__).resolve().parent
 html=get(root/'base.html')
 screen=''
 for m,label in modes.items():
  screen+='<optgroup label="'+label+'">'+''.join(f'<option value="{m}.{k}">{stages[k]}</option>' for k in stages)+'</optgroup>'
 (lab/'visual.html').write_text(html[:html.index('<optgroup')]+screen+html[html.index('</select>',html.index('<optgroup')):],encoding='utf8')
 rows=[]
 for i in [1,2]:
  for model in models:
   key='show'+str(i)+'-'+model.split('-')[-1]
   row=dict(id='fold500-'+key,label='Leafpress · Pair '+str(len(rows)+1),model=model,apps=[],tests=[],samples=[],task='Judge the opening design first. Move the second flap with the arrow keys and undo it. Drag the first flap, press Escape and release. Can you still redo the earlier edit?')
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
 p=lab/'Review.html'
 p.write_text(get(p).replace('488-Review-v1','500-Review-v1').replace('Round 488 · Print studio','Round 500 · Cancel a drag').replace('round488-Review.csv','round500-Review.csv'),encoding='utf8')
if __name__=='__main__':
 build('Review')
