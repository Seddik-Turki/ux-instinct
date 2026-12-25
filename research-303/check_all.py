from study import *
assert json.loads(json.dumps(sign()))==read(root/'freeze.json')
with zipfile.ZipFile(archive) as z:
 for k in ['library.json','route.py']:
  assert z.read('package/'+k)==(root/'fix'/k).read_bytes()
rows=read(root/'keys.json')
assert len(rows)==len({(r['name'],r['width'],r['field']) for r in rows})==24
for r in rows:
 assert r['source']==sha((out/(r['name']+'.html')).read_bytes())
 assert r['start'] and r['exact'] and r['focused'] and r['tabIndex']>=0 and not (r['errors'] or r['overflow'] or r['hits'])
for w in (390,1280):
 assert len(read(root/f'lab{w}.json'))==16
assert len(read(root/'sequence.json'))==384
rows=read(root/'live.json')
assert len(rows)==len({(r['name'],r['width']) for r in rows})==16 and all(r['ok'] for r in rows)
print('Freeze, keyboard choices, conflict lab, replay rows and live sends passed.')
