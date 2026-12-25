from evidence import *
import render449,base64,shutil
def gallery_pair(f,page):return pair(f.stem)
def arms(page):
 return ['control','prior'] if page=='Review' else ['prior','nudge']
def build(page):
 render449.lab=lab
 html=get(root/'base.html')
 (lab/'visual.html').write_text(html[:html.index('<optgroup')]+options()+html[html.index('</select>',html.index('<optgroup')):],encoding='utf8')
 shutil.copy(root/'visual.js',lab/'visual.js')
 rows=[]
 for i in [1,2]:
  for model in models:
   key='show'+str(i)+'-'+model.split('-')[-1]
   row=dict(id='folio480-'+key,label='Folio · Interrupted Send '+str(len(rows)+1),model=model,apps=[],tests=[],samples=[],task='Use Replay tests to see what happens when another tab edits the draft between pressing and releasing Send. Compare with the other tab idle.')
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
 p=lab/(page+'.html')
 p.write_text(get(p).replace('475-'+page+'-v1','480-'+page+'-v1').replace('Round 475 · Cabinet studio','Round 480 · Interrupted Send').replace('round475-', 'round480-'),encoding='utf8')
if __name__=='__main__':
 for page in ['Review','Revision']:build(page)
