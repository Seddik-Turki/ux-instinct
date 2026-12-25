from common import *
assert read(root/'freeze.json')==json.loads(json.dumps(sign()))
rows=[]
for k,m,a in plan:
 f=out/f"{k}-{m.split('-')[-1]}-{a}.html"
 meta=matches(f)
 assert meta['hint']==(get(root/'proposed.txt').strip() if a=='candidate' else '')
 row=dict(model=m,arm=a,output=meta['output'],inputTokens=meta['usage'][0]['input_tokens'],commands=len(meta['traces']),loaded=any(t['exit']==0 and t['checks'] for t in meta['traces']))
 for ext,keys in [('transfer',['leaked','draftPersisted','wrongCast','persisted']),('keys',['line','enter','intact']),('undo',['undoIndependent']),('compose',['notePrivate','msgPrivate','noteCancel','msgCancel']),('offline',['notes','drafts','once','noLeak']),('afterSend',['notesUndone','notesRestored','cleared'])]:
  d=read(f.with_suffix('.'+ext))
  assert not d.get('errors') and not d.get('issue')
  row.update({key:d[key] for key in keys})
 t=read(f.with_suffix('.toggle'))
 row['offlineActive']='Offline' in t['0']['label']
 row['onlineAgain']='Online' in t['1']['label']
 if not row['offlineActive']:row['once']=None
 rows.append(row)
 print(f.stem,row['offlineActive'],row['leaked'],row['notePrivate'],row['msgPrivate'])
with open('checks.csv','w',newline='') as fp:
 w=csv.DictWriter(fp,fieldnames=rows[0])
 w.writeheader()
 w.writerows(rows)
with zipfile.ZipFile('Cuehouse-92.zip','w',zipfile.ZIP_DEFLATED) as z:
 for n in ['brief.txt','protocol.md','freeze.json','proposed.txt','experimental.txt','checks.csv','README.md','Review.html','native.json','minimal.py','minimal.json']:z.write(n)
 for p in out.glob('*.jpg'):z.write(p)
with zipfile.ZipFile('Cuehouse-92.zip') as z:assert not z.testzip()

