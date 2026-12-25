from review437 import *
page=sys.argv[1]
assert page in ['Review','Revision']
needed={('control' if page=='Review' else 'prior'),'nudge'}
for n in cfg:
 if n.split('-')[-1] in needed:
  assert all(grade(n,m) for m in modes)
  assert len(pair(out/(n+'.html')))==121
controls()
build(page)
