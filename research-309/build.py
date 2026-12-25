from pathlib import Path
import zipfile,hashlib
base=Path('../research-306')
src=next(base.glob('UX*.zip'))
assert hashlib.sha256(src.read_bytes()).hexdigest()=='070581246165cbfa4c910fead41d9a5a8bebd475942e43e9ba5818c686026380'
with zipfile.ZipFile(src) as z:data={k:z.read(k) for k in z.namelist()}
for k in ['README.md','INSTALL.md']:data[k]=data[k].replace(b'2.17.71 candidate',b'2.17.72 candidate')
for k in ['package/route.py','ux-instinct/scripts/route.py']:
 s=data[k].decode()
 a="  prefix=re.search(rf'"
 b=r"""  # A measurement unit can separate the coordinate from its inventory.
  unit=r'(?:mm|cm|m|ft|inches|feet|(?:milli|centi)?met(?:res?|ers?))'
  measured=rf'(?: in {unit}| \({unit}\)| \[{unit}\])'
  if re.search(rf'\b(?:{spatial}){measured}(?: of (?:all |the |each |every )?{things})? (?:in|on|inside|within) (?:an? |the )?(?:{things} )?$',before):
   if has(things,before) and not has(r'camera|warehouse|shop|stock|gps|geographic|shelves|shelf|suppliers?|no|not|omit|without|hide|exclude',before) and not has(r'printing|print|colors?|colours?',after):return True
"""
 assert s.count(a)==1
 s=s.replace(a,b+a)
 a="  if m[0]=='table' and not re.search"
 assert s.count(a)==1
 s=s.replace(a,r"""  # In "list ... in the inventory", list is a verb. The inventory check above decides.
  if m[0]=='list' and re.search(r'\b(?:in|on|within|inside) (?:an? |the )?(?:[\w-]+ ){0,2}inventory\b',after):continue
"""+a)
 data[k]=s.encode()
data['test_scene_target.py']+=b"""
 def test_inventory_units(self):
  lead='Build a 3D room planner. Drag props across the floor. '
  for field in ['prop positions in metres', 'coordinates (ft) of all props', 'equipment coordinates in cm']:
   cue=route.guidance(lead+'Show '+field+' in the inventory.',True)
   self.assertIn('Arrow keys nudge',cue)
   self.assertIn('568x320',cue)
   self.assertLessEqual(len(cue),1450)
  for field in ['camera coordinates in metres', 'shelf locations in cm', 'supplier locations (m)']:
   self.assertNotIn('Arrow keys nudge',route.guidance(lead+'List '+field+' in the equipment inventory.',True))
"""
for f in base.glob('*.py'):
 if f.name!='build.py':
  out=f.read_text(encoding='utf8').replace('306','309').replace('301','306').replace('if n>303:', 'if n>307:')
  Path(f.name).write_text(out,encoding='utf8')
dest=Path('UX-Instinct-v2.17.72-candidate.zip')
with zipfile.ZipFile(dest,'w') as z:
 for k,v in sorted(data.items()):z.writestr(zipfile.ZipInfo(k),v,zipfile.ZIP_DEFLATED)
with zipfile.ZipFile(dest) as z:
 assert not z.testzip()
 z.extractall('release')
print(hashlib.sha256(dest.read_bytes()).hexdigest())
