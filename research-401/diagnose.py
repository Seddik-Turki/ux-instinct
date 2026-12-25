from pathlib import Path
import sys
base=Path('../research-400').resolve()
sys.path.insert(0,str(base))
from probe import *
n='show1-sol-nudge'
f=out/(n+'.html')
meta=matches(f)
s=get(f)
gate='if (!initial && compare(remoteRevision, revision) <= 0) return;'
key='${messagePrefix}${rev.by}:${rev.time}'
assert s.count(gate)==s.count(key)==1
def trial(b,variant):
 src=s.replace(gate, 'if (!initial && !consumed && compare(remoteRevision, revision) <= 0) return;') if 'clear' in variant else s
 if 'stable' in variant:src=src.replace(key,'${messagePrefix}${sent.cutoff.by}:${sent.cutoff.time}')
 path=Path(variant+'.html')
 path.write_text(src,encoding='utf8')
 path.with_suffix('.json').write_text(json.dumps(dict(output=sha(path.read_bytes()),source=meta['output'])))
 with application(b,path,1280) as (tab,errors):
  p=tab();msg='Late bulletin 52.'
  insert(p,n,'chat',msg);p.wait_for_timeout(900);q=tab();assert val(locate(q,n,'chat'))==msg
  click(q,n,'send');p.bring_to_front();p.wait_for_timeout(900)
  def state():return [val(locate(p,n,'chat')),locate(p,n,'log').inner_text().count(msg)]
  r={'back':state()}
  if r['back'][0] and locate(p,n,'send').is_enabled():click(p,n,'send')
  p.reload();p.wait_for_timeout(450);r['reload']=state()
  insert(p,n,'chat',msg);p.wait_for_timeout(700);click(p,n,'send')
  p.reload();p.wait_for_timeout(460);r['repeat']=state()
  r['errors']=errors
  print(variant,r,flush=True);return r
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 rows={}
 for variant in ['original','clear','stable','clear-stable']:
  rows[variant]=trial(b,variant)
  Path('diagnosis.json').write_text(json.dumps(rows,indent=2))
 b.close()
