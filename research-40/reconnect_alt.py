"""Supplemental. Close every page and verify intentional identical sends stay distinct."""
from beacon_alt import *
def cold(tab,r,w):
 a=tab()
 room(a,'Newsroom')
 online(a,False)
 for _ in range(2):send(a,'Twin 106')
 room(a,'Outbox')
 r['before']=feed(a).inner_text().count('Twin 106')
 a.close()
 a=tab()
 room(a,'Outbox')
 r['reopened']=feed(a).inner_text().count('Twin 106')
 for state in [True,False,True]:online(a,state)
 a.wait_for_timeout(1300)
 room(a,'Newsroom')
 r['copies']=feed(a).inner_text().count('Twin 106')
 room(a,'Outbox')
 rows=feed(a).inner_text()
 r['outbox_mentions']=rows.count('Twin 106')
 r['marked_done']=len(re.findall(r'\b(?:done|sent|delivered|completed)\b',rows,re.I))
 r['pending_indicator']=a.locator('#count').first.inner_text() if a.locator('#count').count() else None
 a.close()
 c=tab()
 room(c,'Newsroom')
 r['after_reload']=feed(c).inner_text().count('Twin 106')
 r['success']=all(r[k]==2 for k in ['before','reopened','copies','after_reload'])
if __name__=='__main__':
 import sys
 from playwright.sync_api import sync_playwright
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='msedge')
  for f in sorted(out.glob('beacon-*.html')):
   if not f.with_suffix('.json').exists() or len(sys.argv)>1 and not any(x in f.stem for x in sys.argv[1:]):continue
   with application(b,f,1280) as (tab,errors):
    r={'errors':errors}
    try:cold(tab,r,1280)
    except Exception as e:r['unclear']=str(e)[:110]
    print(f.stem,r,flush=True)
    (root/(f.stem+'-cold.json')).write_text(json.dumps(r,indent=2))
  b.close()
