from pathlib import Path
import zipfile,hashlib,tempfile,subprocess,sys
root=Path(__file__).resolve().parent
old=root.parent/'research-62/UX-Instinct-v2.15.0-preview.zip'
sha=lambda f:hashlib.sha256(f.read_bytes()).hexdigest()
assert sha(old)=='f643dee9fef14657d836b00381b2d4eff206670f39b87b639d9b886ebed3606c'
new=root/'UX-Instinct-v2.15.1-preview.zip'
with zipfile.ZipFile(old) as z:files={k:z.read(k) for k in z.namelist()}
files['PROJECT-COMPACT.md']=(root/'updated.md').read_bytes()
assert sha(root/'updated.md')=='205fb9ddbec89e57c7ffa7b94640321d21b17548eb91b2f7a0b89bd22510eeab'
files['README.md']=files['README.md'].decode().replace('2.15.0 preview','2.15.1 preview',1).replace('## Try it','''## Compact project instructions

For a project focused on messaging, writing, draft recovery or a 3D viewer, install the portable skill and merge [the compact guide](PROJECT-COMPACT.md) into that project's AGENTS.md. Preserve the existing project rules. Use one project guide at a time. Start a fresh task. The compact guide is opt-in and adds no hook. Remove its section to undo the change.

This preview changes documentation only. The skill, installer and automatic routing are identical to 2.15.0. Two exploratory viewer reruns handled held F and composition events with this guide. The editor and messaging trials used the previous fullscreen paragraph. Recovery still needs a transfer test. These observations concern the combined setup and do not prove automatic skill selection or a visual preference.

## Try it''').encode()
with zipfile.ZipFile(new,'w') as z:
 for k,v in sorted(files.items()):z.writestr(zipfile.ZipInfo(k),v,compress_type=zipfile.ZIP_DEFLATED)
with tempfile.TemporaryDirectory() as tmp:
 with zipfile.ZipFile(new) as z:
  assert z.testzip() is None and all(z.read(k)==v for k,v in files.items())
  z.extractall(tmp)
 subprocess.run([sys.executable,'-X','utf8','-m','unittest','discover'],cwd=tmp,check=True)
(root/'integration.py').write_bytes((old.parent/'integration.py').read_bytes())
subprocess.run([sys.executable,'-X','utf8','integration.py',str(new)],check=True)
print(sha(new))
