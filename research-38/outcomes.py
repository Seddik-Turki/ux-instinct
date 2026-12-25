"""Pair-level records. A pair is matched by app, draft, model and repeat."""
from review import *
import csv,collections
spec={'beacon':[('Offline send + other draft','delivery.success'),('Quoted draft survives room switch','reply.success')],
'margin':[('Target + immediate undo and redo','immediate.success'),('Duplicate phrase after autosave','saved.success'),('Failed save and recovery','interruption.success')],
'prism':[('Pick red holder','picking.holder.success'),('Pick blue lens after resize','picking.lens.success'),('Native F on and off','controls.fullscreen'),('Orbit without losing selection','controls.orbit'),('Hide and reassemble','controls.hide')]}
def outcome(f,w,key):
 if not f.exists():return '?'
 data=read(f).get(str(w),{})
 for k in key.split('.'):
  if not isinstance(data,dict) or data.get('errors'):return '?'
  data=data.get(k)
 return 'pass' if data is True else 'fail' if data is False else '?'
def main():
 audit={a['file'] for a in read(root/'audit.json') if a['verified']}
 rows=[]
 for item in read(root/'plan.json'):
  if ' control ' not in item:continue
  n,m,_,rep=item.split()
  base=f'{n}-{m.split("-")[-1]}-r{rep}'
  stems=[n+'-'+pilot.draftmodel(n)+'-draft',base+'-control',base+'-skill']
  if not all(s+'.html' in audit for s in stems):continue
  for label,key in spec[n]:
   row=[base,label]
   for w in (390,1280):
    row+=[outcome(root/(s+'-actions.json'),w,key) for s in stems]
   rows.append(row)
 with (root/'outcomes.csv').open('w',newline='',encoding='utf8') as f:
  wr=csv.writer(f)
  wr.writerow(['pair','task','draft390','control390','skill390','draft1280','control1280','skill1280'])
  wr.writerows(rows)
 for i in (3,6):print(i,collections.Counter((r[i],r[i+1]) for r in rows))
if __name__=='__main__':main()
