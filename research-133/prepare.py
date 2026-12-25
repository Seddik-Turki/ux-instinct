from pathlib import Path
for n in ['compare.py','live.py','check_sequence.py','ballot_test.py','replay.html','replay.js','samples.py']:
 s=(Path('../research-127')/n).read_text(encoding='utf8').replace('/127/','/133/').replace("'127/","'133/").replace("127-'+","133-'+").replace("Round 127","Round 133")
 s=s.replace("['escape','capture','blur','commit']","['End','Cancel','touchEnd','touchCancel']").replace("mode=='escape'","mode=='End'")
 if n=='compare.py':
  s=s[:s.index("   task=")]+"""   task='Drag the blue kiln. While still holding it, move a second finger over it. Release the first pointer and try Undo, then Redo. On a desktop without touch, step through the recorded gestures. The extra buttons let you interrupt a drag using focus or capture loss.'
"""+s[s.index("   rows.append"):]
 if n=='replay.html':
  s=s[:s.index('<option')]+"""<option value="End">Mouse + touch</option><option value="Cancel">Second touch cancelled</option><option value="touchEnd">Two fingers</option><option value="touchCancel">Both fingers cancelled</option>"""+s[s.index('</select>'):]
  s=s.replace('A dash means the first undo failed, so the test stopped. ','')
 if n=='replay.js':
  s=s[:s.index(' const actions')]+""" const actions=['Start','First pointer drags','Second pointer moves','First pointer continues',mode==='touchCancel'?'Cancel both':'Release','Undo','Redo']
 $('story').textContent='The kiln should stay still during the second pointer move. Cancelling both touches should restore the start. A completed move should take one Undo.';
 """+s[s.index(" $('metric1')"):]
 if n=='samples.py':
  s=s.replace("read(dest if dest.exists() else Path(f.stem+'.escape.json'))","read(dest)").replace("assert not r.get('issue')","assert r['valid'] and not r.get('issue')").replace("'start','moved','returned','preview','after','redo','undo'","'start','held','otherMove','next','drop','undo','redo'")
 Path(n).write_text(s,encoding='utf8')
