from pathlib import Path
import json,hashlib
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
read=lambda p:json.loads(p.read_text(encoding='utf8'))
stops=['undoTyping','undoEdition','redoEdition','redoTyping']
rows=[]
for study in ['442','449']:
 root=Path('../research-'+study)
 for file in (Path(study)/stops[0]).glob('*.boundary.json'):
  name=file.name.split('.')[0]
  r=read(root/'checks'/file.name)
  assert r['source']==sha(root/'outputs'/(name+'.html'))
  for index,step in enumerate(stops):
   p=Path(study)/step/file.name
   if not p.exists():continue
   t=read(p)
   assert t['source']==r['source'] and not t['errors'] and t['app']==name
   assert [k for k in stops if k in t]==stops[:index+1]
   for k in ['edition','latest','restored','typed',*stops[:index+1]]:
    assert t[k]['values']==r[k]['values'],(study,k,step)
    assert t[k]['angles']==r[k]['angles']
   for key,v in t['observed'].items():assert v['sha']==sha(p.with_suffix('.visible.'+key+'.jpg'))
   values=[t['observed'][k]['value'] for k in ('label','essay','chat')]
   want=[r['latest' if index==1 else 'typed' if index==3 else 'edition']['values'][0],r['latest' if index==1 else 'edition']['values'][1],'Review 94.']
   rows.append(dict(study=study,app=name,stop=step,proposal=values[0]==want[0],notes=values[1]==want[1],draft=values[2]==want[2],sent=t[step]['sent']==1,pose=t[step]['angles']==r['latest']['angles']))
print(len(rows),[v for v in rows if not all(v.values())])
Path('verified.json').write_text(json.dumps(rows,indent=2))
