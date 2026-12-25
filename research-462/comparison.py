import evidence
from evidence import *
import render449,base64,shutil
lab=Path(__file__).resolve().parent
def gallery_pair(f,page):
 return evidence.pair(f,f.stem in read(root/'failures.json'))
def build(page):
 render449.lab=lab
 html=get(root/'base.html')
 (lab/'visual.html').write_text(html[:html.index('<optgroup')]+evidence.options()+html[html.index('</select>',html.index('<optgroup')):],encoding='utf8')
 if root!=lab:shutil.copy(root/'visual.js',lab/'visual.js')
 rows=[]
 for i in [1,2]:
  for model in models:
   key='show'+str(i)+'-'+model.split('-')[-1]
   row=dict(id='undo462-'+key,label='Beamroom · Lighting desk '+str(len(rows)+1),model=model,apps=[],tests=[],samples=[],task='Judge the layout first. Click the lens and use the wheel. Drag a door, press Escape before release, then try the arrows. Edit the plan and send a message. Replay tests include writing and recovery.')
   for arm in [('control' if page=='Review' else 'prior'),'nudge']:
    f=out/(key+'-'+arm+'.html')
    assert matches(f)['arm']==arm
    pics=gallery_pair(f,page)
    row['apps'].append(render449.app(f))
    row['tests'].append({k:t for k,(img,t) in pics.items()})
    row['samples'].append({k:base64.b64encode(img.read_bytes()).decode() if img else '' for k,(img,t) in pics.items()})
   rows.append(row)
 p=lab/(page+'.html')
 assert not p.exists()
 render449.build(rows,page)
 s=get(p).replace('449-'+page+'-v1','462-'+page+'-v1').replace('Round 449 · Folding screens','Round 462 · Wheel zoom').replace('round449-','round462-').replace('1 and 2 are the original tabs. 3 is a fresh visit.','Viewer change is relative to a stationary frame. Storage markers include history.')
 p.write_text(s,encoding='utf8')
if __name__=='__main__':
 for page in ['Review','Revision']:build(page)




