from pathlib import Path
import json,hashlib
root=Path(__file__).resolve().parent
old=root.parent/'research-34'
out=root/'pilot'
out.mkdir(exist_ok=True)
sha=lambda b:hashlib.sha256(b).hexdigest()
for f in ['gallery.py','lab.py','extra.py','real.py','viewer.py','harness.html','escapement.py','precision.py','isolate.py']:
 p=root/f
 p.write_text((old/f).read_text(encoding='utf8').replace('escapement-sol-skill.html','escapement-manual-mask.html'),encoding='utf8')
src=old/'pilot/escapement-sol-skill.html'
assert sha(src.read_bytes())==json.loads(src.with_suffix('.json').read_text())['output']
s=src.read_text(encoding='utf8')
def line(fragment):
 lines=[x for x in s.splitlines() if fragment in x]
 assert len(lines)==1
 return lines[0]
s=s.replace('hit=document.createElement("canvas"),hc=hit.getContext("2d",{willReadFrequently:true})','hit={}')
s=s.replace('let p=hc.getImageData(x,y,1,1).data,i=Math.round(p[0]/40)-1;if(p[3]===255&&i>=0','let i=hit.ids[y*hit.width+x]-1;if(i>=0')
s=s.replace(line('faces.sort('),(root/'mask.js').read_text())
s=s.replace(line('let im=hc.getImageData'),"""if(show[sel]){
 const v=sel+1;ctx.fillStyle="#173d36";
 for(let y=1;y<H-1;y++)for(let x=1;x<W-1;x++){
  const n=y*W+x;
  if(ids[n]===v&&(ids[n-1]!==v||ids[n+1]!==v||ids[n-W]!==v||ids[n+W]!==v))ctx.fillRect(x-.3,y-.3,1.6,1.6)
 }
}""")
assert 'hc.' not in s
dest=out/'escapement-manual-mask.html'
dest.write_text(s,encoding='utf8',newline='\n')
dest.with_suffix('.json').write_text(json.dumps(dict(type='manual diagnostic only',source=sha(src.read_bytes()),output=sha(dest.read_bytes())),indent=2))
