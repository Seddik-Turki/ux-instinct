import json,base64
from pathlib import Path
lab=Path(__file__).resolve().parent
def recorded(name,source):
 folder=lab/'language'
 r=json.loads((folder/(name+'.json')).read_text())
 assert r['source']==source and not r.get('issue') and not r['errors'],(name,r.get('issue'))
 def img(k):
  f=folder/(name+'.'+k+'.png')
  if not f.exists():
   assert r.get('unsupported')
   return None
  return 'data:image/png;base64,'+base64.b64encode(f.read_bytes()).decode()
 return dict(draft=img('draft'),sent=img('sent'),again=r.get('reentered'),single=bool(r.get('unsupported')))

