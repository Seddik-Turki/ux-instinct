from pathlib import Path
import re
src=Path('../research-188')
for name in ['compare.py','live.py','replay.html','replay.js','check_sequence.py','ballot_test.py']:
 s=(src/name).read_text(encoding='utf8').replace('188','190')
 if name=='compare.py':
  s=re.sub("   task='.*'","   task='Select the blue piano. Tap Right four times, then Left four times. Try Up and Down. Switch to overhead and repeat. Does the piano move in the direction of the key and come back to its starting point?'",s)
  s=re.sub('<small>Judge.*?</small>','<small>Judge the design first. In Solo, try the arrow keys on a selected object. Recorded results show screen movement and world coordinates for both cameras.</small>',s)
 if name=='replay.html':
  s=re.sub('<option.*?</select>','<option value="front">Audience view</option><option value="top">Overhead view</option></select>',s)
  s=s.replace('<th>Lamp</th>','<th>Stage X, Z</th>')
  s=re.sub('<small>.*?</small>','<small>Screen movement is measured in canvas pixels relative to the previous step. Stage coordinates are in metres. A positive screen Y goes down.</small>',s)
 if name=='replay.js':
  s=re.sub(' const actions=.*'," const actions=['Select piano','Right × 4','Left × 4 to return','Up × 4','Down × 4 to return','Left × 4','Right × 4 to return','Down × 4','Up × 4 to return']",s)
  s=re.sub(r" \$\('story'\).*"," $('story').textContent='Compare the key with the direction of movement. The opposite key should return the piano to the same stage position.'",s)
  s=s.replace("='Piano'","='Direction'").replace("='Sofa'","='Δ X, Y'").replace(' / 8 ·',' / 9 ·').replace('step===7','step===8').replace('%8','%9')
 if name=='check_sequence.py':s=s.replace("['key','escape','blur']","['front','top']").replace('range(8)','range(9)').replace("mode=='key'","mode=='front'").replace('==768','==576')
 Path(name).write_text(s,encoding='utf8')
