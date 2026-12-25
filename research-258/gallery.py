from pathlib import Path
for file in ['compare.py','replay.html','replay.js','inspect_runs.py','check_sequence.py','ballot_test.py','live.py']:
 s=Path('../research-251',file).read_text(encoding='utf8').replace('251','258')
 if file=='inspect_runs.py':
  s=s.replace("['chat','idle']","['clear','replace']").replace("['selected','returned','replaced','undo','redo']","['initial','peer','writer','before','after']")
  s=s[:s.index(' rows=')]+""" rows=[['Writer' if i in (0,2) else 'Notes',d[k] or 'Empty','Unedited'] for i,k in enumerate(steps[:-1])]
 return rows+[['Reopened',d['after'] or 'Empty','Saved' if d['notes'] else 'Lost edit']]
"""+s[s.index('def trial'):]
  s=s[:s.index("    for k in ['kept'")]+"""    for k in ['shared','sync','exact','stale','private','notes','both']:row[k]=int(d[k])
"""+s[s.index('    rows.append(row)'):]
 if file=='compare.py':
  s=s[:s.index('   task=')]+"""   task='Start a chat draft, erase it and reopen the preview. The replay adds a second tab editing notes. Does an old draft come back?'
"""+s[s.index('   rows.append'):]
  s=s.replace('selection{n}','erase{n}').replace('Selection after interruption','Cleared drafts')
  s=s.replace(" Path(page+'.html')"," import sys\n sys.path.insert(0,str(root.parent/'research-257'))\n from responsive import responsive\n s=responsive(s)\n Path(page+'.html')")
 if file=='replay.html':
  s=s[:s.index('<option')]+"""<option value="clear">Erase draft</option><option value="replace">Replace draft</option>"""+s[s.index('</select>'):]
  s=s.replace('Document</th><th>Selection</th><th>Focused?', 'Tab</th><th>Draft</th><th>Notes')
 if file=='replay.js':
  s=s[:s.index(' const mode=')]+""" const mode=$('method').value,count=5;
 $('story').textContent='Type Signal 419 in chat and open a second tab. '+(mode==='clear'?'Erase the entire draft':'Replace it with Signal 580')+' in the first tab. Edit the notes in the second tab, save where available and close the writer first.';
 $('move').textContent=(step+1)+' / 5 · '+['Type a draft','Open notes tab','Change draft','Before editing notes','Close both and reopen'][step];
 $('explain').textContent='Gold marks changes between observations, including tab switches. A blank draft on reopening is inconclusive if the second tab never saw it. Use ← and → on replay buttons.';
"""+s[s.index(" $('backStep').disabled"):]
 if file=='check_sequence.py':s=s.replace("mode=='chat'","mode=='clear'").replace('range(6)','range(5)').replace('384','320')
 Path(file).write_text(s,encoding='utf8')
