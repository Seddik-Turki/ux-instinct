"""Pixel scores are design preservation diagnostics only. A lower score does not imply better design."""
from pathlib import Path
from PIL import Image,ImageChops
import json
root=Path(__file__).resolve().parent
out=root/'pilot'
rows=[]
for f in sorted(out.glob('*-skill.html')):
 name,model,arm=f.stem.split('-')
 if arm=='draft':continue
 draft=name+('-sol' if name in ('soundcheck','errata') else '-astra')+'-draft'
 for w in [390,1280]:
  left=out/(draft+str(w)+'.png')
  right=out/(f.stem+str(w)+'.png')
  previous=root.parent/'research-33'/'pilot'/(f.stem+str(w)+'.png')
  if not left.exists() or not right.exists():continue
  x=Image.open(left).convert('RGB')
  y=Image.open(right).convert('RGB')
  assert x.size==y.size==(w,860)
  d=ImageChops.difference(x,y)
  delta=sum(max(rgb)>16 for rgb in d.get_flattened_data())
  baseline=Image.open(previous).convert('RGB')
  prior=round(sum(max(rgb)>16 for rgb in ImageChops.difference(x,baseline).get_flattened_data())*100/(860*w),3)
  rows.append(dict(prior=prior,name=name,model=model,arm=arm,width=w,percent=round(delta*100/(860*w),3)))
  print(f.stem,w,rows[-1]['percent'])
(root/'drift.json').write_text(json.dumps(rows,indent=2))


