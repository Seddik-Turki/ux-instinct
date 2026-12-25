from pathlib import Path
import hashlib,zipfile,subprocess,json,sys
assert not Path('freeze.json').exists()
src=Path('../research-170')
archive=next(Path('../research-172').glob('UX*.zip'))
def write(name,s):Path(name).write_bytes(s.encode())
write('brief.txt',"""Build Waxwing, a record label's release desk for three upcoming albums called Glass Harbor, Soft Static and Low Orbit. Each album needs original sleeve artwork, an artist, a catalog number, a release date and a tracklist with durations. The label team can change the track order, revise the liner notes and chat with the artist. Populate the catalog, notes and conversations with realistic material. Include an offline switch and a message outbox. Use localStorage as the simulated backend. Return one complete standalone HTML file inline in a single fenced HTML block. No external resources or web access. Use only this synthetic project.""")
write('protocol.md',"""Freeze 2.17.34 before examining routing. No prompt tuning or quality retries. Two fresh runs per arm and model on Astra 6.3 and Sol 6.2 medium. Supply the automatic hook response inline for the skill arm even if empty. No extra design skill. Shared HTML constraints. Separate visual preference from the behavioral outcome. This is a new brief in a domain used in the routing tests.

Primary outcome follows Airshift. Keep edits and drafts separate across albums, reopening and two tabs. Preserve post-send undo and redo via browser commands and keyboard. Continue typing on Send online and offline. Deliver queued messages once while preserving the next draft. Keep intentional repeats across offline close and reconnect. Secondary tests cover focus changes, history across fields, same-draft conflicts, responsive fit, immediate close and reorder persistence. If manual reordering is absent, record it explicitly.""")
for f in src.iterdir():
 if f.suffix not in ('.py','.js','.html') or f.stem in ['freeze','Review','Revision','comparators']:continue
 s=f.read_text(encoding='utf8')
 if f.stem=='host':s=s.replace('research-168','research-172').replace('2.17.33','2.17.34').replace('4d6af3443e65cd019a4d867ba8077dc2feca68b4b875d9017a6a880d9f49cbd3',hashlib.sha256(archive.read_bytes()).hexdigest())
 if f.stem=='study':s=s.replace("  if args[2]!='nudge':continue","")
 if f.stem=='watch':s=s.replace("len(list(out.glob('*nudge.json')))==4","len(files)==8")
 if f.stem=='costs':s=s.replace('==12','==8').replace("'control','prior','nudge'","'control','nudge'")
 if f.stem in ['compare','live','verified','check_sequence','report','ballot_test','typecheck']:
  s=s.replace('170','173').replace("['Review','Revision']","['Review']").replace("('Review','Revision')","('Review',)").replace("[('Review','control'),('Revision','prior')]","[('Review','control')]").replace('2.17.33','2.17.34').replace('==1792','==896')
 if f.stem=='report':
  s=s.replace('Without | 2.17.32 | 2.17.34 |','Without | 2.17.34 |').replace('|---|---:|---:|---:|','|---|---:|---:|').replace("in ['control','prior','nudge']","in ['control','nudge']").replace('[Previous vs revised](http://127.0.0.1:48731/173/Revision) · ','').replace('Radio production','Release desk')
 if f.stem in ('compare','replay','report','samples'):
  for a,b in [('Airshift','Waxwing'),('Dawn Patrol','Glass Harbor'),('Dawn','Glass Harbor'),('B Side','Soft Static'),('the script','the liner notes'),('Script','Notes'),(' script ',' notes '),('a script','liner notes'),('segment','track'),('Switch shows','Switch albums'),('switch shows','switch albums')]:s=s.replace(a,b)
 write(f.name,s)
Path('fix').mkdir()
with zipfile.ZipFile(archive) as z:
 for n in ['route.py','library.json']:Path('fix',n).write_bytes(z.read('package/'+n))
from study import *
event=subprocess.check_output([sys.executable,'fix/route.py','hook-inline'],input=json.dumps({'prompt':prompt('show1')}),encoding='utf8')
hint=json.loads(event or '{}').get('hookSpecificOutput',{}).get('additionalContext','')
write('revised.txt',hint)
write('freeze.json',json.dumps(sign(),indent=2))
write('selectors.json','{}')
print(len(hint),hint[-180:])
