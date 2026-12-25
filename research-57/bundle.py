from pathlib import Path
import json,hashlib,zipfile,subprocess,tempfile,sys
root=Path(__file__).resolve().parent
sha=lambda b:hashlib.sha256(b).hexdigest()
with zipfile.ZipFile(root.parent/'research-50/UX-Instinct-v2.13.8-review.zip') as z:
 files={k:(root/'release'/k).read_bytes() for k in sorted(z.namelist()+['test_phrasing.py'])}
 assert all(b==z.read(k) for k,b in files.items() if k not in ['README.md','INSTALL.md','package/route.py','ux-instinct/scripts/route.py','test_phrasing.py'])
assert files['package/route.py']==files['ux-instinct/scripts/route.py']
dest=root/'UX-Instinct-v2.14.0-preview.zip'
with zipfile.ZipFile(dest,'w') as z:
 for k,v in files.items():z.writestr(zipfile.ZipInfo(k),v,compress_type=zipfile.ZIP_DEFLATED)
with tempfile.TemporaryDirectory() as tmp:
 with zipfile.ZipFile(dest) as z:
  assert z.testzip()==None
  z.extractall(tmp)
 for cwd,args in [(tmp,['-m','unittest','discover']),(root,['coverage.py']),(root,['integration.py',str(dest)])]:
  subprocess.run([sys.executable,'-X','utf8',*args],cwd=cwd,check=True)
(root/'manifest.json').write_text(json.dumps(dict(archive=sha(dest.read_bytes()),files={k:sha(v) for k,v in files.items()}),indent=2))
print(dest.name,dest.stat().st_size,sha(dest.read_bytes()))
