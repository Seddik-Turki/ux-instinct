from pathlib import Path
src=Path('../research-198')
for n in ['compare.py','samples.py','replay.html','replay.js','check_sequence.py','ballot_test.py','live.py']:
 s=(src/n).read_text(encoding='utf8').replace('from lost import base','from branch import base,modes,steps').replace('198','201')
 if n=='compare.py':
  a=s.index("   task=")
  b=s.index("   rows.append",a)
  s=s[:a]+"""   task='Tap Right on the red workbench and undo it. Drag the blue cabinet, press Escape before releasing, then redo. Which object moves? Compare with releasing the cabinet normally.'
"""+s[b:]
  s=s.replace('Interrupted movement','Redo after a drag').replace('The first three recordings check whether a held key and a tap undo as two moves.', 'The first five recordings compare cancelled drags with completed moves and a keyboard baseline.')
 if n=='samples.py':
  s=s.replace("t=read(base/(f.stem+'.'+k))","t=read(base.parent/'research-198'/(f.stem+'.'+k))")
  s=s.replace(' return result\ndef images',""" for k in modes:
  t=read(base/(f.stem+'.'+k))
  assert t['source']==matches(f)['output'] and not t.get('issue') and not t['errors'],(k,f)
  result['drag'+k]=[[', '.join(format(z,'.2f') for z in t[x][i]) for i in [1,0,2]] for x in steps]
 return result
def images""")
 if n=='replay.html':
  s=s.replace('<option value="keyblur">',''.join('<option value="drag'+k+'">'+v+'</option>' for k,v in [('escape','Escape during drag'),('blur','Focus leaves the viewer'),('capture','Pointer capture lost'),('commit','Complete the drag'),('idle','Keyboard only')])+'<option value="keyblur">')
 if n=='replay.js':
  s=s.replace("const historyMode=mode.startsWith('key');","const branch=mode.startsWith('drag'), historyMode=branch||mode.startsWith('key');")
  s=s.replace('const actions=historyMode?',"""const interrupt={dragescape:'Escape',dragblur:'Lose focus',dragcapture:'Release pointer capture',dragcommit:'Keep dragging',dragidle:'Wait'}[mode];
 const idle=mode==='dragidle';
 const actions=branch?['Start','Workbench right','Undo workbench',idle?'Wait':'Drag cabinet',interrupt,idle?'Wait':'Release','Select workbench','Redo','Undo','Redo again','Reload']:historyMode?""")
  s=s.replace(" $('move').textContent=", """ if(branch){
  $('story').textContent='Move the workbench right and undo. '+(idle?'Skip dragging. ':mode==='dragcommit'?'Drag the cabinet and release normally. ':'Drag the cabinet. '+interrupt+' before letting go. ')+'Select the workbench, redo, undo and redo again. Reload.';
  $('measurement').textContent=(mode==='dragcommit'?'The new cabinet move should replace the undone workbench move.':'After Redo only the workbench should have moved.')+' Dots show displacement from the start. Coordinates are X and Z in metres. Compare Reload separately.';
 }
 $('move').textContent=""")
  s=s.replace('dx*70','dx*25').replace('dz*70','dz*25')
 if n=='check_sequence.py':
  s=s.replace("for mode in ['keyblur'","for mode in ['drag'+k for k in modes]+['keyblur'").replace('range(9 if','range(11 if mode.startswith("drag") else 9 if').replace('==1072','==1952').replace("mode=='keyblur'","mode=='dragcapture'")
 Path(n).write_text(s,encoding='utf8')
