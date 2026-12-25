from probe import *
assert json.loads(json.dumps(sign()))==read(root/'freeze.json')
rows=[]
for k,m,a in [('folio',m,a) for m in models for a in ['control','guided','inline']]:
 folder=out if a=='inline' else root.parent/'research-82/outputs'
 f=folder/f'{k}-{m.split("-")[-1]}-{a}.html'
 meta=matches(f)
 assert (meta['arm'],meta['model'])==(a,m)
 row=dict(model=m,arm=a,contextChars=len(meta['hint']),commands=len(meta['traces']),routerSuccess=any(t['route'] and t['status']=='completed' and t['exit']==0 for t in meta['traces']))
 for suff in ['.restored','.switch']:
  data=read(f.with_suffix(suff))
  assert not data['errors'] and not data.get('review'),(f,suff)
  row.update({k:v for k,v in data.items() if type(v)==bool})
 row.update(inputTokens=sum(u['input_tokens'] for u in meta['usage']),outputTokens=sum(u['output_tokens'] for u in meta['usage']),promptSHA=meta['prompt'],outputSHA=meta['output'])
 row['cached']=sum(u['cached_input_tokens'] for u in meta['usage'])
 row['uncached']=row['inputTokens']-row['cached']
 rows.append(row)
 print(m,a,row['contextChars'],row['routerSuccess'],[k for k,v in row.items() if type(v)==bool and k!='routerSuccess' and v==(k in ['storedPreview','staleHistory','overflow'])])
assert len(set(r['promptSHA'] for r in rows))==1
contexts={read(f)['hint'] for f in out.glob('*inline.json')}
assert len(contexts)==1
(root/'context.txt').write_text(contexts.pop(),encoding='utf8')
with open('checks.csv','w',newline='') as c:
 writer=csv.DictWriter(c,fieldnames=rows[0]);writer.writeheader();writer.writerows(rows)
if (root/'README.md').exists():
 assert get(root/'qa.log').count('passed')==4
 with zipfile.ZipFile('Quire-83.zip','w',zipfile.ZIP_DEFLATED) as z:
  for name in ['Results.html','deferred.txt','Review.html','Interrupted.html','README.md','protocol.md','brief.txt','context.txt','checks.csv','freeze.json','qa.log']:z.write(name)
 with zipfile.ZipFile('Quire-83.zip') as z:
  assert z.testzip() is None and all((root/name).read_bytes()==z.read(name) for name in z.namelist())
  print(sha(Path('Quire-83.zip').read_bytes()))


