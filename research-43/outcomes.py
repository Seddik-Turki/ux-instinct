"""Pair-level records. A pair is matched by app, draft, model and repeat."""
from review import *
import csv,collections
spec={'wing':[('Enter and modified send','keys.success'),('Offline queue and second draft','delivery.success'),('Preserve quote and text','reply.success')],
'liner':[('Accept, undo and redo','immediate.success'),('Failed write and retry','interruption.success'),('Competing tabs · 1280 only','competing.success')],
'kinetic':[('Snare tap','picking.snare.success'),('Tom after orbit and resize','picking.tom.success'),('Orbit and fit','controls.success'),('Fullscreen F twice','fullscreen.success'),('Cancel touch drag','cancel.success')]}
def outcome(f,w,key):
 if key=='competing.success' and w==390:return 'n/a'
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
  if not all(s+'.html' in audit and (root/(s+'-actions.json')).exists() and all((out/(s+str(w)+'.png')).exists() for w in (390,1280)) for s in stems):continue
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
