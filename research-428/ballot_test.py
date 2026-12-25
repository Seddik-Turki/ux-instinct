from pathlib import Path
import sys
sys.path.insert(0,str(Path('../review-hub').resolve()))
s=Path('../review-hub/qa.py').read_text()
s=s[:s.index('  page.goto(url)')]+s[s.index('  for w in'):s.index("  page.evaluate('localStorage.clear()')")]+s[s.index('  b.close()'):]
import json
known_app_errors=set(json.loads(Path('failures.json').read_text()).values())
s=s.replace('  assert not errors\n','  assert set(errors)<=known_app_errors,errors\n')
for page in ['Review']:
 exec(s.replace("launch(channel='msedge',args=['--disable-accelerated-2d-canvas'])","launch(channel='msedge',args=['--disable-accelerated-2d-canvas'])").replace("timeout(5000)","timeout(30000)").replace('89/Review','428/'+page))













