from harness import *
import csv, zipfile
rows=[]
for label,f in zip(['plain','2.16.1','2.16.2'],[root/'prior/page-astra-control.html',root/'prior/page-astra-guided.html',out/'page-astra-guided.html']):
 meta=matches(f)
 for w,z in read(f.with_suffix('.results')).items():
  assert all(not x['errors'] and not x.get('review') for x in z.values())
  row=dict(model=meta['model'],arm=label,width=w,fits=not z['initial']['overflow'])
  for k in ['accept','reject','history','reopen']:
   for a,b in z[k].items():
    if type(b)==bool:row[k+'_'+a]=b
  row.update(promptSHA=meta['prompt'],outputSHA=meta['output'])
  rows.append(row)
  print(label,w,[k for k,v in row.items() if v is False])
assert len(rows)==6 and len(set(r['promptSHA'] for r in rows))==1
with open('checks.csv','w',newline='') as c:
 writer=csv.DictWriter(c,fieldnames=rows[0]);writer.writeheader();writer.writerows(rows)
(root/'context.txt').write_text(read(out/'page-astra-guided.json')['hint'],encoding='utf8')
if (root/'README.md').exists():
 with zipfile.ZipFile('Margin-73.zip','w',zipfile.ZIP_DEFLATED) as z:
  for k in ['Review.html','Revision.html','README.md','protocol.md','context.txt','checks.csv']:z.write(k)
 with zipfile.ZipFile('Margin-73.zip') as z:
  assert z.testzip() is None and all((root/k).read_bytes()==z.read(k) for k in z.namelist())
  print(sha(Path('Margin-73.zip').read_bytes()))
