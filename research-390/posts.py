from results import *
n='show1-sol-nudge'
src=out/(n+'.html')
meta=matches(src)
base=root/'post-test'
base.mkdir(exist_ok=True)
f=base/src.name
s=get(src)
assert s.count('function post(')==2
i=s.index('function post(frame, payload)')
s=s[:i].replace('post(', 'drawRoofPost(')+s[i:]
f.write_text(s,encoding='utf8')
f.with_suffix('.json').write_text(json.dumps(dict(output=sha(f.read_bytes()),parent=meta['output'],experimental=True)))
part=get(root/'handover.py')
exec(part[part.index('def hand('):part.index('def one(')])
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 with application(b,f,1280) as (tab,errors):
  r=dict(source=sha(f.read_bytes()),errors=errors)
  p=tab();p.wait_for_timeout(1150)
  p.wait_for_timeout(600)
  p.screenshot(path=base/'verified.jpg',quality=84)
  p.close()
  hand(tab,n,r)
  (base/'check.json').write_text(json.dumps(r))
  print(r['restored'],r['plan'],r['sent'],r['undo'],r['final'],errors)
 b.close()
