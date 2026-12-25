from pathlib import Path
import json,shutil
source=Path('../research-139')
for f in source.iterdir():
 if f.suffix not in ('.py','.js','.html'):continue
 if f.stem in ('prepare','study','host','Review','Revision','dialog','inline','add_sequential'):continue
 s=f.read_text(encoding='utf8')
 if f.stem in ('compare','live','check_sequence','report','ballot_test'):
  s=s.replace("['Review']","['Review','Revision']").replace('139/','142/').replace('139-','142-').replace('Round 139','Round 142').replace('2.17.25','2.17.26').replace('research-132','research-139').replace('960','1920')
 if f.stem=='compare':s=s.replace("[('Review','control')]","[('Review','control'),('Revision','prior')]")
 if f.stem=='report':
  s=s.replace("arms=['control','nudge']","""tests['Recovery across layouts']='sequential.pass cross.both queue.protected queue.count interruption.pass'
arms=['control','prior','nudge']""").replace('| Without | 2.17.26 |','| Without | 2.17.25 | 2.17.26 |').replace('|---|---:|---:|','|---|---:|---:|---:|').replace('Glasshouse-139.zip','Glasshouse-142.zip').replace('[Blind comparison]','[Previous vs revised](http://127.0.0.1:48731/142/Revision) · [Blind comparison]')
  s=s.replace("('journey','queue','cross','movement','interruption','sequential')","('journey','queue','cross','movement','interruption','sequential')")
 if f.stem=='monitor':s=s.replace('==8','==12')
 if f.stem=='batch':s=s.replace("if sys.argv[1] in n and n not in done","if sys.argv[1] in n and n.endswith('nudge') and n not in done")
 Path(f.name).write_text(s,encoding='utf8')

