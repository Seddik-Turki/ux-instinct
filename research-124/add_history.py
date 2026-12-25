from pathlib import Path
def edit(f,a,b):
 p=Path(f)
 s=p.read_text(encoding='utf8')
 assert a in s
 p.write_text(s.replace(a,b),encoding='utf8')
edit('samples.py',' return dict(tabs=',""" def history(kind):
  from exercise import cfg
  if cfg[f.stem].get('modal'):return [['Separate dialog','Unavailable']]*4
  data=read(f.with_suffix('.'+kind))
  values=[data[('after' if kind=='history' else '')+str(i)] for i in range(4)]
  return [['Edited' if 'Pollen 864' in a else 'Original',b] for a,b in values]
 return dict(native=history('native'),keyboard=history('history'),tabs=""")
edit('replay.html','</select>','<option value="keyboard">Keyboard undo</option><option value="native">Browser undo</option></select>')
edit('replay.js',' const actions=tabs?',""" const undo=['keyboard','native'].includes($('method').value);
 const actions=undo?['Undo method','Undo chat','Redo method','Redo chat']:tabs?""")
edit('replay.js',"$('story').textContent=tabs?", """$('story').textContent=undo?'Original app recording. Edit the method, then type “Signal 419” in chat. Undo each in order and redo both. Watch which field changes.':tabs?""")
edit('replay.js','textContent=tabs?','textContent=(tabs||undo)?')
edit('check_sequence.py',"'recipe','queue'","'recipe','queue','keyboard','native'")
for n in ['check_sequence.py','report.py']:edit(n,'==192','==320')
edit('report.py','or Offline send','Offline send, Keyboard undo or Browser undo')
edit('report.py','The live frames have isolated simulated storage','The live frames use scoped shadow DOM controls in place of child documents that cannot be read in an opaque sandbox. Native history can differ there. Use the two history recordings to compare unmodified applications. Live frames have isolated simulated storage')

