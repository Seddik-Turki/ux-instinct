from shader import *
import render449,base64,shutil
base=lab
names={'run':'Fixture'}
labels=dict(start='Open',step='Nudge slider',orbit='Drag to orbit',reopen='Reopen')
def steps(mode):return list(labels)
def pair(case):
 res={}
 for i in (1,2):
  f=version(case);path=f.parent/f'run{i}.json';r=read(path)
  assert r['source']==sha(f.read_bytes()) and r['support']
  for k in labels:
   v=r[k];img=path.with_suffix('.'+k+'.jpg')
   assert sha(img.read_bytes())==v['image'] and v['error']==(case=='original')
   res[f'run{i}.'+k]=img,('Error displayed' if v['error'] else 'No error displayed')+f' | Left · {v["angles"][0]:g}° | Right · {v["angles"][1]:g}°'
 return res
def audit():
 for case in cases:assert len(pair(case))==8
