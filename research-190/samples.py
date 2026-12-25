from common import *
def samples(f):
 result={}
 for mode in ['front','top']:
  r=read(Path(f.stem+'.'+mode))
  assert not r.get('issue') and not r['errors'] and r['source']==matches(f)['output'],(f.stem,mode,r.get('issue'))
  rows=[]
  for i,step in enumerate(r['steps']):
   a=step['xy']
   b=r['steps'][max(i-1,0)]['xy']
   x,y=a[0]-b[0],a[1]-b[1]
   label=('Right' if x>0 else 'Left') if abs(x)>abs(y) else ('Down' if y>0 else 'Up')
   if max(abs(x),abs(y))<4:label='Still'
   if not r['view']:label='View unchanged'
   rows.append([label if i or not r['view'] else 'Start',str(x)+', '+str(y),', '.join(format(z,'.2f') for z in step['values'][1])])
  result[mode]=rows
 return result
