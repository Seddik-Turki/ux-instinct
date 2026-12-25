"""Additional offline checks, independent of the original scoring."""
from gallery import *
from playwright.sync_api import sync_playwright
from time import monotonic
def measure(b,f,w):
 p=b.new_page(viewport=dict(width=w,height=740),offline=True)
 p.set_default_timeout(2400)
 p.goto((root/'harness.html').as_uri())
 p.set_content('<iframe style="position:fixed;inset:0;width:100%;height:100%;border:none" sandbox="allow-scripts allow-forms"></iframe>')
 p.locator('iframe').evaluate('(e,source)=>{e.srcdoc=source}',wrap(f.read_text(encoding='utf8')))
 frame=p.frame_locator('iframe')
 loc=frame.locator
 draft=loc('textarea')
 conn=loc('#connection,#link')
 if conn.get_attribute('aria-checked')=='true':conn.click()
 def send(t):
  draft.fill(t)
  draft.press('Enter')
 def room(i):loc('#channels button,nav button').nth(i).click()
 def log():return loc('#messages,.messages,#log').inner_text()
 clearance=loc('#notice,.statusbar,#status').evaluate("""e=>{const r=e.getBoundingClientRect(),o=document.querySelector('#outbox,#out').closest('aside').getBoundingClientRect();return {underlap:r.right>o.left&&r.left<o.right&&r.bottom>o.top&&r.top<o.bottom,outboxVisible:document.querySelector('#outbox,#out').getBoundingClientRect().top<innerHeight}}""")
 send('Hold seven')
 send('Hold seven')
 room(1)
 send('Gate four')
 room(2)
 draft.fill('Pending new plan')
 conn.click()
 conn.click()
 conn.click()
 p.wait_for_timeout(1800)
 res=dict(clearance,draft=draft.input_value()=='Pending new plan',isolated='Hold seven' not in log() and 'Gate four' not in log(),settled=not any(x in loc('#outbox,#out').inner_text() for x in ['Hold seven','Gate four']))
 room(0)
 res['identical_intentional_sends']=log().count('Hold seven')==2 and 'Gate four' not in log()
 room(1)
 res['other_room']=log().count('Gate four')==1 and 'Hold seven' not in log()
 room(2)
 res['return_draft']=draft.input_value()=='Pending new plan'
 p.close()
 return res
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 results={}
 for f in sorted(out.glob('chat*.html')):
  for w in [390,1280]:
   result=measure(b,f,w)
   results[f.stem+str(w)]=result
   print(f.stem,w,result,flush=True)
 b.close()
 (root/'stress-chat.json').write_text(json.dumps(results,indent=2))
