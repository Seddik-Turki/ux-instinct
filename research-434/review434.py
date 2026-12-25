from score import *
import base64,render434
titles=dict(label='Description',chat='Chat draft',pose='Backrest')
def pair(f):
 result={}
 for m in modes:
  for u in ['undo','wait']:
   r=trace(f.stem,m,u)
   for step in steps:
    key='.'.join([m,u,step]);value=r[step]['value']
    if m=='pose':caption=f'Angle controls {value[0]:g}° · {value[1]:g}°'
    elif m=='label':
     caption=' · '.join(s+(' present' if s in value else ' absent') for s in ['Mint 71','Amber 82'])
    else:caption='Draft · '+(value or 'empty')
    result[key]=folder/(f.stem+'.'+key+'.jpg'),caption
 return result
def controls():
 html=get(root/'base.html')
 tags=''
 for m in modes:
  for u in ['undo','wait']:
   labels=['1 · Start','1 · First change','2 · Open','2 · Later change','1 · Return','1 · '+u.title(),'2 · Check','3 · Reopen']
   tags+='<optgroup label="'+titles[m]+' · '+u.title()+'">'+''.join('<option value="'+'.'.join([m,u,key])+'">'+tag+'</option>' for key,tag in zip(steps,labels,strict=True))+'</optgroup>'
 (here/'visual.html').write_text(html[:html.index('<optgroup')]+tags+html[html.index('</select>',html.index('<optgroup')):],encoding='utf8')
def build(page):
 assert not (here/(page+'.html')).exists()
 rows=[]
 for i in [1,2]:
  for model in models:
   key='show'+str(i)+'-'+model.split('-')[-1]
   row=dict(id='undo434-'+key,label='Poolside · Shared edits '+str(len(rows)+1),model=model,apps=[],tests=[],samples=[],task='Add Mint to the start of the description. Then open Link tab and add Amber at the end there. Return, focus the description and undo once. Does Amber survive? Try the same in chat or on a single backrest. Replay pairs each test with a version where you wait instead of undoing.')
   for arm in [('control' if page=='Review' else 'prior'),'nudge']:
    f=out/(key+'-'+arm+'.html')
    meta=matches(f)
    assert meta['arm']==arm and meta['model']==model
    pics=pair(f);row['apps'].append(render434.app(f))
    row['tests'].append({k:x[1] for k,x in pics.items()});row['samples'].append({k:base64.b64encode(x[0].read_bytes()).decode() for k,x in pics.items()})
   rows.append(row)
 render434.build(rows,page)
if __name__=='__main__':
 assert all(grade(n,m) for n in cfg for m in modes)
 controls();build('Review');build('Revision')
