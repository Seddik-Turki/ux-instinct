from pathlib import Path
import sys,json
sys.path.insert(0,'release')
from package import route
q=Path('brief.txt').read_text().strip()
assert route.guidance(q,True)==Path('proposed.txt').read_text()
tests=[]
def check(group,text,want):
 answer=route.guidance(text,True)
 tests.append(dict(group=group,brief=text,expected=want,actual='Archive current notes' in answer,length=len(answer)))
for phrase in ['saved versions','version history','earlier versions','previous versions','revision history','past versions','dated history','saved revisions','past drafts','earlier drafts','edit history','previous drafts']:
 check('phrasing',q.replace('saved versions',phrase),True)
for suffix in ['No restore.','Do not allow restoring.','View-only history.','Users can preview but cannot restore.','Keep the history read only.','Do not add a restore button.','No rollback.','Never allow restores.','History is for reference only.','The versions are immutable and cannot be restored.','Only allow previewing older versions.','No version history.']:
 check('exclusion',q+' '+suffix,False)
for x in ['newsroom','law office','film festival','translation studio']:
 check('renamed',q.replace('Cuehouse','Workbench').replace('theater company',x),True)
for x in ['Build a 3D stage planner with version history.','Create a chat room and show release notes.','Build a read-only comparison of document versions.','Create a version history screen for an offline messaging app.']:
 check('other',x,False)
Path('wording.json').write_text(json.dumps(tests,indent=2))
for t in tests:
 if t['expected']!=t['actual']:print(t['group'],t['brief'].split('word count and ')[-1].split(', alongside')[0] if t['group']=='phrasing' else t['brief'].split('project.')[-1])
print(len(tests),sum(t['expected']==t['actual'] for t in tests))

