from pathlib import Path
import re
fields=dict(resize='start moved narrow undo side redo large back last'.split())
def src(n):return Path('../research-235',n).read_text(encoding='utf8').replace('235','240').replace('Keyboard focus','Resize and undo')
def save(n,s):Path(n).write_text(s,encoding='utf8')
s=re.sub('fields=.*','fields='+repr(fields),src('compare.py'))
s=s.replace("    probes.append(trace)",'''    import base64
    trace['images']={k:base64.b64encode((lab/str(n)/(f.stem+'.'+k+'.jpg')).read_bytes()).decode() for k in ['narrow','side','undo']}
    probes.append(trace)''')
s=re.sub('   task=.*',"""   task=f'In Solo, select the blue {word} in the inventory and tap Right. Narrow your window, undo, resize and redo. Open the recorded trial to compare the original screen captures.'""",s)
save('compare.py',s.replace("id=f'focus","id=f'reflow"))
save('verify.py',re.sub('groups=.*','groups='+repr(fields),src('verify.py')).replace('count==896','count==288').replace('     if t+1',"""     if key in ['narrow','side','undo']:
      p.wait_for_function('Array.from(document.querySelectorAll("#pictures img")).every(x=>x.complete&&x.naturalWidth)')
      import base64
      for j,arm in enumerate(order):
       image=p.locator('#pictures img').nth(j).get_attribute('src')
       assert base64.b64decode(image.split(',')[1])==Path(str(n),name+'-'+arm+'.'+key+'.jpg').read_bytes()
     if t+1"""))
save('ballot_test.py',src('ballot_test.py'))
s=re.sub('<option value=.*?</select>','<option value="resize">Resize and undo</option></select>',src('replay.html'))
save('replay.html',s.replace('</section>','<div id="pictures" style="display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:8px"></div></section>'))
s="""const cues={resize:['Select the blue item at desktop width.','Tap Right once.','Narrow to 390 × 800. Compare labels below.','Undo in portrait.','Resize to 740 × 390. Check the shorter window below.','Redo in landscape.','Widen to 1280 × 800.','Undo again.','Redo again.']};
"""+src('replay.js').split('};\nlet step=0;')[1]
s=s.replace('function drawSteps','let step=0;\nfunction drawSteps').replace("$('steps').replaceChildren();","$('steps').replaceChildren();$('pictures').replaceChildren();")
save('replay.js',s.replace('  const tr=',"""  const key=({2:'narrow',3:'undo',4:'side'})[step];
  if(key){
   const img=new Image(),group=document.createElement('div');
   group.append(document.createTextNode('Side '+'AB'[i]),img);
   img.style.cssText='display:block;max-width:100%;height:auto';
   img.alt='Recorded viewport '+'AB'[i];img.src='data:image/jpeg;base64,'+rec.trace[Number(i===sides[index])].images[key];
   $('pictures').append(group);
  }
  const tr="""))
