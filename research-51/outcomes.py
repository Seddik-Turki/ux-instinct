"""Pair-level records. A pair is matched by app, draft, model and repeat."""
from review import *
import csv,collections
spec={
 'relay':[('Reply after changing groups','reply.success'),('Queued send and other draft','delivery.success'),('Keyboard consistency and IME','keys.success')],
 'folio':[('Accept, undo and redo','immediate.success'),('Failed write and retry','interruption.success'),('Competing versions · desktop','competing.success')],
 'burr':[('Pick an exploded part','picking.success'),('Fit and narrow · desktop','resize.success'),('Interrupted orbit','cancel.success'),('Native fullscreen · desktop','fullscreen.success')]}
def outcome(f,w,key):
 if key in ('competing.success','resize.success','fullscreen.success') and w==390:return 'n/a'
 if not f.exists():return '?'
 data=read(f).get(str(w),{})
 if data.get('startup_failure') is True:return 'fail'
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
