from pathlib import Path
import json,hashlib,sys,re
root=Path(__file__).resolve().parent
out=root/'outputs'
out.mkdir(exist_ok=True)
get=lambda p:p.read_text(encoding='utf8')
read=lambda p:json.loads(get(p))
sha=lambda x:hashlib.sha256(x).hexdigest()
models=['gpt-6.3-astra','gpt-6.2-sol']
import time,csv
sys.path.insert(1,str(root.parent/'research-63'))
from buildreview import render
from extra import application,sync_playwright
import frames
import inspect,extra
source=inspect.getsource(application).replace('p.goto(url)','p.goto(url,timeout=16000)')
exec(source,vars(extra))
application=extra.application
def matches(f):
 meta=read(f.with_suffix('.json'))
 assert sha(f.read_bytes())==meta['output']
 base=root.parent/('research-414' if meta['arm']=='control' else 'research-416')
 assert sha(get(base/'brief.txt').strip().encode())==meta['prompt']==read(base/'freeze.json')['prompts'][meta['app']]
 assert meta==read(base/'outputs'/f.with_suffix('.json').name)
 return meta

sys.path.insert(0,str(root))
