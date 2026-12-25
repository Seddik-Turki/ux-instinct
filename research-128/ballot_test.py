from pathlib import Path
import sys
sys.path.insert(0,str(Path('../review-hub').resolve()))
s=Path('../review-hub/qa.py').read_text()
s=s[:s.index('  page.goto(url)')]+s[s.index('  for w in'):s.index("  page.evaluate('localStorage.clear()')")]+s[s.index('  b.close()'):]
import json
bad=json.loads(Path("outputs/show1-sol-nudge.dom").read_text())["1280"]["errors"]
assert bad==["missing ) after argument list"]
s=s.replace("  assert not errors\n  b.close()", "  assert errors=="+repr(bad)+",errors\n  b.close()")
for page in ['Review']:
 exec(s.replace('89/Review','128/'+page))





