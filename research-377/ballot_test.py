from pathlib import Path
import sys
sys.path.insert(0,str(Path('../review-hub').resolve()))
s=Path('../review-hub/qa.py').read_text()
s=s[:s.index('  page.goto(url)')]+s[s.index('  for w in'):s.index("  page.evaluate('localStorage.clear()')")]+s[s.index('  b.close()'):]
# The first pair contains the unmodified Astra startup failure.
expected="Identifier 'project' has already been declared"
s=s.replace("  assert not errors\n","  assert errors and all(x==expected for x in errors),errors\n")
for page in ['Review']:
 exec(s.replace('89/Review','377/'+page))







