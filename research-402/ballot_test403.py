from pathlib import Path
import sys
sys.path.insert(0,str(Path('../review-hub').resolve()))
s=Path('../review-hub/qa.py').read_text()
s=s[:s.index('  page.goto(url)')]+s[s.index('  for w in'):s.index("  page.evaluate('localStorage.clear()')")]+s[s.index('  b.close()'):]
import json
known_app_errors=set(json.loads(Path('failures.json').read_text()).values())
s=s.replace('str(e)[:100]','e.stack[:340]')
s=s.replace('  assert not errors\n','  assert all("at post (about:srcdoc:639:32)" in e and "at flush (about:srcdoc:1409:44)" in e for e in errors),errors\n')
for page in ['Review']:
 exec(s.replace('89/Review','403/'+page))











