import evidence
from evidence import *
import render449,base64,shutil
lab=Path(__file__).resolve().parent
def gallery_pair(f,page):
 broken=f.stem in read(root/'failures.json')
 return evidence.pair(f,broken)
def build(page):
 render449.lab=lab
 html=get(root/'base.html')
 (lab/'visual.html').write_text(html[:html.index('<optgroup')]+evidence.options()+html[html.index('</select>',html.index('<optgroup')):],encoding='utf8')
 shutil.copy(root/'visual.js',lab/'visual.js')
 rows=[]
 for i in [1,2]:
  for model in models:
   key='show'+str(i)+'-'+model.split('-')[-1]
   row=dict(id='undo471-'+key,label='Beamroom · Selection after switching tabs '+str(len(rows)+1),model=model,apps=[],tests=[],samples=[],task='Select text in the plan. Use Link tab to type a draft in a second view. Return and type without clicking the editor. Try undo and redo.')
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
 s=get(p).replace('462-'+page+'-v1','471-'+page+'-v1').replace('Round 462 · Stage lighting','Round 471 · Selection after switching tabs').replace('round462-','round471-')
 p.write_text(s,encoding='utf8')
if __name__=='__main__':
 for page in ['Review','Revision']:build(page)




