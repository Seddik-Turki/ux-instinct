import audit as a
import trials as t
from audit import audit
from pathlib import Path
import audit as a
t.data=a.data=Path('repeat')
t.data.mkdir(exist_ok=True)
n='show1-sol-control'
with t.sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for m in ['upperwide','upperfixed']:
  t.trial(b,n,m)
  print(audit(n,m))

