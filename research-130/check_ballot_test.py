from pathlib import Path
import sys
sys.path.insert(0,str(Path('../review-hub').resolve()))
s=Path('../review-hub/qa.py').read_text()
s=s[:s.index('  page.goto(url)')]+s[s.index('  for w in'):s.index("  page.evaluate('localStorage.clear()')")]+s[s.index('  b.close()'):]
s=s.replace("  page.select_option('#trial','1')","").replace("and len(x)==2 and x[0]['behaviorAfterReveal'] and not x[0]['designAfterReveal'] and x[1]['design']=='B'","and len(x)==1 and x[0]['behaviorAfterReveal'] and x[0]['design']=='B'").replace("saved()[0][2][1]","saved()[0][2][0]")
for page in ['Check']:
 exec(s.replace('89/Review','130/'+page))




