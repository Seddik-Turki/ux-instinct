from remote_gallery import *
rows=[]
for n in cfg:
 f=out/(n+'.html')
 describe(f)
 d=read(lab/(n+'.json'))
 assert d['delivered']['copies']==1 and not d['delivered']['chat']
 if '--live' in sys.argv:
  z=read(lab/(n+'.linked'))
  assert 'issue' not in z and not z['diffs'],(n,z)
 rows.append((n,d))
assert len(rows)==8
for group in ['control','nudge']:
 print(group,{k:sum(d[k] for n,d in rows if n.endswith(group)) for k in ['synced','retired','undoLeak','noteKept','next']})
if '--live' in sys.argv:
 assert read(lab/'steps_check.json')['captures']==112
 for f,count in [('allFull',8),('tabChecks',8),('fullscreen-check-366',4)]:
  assert len(read(lab/(f+'.json')))==count
 print('All native and linked traces match')
