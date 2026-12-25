import study,followup
from compare import *
import zipfile,study,followup
assert json.loads(json.dumps(study.sign()))==read(root/'freeze.json')
assert json.loads(json.dumps(followup.sign()))==read(root/'followup-freeze.json')
rows=[]
for arm in ['control','inline','recovery','durable']:
 for m in ['astra','sol']:
  f,meta=source('radio',m,arm)
  key=f.stem
  prior=arm in ['control','inline']
  if not prior:assert meta['hint']==get(root/('followup.txt' if arm=='durable' else 'proposed.txt')).strip()
  records=[]
  for mode in ['confirm','cancel']:
   path=root.parent/'research-90/outputs' if prior else out
   r=read(path/(f'radio-{m}-{arm}-{mode}'+('-verified' if arm=='durable' else '')+'.json'))
   assert r['sha']==meta['output']==sha(f.read_bytes()) and not r['errors']
   assert r['preeditKept'] and r['peer']['text'].strip()=='Cobalt 481'
   records.append(r)
  a,c=records
  row=dict(model=meta['model'],arm=arm,confirmedStored=a['mineStored'] and a['peerStored'],cancelPeer=c['visible'].strip()=='Cobalt 481',noPreview=all(r['preeditPrivate'] and r['noPreview'] for r in records),inputTokens=meta['usage'][0]['input_tokens'],hash=meta['output'])
  for w in (390,1280):
   if prior:
    assert not row['confirmedStored']
    row[f'reachable{w}']=False
    continue
   x=read(f.with_suffix(f'.access{w}'))
   assert not x['errors']
   row[f'reachable{w}']=bool(x.get('both') and x.get('roundtrip') and x['unsent'])
   row[f'onlySelectedSent{w}']=x.get('onlyOne')
   row[f'remainingAfterReopen{w}']=x.get('keptOther')
   row[f'quietBefore{w}']=x['clean']
   row[f'quietAfter{w}']=x.get('hiddenAgain')
  for suffix,keys in [('offline',['once','newer','isolated']),('keys',['enter','line','repeat']),('ime',['private','confirmed']),('shared',['oneCopy','crossRoom'])]:
   path=f.with_suffix('.'+suffix)
   if not path.exists() and prior:continue
   t=read(path)
   assert not t['errors'] and 'review' not in t
   row.update({k:t.get(k) for k in keys})
  if not prior:assert all(row[k] for k in ['once','newer','isolated','enter','line','repeat','private','confirmed','oneCopy','crossRoom'])
  print(arm,m,row['reachable390'],row['reachable1280'],row['cancelPeer'])
  rows.append(row)
with open('checks.csv','w',newline='') as f:
 w=csv.DictWriter(f,fieldnames=list(dict.fromkeys(k for row in rows for k in row)))
 w.writeheader()
 w.writerows(rows)
if Path('README.md').exists():
 with zipfile.ZipFile('Signal-Room-91.zip','w',zipfile.ZIP_DEFLATED) as z:
  for name in ['README.md','Review.html','Revision.html','Pilot.html','brief.txt','checks.csv','freeze.json','followup-freeze.json','protocol.md','followup.md','proposed.txt','followup.txt','unit.log','install.log','coverage.log','qa.log','UX-Instinct-v2.17.3-candidate.zip']:z.write(name)
  for path in out.glob('*.jpg'):z.write(path)
 with zipfile.ZipFile('Signal-Room-91.zip') as z:assert z.testzip() is None


