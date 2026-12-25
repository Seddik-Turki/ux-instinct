import modifier,evidence
from evidence import *
import render449,base64,shutil
lab=Path(__file__).resolve().parent
def gallery_pair(f,page):
 broken=f.stem in read(root/'failures.json')
 return evidence.pair(f,broken)|modifier.pair2(f,broken)
def build(page):
 render449.lab=lab
 html=get(root/'base.html')
 (lab/'visual.html').write_text(html[:html.index('<optgroup')]+evidence.options()+modifier.options()+html[html.index('</select>',html.index('<optgroup')):],encoding='utf8')
 shutil.copy(root/'visual.js',lab/'visual.js')
 rows=[]
 for i in [1,2]:
  for model in models:
   key='show'+str(i)+'-'+model.split('-')[-1]
   row=dict(id='undo466-'+key,label='Beamroom · Scroll during drag '+str(len(rows)+1),model=model,apps=[],tests=[],samples=[],task='Grab one door and rotate it. Scroll down while holding it, then move one pixel. Press Escape and release. In Replay tests compare a steady grip with the same grip interrupted by a wheel movement.')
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
 s=get(p).replace('462-'+page+'-v1','466-'+page+'-v1').replace('Round 462 · Stage lighting','Round 466 · Scroll during drag').replace('round462-','round466-').replace('1 and 2 are the original tabs. 3 is a fresh visit.','Scroll is page offset. Modifier tests record whether the app cancelled the browser default.')
 p.write_text(s,encoding='utf8')
if __name__=='__main__':
 for page in ['Review','Revision']:build(page)




