from browser import *
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for j in jobs():
  path=P('observed',j['id']+'.json')
  if not path.exists():continue
  a=json.loads(read(path))
  if 'incomplete' in a or j['id'] in sys.argv or any(x['signal']==None and isinstance(x['proof'],str) and 'Timeout' in x['proof'] for x in a.get('exercise',{}).values()):
   P('initial').mkdir(exist_ok=True)
   if not P('initial',path.name).exists():P('initial',path.name).write_bytes(path.read_bytes())
   inspect(b,j)
 b.close()
