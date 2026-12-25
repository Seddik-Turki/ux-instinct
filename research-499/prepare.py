from pathlib import Path
def copy(num,k,changes=()):
 s=(Path('../research-'+str(num))/k).read_text(encoding='utf8').replace(str(num),'499')
 for a,b in changes:
  assert a in s,a
  s=s.replace(a,b)
 Path(k).write_text(s,encoding='utf8')
copy(495,'comparison.py',[('from trial import *',"""import sys
from pathlib import Path
sys.path.append(str(Path('../research-495').resolve()))
from trial import *
lab=Path.cwd()"""),("return ['control','nudge'] if page=='Review' else ['prior','nudge']","return ['control','prior']"),("for page in ['Review','Revision']:build(page)","build('Review')")])
copy(495,'steps.py')
copy(495,'render449.py',[('snapshot-63','snapshot-65'),('storage-63','storage-65')])
copy(495,'visual.js')
copy(495,'failures.json')
copy(498,'verify.py',[('==16','==113')])
copy(498,'ballot_test.py')

