from pathlib import Path
src=Path('../research-201')
for name in ['compare.py','samples.py','live.py','ballot_test.py','check_sequence.py','replay.html','replay.js']:
 s=(src/name).read_text(encoding='utf8').replace('201','207')
 if name=='compare.py':
  a=s.index("   task=")
  b=s.index("   rows.append",a)
  s=s[:a]+"""   task='Select the red workbench and hold Right. While the key is down, drag the blue cabinet. Release the key and then the mouse. Undo twice. Try again, pressing Escape before releasing the mouse.'
"""+s[b:]
  s=s.replace('Redo after a drag','Held key during drag').replace('The first five recordings compare cancelled drags with completed moves and a keyboard baseline.', 'The first five recordings vary the order of key release, mouse drag and cancellation.')
 if name=='replay.html':
  a=s.index('<option value="dragescape">')
  b=s.index('<option value="keyblur">')
  s=s[:a]+''.join('<option value="drag'+k+'">'+v+'</option>' for k,v in [('repeat','Repeat while dragging'),('overlap','Release key during drag'),('released','Release key first'),('cancel','Escape during drag'),('repeatcancel','Repeat then Escape')])+s[b:]
 if name=='replay.js':
  a=s.index(' const interrupt=')
  b=s.index(':historyMode?',a)
  s=s[:a]+""" const repeat=mode.startsWith('dragrepeat'), cancel=mode.endsWith('cancel'), released=mode==='dragreleased';
 const actions=branch?['Start',released?'Hold and release Right':'Hold Right','Drag cabinet',repeat?'Right repeats':'Pause',released?'Wait':'Release Right',cancel?'Press Escape':'Hold pointer','Release pointer','Undo','Undo again','Redo','Redo again','Reload']"""+s[b:]
  a=s.index(' if(branch){')
  b=s.index(" $('move').textContent=",a)
  s=s[:a]+""" if(branch){
  $('story').textContent='Hold Right on the workbench for four keydowns. '+(released?'Release Right. ':'Keep holding Right. ')+'Drag the cabinet. '+(repeat?'Let Right repeat once. ':'')+(released?'':'Release Right. ')+(cancel?'Press Escape. ':'')+'Release the mouse, undo twice, redo twice and reload.';
  $('measurement').textContent='Watch the cabinet between steps 3 and 5. A held workbench key should not move the cabinet. '+(cancel?'Escape should cancel only the drag.':'The first Undo should reverse only the drag.')+' X and Z are in metres.';
 }
"""+s[b:]
 if name=='check_sequence.py':
  s=s.replace('range(11 if','range(12 if').replace('==1952','==2032').replace("mode=='dragcapture'","mode=='dragrepeat'")
 Path(name).write_text(s,encoding='utf8')
