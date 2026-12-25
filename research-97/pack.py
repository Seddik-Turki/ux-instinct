from build import *
import zipfile
assert read(root/'freeze.json')==json.loads(json.dumps(sign()))
for page in ['Review','Revision']:
 qa=read(root/('qa'+page+'.json'))
 assert len(qa)==8 and all(x['reopen'] and x['local']==x['isolated'] for x in qa)
rows=[]
for arm in ['control','scoped','isolated']:
 for m in ['astra','sol']:
  stem=f'cue-{m}-{arm}'
  base={'control':old,'scoped':prev,'isolated':root}[arm]
  evidence=(root.parent/'research-96' if arm=='scoped' else root)/'outputs'
  f=base/'outputs'/(stem+'.html')
  meta=matches(f)
  assert meta['hint']==('' if arm=='control' else get(base/'proposed.txt').strip())
  row=dict(app=stem,sha256=meta['output'],hintChars=len(meta['hint']),inputTokens=meta['usage'][0]['input_tokens'])
  for mode in ['native','keyboard','sent','afterSend','ime','access','phone','fast','offline','project','branch','empty','selection','typing','reloadnote','reloadmsg']:
   d=read(evidence/(f.stem+'.'+mode))
   assert not d.get('errors') and not d.get('issue'),(stem,mode,d.get('issue'))
   if mode.startswith('reload'):
    assert len(d['tests'])==3
    row[mode]=sum(d['tests'])
   else:
    v={k:x for k,x in d.items() if type(x)==bool}
    assert v
    row[mode]=all(not x if k in ['injected','overflow'] else x for k,x in v.items())
    if mode=='native':row['sequence']=d['roundtrip']
    if mode=='offline' and stem=='cue-sol-control':row[mode]=None
  print(stem,row['inputTokens'],[k for k,v in row.items() if v is False],row['reloadnote'],row['reloadmsg'])
  rows.append(row)
with open('checks.csv','w',newline='') as fp:
 w=csv.DictWriter(fp,fieldnames=rows[0])
 w.writeheader()
 w.writerows(rows)
if Path('README.md').exists():
 with zipfile.ZipFile('Cuehouse-97.zip','w',zipfile.ZIP_DEFLATED) as z:
  for k in ['README.md','Review.html','Revision.html','checks.csv','qaReview.json','qaRevision.json','protocol.md','brief.txt','proposed.txt','freeze.json','unit.log','coverage.log','install.log','UX-Instinct-v2.17.6-candidate.zip','suite.py','reload.py','qa.py']:z.write(k)
  for folder in [root,prev,old]:
   for f in (folder/'outputs').glob('cue-*.jpg'):
    if 'candidate' not in f.name:z.write(f,'screens/'+f.name)
 with zipfile.ZipFile('Cuehouse-97.zip') as z:assert not z.testzip()
