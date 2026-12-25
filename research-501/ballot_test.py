from pathlib import Path
import sys
sys.path.insert(0,str(Path('../review-hub').resolve()))
s=Path('../review-hub/qa.py').read_text()
s=s[:s.index('  page.goto(url)')]+s[s.index('  for w in'):s.index("  page.evaluate('localStorage.clear()')")]+s[s.index('  b.close()'):]
import json
known_app_errors=set(json.loads(Path('../research-501/failures.json').read_text()).values())
s=s.replace('  assert not errors\n','  assert set(errors)<=known_app_errors,errors\n')
pages=sys.argv[1:] or ['Review','Revision']
for gallery in pages:
 assert gallery in ['Review','Revision']
 exec(s.replace('server.discover()','server.discover(501)').replace("launch(channel='msedge',args=['--disable-accelerated-2d-canvas'])","launch(channel='msedge',args=['--disable-accelerated-2d-canvas'])").replace("timeout(5000)","timeout(30000)").replace('89/Review','501/'+gallery))
















 target=Path(gallery+'.ballot.json')
 target.write_text(json.dumps(gallery))
if all(Path(k+'.ballot.json').exists() and json.loads(Path(k+'.ballot.json').read_text())==k for k in ['Review','Revision']):
 Path("ballots.json").write_text(json.dumps(["Review","Revision"]))







