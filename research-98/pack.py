from common import *
import revised
rows=[]
for k,m,a in plan+revised.plan:
 f=out/f"{k}-{m.split('-')[-1]}-{a}.html"
 meta=matches(f)
 assert meta['hint']==('' if a=='control' else get(root/('revised.txt' if a=='revised' else 'proposed.txt')).strip())
 d,bl,tc,tx,cam,desktop,phone=[read(f.with_suffix('.'+n)) for n in ['drag','blur','touch','text','camera','1280','390']]
 for t in [d,bl,tc,tx,cam,desktop,phone]:
  assert not t.get('issue'),(f.stem,t['issue'])
 row=dict(name=f.stem,arm=a,model=m,sha256=meta['output'],inputTokens=meta['usage'][0]['input_tokens'],hintChars=len(meta['hint']),checksLoaded=any(x['exit']==0 and x['checks'] for x in meta['traces']),clean=not any(t['errors'] for t in [d,bl,tc,tx,cam,desktop,phone]),widthOK=not desktop['overflow'] and not phone['overflow'])
 row.update({k:d.get(k,False) for k in ['drag','undo','redo','escape','branch']})
 row.update(blur=bl['safe'],touch=tc['safe'],touchMoved=tc['active'],text=tx['undo'] and tx['redo'])
 row.update({k:cam.get(k,False) for k in ['switch','cameraUndo','topDrag','bounds','returnView']})
 rows.append(row)
print('check',*list(rows[0])[8:])
for a in ['control','guided','revised']:
 group=[r for r in rows if r['arm']==a]
 print(a,*[sum(r[k] for r in group) for k in list(rows[0])[8:]],sum(r['inputTokens'] for r in group))
with open('checks.csv','w',newline='') as fp:
 w=csv.DictWriter(fp,fieldnames=rows[0])
 w.writeheader()
 w.writerows(rows)
if Path('README.md').exists():
 with zipfile.ZipFile('Soundcheck-98.zip','w',zipfile.ZIP_DEFLATED) as z:
  for n in ['README.md','Frozen.html','Review.html','Revision.html','qaFrozen.json','qaReview.json','qaRevision.json','protocol.md','brief.txt','proposed.txt','revised.txt','freeze.json','followup.json','checks.csv','routing.json','unit.log','coverage.log','install.log','UX-Instinct-v2.17.7-candidate.zip','probe.py','camera.py','scout.py','qa.py']:z.write(n)
  z.write(out/'top.jpg','evidence/top.jpg')
  for f in out.glob('stage*'):
   if f.suffix in ['.jpg','.firstCamera','.drag','.blur','.touch','.camera','.text']:z.write(f,'evidence/'+f.name)
 with zipfile.ZipFile('Soundcheck-98.zip') as z:assert not z.testzip()

