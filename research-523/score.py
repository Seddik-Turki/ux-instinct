import hashlib,json,collections
from pathlib import Path
def sha(b):return hashlib.sha256(b).hexdigest()
assert sha(Path('ratings.txt').read_bytes())=='b6d955af33654cb014ad95a8ecf911d8a0aaec330c89bec0a8499ae4ab621446'
rows=json.load(open('manifest.json'))
ratings=Path('ratings.txt').read_text().splitlines()
groups=collections.defaultdict(dict)
arms=['control','prior','nudge']
for i,(r,t) in enumerate(zip(rows,ratings,strict=True),1):
 assert sha(Path(f'{i}.png').read_bytes())==r['preview']
 groups[r['n'],r['model'],r['run']][r['arm']]=(i,list(map(int,t[:3])))
assert len(groups)==12
for a in arms:
 print(a,[sum(v[a][1][i] for v in groups.values()) for i in range(3)])
for key,v in sorted(groups.items()):
 print(*key,*(str(v[a][0])+'='+str(sum(v[a][1])) for a in arms))
for a in arms[:2]:
 print('revised vs',a,collections.Counter((d>0)-(d<0) for d in [sum(v['nudge'][1])-sum(v[a][1]) for v in groups.values()]))
