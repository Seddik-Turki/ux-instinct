from pathlib import Path
import sys
sys.path.insert(0,str(Path('../review-hub').resolve()))
s=Path('../review-hub/qa.py').read_text()
s=s[:s.index('  page.goto(url)')]+s[s.index('  for w in'):s.index("  page.evaluate('localStorage.clear()')")]+s[s.index('  b.close()'):]
import json
for page in ['Review','Revision']:
 expected='show1-sol-prior' if page=='Revision' else None
 script=s.replace('89/Review','132/'+page)
 if expected:
  bad=json.loads(Path('outputs/'+expected+'.dom').read_text())['1280']['errors']
  assert bad==['missing ) after argument list']
  script=script.replace("  assert not errors\n  b.close()", "  assert errors=="+repr(bad)+",errors\n  b.close()")
 exec(script)
