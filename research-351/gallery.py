from pathlib import Path
import sys
sys.path.insert(0,str(Path('../research-347').resolve()))
from workflow import *
from responsive import responsive
orig=out/'show1-astra-nudge.html'
md=matches(orig)
src=get(orig)
fixed=Path('five.html')
for k in ['brief','send','undo','redo','reset']:
 for pre in ['<symbol id="','href="#']:
  src=src.replace(pre+k+'"',pre+'icon-'+k+'"')
assert src==get(fixed)
rows=[dict(id='icon351',label='Pinwheel · Toolbar diagnostic',model=md['model'],apps=[render(get(Path("two.html"))),render(src)],task='In top view, rotate the blue leaf. Try the toolbar buttons for Undo, Redo and Reset camera. Compare with Ctrl+Z after dragging.')]
s=get(root.parent/'research-58/review.template.html')
s=s.replace('58-v1','351-Review-v1').replace('snapshot-58','snapshot-63').replace('storage-58','storage-63').replace('Round 58','Round 351 · Pinwheel').replace('round58.csv','round351.csv').replace('Skill on ','ID repair on ').replace('model,skill,','model,id_repair,')
s=re.sub(r'<small>Both revisions.*?</small>','<small>Same generated app on both sides. One copy has three additional icon IDs renamed. Reopen simulates closing and restoring this workspace. Full screen keeps your edits. ↗ opens a fresh tab.</small>',s)
s=responsive(s).replace('</style>','#panels .screenActions button:last-child::after{content:"New tab"}@media(max-width:370px){#panels .screenActions button:last-child::after{content:none}}</style>',1)
Path('Review.html').write_text(s.replace('__RECORDS__',json.dumps(rows).replace('<',r'\u003c')),encoding='utf8')
