from pathlib import Path
import zipfile,csv,json
read=lambda f:json.loads(Path(f).read_text())
d=read('delta.json')
assert len(d)==130
for a,b,c,_ in d.values():assert b==a-6 if c else b==a
with zipfile.ZipFile('UX-Instinct-v2.18.41-candidate.zip') as z:
 assert not z.testzip()
 assert z.read('ux-instinct/scripts/visual-probe.js')==Path('visual-probe.js').read_bytes()
 assert z.read('package/route.py')==z.read('ux-instinct/scripts/route.py')
 for k in z.namelist():assert z.read(k)==(Path('release')/k).read_bytes()
rows=list(csv.DictReader(open('../research-530/directed/chat-visibility.csv')))
assert len(rows)==8
for row in rows:
 k=row['app'].removeprefix('wardrobe-')
 r=read(k+'.json')
 flags=[f['kind'] for f in r['new'] if f not in r['old']]
 assert ('focused-editor-offscreen' in flags)==(row['send_visible']=='no')
 assert bool(flags)==(row['last_line_fully_readable']=='no')
print('Eight image annotations compared. Six prompts shortened. ZIP verified.')
