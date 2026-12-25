from study import *
import csv
assert read(root/'freeze.json')==json.loads(json.dumps(sign()))
rows=[]
for mode in ['confirm','cancel']:
 for f in sorted(out.glob('*-'+mode+'.json')):
  d=read(f)
  assert not d['errors'] and d['preeditKept']
  assert d['peer']['text']=='Cobalt 481 '+d['base']
  assert sum(e[0]=='input' and e[1] and e[2] for e in d['pending']['events'])>=3
  r={k:d[k] for k in ['model','app','arm','mode','preeditKept','preeditPrivate','peerLive','mineLive','peerStored','mineStored','noPreview','sha']}
  a=f.with_suffix('.access')
  method=read(a).get('method','') if a.exists() else ''
  r['retrieval']=method
  r['passed']=bool(method and d['visible'] in ['Cobalt 481 '+d['base'],'港'+d['base']]) if mode=='confirm' else d['visible'].rstrip()==('Cobalt 481 '+d['base']).rstrip() and d['noPreview']
  rows.append(r)
assert len(rows)==24
for f in out.glob('*.restored'):
 d=read(f)
 assert all(d[k] for k in ('atomic','redoCorrect','survived','baseIntact','duringIntact','pairsIntact'))
for mode in ['normal','reverse','serial','freeze']:
 for m in ['astra','sol']:assert read(out/f'folio-{m}-recovery-{mode}.json')['success']
with open('checks.csv','w',newline='') as fp:
 w=csv.DictWriter(fp,fieldnames=rows[0])
 w.writeheader()
 w.writerows(rows)
for k in sorted({(r['app'],r['arm']) for r in rows}):
 print(k,[sum(r['passed'] for r in rows if (r['app'],r['arm'])==k and r['mode']==s) for s in ['confirm','cancel']])
with zipfile.ZipFile('Overlap-90.zip','w',zipfile.ZIP_DEFLATED) as z:
 for f in ['README.md','Review.html','Revision.html','Messages.html','protocol.md','checks.csv','proposed.txt','brief.txt','freeze.json']:z.write(f)
with zipfile.ZipFile('Overlap-90.zip') as z:assert z.testzip() is None

