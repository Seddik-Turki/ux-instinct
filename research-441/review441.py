from grade441 import *
import render437,base64,shutil
names=dict(wait='Baseline · Wait',escape='Escape',switch='Leave the tab',competing='Edit the other panel')
labels=dict(start='Start',move='Fold left',undo='Undo',inherited='Second tab opens',drag='Drag again',away='Second tab',**{'return':'Return'},release='Release late',redo='Redo',reopen='Reopen')
def seq(m):
 return [k for k in labels if (m=='competing' or k not in ['away','inherited']) and (m!='wait' or k not in ['drag','return','release'])]
def pair(f):
 res={}
 for m in paths:
  grade(f.stem,m)
  t=load_trial(f.stem,m)
  for k in seq(m):
   key=m+'.'+k
   a,b=t[k]['angles']
   res[key]=(base/(f.stem+'.'+key+'.jpg'),f'Left {a:g}° · Right {b:g}°')
 return res
def build():
 assert not (base/'Review.html').exists()
 render437.lab=base
 html=get(root/'base.html')
 tags=''.join('<optgroup label="'+label+'">'+''.join('<option value="'+m+'.'+step+'">'+labels[step]+'</option>' for step in seq(m))+'</optgroup>' for m,label in names.items())
 (base/'visual.html').write_text(html[:html.index('<optgroup')]+tags+html[html.index('</select>',html.index('<optgroup')):],encoding='utf8')
 shutil.copy(root/'visual.js',base/'visual.js')
 rows=[]
 for i in [1,2]:
  for model in models:
   key=f'show{i}-'+model.split('-')[-1]
   row=dict(id='carry441-'+key,label='Wings · Interrupted Redo '+str(len(rows)+1),model=model,apps=[],tests=[],samples=[],task='Drag the left panel, release, then press Ctrl+Z. Drag it again and press Escape before releasing. Does Ctrl+Shift+Z recover the original move? Try switching tabs during the second drag. In Replay, the second tab also folds the right panel.')
   for arm in ['prior','nudge']:
    f=out/(key+'-'+arm+'.html');info=matches(f)
    assert info['model']==model and info['arm']==arm
    pics=pair(f);row['apps'].append(render437.app(f))
    row['tests'].append({k:x[1] for k,x in pics.items()});row['samples'].append({k:base64.b64encode(x[0].read_bytes()).decode() for k,x in pics.items()})
   rows.append(row)
 render437.build(rows)
 p=base/'Review.html'
 html=get(p).replace('437-Review-v1','441-Review-v1').replace('Round 437 · Shared Undo','Round 441 · Interrupted Redo').replace('round437-','round441-').replace('Skill on ','Revised guidance on ').replace('1 and 2 are the original tabs. 3 is a fresh visit.','The baseline has no second drag.')
 p.write_text(html,encoding='utf8')
if __name__=='__main__':build()
