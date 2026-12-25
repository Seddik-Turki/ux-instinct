"""Secondary reliability checks in new browser contexts. Never update primary observations."""
from preview import *
import csv
with sync_playwright() as pw, (root/'repeats.csv').open('w',newline='') as fh:
 b=pw.chromium.launch(channel='msedge')
 writer=csv.writer(fh)
 writer.writerow(['app','repeat','order','overlap','writes','both_saved','both_readable','primary_unchanged'])
 for i in range(1,4):
  for f in sorted(out.glob('liner-*-skill.html')):
   for reverse in [False,True]:
    with application(b,f,1280) as (tab,errors):
     r=record(tab,reverse)
     assert not errors
     visible=r['available']
     stable=not r['primary_changed']
     if 'sol-r1' in f.name or ('astra-r2' in f.name and r['control']=='button'):
      p=tab()
      other=preview(p)
      visible=[x or y for x,y in zip(r['initial'],other)]
      p.wait_for_timeout(1450)
      p.close()
      stable=stable and flags(value(edit(tab())))==r['initial']
     assert not errors
     writer.writerow([f.stem,i,'reverse' if reverse else 'forward',r['overlap'],r['writes'],all(r['present_in_store']),all(visible),stable])
     fh.flush()
 b.close()

