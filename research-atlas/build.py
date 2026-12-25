from pathlib import Path
import json, collections, re, zipfile, os
from urllib.parse import urlsplit,parse_qs
os.chdir(Path(__file__).parent)
def read(p): return Path(p).read_text(encoding='utf-8-sig')
def load(p): return json.loads(read(p))
base={r['id']:r['text'] for r in load('../principles/release/package/library.json')}
assert len(base)==57
tiers=['Video frame','Figure','Source text','Description','Lead']
sources=['interaction','commerce','access','workflows','global','ethics']
data={}
def canonical(url):
 u=urlsplit(url)
 assert u.scheme in ('https','http') and u.hostname
 if 'youtube.com' in u.netloc or 'youtu.be' in u.netloc:
  vid=parse_qs(u.query).get('v',[u.path.split('/')[-1]])[0]
  assert re.fullmatch('[a-zA-Z0-9_-]{11}',vid),url
  return 'yt:'+vid
 return url.split('#')[0].rstrip('/')
for src in sources:
 if not Path(src+'.json').exists():continue
 for i,r in enumerate(load(src+'.json')):
  assert all(isinstance(r.get(k),str) for k in 'title author url level locator observation topic rule test exception'.split()),(src,i)
  assert '\ufffd' not in str(r)
  k=canonical(r['url'])
  isyt=k.startswith('yt:')
  tier={'frame':0,'visual':1,'text':2,'discovery':4}[r['level']]
  if isyt and tier==2 and re.search('description only|chapter list|youtube description|metadata|video description',r['locator'],re.I):tier=3
  if tier<4:assert all(r[f].strip() for f in ('rule','test','exception','observation','locator')),(src,i)
  if tier==4:r.update(rule='',test='',exception='')
  key=k if isyt else r['url']+' '+r['locator']
  if key in data and tiers.index(data[key]['tier'])<=tier:continue
  r.update(tier=tiers[tier],group=src,source=k,video=isyt,baseline=base.get(r['topic'],''),ref=src+'-'+str(i))
  data[key]=r
rows=sorted(data.values(),key=lambda x:tiers.index(x['tier']))
stats=collections.Counter(x['tier'] for x in rows)
stats.update(records=len(rows),sources=len(set(x['source'] for x in rows)),videos=sum(x['video'] for x in rows),topics=len(set(x['topic'] for x in rows if x['level']!='discovery')),tests=len(rows)-stats['Lead'])
print(dict(stats))
for r in rows:
 if r['video'] and r['tier']=='Source text': print(r['locator'][:62])
def write(n,s):Path(n).write_text(s,encoding='utf8')
write('catalog.json',json.dumps(rows,ensure_ascii=False,indent=1))
write('index.html',read('atlas.html').replace('__ROWS__',read('catalog.json').replace('<','\\u003c')).replace('__STATS__',json.dumps(stats)))
write('checks.md','# Interaction tests by topic\n\nEach case is a proposed check. A matching topic ID only indicates shared vocabulary with v2.2. No generated app has been scored here.\n\n'+'\n\n'.join('## '+k+'\n\n'+('\n\n'.join('### '+x['rule']+'\n\n'+x['test']+'\n\n**Boundary** — '+x['exception']+'\n\n['+x['author']+']('+x['url']+') · '+x['tier']+' · '+x['locator'] for x in rows if x['topic']==k and x['rule'])) for k in sorted(set(x['topic'] for x in rows if x['rule']))))
if Path('README.md').exists():
 with zipfile.ZipFile('UX-Instinct-Research.zip','w',zipfile.ZIP_DEFLATED) as z:
  for f in ['index.html','catalog.json','checks.md','README.md','lab.html','holdout.md']:z.write(f)
 with zipfile.ZipFile('UX-Instinct-Research.zip') as z:assert not z.testzip() and all(z.read(n)==Path(n).read_bytes() for n in z.namelist())

