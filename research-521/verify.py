from pathlib import Path
import hashlib,json
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
rows=[]
for f in sorted(Path('../research-518/chat').glob('*-resize.json')):
 d=json.loads(f.read_text())
 assert d['2']['image']==sha(f.with_suffix('.2.jpg'))
 g=Path('repeat-'+f.name)
 if not g.exists():
  assert d['2']['bottomGap']<12
  continue
 r=json.loads(g.read_text())
 assert r['source']==d['source'] and r['layout'] and not r['errors']
 assert r['patch']==hashlib.sha256(Path('follow.js').read_text().encode()).hexdigest()
 assert r['sent']==[True,1]
 assert all(r[k]==[True,True,0] for k in ['0','1','2','3','second'])
 for k,selection in [('manual',[117,117]),('selection',[2,6]),('earlier',[4,4])]:
  assert r[k][:3]==[0,*selection] and r[k][3]>0
 rows.append([f.stem,d['2']['bottomGap'],r['unchanged'],sha(g.with_suffix('.2.jpg'))])
assert len(rows)==7
print(len(rows),sum(item[2] for item in rows))
Path('verified.json').write_text(json.dumps(rows,indent=2))
