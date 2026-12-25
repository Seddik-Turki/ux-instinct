from cases_loader import *
old=load(Path('../research-487/release/package/route.py'))
new=load(Path('release/package/route.py'))
from pathlib import Path
import json
q=Path('../research-488/brief.txt').read_text().strip()
res=[]
for kind,text in [('routing development',q),('compound','Build a 3D paper toy editor. Drag the wings independently around their fold lines.'),('compound','Build a 3D brochure workspace. Pull a panel around the crease.'),('compound','Build a 3D card designer. Drag the inner flap about its diagonal fold.'),('scope','Build a 3D viewer. Drag the camera around a folded sheet.'),('scope','Build a 3D product preview. Drag the panel along a crease.'),('scope','Build a messaging app. The sample message reads "Drag each flap about its fold".'),('scope','Build a 3D read-only demo of a paper fan. Do not drag the panels around the folds.'),('scope','Build a 3D brochure viewer. Show a video of how to drag a flap around its crease.'),('scope','Build a 3D desktop. Drag files around the folder.')]:
 vals=[]
 for mod in [old,new]:
  hits=set();mod.plan(text,matched=hits)
  cue=mod.guidance(text,True) or ''
  vals.append(dict(turn='manipulation' in hits,chars=len(cue),chat='unchanged since press' in cue,restore='BOTH texts' in cue))
 res.append(dict(kind=kind,prompt=text,before=vals[0],after=vals[1]))
 print(kind,vals[0]['turn'],vals[1]['turn'],vals[1]['chars'],text[:50])
Path('activation.json').write_text(json.dumps(res,indent=2))
assert all(r['after']['turn']==(r['kind']!='scope') and r['after']['chars']<=1450 for r in res)
assert res[0]['after']['chat'] and res[0]['after']['restore']
