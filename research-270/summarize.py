from study import *
import csv,math
def changed(r,step):
 return [j for j in range(3) if r[step][j]!=r['start'][j]]
rows=[]
for f in sorted(out.glob('*.html')):
 meta=read(f.with_suffix('.json'))
 assert meta['valid'] and meta['output']==sha(f.read_bytes())
 if not f.with_suffix('.camera').exists():continue
 def check(k,shift=False):
  file=(root/'shifts'/f.name if shift else f).with_suffix('.'+k)
  d=read(file)
  assert d['source']==meta['output'] and not d.get('errors') and not d.get('issue'),file
  for key in ['start','moved','preview','release','undo','redo','end']:
   if key in d:assert len(d[key])==3 and all(len(pair)==2 and all(math.isfinite(x) for x in pair) for pair in d[key]),file
  return d
 row=dict(name=f.stem,arm=meta['arm'])
 for k in ['canvas','list','tab','name']:
  r=check(k)
  row['caret' if k=='name' else k]=int(r['pass'])
  if k!='name':
   row[k+'Move']=int(r['picked'])
   if k=='tab':row['wrongTab']=int(r['reached'] and bool(changed(r,'moved')) and changed(r,'moved')!=[1])
 camera=check('camera')
 row['cameraLeak']=int(camera['changed'])
 for k,a,b,shift in [('resize','fixed','narrow',False),('still','steady','shift',True),('move','fixed','narrow',True),('twice','unshifted','twice',False)]:
  x,y=check(a,shift),check(b,shift)
  assert x['start']==y['start'] and x['preview']==y['preview'],(f,k)
  fields=['move0','move1','end'] if k=='twice' else ['release']
  last=fields[-1]
  valid=changed(x,'preview')==changed(y,'preview')==[1] and changed(x,last)==[1]
  cancel=valid and y[last]==y['start']
  stable=valid and changed(y,last)==[1] and all(math.dist(x[t][1],y[t][1])<=.15 for t in fields)
  row[k]=int(stable)
  row[k+'Cancel']=int(cancel)
  row[k+'History']=int(stable and y['undo']==y['start'] and y['redo']==y[last])
 fit=check('fit')
 assert len(fit['widths'])==7
 row['warnings']=sum(bool(w['crop'] or w['occluded'] or w['mixed']) for w in fit['widths'].values())
 rows.append(row)
for arm in ['control','nudge']:
 g=[r for r in rows if r['arm']==arm]
 print(arm,len(g),{k:sum(d[k] for d in g) for k in list(rows[0])[2:]})
if len(rows)==8:
 with open('summary.csv','w',newline='') as h:
  w=csv.DictWriter(h,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
