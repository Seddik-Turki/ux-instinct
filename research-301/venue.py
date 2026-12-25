from pathlib import Path
import sys,importlib.util,json
def load(n):
 path=Path(f'../research-{n}/release/package/route.py')
 spec=importlib.util.spec_from_file_location('m'+str(n),path)
 mod=importlib.util.module_from_spec(spec)
 spec.loader.exec_module(mod)
 return mod
q=Path('../research-213/brief.txt').read_text().strip()
group="an inventory showing each piece's live X and Z position in metres"
assert group in q
checks=[]
for venue in ['art gallery','exhibition gallery','museum']:
 for want,phrases in [(True,['an inventory showing the coordinates of every item','an inventory with live object positions','a list of pieces',group]),(False,['a read-only inventory showing object positions','an inventory of materials','an inventory of equipment prices','a static inventory showing furniture coordinates','a noninteractive inventory of object positions','a summary of the room','an inventory showing the current stock of parts'])]:
  for phrase in phrases:checks.append((q.replace('art gallery',venue).replace(group,phrase),want,False))
 for end in [' Mouse only.',' No keyboard.',' Pointer only.']:checks.append((q.replace('art gallery',venue)+end,False,False))
for end in [' Add a photo gallery.',' Include an image gallery with thumbnails.',' Add a gallery of photos.']:checks.append((q+end,None,True))
for n in [296,301]:
 m=load(n)
 rows=[]
 for text,want,gallery in checks:
  cue=m.guidance(text,True)
  ids=m.plan(text)[0]
  ok=(want==None or ('Never start a move on repeat' in cue)==want) and ('gallery' in ids)==gallery and len(cue)<=1450
  rows.append(dict(prompt=text,expected=want,gallery=gallery,ids=ids,hint=cue,ok=ok))
  if n==301 and not ok:print(text[220:370],ids)
 print(n,sum(r['ok'] for r in rows),len(rows),len(m.guidance(q,True)))
 Path(f'venue-{n}.json').write_text(json.dumps(rows,indent=2))















