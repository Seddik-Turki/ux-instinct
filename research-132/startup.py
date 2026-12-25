"""Parse inline scripts without executing them. Also require a rendered editor and chat."""
import json,subprocess
from pathlib import Path
from html.parser import HTMLParser
class Scripts(HTMLParser):
 def __init__(self):
  super().__init__()
  self.blocks=[]
  self.kind=None
 def handle_starttag(self,tag,attrs):
  if tag=='script':
   self.kind=dict(attrs).get('type','').strip().lower()
   self.parts=[]
 def handle_data(self,data):
  if self.kind is not None:self.parts.append(data)
 def handle_endtag(self,tag):
  if tag=='script' and self.kind is not None:
   if self.kind in ('','text/javascript','application/javascript','module'):
    self.blocks.append((self.kind,''.join(self.parts)))
   self.kind=None
def check(f):
 parser=Scripts()
 parser.feed(f.read_text(encoding='utf8'))
 result=[]
 for kind,code in parser.blocks:
  cmd=['node','--check','--input-type='+('module' if kind=='module' else 'commonjs')]
  run=subprocess.run(cmd,input=code,encoding='utf8',capture_output=True)
  result.append(dict(ok=run.returncode==0,diagnostic=run.stderr.splitlines()[:5]))
 return result
if __name__=='__main__':
 rows=[]
 for f in sorted(Path('outputs').glob('show*.html')):
  if not f.with_suffix('.dom').exists():continue
  info=json.loads(f.with_suffix('.dom').read_text())
  r=dict(name=f.stem,parse=check(f),errors={k:v['errors'] for k,v in info.items()},controls={k:len(v['controls']) for k,v in info.items()})
  rows.append(r)
  print(f.stem,[s['ok'] for s in r['parse']],r['controls'],r['errors']['1280'])
 Path('startup.json').write_text(json.dumps(rows,indent=2))
