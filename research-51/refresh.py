"""Regenerate measured results only when new action records exist."""
import time,sys
from review import *
import report,conflict_review
def refresh():
 report.report()
 conflict_review.build()
 print('Published',len(read(root/'metrics.json')),'measured pairs',flush=True)
if __name__=='__main__':
 last=None
 while True:
  state=tuple(sorted((f.name,f.stat().st_mtime_ns) for f in root.glob('*-actions.json') if not f.name.startswith('before-')))
  if state!=last:
   try:refresh()
   except (json.JSONDecodeError,PermissionError):
    time.sleep(3)
    continue
   last=state
   seen=time.monotonic()
  if '--watch' not in sys.argv or len(read(root/'metrics.json'))==12:break
  if time.monotonic()-seen>580:sys.exit(24)
  time.sleep(8)
