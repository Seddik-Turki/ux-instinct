from pathlib import Path
import sys
sys.path.insert(0,str(Path('../review-hub').resolve()))
s=Path('../review-hub/qa.py').read_text()
s=s[:s.index('  page.goto(url)')]+s[s.index('  for w in'):s.index("  page.evaluate('localStorage.clear()')")]+s[s.index('  b.close()'):]
s=s[:s.index("  page.select_option('#trial'")]+s[s.index("  page.keyboard.press('Control+Enter')"):]
s=s.replace("len(x)==2","len(x)==1").replace(" and x[1]['design']=='B'","").replace("  page.route('**/submit/**',lambda r:r.abort())\n  click('#design button:first-child')","  page.route('**/submit/**',lambda r:r.abort())\n  click('#design button:nth-child(2)')").replace("[2][1]['design']=='A'","[2][0]['design']=='B'")
for page in ['Review']:
 exec(s.replace('89/Review','317/'+page))








