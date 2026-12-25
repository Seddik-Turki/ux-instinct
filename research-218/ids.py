from html.parser import HTMLParser
from collections import defaultdict
from pathlib import Path
import json
class Ids(HTMLParser):
 def __init__(self):
  super().__init__()
  self.ids=defaultdict(list)
 def handle_starttag(self,tag,attrs):
  key=dict(attrs).get('id')
  if key:self.ids[key].append([tag,self.getpos()[0]])
report={}
for f in sorted(Path('outputs').glob('*.html')):
 parser=Ids()
 parser.feed(f.read_text(encoding='utf8'))
 report[f.stem]={key:tags for key,tags in parser.ids.items() if len(tags)>1}
 if report[f.stem]:print(f.stem,report[f.stem])
Path('duplicates.json').write_text(json.dumps(report,indent=2))

