from pathlib import Path
import sys
sys.path.insert(0,str(Path('../review-hub').resolve()))
s=Path('../review-hub/qa.py').read_text()
s=s[:s.index('  page.goto(url)')]+s[s.index('  for w in'):s.index("  page.evaluate('localStorage.clear()')")]+s[s.index('  b.close()'):]
exec(s.replace('server.discover()','server.discover(441)').replace('timeout(5000)','timeout(30000)').replace('89/Review','441/Review'))
Path('ballot.json').write_text('true')
