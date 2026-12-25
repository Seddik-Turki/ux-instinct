from pathlib import Path
import json,hashlib,subprocess,sys,tempfile,zipfile
root=Path(__file__).resolve().parent
sha=lambda b:hashlib.sha256(b).hexdigest()
archive=root/'UX-Instinct-v2.13.7.zip'
assert sha(archive.read_bytes())=='8220527b3de5ff133d82830e63065a252e089bbd03d916ed7bd1c120df970141'
with zipfile.ZipFile(archive) as z:files={n:z.read(n) for n in z.namelist()}
files['README.md']=(root/'Overview.md').read_bytes()
install=files['INSTALL.md'].decode('utf8')
install=install.split('## 2.8.1 pilot follow-up')[0].rstrip()
install=install.replace('v2.10 design-first candidate','2.13.7 review candidate')
install+="""

## Version notes

2.13.7 preserves existing send bindings across widths, distinguishes editorial decisions from autocomplete and asks the agent to verify competing edits through the interface. It asks for startup checks and a read-only preview before an explicit restore.

If you have a previous project hook, use its original installer to remove that managed copy first. The installer checks for unexpected modifications. Review changes if it reports a conflict. For the portable skill, keep a backup of any local changes when replacing that folder.
"""
files['INSTALL.md']=install.encode()
notes=(root.parent/'research-44/Manuals.md').read_text(encoding='utf8')
notes=notes[notes.index('## What survives'):]
files['SOURCES.md']+=('\n\n## Additional product precedents for 2.13.7\n\n'+notes).encode()
dest=root/'UX-Instinct-v2.13.7-review.zip'
with tempfile.TemporaryDirectory() as folder:
 d=Path(folder)
 target=d/dest.name
 with zipfile.ZipFile(target,'w') as z:
  for k,v in sorted(files.items()):z.writestr(zipfile.ZipInfo(k),v,compress_type=zipfile.ZIP_DEFLATED)
 with zipfile.ZipFile(target) as z:z.extractall(d/'clean')
 assert all((d/'clean'/k).read_bytes()==v for k,v in files.items())
 subprocess.run([sys.executable,'-m','unittest','discover'],cwd=d/'clean',check=True)
 subprocess.run([sys.executable,str(root/'integration.py'),str(target)],cwd=root,check=True)
 dest.write_bytes(target.read_bytes())
(root/'review-manifest.json').write_text(json.dumps(dict(archive=sha(dest.read_bytes()),files={k:sha(v) for k,v in files.items()}),indent=2))
print(dest.name,len(files),dest.stat().st_size,sha(dest.read_bytes()))
