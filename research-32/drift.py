from PIL import Image,ImageChops
from gallery import *
def changed(f,g):
 x,y=[Image.open(p).convert('RGB') for p in (f,g)]
 assert x.size==y.size
 r,b,g=ImageChops.difference(x,y).split()
 return round(100*sum(ImageChops.lighter(r,ImageChops.lighter(b,g)).histogram()[17:])/(x.width*x.height),3)
scores={}
for app in ['folio']:
 for w in [390,1280]:
  older=root.parent/('research-29' if app=='axis' else 'research-31')/'pilot'
  a=app+('-sol-draft' if app=='axis' else '-astra-draft')+str(w)+'.png'
  s=app+'-sol-skill'+str(w)+'.png'
  scores[app+str(w)]={'baseline_to_baseline':changed(older/a,out/a),'prior':changed(older/a,older/s),'2.11.2':changed(out/a,out/s)}
print(scores)
(root/'drift.json').write_text(json.dumps(scores,indent=2))
