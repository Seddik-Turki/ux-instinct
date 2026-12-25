from pathlib import Path
import sys
sys.path.insert(0,str(Path('../review-hub').resolve()))
s=Path('../review-hub/qa.py').read_text()
s=s[:s.index('  page.goto(url)')]+s[s.index("  page.goto(base+'/89/Review')"):s.index("  print('partial")]+"""  assert not errors,errors
  b.close()
 srv.shutdown()
 print('Disposable one-pair submit, reload, revision, retry and new ballot passed')
"""
s=s.replace('89/Review','490/Review').replace('server.discover()','server.discover(490)').replace("  page.select_option('#trial','1')","").replace('len(x)==2','len(x)==1').replace("not x[0]['designAfterReveal'] and x[1]", "x[0]['designAfterReveal'] and x[0]").replace("saved()[0][2][1]","saved()[0][2][0]").replace('timeout(5000)','timeout(20000)')
exec(s)
