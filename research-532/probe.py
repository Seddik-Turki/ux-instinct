import sys
from pathlib import Path
sys.path.insert(0,str(Path('../research-531').resolve()))
from probe import *
old=Path('../research-529/release/ux-instinct/scripts/visual-probe.js').read_text()
new=old.replace('  for (const node',Path('focus.js').read_text().rstrip()+'\n  for (const node',1)
Path('visual-probe.js').write_text(new)
assert old!=new
with browser() as b:
 for k,p in each(b):
  rotate(p)
  state="()=>[document.activeElement.scrollTop,document.activeElement.selectionStart,document.activeElement.selectionEnd,window.scrollY,document.activeElement.value]"
  before=p.evaluate(state)
  base=p.evaluate(old)
  updated=p.evaluate(new)
  assert p.evaluate(state)==before
  assert all(flag in updated for flag in base)
  found=[x['kind'] for x in updated if x not in base]
  print(k,found,flush=True)
  Path(k+'.json').write_text(json.dumps(dict(old=base,new=updated)))
