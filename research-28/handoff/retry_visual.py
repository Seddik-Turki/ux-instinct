"""Measure visual drift on matched viewport screenshots without scoring preference."""
from gallery import root,out
from PIL import Image,ImageChops
import json
rows=[]
for draft in sorted(out.glob('*-draft*.png')):
 for arm in ['control','skill']:
  name=draft.name.replace('-draft','-'+arm)
  if name.startswith('museum-astra-skill'):name=name.replace('-skill','-skill-retry')
  x=Image.open(draft).convert('RGB')
  y=Image.open(out/name).convert('RGB')
  assert x.size==y.size
  d=ImageChops.difference(x,y)
  change=sum(max(px)>16 for px in (d.get_flattened_data() if hasattr(d,'get_flattened_data') else d.getdata()))
  rows.append(dict(image=name,width=x.width,percent=round(100*change/x.width/x.height,3)))
  print(name,rows[-1]['percent'])
(root/'drift.json').write_text(json.dumps(rows,indent=2))
