from trial import *
sys.path.insert(0,str(lab))
import evidence,render449,base64
def gallery_pair(f,page):return evidence.pair(f.stem)
def arms(page):
 return ['control','nudge'] if page=='Review' else ['prior','nudge']
def build(page):
 render449.lab=lab
 html=get(root/'base.html')
 (lab/'visual.html').write_text(html[:html.index('<optgroup')]+evidence.options()+html[html.index('</select>',html.index('<optgroup')):],encoding='utf8')
 rows=[]
 for i in [1,2]:
  for model in models:
   key='show'+str(i)+'-'+model.split('-')[-1]
   row=dict(id='fold492-'+key,label='Same words · Pair '+str(len(rows)+1),model=model,apps=[],tests=[],samples=[],task='Compare Replay tests for a held Send. In one path tab 2 waits. In the other it replaces the draft and then types the original words again. Check the message count on release and on reopening.')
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
 p.write_text(get(p).replace('488-'+page+'-v1','492-'+page+'-v1').replace('Round 488 · Print studio','Round 492 · Same words').replace('round488-','round492-'),encoding='utf8')
if __name__=='__main__':
 for page in ['Review','Revision']:build(page)
