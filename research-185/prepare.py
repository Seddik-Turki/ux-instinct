from pathlib import Path
import shutil
src=Path('../research-183')
Path('repeat').mkdir(exist_ok=True)
for name in ['probe.py','repeat.py','samples.py','compare.py','check_sequence.py','ballot_test.py','live.py','replay.html','replay.js']:
 s=(src/name).read_text(encoding='utf8').replace("sys.path.append('../research-173')","").replace('183/','185/').replace('Round 183','Round 185').replace('round183-','round185-').replace("'183-'","'185-'")
 if name=='compare.py':
  s=s.replace('research-167','research-173').replace('2.17.34 on','2.17.38 on').replace("[('Review','control')]","[('Review','control'),('Revision','prior')]")
 if name in ['ballot_test.py','check_sequence.py']:s=s.replace("['Review']","['Review','Revision']").replace('==160','==320')
 Path(name).write_text(s,encoding='utf8')
for folder in ['.','repeat']:
 for action in ['confirm','cancel']:
  for f in (src/folder).glob('show*.'+action):
   dest=Path(folder)/f.name.replace('nudge','prior')
   if not dest.exists():shutil.copyfile(f,dest)

