from common import *
assert read(root/'freeze.json')==json.loads(json.dumps(sign()))
rows=[]
for k,m,a in [('cue',m,a) for m in models for a in ['control','candidate','mixed']]:
 base=root if a=='mixed' else root.parent/'research-92'
 f=base/'outputs'/f"{k}-{m.split('-')[-1]}-{a}.html"
 meta=matches(f)
 assert meta['hint']==(get(base/'proposed.txt').strip() if a!='control' else '')
 row=dict(model=m,arm=a,output=meta['output'],inputTokens=meta['usage'][0]['input_tokens'],commands=len(meta['traces']),loaded=any(t['exit']==0 and t['checks'] for t in meta['traces']))
 for ext,keys in [('transfer',['leaked','draftPersisted','wrongCast','persisted']),('keys',['line','enter','intact']),('undo',['undoIndependent']),('compose',['notePrivate','msgPrivate','noteCancel','msgCancel']),('offline',['notes','drafts','once','noLeak']),('afterSend',['notesUndone','notesRestored','cleared'])]:
  d=read(f.with_suffix('.'+ext))
  assert not d.get('errors') and not d.get('issue')
  row.update({key:d[key] for key in keys})
 t=read(f.with_suffix('.toggle'))
 row['offlineActive']='Offline' in t['0']['label']
 row['onlineAgain']='Online' in t['1']['label']
 if not row['offlineActive']:row['once']=None
 for mode in ['reverse','occupied','sent']:
  d=read(out/(f.stem+'.'+mode))
  row[mode]=d['safe']
  if mode!='sent':row[mode+'Origin']=d['originOK']
 rows.append(row)
 print(f.stem,row['offlineActive'],row['leaked'],row['notePrivate'],row['msgPrivate'])
with open('checks.csv','w',newline='') as fp:
 w=csv.DictWriter(fp,fieldnames=rows[0])
 w.writeheader()
 w.writerows(rows)
if (root/'README.md').exists():
 with zipfile.ZipFile('Cuehouse-93.zip','w',zipfile.ZIP_DEFLATED) as z:
  for n in ['brief.txt','protocol.md','freeze.json','proposed.txt','checks.csv','README.md','Review.html','Revision.html','native.json','unit.log','coverage.log','install.log','UX-Instinct-v2.17.4-candidate.zip']:z.write(n)
  for folder in [root,root.parent/'research-92']:
   for p in (folder/'outputs').glob('cue-*.jpg'):z.write(p,'screens/'+p.name)
 with zipfile.ZipFile('Cuehouse-93.zip') as z:assert not z.testzip()
