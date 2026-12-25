from results import *
n='show1-astra-nudge'
src=out/(n+'.html')
meta=matches(src)
base=root/'icon-test'
base.mkdir(exist_ok=True)
f=base/src.name
s=get(src)
assert s.count('id="chat"')==2 and s.count('href="#chat"')==1
s=s.replace('<symbol id="chat"','<symbol id="icon-chat"').replace('href="#chat"','href="#icon-chat"')
f.write_text(s,encoding='utf8')
f.with_suffix('.json').write_text(json.dumps(dict(output=sha(f.read_bytes()),parent=meta['output'],experimental=True)))
part=get(root/'handover.py')
exec(part[part.index('def hand('):part.index('def one(')])
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 with application(b,f,1280) as (tab,errors):
  r=dict(source=sha(f.read_bytes()),errors=errors)
  hand(tab,n,r)
  (base/'check.json').write_text(json.dumps(r))
  print(r['restored'],r['plan'],r['sent'],r['undo'],r['final'],errors)
 b.close()
