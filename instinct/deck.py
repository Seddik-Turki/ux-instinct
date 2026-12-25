from harness import pagecode
from pathlib import Path as P
from generate import jobs,cases,verify
import random,json
def mapping():
 pairs={}
 for j,_ in jobs():
  pair='|'.join(map(str,[j['app'],j['model'],j['rep']]))
  pairs.setdefault(pair,[]).append(dict(id=j['id'],arm=j['arm']))
 rng=random.Random(28609)
 for items in pairs.values():rng.shuffle(items)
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
