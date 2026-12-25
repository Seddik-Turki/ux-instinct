from picker import *
from browser import inspect
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for j in jobs():
  u=j['id']
  path=P('observed',u+'.json')
  if not path.exists():continue
  a=json.loads(read(path))
  if u=='xc30849526':
   P('initial/picker-timeout.json').write_bytes(P('picker',u+'.json').read_bytes())
   run_picker(b,j)
  if a['app'] in list(cases)[:3] and (a['errors'] or a['exercise']['draft']['signal']==None):
   P('initial',path.name).write_bytes(path.read_bytes())
   inspect(b,j)
 b.close()

