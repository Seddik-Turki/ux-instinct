from pathlib import Path
import zipfile,hashlib,json,tempfile,subprocess,sys
root=Path(__file__).resolve().parent
base=root/'release'
archive=root/'UX-Instinct-v2.5.zip'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
previous=root.parent/'field24'
for name,checksum in json.loads((previous/'lock.json').read_text(encoding='utf-8-sig')).items():
 assert sha(previous/name)==checksum,name
files={p.relative_to(base).as_posix():sha(p) for p in base.rglob('*') if p.is_file() and '__pycache__' not in p.parts}
with zipfile.ZipFile(archive,'w',zipfile.ZIP_DEFLATED) as z:
 for name in sorted(files):z.write(base/name,name)
with tempfile.TemporaryDirectory() as d,zipfile.ZipFile(archive) as z:
 z.extractall(d)
 for name,value in files.items():assert sha(Path(d)/name)==value
 subprocess.run([sys.executable,'-m','unittest','discover'],cwd=d,check=True)
(root/'manifest.json').write_text(json.dumps(dict(archive=sha(archive),files=files),indent=2))
print(archive.name,archive.stat().st_size,sha(archive),flush=True)

