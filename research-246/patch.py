from pathlib import Path
import hashlib,json
source=Path('../research-218/outputs/show1-astra-nudge.html')
assert hashlib.sha256(source.read_bytes()).hexdigest()==json.loads(source.with_suffix('.json').read_text())['output']
s=source.read_text(encoding='utf8')
def swap(a,b):
 global s
 assert s.count(a)==1,a
 s=s.replace(a,b)
swap('gesture={kind:"object",id:e.pointerId,i,before:snapshot(),','gesture={kind:"object",id:e.pointerId,i,before:snapshot(),bounds:canvas.getBoundingClientRect(),last:[e.clientX,e.clientY],')
swap('    const q=floorPoint(...p);\n    place(items[g.i],', '''    const rect=canvas.getBoundingClientRect();
    if(!rect.width||!rect.height){cancelGesture();return}
    if(["width","height","left","top"].some(k=>rect[k]!==g.bounds[k])){
      if(W!==rect.width||H!==rect.height)resize();
      const prior=floorPoint(g.last[0]-rect.left,g.last[1]-rect.top);
      g.ox=items[g.i].x-prior[0];
      g.oz=items[g.i].z-prior[1];
      g.bounds=rect;
    }
    g.last=[e.clientX,e.clientY];
    const q=floorPoint(...p);
    place(items[g.i],''')
swap('  moveGesture(e);\n  const g=gesture;', '  moveGesture(e);\n  if(!gesture)return;\n  const g=gesture;')
dest=Path('adapted.html')
dest.write_text(s,encoding='utf8')
Path('hashes.json').write_text(json.dumps({f.name:hashlib.sha256(f.read_bytes()).hexdigest() for f in [source,dest]},indent=2))
dest.with_suffix('.json').write_text(json.dumps(dict(source=hashlib.sha256(source.read_bytes()).hexdigest(),output=hashlib.sha256(dest.read_bytes()).hexdigest())))
