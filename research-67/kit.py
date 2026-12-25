from verified import *
import zipfile
assert json.loads(json.dumps(sign()))==read(root/'freeze.json')
assert sha((root/'candidate.md').read_bytes())=='e55e19a65788363eba9573d2803296290df4724e8eeda0689bdb65dc4c4b3b19'
rows=[]
for folder in [out,root/'revision']:
 for f in sorted(folder.glob('*.html')):
  meta=matches(f)
  load=lambda ext:read(f.with_suffix('.'+ext))
  t=load('touch')
  e=load('edits')
  for w,d in load('checked').items():
   for v in [t,*e.values(),*d.values()]:assert not v.get('review') and not v.get('errors')
   a=d['basic'];b=d['turned'];z=d['focus']
   r=dict(model=meta['model'],condition='revised' if folder!=out else meta['arm'],width=w,drag=a['tracked'] and a['isolated'],afterOrbit=b['tracked'] and b['isolated'] and b['orbited'],errorPixels=b['error'],reset=a['resetKeepsPosition'],fit=z['fit'] and z['restored'],cancel=d['cancel']['stopped'],blur=d['blur']['stopped'],heldF=z['entered'] and z['held'] and z.get('toggle') and z.get('exitReachable'),pinch=t['fixed'] and t['nextWorks'] and t['zoomed'] if w=='390' else '',escape=e['escape']['cancelled'] if w=='1280' else '',undoRedo=e['undo']['step'] if w=='1280' else '',output=meta['output'],prompt=meta['prompt'])
   rows.append(r)
assert len(rows)==12 and len(set(r['prompt'] for r in rows))==1
with open('checks.csv','w',newline='') as c:
 writer=csv.DictWriter(c,fieldnames=rows[0]);writer.writeheader();writer.writerows(rows)
for r in rows:print(r['model'],r['condition'],r['width'],[k for k,v in r.items() if v is False])
dest=root/'Block-Review-67.zip'
with zipfile.ZipFile(dest,'w',zipfile.ZIP_DEFLATED) as z:
 for name in 'Review.html Revision.html README.md checks.csv protocol.md candidate.md'.split():z.write(root/name,name)
with zipfile.ZipFile(dest) as z:
 assert z.testzip() is None and all(z.read(k)==(root/k).read_bytes() for k in z.namelist())
print(dest.stat().st_size,sha(dest.read_bytes()))
