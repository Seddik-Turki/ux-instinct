from pathlib import Path
base=Path('../research-320')
s=(base/'motion.html').read_text(encoding='utf8')
s=s[:s.index('<header>')]+"""<header><strong id="motionLabel">Resize during a drag</strong><button id="exitMotion">Back to apps</button></header>
<div class="line"><select id="dragDir" aria-label="Window size during the drag"><option value="resize">Resize from 1280 to 1120 px</option><option value="same">Keep 1280 px</option></select></div>
<div class="line" id="keySteps" aria-label="Recorded step"><button>1 · Orbit</button><button>2 · Drag</button><button>3 · Pause</button><button>4 · Move 2 px</button><button>5 · Release</button><button>6 · Undo</button></div>
<output id="moHelp" aria-live="polite"></output>
<div class="mo-cards"></div>
<small>Use ← and → on the step buttons. Coordinates are read from each app’s inventory. Compare distances in metres because the camera framing can change.</small>
</dialog>"""
Path('motion.html').write_text(s,encoding='utf8')
s=(base/'motion.js').read_text(encoding='utf8')
s=s[:s.index(' const keys')]+""" const keys=['orbit','held','window','tiny','drop','undo'],buttons=Array.from($('keySteps').children);
 const clamp=(v,max)=>Math.max(0,Math.min(max,v));
 function draw(){
  buttons.forEach((b,i)=>b.setAttribute('aria-pressed',String(tick===i)));
  const mode=$('dragDir').value;
  const wall=$('motion').querySelector('.mo-cards');
  wall.replaceChildren();
  $('moHelp').textContent=['Rotate the camera before picking Iris.','Move the planter 65 px left and 15 px down. Keep holding.',mode==='resize'?'Narrow the window by 160 px with the pointer still held.':'Keep the pointer still and the window unchanged.','Move just two pixels to the right. Does the planter jump?','Release the pointer. Does Iris keep its position?','Undo once. Compare with the starting coordinates.'][tick];
  for(let j=0;j<2;j++){
   const run=records[index].runs[Number(j===sides[index])][mode],d=run[keys[tick]];
   const fig=document.createElement('figure'),img=document.createElement('img'),cap=document.createElement('figcaption');
   const [x,z]=d.coords[1], [u,v]=run.held.coords[1];
   const version='Version '+labels[j];
   cap.textContent=version+' · X '+x+' m · Z '+z+' m'+(tick>=2&&tick<=4?' · '+Math.hypot(x-u,z-v).toFixed(2)+' m from drag position':'');
   img.alt=version+' · '+buttons[tick].textContent;
   img.style.cssText='position:static;height:auto;width:100%;border-radius:9px';
   img.src='data:image/jpeg;base64,'+d.img;
   fig.append(cap,img);wall.append(fig);
  }
 }
"""+s[s.index(" $('motionOpen')"):]
s='\n'.join(x for x in s.splitlines() if 'zoomMotion' not in x).replace(':-1),2)',':-1),5)')
Path('motion.js').write_text(s,encoding='utf8')
s=(base/'compare.py').read_text(encoding='utf8')
s=s[:s.index('def sample')] + """import math
def check(f,mode):
 d=read(lab/(f.stem+'.'+mode+'.json'))
 assert d['source']==matches(f)['output'] and not d.get('issue') and not d['errors'],f
 assert d['turned'] and d['drag']
 ev=d['events']
 assert all(e[1] for e in ev)
 moves=[e for e in ev if e[0]=='pointermove' and e[4]==1]
 assert len(moves)>=2 and moves[-1][2]-moves[-2][2]==2 and moves[-1][3]==moves[-2][3]
 assert any(e[0]=='resize' for e in ev)==(mode=='resize')
 return d
if __name__=='__main__':
 scores=[]
""" +s[s.index(' rows=[]'):]
s=s[:s.index('    for sign in')]+"""    for mode in ['same','resize']:
     d=check(f,mode)
     shots[mode]={}
     for k in ['orbit','held','window','tiny','drop','undo']:
      shot=lab/(name+'.'+mode+'.'+k+'.jpg')
      shots[mode][k]=dict(coords=d[k]['coords'],img=base64.b64encode(shot.read_bytes()).decode())
     scores.append({k:d[k] for k in ['name','mode','turned','drag','jump','cancelled','landed','history','persisted']})
    runs.append(shots)
   rows.append(dict(id='resize328-'+key,model=model,label='Canopy · Pair '+str(len(rows)+1),apps=apps,runs=runs,task='Use Resize replay. Compare the movement after a two-pixel step with and without a resize. In the live apps, orbit, drag Iris and release. Can you undo the drop?'))
 with open('comparison.csv','w',newline='') as h:
  w=csv.DictWriter(h,fieldnames=scores[0]);w.writeheader();w.writerows(scores)
""" +s[s.index(" s=get(root.parent/"):]
s=s.replace('320','328').replace('Motion replay','Resize replay')
Path('compare.py').write_text(s,encoding='utf8')
Path('ballot_test.py').write_text((base/'ballot_test.py').read_text().replace('320','328'))
