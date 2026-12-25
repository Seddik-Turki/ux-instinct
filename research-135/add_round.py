from pathlib import Path
for n in ['samples.py','replay.html','replay.js','check_sequence.py','report.py']:
 p=Path(n)
 s=p.read_text(encoding='utf8').replace("'sentNative']","'sentNative','roundKey','roundNative']").replace('1408','1664')
 if n=='samples.py':
  s=s.replace(' return dict(ime=ime,',""" def trip(mode):
  r=read(f.with_suffix('.round'+mode))
  assert not r.get('issue') and not r['errors']
  return [['Edited' if r[k][0]==r['new'][0] else 'Changed',r[k][1] or 'Empty'] for k in ['new','undo1','redo','undoNote']]
 return dict(roundKey=trip('shortcut'),roundNative=trip('browser'),ime=ime,""")
 if n=='replay.html':s=s.replace('</select>','<option value="roundKey">Single undo · keys</option><option value="roundNative">Single undo · browser</option></select>')
 if n=='replay.js':
  s=s.replace("sent=mode.startsWith('sent')","round=mode.startsWith('round'),sent=round||mode.startsWith('sent')").replace("sent?['Undo new draft'","round?['Type new draft','Undo once','Redo','Undo notes']:sent?['Undo new draft'").replace("sent?'Edit notes.","round?'After sending, type Iris 174 one character at a time. Undo once, then redo. Undoing notes should leave Iris 174 intact.':sent?'Edit notes.")
 if n=='report.py':
  s=s.replace("arms=['control'","""tests['Single undo and redo restores typed draft']='roundshortcut.newDraft roundbrowser.newDraft'
tests['Plus independent notes Undo']='roundshortcut.pass roundbrowser.pass'
arms=['control'""").replace('Quantity arrows Short','Quantity arrows, Short').replace('or Undo after Send','Undo after Send or Single undo')
 p.write_text(s,encoding='utf8')
