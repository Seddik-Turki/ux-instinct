from pathlib import Path
import re
for name in ['build.py','qa.py','ballot_test.py']:
 s=Path('../research-103',name).read_text(encoding='utf8').replace('103','109')
 if name=='build.py':
  s=s.replace("['other','owner']","['capture']").replace("('start','first','second','partial','continued','final')","('initial','preview','afterLoss','released')").replace("r['correct']","r['rollback']")
  s=s.replace("Recorded two-finger test","Recorded drag interruption")
  s=re.sub(r'<select id="order".*?</select>','',s)
  s=s[:s.index(' const own=')]+""" const captions=['Starting positions','The drums move while the pointer is down','The stage loses pointer capture. The drums should return to the outline.','Pointer released. The interrupted move should stay cancelled.'];
"""+s[s.index(" $('caption').textContent"):]
  s=s.replace(' / 6 · ',' / 4 · ').replace('tick===5','tick===3').replace('%6','%4').replace("[$('order').value]",".capture").replace("$('order').onchange=()=>{tick=0;drawTrace()};","")
  s=s.replace('exec(s)',"""s=s.replace('Drag the blue drum kit and release.', 'Choose Release capture and drag the blue drum kit. Once capture is lost, check that the drums return to their starting point. Then drag again normally and release.')
exec(s)""")
 if name=='qa.py':
  s=s.replace("['other','owner']","['capture']").replace("    p.select_option('#order',order)","").replace('range(6)','range(4)').replace("['start','first','second','partial','continued','final']","['initial','preview','afterLoss','released']").replace("r['start']","r['initial']")
 Path(name).write_text(s,encoding='utf8')
