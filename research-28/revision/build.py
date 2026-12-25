"""Build a deterministic distribution and verify the files the user will receive."""
from pathlib import Path
import hashlib,json,zipfile,subprocess,sys,tempfile,gzip
root=Path(__file__).resolve().parent
release=root/'release'
evidence=(root.parent/'reentry.template.md').read_text(encoding='utf8')
locators=json.loads((root.parent/'locators.json').read_text())
assert len(locators)==len({x['url'] for x in locators})==17
for i,x in enumerate(locators):
    with gzip.open(root.parent.parent/'collection/raw'/x['family']/x['file']) as lines:
        line=next(line for n,line in enumerate(lines) if n==x['row'])
    assert hashlib.sha256(line).hexdigest()==x['digest']
    assert json.loads(line)['url']==x['url'] and f'@{i}@' in evidence
    evidence=evidence.replace(f'@{i}@',x['url'])
evidence=evidence.replace('Simulate a timeout after the server accepted a send.', 'Confirm routine delivery succeeds without manual retry. In an isolated test only, simulate a timeout after the server accepted a send.')
assert (release/'ux-instinct/references/reentry.md').read_text(encoding='utf8')==evidence
print('Verified 17 original source locators')
files={p.relative_to(release).as_posix():p.read_bytes() for p in sorted(release.rglob('*')) if p.is_file() and '__pycache__' not in p.parts}
assert all(Path(k).suffix in ('.md','.py','.json','.yaml','.js') for k in files)
sha=lambda b:hashlib.sha256(b).hexdigest()
with tempfile.TemporaryDirectory() as d:
    tmp=Path(d)
    archive=tmp/'UX-Instinct-v2.8.1.zip'
    with zipfile.ZipFile(archive,'w') as z:
        for key,data in files.items():z.writestr(zipfile.ZipInfo(key),data,compress_type=zipfile.ZIP_DEFLATED)
    clean=tmp/'clean'
    with zipfile.ZipFile(archive) as z:z.extractall(clean)
    for name,data in files.items():assert (clean/name).read_bytes()==data
    subprocess.run([sys.executable,'-m','unittest','discover'],cwd=clean,check=True)
    payload=archive.read_bytes()
    (root/archive.name).write_bytes(payload)
    (root/'manifest.json').write_text(json.dumps(dict(archive=sha(payload),files={k:sha(v) for k,v in files.items()}),indent=2))
    print(archive.name,len(files),len(payload),sha(payload))
