import resize
from resize import *
import render442,base64,shutil
lab=Path(__file__).resolve().parent
def gallery_pair(f,page):
 return resize.pair(f,f.stem in read(root/'failures.json'))
def build(page):
 render442.lab=lab
 html=get(root/'base.html')
 (lab/'visual.html').write_text(html[:html.index('<optgroup')]+resize.options()+html[html.index('</select>',html.index('<optgroup')):],encoding='utf8')
 shutil.copy(root/'visual.js',lab/'visual.js')
 rows=[]
 for i in [1,2]:
  for model in models:
   key='show'+str(i)+'-'+model.split('-')[-1]
   row=dict(id='undo450-'+key,label='Sunyard · Drag '+str(len(rows)+1),model=model,apps=[],tests=[],samples=[],task='Drag a solar panel, resize the window while holding it, then press Escape and release. In Replay tests compare a one-pixel movement after a resize with the same movement at a fixed width.')
   for arm in [('control' if page=='Review' else 'prior'),'nudge']:
    f=out/(key+'-'+arm+'.html')
    assert matches(f)['arm']==arm
    pics=gallery_pair(f,page)
    row['apps'].append(render442.app(f))
    row['tests'].append({k:t for k,(img,t) in pics.items()})
    row['samples'].append({k:base64.b64encode(img.read_bytes()).decode() if img else '' for k,(img,t) in pics.items()})
   rows.append(row)
 p=lab/(page+'.html')
 assert not p.exists()
 render442.build(rows,page)
 s=get(p).replace('442-'+page+'-v1','450-'+page+'-v1').replace('Round 442 · Recovered drafts','Round 450 · Resize during a drag').replace('round442-','round450-').replace('1 and 2 are the original tabs. 3 is a fresh visit.','The same movement runs with and without resizing.')
 p.write_text(s,encoding='utf8')
if __name__=='__main__':
 for page in ['Review','Revision']:build(page)
