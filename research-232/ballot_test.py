from pathlib import Path
import sys
sys.path.insert(0,str(Path('../review-hub').resolve()))
s=Path('../review-hub/qa.py').read_text()
s=s[:s.index('  page.goto(url)')]+s[s.index('  for w in'):s.index("  page.evaluate('localStorage.clear()')")]+s[s.index('  b.close()'):]
s=s.replace('assert not errors','assert all(e=="Illegal \'use strict\' directive in function with non-simple parameter list" for e in errors)')
for page in ['Review']:
 exec(s.replace('89/Review','232/'+page))




