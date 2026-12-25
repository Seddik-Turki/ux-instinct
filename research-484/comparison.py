from motion import *
sys.path.insert(0,str(lab))
import render449,base64
from score import inspect_case
def gallery_pair(f,page):
 return {k:v for m in modes for k,v in inspect_case(f,m)[0].items()}
def arms(page):
 return ['control','nudge'] if page=='Review' else ['prior','nudge']
def build(page):
 render449.lab=lab
 html=get(lab/'base.html')
 opts=''.join('<optgroup label="'+label+'">'+''.join(f'<option value="{m}.{k}">{title}</option>' for k,title in stages.items())+'</optgroup>' for m,label in modes.items())
 (lab/'visual.html').write_text(html[:html.index('<optgroup')]+opts+html[html.index('</select>',html.index('<optgroup')):],encoding='utf8')
 rows=[]
 for i in [1,2]:
  for model in models:
   key='show'+str(i)+'-'+model.split('-')[-1]
   row=dict(id='fold484-'+key,label='Panel history · Pair '+str(len(rows)+1),model=model,apps=[],tests=[],samples=[],task='Focus the left fold slider. Hold Right, release, then try Undo and Redo. Use Replay tests to see what happens when another tab also changes the right panel.')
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
 for page in ['Review','Revision']:build(page)
