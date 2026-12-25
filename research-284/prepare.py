from pathlib import Path
import re
src=Path('../research-282')
for f in ['template.py','replay.html','replay.js','verify.py','visual_test.py','live.py','ballot_test.py','visual.html','visual.js','responsive.py']:
 s=(src/f).read_text(encoding='utf8').replace('282','284').replace('Reopen','Review').replace('research-270','research-284').replace('Keyboard recovery','Daybreak').replace('planet','pedestal').replace('Planet','Cobalt').replace('Skull','Ember').replace('Crystal','Sunbeam')
 if f=='replay.html':s=s.replace('</select>','<option value="reload">Reload during drag</option></select>').replace('Each pair shows X and Z in metres.','Each pair shows X and Z in metres. Tap a capture to enlarge it.')
 if f=='verify.py':
  s=s.replace("fields={'reopen':","fields={'reload':pictures,'reopen':").replace('count==432','count==512')
  s=re.sub(r"d=json.loads\(Path\('\.' .*?\.read_text\(\)\)", "d=json.loads(Path('outputs',name+'-'+arm+'.'+mode).read_text())",s)
  s=s.replace("Path('275' if arm=='nudge' else '270',name+'-nudge.'+key+'.jpg')","Path('outputs',name+'-'+arm+'.'+key+'.jpg')")
 if f=='visual_test.py':s=s.replace("Path('../research-'+('275' if j==side else '270'))/'outputs'", "Path('outputs')").replace("+'initial.jpg'","+'.jpg'")
 Path(f).write_text(s,encoding='utf8')
