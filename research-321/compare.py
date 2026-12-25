from pathlib import Path
import sys
lab=Path.cwd()
sys.path.insert(0,str(lab.parent/'research-319'))
from common import *
sizing=lab.parent/'research-310/responsive.py'
exec(get(sizing).replace('[(568,320),','[(320,640),(390,640),(441,700),(568,320),').replace(',(390,640)]',']').replace('<option value="auto">Fit window</option>','<option value="auto">Fit window</option>').replace('+(\'x\')',''))
original=out/'show2-sol-control.html'
fixed=lab/'scoped.html'
if __name__=='__main__':
 a=get(original)
 before='.schedule-scroller { overflow-x: auto; }'
 assert a.count(before)==1
 b=a.replace(before,'.schedule-scroller { position: relative; overflow-x: auto; }')
 fixed.write_text(b,encoding='utf8')
 fixed.with_suffix('.json').write_text(json.dumps(dict(original=matches(original)['output'],output=sha(fixed.read_bytes()))))
 rows=[dict(id='scope321',label='Loom · Phone layout',model='GPT-6.2 Sol · CSS adjustment',apps=[render(a),render(b)],task='Try scrolling the whole app sideways beside the rug cards. Then scroll sideways inside the weaving schedule. Can you reach the last week without shifting the page?')]
 s=get(root.parent/'research-58/review.template.html')
 s=s.replace('58-v1','321-Review-v1').replace('snapshot-58','snapshot-63').replace('storage-58','storage-63').replace('Round 58','Round 321 · Phone layout').replace('round58.csv','round321.csv').replace('Skill on ','Layout change on ')
 s=re.sub(r'<small>Both revisions.*?</small>','<small>One CSS change. Test at 320 or 390 px. Full screen uses your actual window size.</small>',s)
 s=responsive(s).replace('<option>320 × 640</option>','<option selected>320 × 640</option>')
 s=s.replace('function load(){',get(root/'toolbar.js')+chr(10)+'function load(){',1)
 Path('Review.html').write_text(s.replace('__RECORDS__',json.dumps(rows).replace('<',r'\u003c')),encoding='utf8')
