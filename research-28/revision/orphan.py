"""Check the withdrawn-target case separately from initial six editor outcomes."""
from gallery import *
from playwright.sync_api import sync_playwright
def probe(b,f,w):
 p=b.new_page(viewport=dict(width=w,height=860),offline=True)
 p.set_default_timeout(2500)
 p.goto((root/'harness.html').as_uri())
 p.set_content('<iframe style="position:fixed;inset:0;width:100%;height:100%;border:none" sandbox="allow-scripts allow-forms"></iframe>')
 p.locator('iframe').evaluate('(e,source)=>{e.srcdoc=source}',wrap(f.read_text(encoding='utf8')))
 p.wait_for_timeout(320)
 frame=p.frames[-1]
 l=frame.locator
 paras=l('#copy [contenteditable],#copy textarea')
 def value(x):return x.evaluate('e=>e.value??e.innerText')
 before=value(paras.first)
 closing=value(paras.last)
 assert 'late stalls' in before and 'late stalls' in closing
 replacement=closing.replace('late stalls','last counters')
 paras.last.fill(replacement)
 p.wait_for_timeout(240)
 buttons=l('#cards button:visible').filter(has_text='Accept')
 target=buttons.evaluate_all("""buttons=>buttons.findIndex(b=>{let e=b;while(e&&e.id!=='cards'){if(e.textContent.includes('lantern stalls'))return true;e=e.parentElement}return false})""")
 actionable=target>=0 and buttons.nth(target).is_enabled()
 if actionable:buttons.nth(target).click()
 result=dict(actionable=actionable,opening_intact=value(paras.first)==before,replacement_intact=value(paras.last)==replacement,other_available=buttons.count()>=1)
 p.close()
 return result
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 results={}
 for f in sorted(out.glob('doc-*.html')):
  for width in (390,1280):
   key=f.stem+'-'+str(width)
   results[key]=probe(b,f,width)
   print(key,results[key])
 b.close()
 (root/'orphan-results.json').write_text(json.dumps(results,indent=2))
