from review442 import *
page=sys.argv[1]
assert page in ['Review','Revision']
needed={('control' if page=='Review' else 'prior'),'nudge'}
for n in cfg:
 if n.split('-')[-1] in needed:
  assert all(grade(n,m) for m in modes if not (m=='chat' and cfg[n].get('blockedChat')))
  assert len(pair(out/(n+'.html')))==124
controls()
build(page)
