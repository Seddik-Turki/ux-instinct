from evaluate import *
import zipfile,csv,hashlib,shutil
folder=root/'review'
folder.mkdir(exist_ok=True)
archive=root/'UX-Instinct-v2.16.0-preview.zip'
shutil.copyfile(archive,folder/archive.name)
for i in [64,65,66,67]:
 p=next((root.parent/f'research-{i}').glob('*Review*.zip'))
 with zipfile.ZipFile(p) as z:
  assert z.testzip() is None
  z.extractall(folder/str(i))
tests=sum([json.loads((root/k).read_text(encoding='utf8')) for k in ['cases.json','fresh.json']],[])
rows=[]
a,b=[assess(k,tests) for k in ['baseline','release']]
first=json.loads((root/'fresh-first.json').read_text())[1]
assert all(x['ok'] for x in b) and len(tests)==47
with (folder/'routing.csv').open('w',newline='') as c:
 wr=csv.writer(c)
 wr.writerow(['case','brief','expected','exclude','baseline','final','baseline_ok','first_fresh_ok','final_ok','hint_chars','checks_chars'])
 for i,(u,v) in enumerate(zip(a,b)):
  rows.append(dict(prompt=u['prompt'],versions=[u,v]))
  wr.writerow([i+1,*tests[i],' '.join(u['ids']),' '.join(v['ids']),u['ok'],first[i-27]['ok'] if i>=27 else '',v['ok'],len(v['hint']),len(v['checks'])])
(folder/'Start.html').write_text((root/'index.tpl').read_text(encoding='utf8').replace('__DATA__',json.dumps(rows).replace('<',r'\u003c')),encoding='utf8')
shutil.copyfile(root/'README.md',folder/'README.md')
dest=root/'UX-Instinct-68-Review.zip'
with zipfile.ZipFile(dest,'w',zipfile.ZIP_DEFLATED) as z:
 for f in folder.rglob('*'):
  if f.is_file():z.write(f,f.relative_to(folder))
with zipfile.ZipFile(dest) as z:
 assert z.testzip() is None and all(z.read(k)==(folder/k).read_bytes() for k in z.namelist())
print(dest.stat().st_size,hashlib.sha256(dest.read_bytes()).hexdigest())
