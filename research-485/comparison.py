from motion import *
sys.path.insert(0,str(lab))
import render449,base64
from score import inspect_case
def gallery_pair(f,page):
 return {k:v for rev in [False,True] for m in modes for k,v in inspect_case(f,m,rev)[0].items()}
def arms(page):
 return ['control','nudge'] if page=='Review' else ['prior','nudge']
def build(page):
 render449.lab=lab
 html=get(lab/'base.html')
 opts=''.join('<optgroup label="'+label+ending+'">'+''.join(f'<option value="{pre}{m}.{k}">{title}</option>' for k,title in [(k,titles[k]) for k in order(m)])+'</optgroup>' for pre,ending in [('', ' · Close notes first'),('rev-', ' · Close wall first')] for m,label in modes.items())
 (lab/'visual.html').write_text(html[:html.index('<optgroup')]+opts+html[html.index('</select>',html.index('<optgroup')):],encoding='utf8')
 rows=[]
 for i in [1,2]:
  for model in models:
   key='show'+str(i)+'-'+model.split('-')[-1]
   row=dict(id='fold485-'+key,label='Editing across tabs · Pair '+str(len(rows)+1),model=model,apps=[],tests=[],samples=[],task='Edit the wall text. Use Link tab to change the production notes in another tab. Try Undo and Redo back in the wall text. Open Replay tests to see both orders.')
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


