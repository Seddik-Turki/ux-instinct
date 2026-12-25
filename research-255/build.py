from pathlib import Path
import json,hashlib
src=Path('../research-253/outputs/show1-sol-nudge.html')
sha=lambda x:hashlib.sha256(x).hexdigest()
data=src.read_bytes()
assert sha(data)=='965cfb23a5551bfafcfd386dd82b260a5ef897f37454c00782b88d5ffd5c9de1'
s=data.decode()
s=s.replace('anchor: groundAt(point)','anchor: groundAt(point), lastClient: {clientX:event.clientX,clientY:event.clientY}, lastLocal:point')
s=s.replace('updatePointer(point);','updatePointer(point,event);')
s=s.replace('function updatePointer(point) {','''function updatePointer(point,event) {
  if (pointer.obstacle) {
    const previous = screenPoint(pointer.lastClient);
    const original = pointer.lastLocal;
    if (previous.x !== original.x || previous.y !== original.y) {
      const a = groundAt(original), b = groundAt(previous);
      pointer.anchor.x += b.x - a.x;
      pointer.anchor.z += b.z - a.z;
    }
    pointer.lastClient = {clientX:event.clientX,clientY:event.clientY};
    pointer.lastLocal = point;
  }''')
assert s.count('updatePointer(point,event)')==3 and s.count('lastLocal')==3
for name,content in [('original',data),('adjusted',s.encode())]:
 Path(name+'.html').write_bytes(content)
 Path(name+'.json').write_text(json.dumps(dict(output=sha(content))))
s=Path('../research-254/shift.py').read_text()
s=s[:s.index('modes=')].replace('name=f.stem',"name='show1-sol-nudge'").replace("lab/(name+'.'","lab/(f.stem+'.'").replace("  if mode in ['shift','narrow']:","  if mode in ['shift','narrow','cancel','reverse']:").replace("p.add_style_tag(content='body{translate:0 52px!important;transition:none!important}html{background:#e6e9e6!important}')","p.add_style_tag(content='body{translate:0 '+('-52' if mode=='reverse' else '52')+'px!important;transition:none!important}html{background:#e6e9e6!important}')").replace("if mode in ['fixed','narrow']:p.mouse.move", "if mode in ['fixed','narrow','cancel','reverse']:p.mouse.move").replace("  p.mouse.up()", "  if mode=='cancel':p.keyboard.press('Escape')\n  p.mouse.up()")
s+="""
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for mode in ['shift','steady','narrow','fixed','cancel','reverse']:
  for stem in ['original','adjusted']:
   f=lab/(stem+'.html')
   dest=f.with_suffix('.'+mode)
   if dest.exists():continue
   with application(b,f,1280) as (tab,errors):
    r=dict(source=sha(f.read_bytes()),errors=errors)
    exercise(tab(),f,r,mode)
    dest.write_text(json.dumps(r))
    print(stem,mode,r['release'][1],r['pass'],flush=True)
 b.close()
"""
Path('exercise_local.py').write_text(s)
