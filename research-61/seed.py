from pathlib import Path
import zipfile,hashlib,json
root=Path(__file__).resolve().parent
archive=root.parent/'research-57/UX-Instinct-v2.14.0-preview.zip'
assert hashlib.sha256(archive.read_bytes()).hexdigest()=='8b82bfd4b058a4d66a2ad711b7fa34019d07cfe0c7a7a3b890664105394d7cff'
guide=(root.parent/'research-60/map.txt').read_text(encoding='utf8')
assert hashlib.sha256((root.parent/'research-60/map.txt').read_bytes()).hexdigest()==json.loads((root.parent/'research-60/freeze.json').read_text())['map.txt']
with zipfile.ZipFile(archive) as z:
 for k in z.namelist():
  if not k.startswith('ux-instinct/'):continue
  dst=root/'candidate'/k
  dst.parent.mkdir(parents=True,exist_ok=True)
  data=z.read(k)
  if k.endswith('/SKILL.md'):
   s=data.decode()
   s=s[:s.index('After the design exists')]+guide+"""

Use the controls and the user's goal to choose up to three IDs above. Load them once from the skill directory with `python scripts/route.py checks ID ...`. Include the media ID and append `--scene` for 3D navigation if relevant. For support outside this map, pipe the brief to `python scripts/route.py preview` instead. If a project hook already suggested IDs, check that they cover the actual actions and run only one combined checks command. Skip irrelevant IDs. When Python is unavailable, read only the matching entries in [the catalog](scripts/library.json).

"""+s[s.index('Trace what a user'):]
   data=s.encode()
  if dst.exists():assert dst.read_bytes()==data
  else:dst.write_bytes(data)

