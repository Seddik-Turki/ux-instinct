import probe,inspect
from probe import *
import inspect
s=inspect.getsource(probe.runone)
s=s.replace("click(p,n,'save');snap('edition')","""click(p,n,'save')
    show(p,n,'essay')
    actions(p,'button:visible:text-is("Save version")')
    snap('edition')""")
s=s.replace("    show(p,n,'chat');snap('restored')","""    snap('one')
    show(p,n,'essay')
    actions(p,['?details:visible:not([open]) summary',cfg[n]['restore']])
    show(p,n,'chat');snap('restored')""")
s=s.replace("elif m=='restore':","elif m=='separate':")
exec(s,vars(probe))
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for n in ('show1-sol-nudge','show2-sol-nudge'):
  probe.runone(b,n,'separate')
  f=dest/(n+'.separate.json')
  if not f.exists():continue
  z=read(f)
  print(n,[(k,z[k]['values'][:2]==z['edition']['values'][:2],z[k]['sent'],z[k]['values'][2]) for k in ['one','restored','reopen']])
 b.close()

