from pathlib import Path
import sys
sys.path.insert(0,str(Path('../review-hub').resolve()))
s=Path('../review-hub/qa.py').read_text()
s=s[:s.index('  page.goto(url)')]+s[s.index('  for w in'):s.index("  page.evaluate('localStorage.clear()')")]+s[s.index('  b.close()'):]
s=s.replace('server.discover()','server.discover(514)').replace('89/Review','514/Review').replace('5000)','18000)').replace("  click('#show')","  click('#openLive')\n  click('#show')").replace("  page.wait_for_load_state()\n  click('#behavior","  page.wait_for_load_state()\n  click('#openLive')\n  click('#behavior")
exec(s)
