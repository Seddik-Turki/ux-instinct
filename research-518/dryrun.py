"""Exercise pairing and ID masking with throwaway state. Never write to actual study outputs."""
import build as g, tempfile, json
from pathlib import Path
from unittest.mock import patch
with tempfile.TemporaryDirectory() as td:
 d=Path(td);(d/'frames').mkdir()
 def inputs():
  for n in g.names:
   for run,model,arm in g.read(g.folder(n)/'freeze.json')['plan']:
    name=f'{n}-{run}-{model}-{arm}'
    yield n,run,model,arm,Path(name+'.html'),dict(valid=True)
 rows=list(inputs())
 for n,_,_,_,file,_ in rows:
  for w,h in g.sizes:
   f=d/'frames'/f'{n}-{file.stem}-{w}.jpg'
   f.write_bytes(file.stem.encode())
   f.with_suffix('.json').write_text(json.dumps(dict(encoding='UTF-8',stats=[w,h,0,1],app=g.sha(file.stem.encode()),image=g.sha(f.read_bytes()),errors=[])))
 assert len(rows)==36
 with patch.object(g,'jobs',lambda:iter(rows)),patch.object(g,'here',d),patch.object(g,'render',lambda f:f.stem),patch.object(g,'folder',lambda n:d):
  for number,condition in [(518,'control'),(519,'prior')]:
   g.build(number,condition)
   s=(d/'Review.html').read_text(encoding='utf8')
   data=json.JSONDecoder().raw_decode(s.split('const records=',1)[1])[0]
   assert len({r['id'] for r in data})==12
   assert {a for r in data for a in r['apps']}=={file.stem for _,_,_,arm,file,_ in rows if arm in [condition,'nudge']}
   for r in data:
    a,b=r['apps']
    assert a.endswith('-'+condition) and b==a.removesuffix(condition)+'nudge' and r['model'] in a
    assert r['model'] not in r['label']
   assert 'const $=id=>' in s and 'v.live' in s
  rows.pop()
  try:g.build(519,'prior')
  except ValueError:print('Missing pair rejected')
  else:raise AssertionError
print('All 36 planned identities mapped correctly in temporary storage.')
