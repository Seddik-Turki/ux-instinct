"""Developer repair of the frozen generated output. Always label separately."""
from gallery import *
f=out/'museum-astra-skill.html'
assert hashlib.sha256(f.read_bytes()).hexdigest()==json.loads(f.with_suffix('.json').read_text())['output']
original=f.read_text(encoding='utf8')
fragment="""
let explicitPick=false;
const stencil=document.createElement('canvas'),ring=document.createElement('canvas');
function outline(){
 if(!explicitPick||!shown[selected])return;
 const m=stencil.getContext('2d'),edge=ring.getContext('2d');
 for(const img of [stencil,ring]){
  if(img.width!==canvas.width||img.height!==canvas.height){img.width=canvas.width;img.height=canvas.height}
 }
 const d=g.getTransform().a;
 m.setTransform(1,0,0,1,0,0);m.clearRect(0,0,stencil.width,stencil.height);
 m.setTransform(g.getTransform());m.lineWidth=.7;
 // Replay the same face order. Later geometry removes occluded regions.
 for(const f of paths){
  m.globalCompositeOperation=f.id===selected?'source-over':'destination-out';
  m.fill(f.path);m.stroke(f.path)
 }
 m.globalCompositeOperation='source-over';
 g.save();g.resetTransform();
 for(const [width,tint] of [[3.4,'#fffef4'],[2,'#154f48']]){
  edge.clearRect(0,0,ring.width,ring.height);
  edge.globalCompositeOperation='source-over';
  for(let k=0;k<12;k++){let a=k*Math.PI/6;edge.drawImage(stencil,Math.round(width*d*Math.cos(a)),Math.round(width*d*Math.sin(a)))}
  edge.globalCompositeOperation='source-in';edge.fillStyle=tint;edge.fillRect(0,0,ring.width,ring.height);
  edge.globalCompositeOperation='destination-out';edge.drawImage(stencil,0,0);
  edge.globalCompositeOperation='source-over';g.drawImage(ring,0,0)
 }
 g.restore()
}
"""
s=original.replace('function draw(){',fragment+'function draw(){')
s=s.replace('g.fill(f.path);g.stroke(f.path)}}','g.fill(f.path);g.stroke(f.path)}outline()}')
s=s.replace('selected=i;panel()','selected=i;explicitPick=true;panel();draw()').replace('selected=f.id;panel()','selected=f.id;explicitPick=true;panel();draw()')
assert s.count('explicitPick=true')==2 and 'outline()}' in s
(root/'selection-prototype.html').write_text(s,encoding='utf8')
records=[dict(id='manual-selection',label='Cutaway · selection',model='manual prototype',task='Select Folded peak in the tree, then tap the blue vessel. Rotate the assembly. Hide and show the selected item. Compare the feedback as you switch.',apps=[wrap(original),wrap(s)])]
template=(root/'gallery.template.html').read_text(encoding='utf8').replace('First impressions','Selection feedback').replace('Generated trials','Manual prototype').replace('Skill on ','Prototype on ').replace('Both revisions start from the same generated draft. One gets general feedback and one also gets the skill’s checks. These are unedited model outputs.','One side is the original model output with UX Instinct. The other adds a hand-coded selection outline. This is a separate interaction experiment.').replace('ux-instinct-28-votes','selection-feedback-votes').replace('trial,model,skill,design','trial,model,prototype,design')
assert 'unedited model' not in template
(root/'Selection.html').write_text(template.replace('__RECORDS__',json.dumps(records).replace('<',r'\u003c')),encoding='utf8')
