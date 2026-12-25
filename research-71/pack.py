from harness import *
import zipfile
assert json.loads(json.dumps(sign()))==read(root/'freeze.json')
rows=[]
for f in out.glob('*.html'):
 meta=matches(f)
 h=read(f.with_suffix('.history'))
 for w,z in read(f.with_suffix('.results')).items():
  v=h[w]['history']
  assert all(not x['errors'] and not x.get('review') for x in [*z.values(),v])
  row=dict(model=meta['model'],arm=meta['arm'],width=w)
  for k in ['accept','reject']:
   for field in ['correct','undone','redone']:row[k+'_'+field]=z[k][field]
  row.update(savedVersion=v['found'],previewUnchanged=v['unchanged'],latestDraft=v['draft'],promptSHA=meta['prompt'],outputSHA=meta['output'])
  rows.append(row)
  print(meta['arm'],w,[k for k,v in row.items() if v is False])
assert len(rows)==4 and len(set(r['promptSHA'] for r in rows))==1
with open('checks.csv','w',newline='') as c:
 writer=csv.DictWriter(c,fieldnames=rows[0]);writer.writeheader();writer.writerows(rows)
(root/'context.txt').write_text(read(out/'page-astra-guided.json')['hint'],encoding='utf8')
if (root/'README.md').exists():
 with zipfile.ZipFile('Margin-71.zip','w',zipfile.ZIP_DEFLATED) as z:
  for k in ['Review.html','README.md','protocol.md','context.txt','checks.csv']:z.write(k)
 with zipfile.ZipFile('Margin-71.zip') as z:
  assert z.testzip() is None and all((root/k).read_bytes()==z.read(k) for k in z.namelist())
  print(sha(Path('Margin-71.zip').read_bytes()))
