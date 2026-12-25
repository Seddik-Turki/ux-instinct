from pathlib import Path
import re
steps='start preview resized tiny release undo redo'.split()
groups=dict(narrow=steps,fixed=steps)
def src(n):return Path('../research-240',n).read_text(encoding='utf8').replace('240','245').replace('Resize and undo','Mid-drag resize').replace("['narrow','side','undo']","['preview','resized','tiny']")
def put(n,s):Path(n).write_text(s,encoding='utf8')
s=re.sub('fields=.*','fields='+repr(groups),src('compare.py'))
s=s.replace("trace['images']={k:", "trace['images']={mode+k:").replace("f.stem+'.'+k+'.jpg'","f.stem+'.'+mode+k+'.jpg'").replace("for k in ['preview','resized','tiny']","for mode in fields for k in ['preview','resized','tiny']")
s=re.sub('   task=.*',"""   task=f'Try dragging the blue {word}. Open the recorded test below to see what happened when the viewport narrowed while the pointer stayed down. Compare how far the piece moved with the last two pixels.'""",s)
put('compare.py',s.replace('reflow{n}','held{n}'))
s=re.sub('groups=.*','groups='+repr(groups),src('verify.py'))
s=s.replace("arm+'.'+key+'.jpg'","arm+'.'+mode+key+'.jpg'").replace('count==288','count==448')
s=s.replace("       image=p.locator('#pictures img').nth(j).get_attribute('src')","       image=p.locator('#pictures img').nth(j).get_attribute('src')")
put('verify.py',s)
put('ballot_test.py',src('ballot_test.py'))
s=src('replay.html').replace('<option value="resize">Mid-drag resize</option>','<option value="narrow">Narrow mid-drag</option><option value="fixed">Constant width</option>').replace('Gold marks','Click a capture to enlarge it. Gold marks')
put('replay.html',s.replace('</section>','<dialog id="zoomShot" style="max-width:94vw;max-height:94vh;padding:10px;border:0"><button onclick="this.parentElement.close()">Close</button><img style="display:block;max-width:100%;height:auto" alt="Enlarged drag trial"></dialog></section>'))
s=src('replay.js')
s="""const cues={};
for(const mode of ['narrow','fixed'])cues[mode]=['Start at 1280 pixels wide.','Drag the blue object 45 pixels right and 21 down. Keep holding.',mode==='fixed'?'Wait without moving the mouse.':'Narrow the viewport to 1040 pixels. Do not move the pointer.','Move just two pixels to the right. Compare the blue coordinates.','Release the object.','Undo the drag.','Redo it.'];
"""+s[s.index('let step=0;'):]
s=s.replace("{2:'narrow',3:'undo',4:'side'}","{1:'preview',2:'resized',3:'tiny'}").replace('.images[key]','.images[mode+key]')
s=s.replace("group.append(document.createTextNode('Side '+'AB'[i]),img);","group.append(document.createTextNode('Side '+'AB'[i]));group.append(img);")
s=s.replace('group.append(img);',"""const zoom=document.createElement('button');zoom.style.cssText='width:100%;padding:0;border:0;background:transparent;cursor:zoom-in';zoom.append(img);
   zoom.onclick=()=>{const dialog=$('zoomShot');dialog.querySelector('img').src=img.src;dialog.showModal()};
   group.append(zoom);""")
put('replay.js',s)
