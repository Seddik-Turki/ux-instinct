from pathlib import Path
import json
root=Path(__file__).resolve().parent
p=root/'Start.html'
s=p.read_text(encoding='utf8')
if len([r for r in json.loads((root/'audit.json').read_text()) if r['verified']])==27:
 s=s.replace('The review adds completed pairs as the study runs. Refresh to see more. The planned 12 pairs cover','The 12 pairs cover')
if 'Repaired.html' not in s:
 s=s.replace('<details><summary>Open after voting',"""<section><h2>Will the next words land in the right place?</h2><p><a href="../research-61/Resume.html">Try the form recovery test →</a> Return to an unfinished sentence and type in the middle. This follow-up used a separate project guide.</p></section>
<details><summary>Open after voting""")
 s=s.replace('<a href="Ballots.html">','<a href="Results.html">See measured outcomes</a><a href="Repaired.html">Replay the startup fixes</a><a href="Ballots.html">').replace('../research-57/Compare.html','../research-60/Compare.html')
 s=s.replace('Review and recovery have separate ballots.','Review, recovery and repairs have separate ballots. The form trial has its own CSV outside this reader.')
p.write_text(s,encoding='utf8')
p=root/'Ballots.html'
s=p.read_text(encoding='utf8')
if "'58-repair':" not in s:
 s=s.replace("labels={'58':","labels={'58-repair':'58 · Startup repairs','58':").replace('51|58-recovery|58)','51|58-recovery|58-repair|58)').replace("id==='58'?['sound'","['58','58-repair'].includes(id)?['sound'")
 p.write_text(s,encoding='utf8')
p=root/'desk.py'
s=p.read_text().replace("root.parent/'research-57'","root.parent/'research-60',root.parent/'research-61'")
p.write_text(s)
