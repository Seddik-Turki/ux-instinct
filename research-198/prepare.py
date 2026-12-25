from pathlib import Path
src=Path('../research-191')
def write(f,s):Path(f).write_text(s,encoding='utf8')
for f in ['compare.py','check_sequence.py','live.py','ballot_test.py','replay.html','replay.js','samples.py']:
 s=(src/f).read_text(encoding='utf8').replace('191','198')
 if f.endswith('.py') and f!='ballot_test.py':s='from lost import base\n'+s
 if f=='samples.py':
  s=s.replace(' return result\ndef images',""" for k in ['blur','switch','same']:
  t=read(base/(f.stem+'.'+k))
  assert t['source']==matches(f)['output'] and not t.get('issue') and not t['errors'] and t['trusted'] and t['lost']==(k=='blur'),(k,f)
  result['key'+k]=[[', '.join(format(z,'.2f') for z in t[x][i]) for i in [1,0,2]] for x in ['start','held','returned','next','undo1','undo2','redo1','redo2','opened']]
 return result
def images""")
 if f=='compare.py':
  s=s.replace('Joinery · Workshop planner','Joinery · Interrupted movement').replace('Select the blue cabinet from the list.', 'These are the earlier workshop designs. For the new test, hold Right on the blue cabinet, then tap Right once. Undo twice. Use Recorded test for a release outside the app.').replace('The recorded steps show all four camera views.', 'The first three recordings check whether a held key and a tap undo as two moves. The same designs appeared in round 191.')
  s=s.replace('get(Path(\'replay.html\'))','get(Path(\'replay.html\'))')
 if f=='replay.html':s=s.replace('<option value="front">','<option value="keyblur">Release outside the app</option><option value="keysame">Release in the app</option><option value="keyswitch">Move a different item</option><option value="front">')
 if f=='replay.js':
  s=s.replace("const visual=!","const historyMode=mode.startsWith('key');\n const visual=!historyMode&&!")
  s=s.replace("const actions=mode===","const actions=historyMode?['Start','Hold Right','Release and return','Tap Right','Undo tap','Undo hold','Redo hold','Redo tap','Reload']:mode===")
  s=s.replace("$('move').textContent=", """if(historyMode){
  $('story').textContent='Hold Right on the cabinet. '+(mode==='keyblur'?'Switch focus out of the app before releasing the key. Return to the cabinet.':mode==='keyswitch'?'Release the key and select the workbench.':'Release inside the app and select the cabinet again.')+' Tap Right once. Undo twice, redo twice and reload.';
  $('measurement').textContent='X and Z in metres. The first Undo should return to the held position. The second should return to the start. The dots show the cabinet and workbench relative to their starting points, independently of the camera.';
 }
 $('move').textContent=""")
  s=s.replace('  if(visual){',"""  if(historyMode){
   const fig=document.createElement('div');
   const title=document.createElement('strong');title.textContent=labels[j]+' · Movement in metres';fig.append(title);
   const canvas=document.createElement('canvas');canvas.width=640;canvas.height=260;
   canvas.style.cssText='width:100%;display:block;background:#f6f7f9;border-radius:8px';
   const ctx=canvas.getContext('2d');ctx.scale(2,2);
   ctx.font='12px system-ui';ctx.textAlign='center';
   const pos=(t,i)=>rows[t][i].split(', ').map(Number);
   for(let i=0;i<2;i++){
    const x=i*160+54,y=51;
    ctx.strokeStyle='#c8cfd5';ctx.strokeRect(x-38,y-38,137,81);
    ctx.beginPath();ctx.moveTo(x-38,y);ctx.lineTo(x+99,y);ctx.moveTo(x,y-38);ctx.lineTo(x,y+43);ctx.stroke();
    const a=pos(0,i),b=pos(step,i),dx=b[0]-a[0],dz=b[1]-a[1];
    const color=i?'#b63b2c':'#155997';
    ctx.fillStyle=color;ctx.strokeStyle=color;ctx.beginPath();ctx.moveTo(x,y);ctx.lineTo(x+dx*130,y-dz*130);ctx.stroke();
    ctx.beginPath();ctx.arc(x+dx*130,y-dz*130,5,0,2*Math.PI);ctx.fill();
    ctx.fillText((i?'Workbench':'Cabinet')+'  '+Math.hypot(dx,dz).toFixed(2)+' m',x+23,115);
   }
   fig.append(canvas);shots.append(fig);
  }
  if(visual){""")
 if f=='check_sequence.py':
  s=s.replace("['front','right'","['keyblur','keysame','keyswitch','front','right'").replace("range(4 if","range(9 if mode.startswith('key') else 4 if").replace('==640','==1072').replace("if t==1 and i==0 and mode=='back'","if t==5 and i==0 and mode=='keyblur'")
 write(f,s)
