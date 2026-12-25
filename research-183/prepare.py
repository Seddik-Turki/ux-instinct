from pathlib import Path
import re
for name in ['compare.py','live.py','check_sequence.py','ballot_test.py','replay.html','replay.js']:
 s=(Path('../research-182')/name).read_text(encoding='utf8').replace('182','183')
 if name=='compare.py':
  s=re.sub("   task='.*'","   task='In Glass Harbor, start a message, switch albums and return. Reopen and check your draft. Use Recorded test to see how simultaneous edits from two tabs interact. The live panels are independent.'",s)
  s=s.replace('Replay shows the end of the field and whether unfinished text was found in local storage at each measured point.', 'Recordings use two tabs sharing storage. After closing both, a fresh tab reads the saved draft.')
 if name=='check_sequence.py':
  s=s.replace("['chatconfirm','chatcancel','notesconfirm','notescancel']","['confirm','cancel']").replace('range(4):\n      assert','range(5):\n      assert').replace('==256','==160').replace("'chatconfirm'","'confirm'")
 if name=='replay.html':
  s=re.sub('<option.*</select>','<option value="cancel">Cancel composition</option><option value="confirm">Confirm composition</option></select>',s)
  s=s.replace('<th>End of field</th><th>Unfinished text in storage</th>','<th>First tab</th><th>Second tab</th><th>Found in storage</th>').replace('A dash means storage was not sampled at this step.', 'At the last step the first column shows the freshly reopened draft. Storage lists matching text fragments.')
 if name=='replay.js':
  s=re.sub(r" \$\('story'\).*"," $('story').textContent='Start composing Japanese text in tab one. Replace the draft in tab two. '+(confirm?'Confirm the text in tab one. Check whether both edits survive.':'Cancel in tab one. Check whether Remote 427 survives.');",s)
  s=s.replace(" / 4 · "," / 5 · ").replace("'While composing',","'While composing','Second tab edits',").replace('step===3','step===4').replace('%4','%5')
 Path(name).write_text(s,encoding='utf8')
