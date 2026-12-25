from pathlib import Path
import json,gzip,hashlib,re,sys
root=Path(__file__).resolve().parent
pages=json.loads((root/'pages.local.json').read_text(encoding='utf8'))
def read(i):
 p=pages[i]
 with gzip.open(root.parent/'collection/raw'/p['family']/p['file']) as f:
  raw=next(line for n,line in enumerate(f) if n==p['row'])
 assert hashlib.sha256(raw).hexdigest()==p['digest']
 item=json.loads(raw)
 assert item['url']==p['url']
 return re.sub(r'\s+',' ',re.sub(r'<[^>]*>|[\x60*]',' ',item['text']))
if __name__=='__main__':
 for k in sys.argv[1:]:
  i=int(k)
  text=read(i)
  print(i,pages[i]['path'][-65:])
  pat='pointercancel|touchcancel|lostpointercapture|pointer capture|cancel.{0,15}drag|cancel.{0,15}gesture' if i>=55 else 'draft sync|sync.{0,12}draft|global draft|other devices|draft messages|restore|reject the|undo edits|accept or reject'
  print([text[max(0,m.start()-40):m.end()+90] for m in list(re.finditer(pat,text,re.I))[:2]])
