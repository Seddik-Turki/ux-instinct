from pathlib import Path
for file in ['compare.py','replay.html','replay.js','ballot_test.py','live.py','check_sequence.py']:
 s=Path('../research-249',file).read_text(encoding='utf8').replace('249','251').replace('Offline handoff','Selection after interruption')
 if file=='compare.py':
  s=s.replace("read(Path(f'previews-","read(Path(f'../research-249/previews-").replace('delay{n}','selection{n}')
  s=s[:s.index('Try sending')]+'Select a word in the document, switch away and return. Replace it without clicking, then undo and redo. The replay tests this while a second tab holds a new chat draft.'+s[s.index("'\n   rows.append"):]
 if file=='replay.html':
  s=s[:s.index('<option')]+'<option value="chat">Draft in second tab</option><option value="idle">Idle second tab</option>'+s[s.index('</select>'):]
  s=s.replace('<th>Draft</th><th>Signal 419</th><th>Pine in log?</th>','<th>Document</th><th>Selection</th><th>Focused?</th>')
 if file=='replay.js':
  s=s[:s.index(' const mode=')]+""" const mode=$('method').value,count=6;
 $('story').textContent='Select Pollen in the notes. '+(mode==='chat'?'Type Signal 419 in chat in a second tab.':'Visit a second tab without typing.')+' Return to the notes and type Willow without clicking.';
 $('move').textContent=(step+1)+' / 6 · '+['Select a word','Return from second tab','Replace selection','Undo','Redo','Save, close both and reopen'][step];
 $('explain').textContent='The document label checks the entire text. Gold marks changes. Use ← and → on the replay buttons.';
 const headers=document.querySelectorAll('#replay th');
 headers[2].textContent=step===5?'Field':'Selection';
 headers[3].textContent=step===5?'Restored':'Focused?';
"""+s[s.index(" $('backStep').disabled"):]
 if file=='check_sequence.py':
  s=s.replace('for t in range(8)','for t in range(6)').replace('1024','384').replace("mode=='back'","mode=='chat'")
 Path(file).write_text(s,encoding='utf8')
