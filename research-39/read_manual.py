from discover import *
def load(i):
 h=json.loads((root/'index.local.json').read_text(encoding='utf8'))[i]
 with gzip.open(root.parent/'collection/raw'/h['family']/h['file']) as stream:
  raw=next(line for n,line in enumerate(stream) if n==h['row'])
 assert hashlib.sha256(raw).hexdigest()==h['digest']
 r=json.loads(raw)
 assert h['url']==r['url']
 return h['url'],norm(r['text'])
if __name__=='__main__':
 for item in sys.argv[1:]:
  i,k=item.split(':')
  url,text=load(int(i))
  print(i,url)
  print([text[max(0,m.start()-28):m.end()+52] for m in patterns[k].finditer(text)][:3])
