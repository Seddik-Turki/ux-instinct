from pathlib import Path
import json,csv,hashlib,itertools,sys
read=lambda f:json.loads(f.read_text(encoding='utf8'))
events=read(Path('calibration.json'))
def clean(seq):return [list(k) for k,g in itertools.groupby(tuple(x[:2]) for x in seq if x[0] in ['compositionstart','compositionend'])]
expected=clean(events[0])
assert expected==clean(events[1])==[['compositionstart',True],['compositionend',False]]
rows=[]
for n in [278,280]:
 for p in sorted(Path(str(n)).glob('*.json')):
  d=read(p)
  f=Path(f'../research-{n}/outputs')/(p.stem+'.html')
  assert d['source']==hashlib.sha256(f.read_bytes()).hexdigest()
  assert not d['errors'] and not d.get('issue'),(p,d.get('issue'))
  keys=['note','sent','draft']
  observed=all(d[k]['preedit'] and clean(d[k]['events'])==expected for k in keys)
  rows.append(dict(arm='control' if p.stem.endswith('control') else str(n),name=p.stem,calibrated=observed,strict=d['setup'],noteTemporary=d['note']['exposed'],chatTemporary=d['sent']['exposed'],nextTemporary=d['draft']['exposed'],protected=d['private'],confirmed=d['commit'],restored=d['restored'],cleared=d['cleared'],source=d['source']))
for a in ['control','278','280']:
 g=[r for r in rows if r['arm']==a]
 if g:print(a,len(g),{k:sum(r[k] for r in g) for k in list(g[0])[2:-1]})
if '--partial' not in sys.argv:
 assert len(rows)==len(set(r['source'] for r in rows))==12
 with open('report.csv','w',newline='') as h:
  w=csv.DictWriter(h,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
