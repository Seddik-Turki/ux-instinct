"""Offline screen for generated single-file HTML. Parse only. See README for limits."""
from pathlib import Path
from collections import defaultdict
from html.parser import HTMLParser
import json,re,subprocess,sys
class Collector(HTMLParser):
 def __init__(self):
  super().__init__()
  self.ids=defaultdict(list);self.code=[];self.current=None;self.templates=0
 def handle_starttag(self,tag,attrs):
  attrs=dict(attrs)
  if tag=='template':self.templates+=1
  if self.templates:return
  line=self.getpos()[0]
  if attrs.get('id'):self.ids[attrs['id']].append(line)
  if tag=='script' and not attrs.get('src') and (attrs.get('type') or '').strip().lower() in ('','text/javascript','application/javascript'):
   self.current=dict(line=line,source='')
   self.code.append(self.current)
 def handle_endtag(self,tag):
  if tag=='script':self.current=None
  if tag=='template':self.templates=max(self.templates-1,0)
 def handle_data(self,data):
  if self.current is not None:self.current['source']+=data
def scan(f):
 parser=Collector()
 parser.feed(f.read_text(encoding='utf-8-sig'))
 parser.close()
 flags=[dict(kind='duplicate-id',name=k,lines=v) for k,v in parser.ids.items() if len(v)>1]
 functions=defaultdict(list)
 for script in parser.code:
  for match in re.finditer(r'(?m)^([ \t]*)(?:async\s+)?function\s*\*?\s*([$\w]+)\s*\(',script['source']):
   functions[(match[1],match[2])].append(script['line']+script['source'].count('\n',0,match.start()))
 flags.extend(dict(kind='review-function',name=k[1],lines=v) for k,v in functions.items() if len(v)>1)
 # Data is piped through stdin. Never execute the guest code.
 validator="""const vm=require('node:vm'), fs=require('node:fs');
 let errors=[];
 for (const {source,line} of JSON.parse(fs.readFileSync(0,'utf8'))) {
 try {new vm.Script(source,{filename:'inline',lineOffset:line-1})}
 catch(e){errors.push({kind:'syntax',name:e.message,lines:[Number(/^inline:(\\d+)/.exec(e.stack)?.[1]||line)]})}
 }
 process.stdout.write(JSON.stringify(errors))"""
 result=subprocess.run(['node','-e',validator],input=json.dumps(parser.code),capture_output=True,encoding='utf8',timeout=12,check=True)
 flags.extend(json.loads(result.stdout))
 return dict(file=f.name,classic=len(parser.code),flags=flags)
if __name__=='__main__':
 for arg in sys.argv[1:]:print(json.dumps(scan(Path(arg)),ensure_ascii=False))

