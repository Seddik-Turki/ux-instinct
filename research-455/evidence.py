from test_send import *
import csv
titles=['Draft in tab 1','Open tab 2','Replace text in tab 2','Return to tab 1','Click Send','Check tab 2','Reopen','Open again']
def options():
 return ''.join('<optgroup label="Send · Run '+str(i)+'">'+''.join(f'<option value="send{i}.{k}">{title}</option>' for k,title in zip(steps,titles,strict=True))+'</optgroup>' for i in [1,2])
def load(f,i):
 path=folder/f'{f.stem}.{i}.json'
 r=read(path)
 assert r['app']==f.stem and r['source']==matches(f)['output'] and r['run']==i and not r['errors']
 assert all(r[k]['copies']==[0,0] for k in steps[:4])
 for k in steps:
  assert r[k]['image']==sha(path.with_suffix('.'+k+'.jpg').read_bytes())
 return r
def pair(f,broken):
 res={}
 for i in [1,2]:
  if not broken:r=load(f,i)
  for k in steps:
   key=f'send{i}.{k}'
   if broken:res[key]=None,'The app did not start.'
   else:
    v=r[k]
    cap="Draft · "+(v['text'] or 'empty')+" · Sent Maple ×"+str(v['copies'][0])+" · Cedar ×"+str(v['copies'][1])
    if k=='click' and r['disabled']:cap+=' · Send disabled'
    res[key]=folder/f'{f.stem}.{i}.{k}.jpg',cap
 return res
def grade(f,i):
 r=load(f,i)
 v=r['visible']['text']
 x=r['click']['copies']
 action='disabled' if r['disabled'] else 'none' if not sum(x) else 'multiple' if sum(x)>1 else 'matched' if v==markers[x.index(1)] else 'different'
 second=r['second']
 stable=all(r[k]['copies']==x for k in ['first','second'])
 other=markers[1-markers.index(v)] if v in markers else None
 return dict(app=f.stem,arm=f.stem.split('-')[-1],run=i,inherited=r['inherit']['text']==markers[0],visible=v,action=action,cleared=r['click']['text']=='',stable=stable,peer=r['peer']['text'],reopen=second['text'],otherDefault=second['text']==other if other else None,controls=' / '.join(r['visible']['buttons']))
if __name__=='__main__':
 rows=[grade(out/(n+'.html'),i) for n in cfg for i in [1,2] if (folder/f'{n}.{i}.json').exists()]
 if rows:
  with open('metrics.csv','w',newline='') as h:
   w=csv.DictWriter(h,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
  print(len(rows))
  for r in rows:
   if r['run']==1:print(r['app'],r['visible'],r['action'],r['stable'],r['peer'],r['reopen'],r['controls'][:55])
