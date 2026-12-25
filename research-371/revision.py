from pathlib import Path
import sys,textwrap
sys.path.insert(0,str(Path('../research-370').resolve()))
from compare import *
from limits_report import samples,prior,stages
def source(name,j):
 return (prior if j==0 else root)/'outputs'/(name+'-nudge.html')
def pair(f):
 v=matches(f)
 assert v['hint']==get(f.parent.parent/'revised.txt').strip()
 assert v['valid'] and not v['traces']
 pics=samples(f)
 for w in [320,390,600,768,1280]:pics[str(w)]=(f.with_suffix('.'+str(w)+'.jpg'),'')
 return pics
def build():
 rows=[]
 for i in [1,2]:
  for model in models:
   name='show'+str(i)+'-'+model.split('-')[-1]
   images=[];texts=[];apps=[]
   for j in [0,1]:
    f=source(name,j)
    assert matches(f)['model']==model
    pics=pair(f)
    apps.append(app(f))
    texts.append({k:x[1] for k,x in pics.items()})
    images.append({k:base64.b64encode(x[0].read_bytes()).decode() for k,x in pics.items()})
   rows.append(dict(id='stop371-'+name,label='Door stops · Pair '+str(len(rows)+1),model=model,apps=apps,tests=texts,samples=images,task='Open the blue door a little. Drag it shut and keep going, then retrace your path before releasing. Use Replay tests to compare the start and finish.'))
 html=get(root/'visual.html')
 html=html[:html.index('<optgroup')]+html[html.index('<optgroup'):html.index('<optgroup label="Door swing">')].replace('limit.','')+html[html.rindex('<optgroup'):]
 Path('visual.html').write_text(html,encoding='utf8')
 Path('visual.js').write_text(get(root/'visual.js'),encoding='utf8')
 s=get(root/'compare.py')
 s=s[s.index(" s=get(root.parent/"):s.index("if __name__")].replace('370','371').replace('Foldline follow-up','Foldline revisions').replace('Replay shows native browser captures.','Both versions use the skill. Each was generated independently. Replay shows native browser captures.').replace(' s=responsive(s)'," s=s.replace('Skill on ','2.17.93 on ').replace('model,skill,','model,revision_93,')\n s=responsive(s)")
 exec(textwrap.dedent(s))
if __name__=='__main__':build()
