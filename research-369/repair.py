from pathlib import Path
import sys
sys.path.insert(0,str(Path('../research-365').resolve()))
from rotate import *
f=out/'show2-sol-control.html'
md=matches(f)
target=Path('startup.html')
old=b', caseColor);'
new=b', undefined, caseColor);'
s=f.read_bytes()
assert s.count(old)==2
if __name__=='__main__':
 target.write_bytes(s.replace(old,new).replace(b'finish.color, finish.edge, finish.edge',b'finish.color, transform, finish.edge'))
 d=dict(source=md['output'],output=sha(target.read_bytes()))
 target.with_suffix('.json').write_text(json.dumps(d))
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='msedge')
  with application(b,target,1280) as (tab,errors):
   p=tab();p.wait_for_timeout(1020)
   p.screenshot(path='initial.jpg')
   p.get_by_role('button',name='Plan',exact=True).click()
   p.wait_for_timeout(900);p.screenshot(path='plan.jpg')
   p.locator('#notes').fill('Maple 42')
   p.locator('#chat-tab').click()
   p.locator('#message').fill('Depth 315')
   p.locator('#composer button').click()
   p.wait_for_timeout(620)
   d.update(sent=p.locator('#thread').inner_text().count('Depth 315')==1,errors=errors)
   p.reload();p.wait_for_timeout(930)
   d['notes']=p.locator('#notes').input_value()=='Maple 42'
   p.locator('#chat-tab').click();d['posted']=p.locator('#thread').inner_text().count('Depth 315')==1
   target.with_suffix('.json').write_text(json.dumps(d))
   print(d)
   assert not errors and d['posted'] and d['sent'] and d['notes']
  b.close()
