from pathlib import Path as P
from generate import jobs,cases,verify
from corrected_checks import pagecode as fresh
import random,json,hashlib
previous=json.loads(P('prior/manifest.json').read_text())
def pagecode(uid):
 if int(uid[-3:])>=100:return fresh(uid)
 raw=P('prior',uid+'.html').read_bytes()
 assert hashlib.sha256(raw).hexdigest()==next(r['sha'] for r in previous if r['id']==uid)
 # Reuse exactly the same wrapper for old and new clients.
 from re import search,sub,I
 doc=raw.decode()
 head="""<meta charset="utf-8"><meta http-equiv="Content-Security-Policy" content="default-src 'none'; script-src 'unsafe-inline'; style-src 'unsafe-inline'; img-src data: blob:; font-src data:; connect-src 'none'; form-action 'none'; base-uri 'none'"><script>"""+P('runtime.js').read_text(encoding='utf-8-sig')+'</script>'
 tag=search(r'<head(?:\s[^>]*)?>',doc,I)
 if tag:return doc[:tag.end()]+head+doc[tag.end():]
 return '<!doctype html>'+head+sub(r'<!doctype html>','',doc,flags=I)
def mapping():
 pairs={}
 def key(r):return '|'.join(map(str,[r['app'],r['model'],r['rep']]))
 for j,_ in jobs():
  row=dict(id=j['id'],arm=j['arm'])
  pairs.setdefault('base|'+key(j),[]).append(row)
  if j['arm']=='skill':pairs['upgrade|'+key(j)]=[row]
 for j in previous:
  pairs['upgrade|'+key(j)].append(dict(id=j['id'],arm='previous'))
 rng=random.Random(31072)
 for items in pairs.values():
  assert len(items)==2
  rng.shuffle(items)
 return pairs
def safe(x):return json.dumps(x).replace('<',r'\u003c')
def render(ports=None):
 pairs=mapping()
 pages={}
 if not ports:
  offline=P('offline.js').read_text(encoding='utf-8-sig')
  for pair in pairs.values():
   for row in pair:
    uid=row['id']
    pages[uid]=pagecode(uid).replace('<script>','<script>'+offline+'\n',1)
 return P('shell.html').read_text(encoding='utf-8-sig').replace('PAIRS_HERE',safe(pairs)).replace('BRIEFS_HERE',safe({k:v[0] for k,v in cases.items()})).replace('PORTS_HERE',safe(ports)).replace('PAGES_HERE',safe(pages))
if __name__=='__main__':
 verify()
 P('Compare.html').write_text(render(),encoding='utf8')
