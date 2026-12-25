from pathlib import Path
import sys,json,re
sys.path.insert(0,str(Path('../research-510').resolve()))
from scan import scan
rows=[]
for r,s in scan():
 if r['status']!='candidate':continue
 m=list(re.finditer(r'focus (ring|indicator|outline|style)|keyboard focus|arrow keys|focus visible|keyboard navigation|keyboard interaction|thumb (is|moves)|arrow key',s,re.I))
 if not m:continue
 rows.append(dict(**r,hits=len(m)))
 if re.search(r'/slider|/focus|/keyboard|/guidance/accessibility|/accessibility-principles',r['url']):
  print(r['url'])
  for t in m[:3]:print(s[max(0,t.start()-38):t.end()+113])
Path('keyboard.json').write_text(json.dumps(rows,indent=1))
print(len(rows))
