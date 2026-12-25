from interrupt import *
def data(f,k):
 d=read(lab/(f.stem+'.'+k+'.json'))
 assert d['source']==matches(f)['output'] and not d['errors'] and not d.get('issue'),(f,k,d.get('issue'))
 return d
def describe(f):
 d=data(f,'drag')
 u=data(f,'undo')
 assert change(d['start'],d['held'],1)
 assert u['full']==['Fir 184 '+u['initial'][0],'Oak 392'+u['initial'][1]]
 values={}
 for step,key in [('held','held'),('focus','tab'),('drop','drop')]:
  x,z=d[key][1]
  target=d['target']
  where=target[2] or target[1] or target[0].lower()
  suffix={'held':'Pointer held','focus':'Focus on '+where,'drop':'After reload, '+('column moved' if d['persistedWrong'] else 'original position')}[step]
  values[step]=f'Blue column at X {x:g}, Z {z:g} m. {suffix}.'
 for step,key in [('written','full'),('undo','undo'),('redo','redo')]:
  a,b=u[key]
  def status(x,i):return 'present' if x==u['full'][i] else 'absent' if x==u['initial'][i] else 'changed'
  values[step]=f'Script edit {status(a,0)}. Chat draft {status(b,1)}.'
 return values
if __name__=='__main__':
 rows=[]
 for f in sorted(out.glob('show*.html')):
  d=data(f,'drag');u=data(f,'undo')
  row=dict(build=f.stem,field=d['typedTarget'],safe=d['safe'],restored=d['tab']==d['start'],reload=not d['persistedWrong'],isolated=u['isolated'],roundtrip=u['roundtrip'],wrong=u['otherChanged'],scene=u['sceneSafe'])
  rows.append(row)
  print(f.stem,[int(x) for x in list(row.values())[1:]])
 with open('results.csv','w',newline='') as h:
  w=csv.DictWriter(h,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
