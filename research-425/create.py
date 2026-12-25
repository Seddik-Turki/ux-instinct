import sys,json,hashlib,re
from pathlib import Path
here=Path(__file__).resolve().parent
old=here.parent/'research-423'
sys.path.insert(0,str(old))
from preview import preview
from responsive import responsive
def read(p):return p.read_text(encoding='utf8')
name='show2-sol-nudge'
f=old/'outputs'/(name+'.html')
assert hashlib.sha256(f.read_bytes()).hexdigest()==json.loads(f.with_suffix('.json').read_bytes())['output']
def change(text,a,b):
 assert text.count(a)==1,a
 return text.replace(a,b)
def modify(gain):
 s=read(f)
 if not gain:return s
 s=change(s,'function rotateAt(gesture,cursor) {',"""
// Keep the accumulated angle continuous when switching drag modes.
function choosePrecision(gesture,on) {
  if (gesture.fine===on) return;
  gesture.fine=on;
  anchorRotation(gesture,canvasCursor(gesture));
}
for (const type of ['keydown','keyup']) {
  window.addEventListener(type,event=>{
    if (event.key!=='Shift'||event.isComposing||currentGesture?.kind!=='panel') return;
    choosePrecision(currentGesture,event.shiftKey);
  });
}
function rotateAt(gesture,cursor) {
  if (gesture.fine) {
    gesture.raw=gesture.rawAnchor+(cursor.x-gesture.pixelAnchor.x)*GAIN;
    preview(gesture,gesture.raw);
    return;
  }""".replace("GAIN",str(gain)))
 s=change(s,'anchorRotation(gesture,cursor,hit.edge);','gesture.fine=event.shiftKey;anchorRotation(gesture,cursor,hit.edge);')
 s=change(s,'} else rotateAt(gesture,cursor);','} else {choosePrecision(gesture,event.shiftKey);rotateAt(gesture,cursor);}')
 return s
apps={}
for k,g in [('base',0),('fine',.25),('quick',.75)]:
 p=here/'cases'/(k+'.html');p.parent.mkdir(exist_ok=True)
 p.write_text(modify(g),encoding='utf8')
 p.with_suffix('.json').write_text(json.dumps(dict(output=hashlib.sha256(p.read_bytes()).hexdigest(),gain=g)))
 apps[k]=preview(p)
def publish():
 dest=here/'Review.html';assert not dest.exists()
 s=read(here.parent/'research-58/review.template.html')
 s=responsive(s).replace('58-v1','425-v1').replace('snapshot-58','snapshot-63').replace('storage-58','storage-63').replace('Round 58','Round 425 · Glass').replace('round58.csv','round425.csv')
 s=s.replace('Skill on ','Fine drag on ').replace('trial,model,skill,','trial,model,fine_drag,')
 s=re.sub('<small>Both revisions.*?</small>','<small>Same artwork and camera. Only the Shift-drag behavior can differ. Submit your interaction vote on its own, or choose Tie for design. Full screen keeps your work. New tab starts fresh.</small>',s)
 s=s.replace('document.querySelector("details").open=false;','')
 s=s.replace('<details><summary>Show task after voting on design</summary><p id="help"></p></details>','<p id="help"></p>')
 s=s.replace('</style>','#help{line-height:1.5;max-width:84ch}#panels .screenActions button:last-child::after{content:"New tab"}@media(max-width:404px){#panels .screenActions button:last-child::after{content:none}}</style>',1)
 rows=[]
 for i,(k,title,desc,task) in enumerate([
 ('base','Small adjustment','Original vs fine','Try to move the first glass screen from −23° to −18°. Hold Shift and drag the glass horizontally. Compare how easily you can stop on the exact number.'),
 ('quick','Longer adjustment','Two precision speeds','Move the second glass screen from 31° to 61° with Shift held. Then try 62°. Which feels easier for both moves?')],1):
  rows.append(dict(id='glass425-'+str(i),label=title,model=desc,task=task,apps=[apps[k],apps['fine']]))
 dest.write_text(s.replace('__RECORDS__',json.dumps(rows).replace('<',r'\u003c')),encoding='utf8')
if __name__=='__main__':publish()


