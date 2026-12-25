"""Replay plain apps with read-only storage checks after each step."""
from motion import *
from inspect import getsource
dest=lab/'diagnostic';dest.mkdir(exist_ok=True)
def present(p):
 values=p.evaluate('Object.values(localStorage)')
 return ''.join(k if any(marker in v for v in values) else '-' for k,marker in [('W',prefix),('N',note)])
s=getsource(trial).replace('path=folder/', 'path=dest/').replace('image=sha(p.screenshot(path=path.with_suffix(\'.\'+k+\'.jpg\'),quality=76))','markers=present(p)').replace('c.close();a.close()',"""c.close();a.wait_for_timeout(330);row['closedOther']=present(a);a.close()""").replace("[row[k]['text'][:9] for k in order(m)]","[row[k]['markers'] for k in order(m)]+[row['closedOther']]")
assert 'screenshot' not in s and 'closedOther' in s
exec(s)
if __name__=='__main__':
 with browser() as b:
  for n in cfg:
   if n.endswith('-control'):
    for m in modes:trial(b,n,m)
