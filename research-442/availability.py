from pathlib import Path
def edit(file,old,new):
 p=Path(file+'.py')
 s=p.read_text(encoding='utf8')
 assert s.count(old)>=1,(file,old)
 p.write_text(s.replace(old,new,1),encoding='utf8')
edit('review442',' for m in modes:\n  for u',""" blocked=cfg[f.stem].get('blockedChat')
 if blocked:
  evidence=read(here/'blocked.json')
  assert evidence['source']==matches(f)['output'] and evidence['hidden'] and evidence['image']==sha((here/'unavailable.jpg').read_bytes())
 for m in modes:
  if blocked and m=='chat':
   for u in ['undo','wait']:
    for step in steps:result[m+'.'+u+'.'+step]=(None,'Chat stayed hidden after the tab was selected.')
   continue
  for u""")
edit('review442',' for method in follow.method_labels:result.update',""" if blocked:
  for method in follow.method_labels:
   for k in follow.phases:result[method+'.'+k]=(here/'unavailable.jpg' if k=='typed' else None,'Chat stayed hidden after the tab was selected.')
  return result
 for method in follow.method_labels:result.update""")
edit('replays','  r=result(f,m)',"""  if cfg[n].get('blockedChat') and m in ['mixed','draft']:
   for k in seq:res[m+'.'+k]=(None,'This sequence needs the unavailable chat panel.')
   continue
  r=result(f,m)""")
for file in ['publish_one','review442','aggregate','verify']:
 edit(file,'for m in modes)' if file!='verify' else 'for m in modes]',"for m in modes if not (m=='chat' and cfg[n].get('blockedChat'))"+(']' if file=='verify' else ')'))
edit('verify','3*len(cfg)','3*len(cfg)-1')
edit('aggregate','for m in groups)',"for m in groups if not cfg[n].get('blockedChat') or m=='fold')")
edit('aggregate'," r=read(root/'preview-checks'/(n+'.json'))\n assert all(r[k] for k in fields)", """ blocked=cfg[n].get('blockedChat')
 r=read(root/'preview-checks'/(n+('.issue' if blocked else '.json')))
 if blocked:assert 'not visible' in r['issue'] and read(here/'blocked.json')['hidden']
 assert all(r[k] for k in (fields[:2] if blocked else fields))""")
edit('aggregate',' if not all((follow.diag',' if not blocked and not all((follow.diag')
edit('aggregate','for method in follow.method_labels:',"for method in ([] if blocked else follow.method_labels):")
edit('aggregate',"bothTexts=d['description'] and d['notes']","bothTexts=None if blocked else d['description'] and d['notes']")


