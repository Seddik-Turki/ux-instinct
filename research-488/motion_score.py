from motion import *
def inspect_case(f,m):
 n=f.stem;path=folder/f'{n}.{m}.json';r=read(path)
 meta=matches(f)
 assert r['source']==meta['output'] and m==r['mode']
 assert r['keys'][:4]==[[k,'ArrowRight',repeat,True,False] for k,repeat in [('keydown',False),('keydown',True),('keydown',True),('keyup',False)]]
 assert [[e[1],e[3],e[4]] for e in r['keys'][4:] if e[0]=='keydown']==[[k,True,False] for k in ['Control','z','Control','Shift','z']]
 if m=='peer':
  assert ['keydown','ArrowRight',False,True,False] in r['otherKeys']
  assert [e[-1] for e in r['keys'] if e[0]=='visibilitychange']==[True,False]
 pics={}
 for k in stages:
  p=path.with_suffix('.'+k+'.jpg')
  assert r[k]['active'] and sha(p.read_bytes())==r[k]['image']
  x,y=r[k]['angles']
  pics[m+'.'+k]=p,f'Left {x:g}° · Right {y:g}°'
 a=lambda k:r[k]['angles']
 l,h=a('start');x,y=a('commit');u,v=a('right')
 row=dict(app=n,arm=meta['arm'],mode=m,errors=len(r['errors']),focus=r['return']['focus'],move=x!=l and y==h and a('hold')==a('commit'),second=(m=='solo' or (r['before']==[x,h] and u==x and v!=h)),sync=a('return')==[x,v],undo=a('undo')==[l,v],redo=a('undo')==[l,v] and a('redo')==[x,v],saved=a('reopen')==[x,v],keptRight=all(a(k)[1]==v for k in ['return','undo','redo','reopen']))
 row['complete']=all(list(row.values())[4:]) and not row['errors']
 return pics,row
if __name__=='__main__':
 rows=[inspect_case(out/(n+'.html'),m)[1] for n in cfg for m in modes if (folder/f'{n}.{m}.json').exists()]
 print(len(rows))
 for arm in ['control','prior','nudge']:
  for m in modes:
   group=[r for r in rows if r['arm']==arm and r['mode']==m]
   if group:print(arm,m,len(group),{k:sum(r[k] for r in group) for k in list(group[0])[3:]})
 if len(rows)==24:
  with open('motion_score.csv','w',newline='') as g:
   w=csv.DictWriter(g,fieldnames=rows[0]);w.writeheader();w.writerows(rows)

