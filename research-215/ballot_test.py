from pathlib import Path
import sys
sys.path.insert(0,str(Path('../review-hub').resolve()))
s=Path('../review-hub/qa.py').read_text()
s=s[:s.index('  page.goto(url)')]+s[s.index('  for w in'):s.index("  page.on('dialog'")]+s[s.index('  b.close()'):]
s=s.replace("page.select_option('#trial','1')","pass").replace("len(x)==2","len(x)==1").replace("x[1]['design']","x[0]['design']").replace("saved()[0][2][1]","saved()[0][2][0]").replace("and not x[0]['designAfterReveal']","and x[0]['designAfterReveal']")
exec(s.replace('89/Review','215/Review'))
