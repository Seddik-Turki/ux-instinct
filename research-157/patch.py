from pathlib import Path
src=Path('../research-150')
for name in ['compare.py','live.py','ballot_test.py','check_sequence.py','replay.js','replay.html']:
 s=(src/name).read_text(encoding='utf8').replace('150','157').replace('2.17.28','2.17.30').replace('Glasshouse','Plinth').replace("['Review','Revision']","['Review']").replace("[('Review','control'),('Revision','prior')]","[('Review','control')]")
 if name=='compare.py':
  s=s[:s.index('   task=')]+"""   task='In Paper Orbit, start a chat draft. Change the wall label and try Undo, then Redo. Switch exhibits and return. Use Reopen and check both edits. Try sending offline, then type another draft without clicking back. Reconnect and inspect the conversation.'
"""+s[s.index('   rows.append'):]
  s=s[:s.index('Try Up and Down')]+'The replay shows recorded edits, queued messages and typing after Send. '+s[s.index('Reopen simulates'):]
 if name=='check_sequence.py':
  s=s[:s.index('    for mode in')]+"""    for mode in ['typing','history','choice','edits','recovery','queue','close','stale']:
"""+s[s.index('     p.select_option'):]
  s=s.replace('==2432','==512').replace("mode=='tabs'","mode=='typing'")
 if name=='replay.html':
  s=s[:s.index('<option')]+''.join('<option value="'+k+'">'+v+'</option>' for k,v in [('typing','Keep typing after Send'),('history','Undo after Send'),('choice','Change focus'),('edits','Edit a wall label'),('recovery','Reopen'),('queue','Send offline'),('close','Close while offline'),('stale','Two tabs, one draft')])+s[s.index('</select>'):]
 if name=='replay.js':
  s=s[:s.index(' const recipe')]+""" const mode=$('method').value;
 const [story,first,second,...actions]={
 typing:['Send Signal 419. After 400 ms type Iris 174 without another click. Reconnect the offline version.','Online','Offline','After Send','Type Iris 174','Settled draft','Copies sent'],
 history:['Send Signal 419. Enter Iris 174 as a single edit. Undo twice, then redo. Watch for sent text returning.','Keys','Browser','New draft','Undo','Undo again','Redo'],
 choice:['After sending, immediately type Dahlia 386 or click the wall label first and type there.','Chat','Wall label','Text entered','Field focused','Chat draft','Copies sent'],
 edits:['With a chat draft present, edit the label and use native history. Then save and switch exhibits.','Action','Both intact','Undo','Redo','Save','Return'],
 recovery:['Check the saved label and draft after reopening. In the second test two tabs edited different fields.','Source','Kept','Label','Draft','Label','Draft'],
 queue:['Send Signal 419 while offline and type Orchid 792. Reconnect twice, then reopen.','Draft','Delivery','Send','Type again','Reconnect','Reopen'],
 close:['Offline, send Ready 846 twice in Orbit, send Again 325 once in Loom, and type Pending 702 in Loom. Close, reopen and reconnect. Counts show Ready / Again.','Counts','Draft','Loom before close','Loom on reopen','Orbit final','Loom final'],
 stale:['Start Cuttings 305 in tab one. Replace it with Seedlings 743 in tab two. Close tab two, switch exhibits and reopen.','First tab','Second tab','Open','Replace','Close','Loom / Orbit']
 }[mode];
 $('story').textContent=story;
 $('metric1').textContent=first;
 $('metric2').textContent=second;
"""+s[s.index(" $('move').textContent"):]
 Path(name).write_text(s,encoding='utf8')
