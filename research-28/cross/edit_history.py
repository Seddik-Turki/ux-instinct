"""Probe native undo boundaries after a review decision. Separate from the original score."""
from gallery import *
from playwright.sync_api import sync_playwright
def probe(b,f,w):
 p=b.new_page(viewport=dict(width=w,height=860),offline=True)
 p.set_default_timeout(2400)
 p.goto((root/'harness.html').as_uri())
 p.set_content('<iframe style="position:fixed;inset:0;width:100%;height:100%;border:none" sandbox="allow-scripts allow-forms"></iframe>')
 p.locator('iframe').evaluate('(e,source)=>{e.srcdoc=source}',wrap(f.read_text(encoding='utf8')))
 frame=p.frame_locator('iframe')
 loc=frame.locator
 paras=loc('#copy [contenteditable],#copy textarea')
 def value(x):return x.evaluate('e=>e.value??e.innerText')
 first=value(paras.first)
 last=value(paras.last)
 prefix='The late stalls were quiet. '
 paras.last.click()
 paras.last.press('Control+Home')
 p.keyboard.insert_text(prefix)
 actions=loc('#cards button:visible').filter(has_text='Accept')
 which=actions.evaluate_all("""buttons=>buttons.findIndex(b=>{let e=b;while(e&&e.id!=='cards'){if(e.textContent.includes('lantern stalls'))return true;e=e.parentElement}return false})""")
 assert which>=0
 actions.nth(which).click()
 after=value(paras.last)
 def focus():return p.frames[-1].evaluate("document.activeElement.tagName")
 role=focus()
 result={'same_paragraph_exact':after==prefix+last.replace('late stalls','lantern stalls'),'focus_after':role,'other_suggestion':actions.count()==1}
 paras.last.click()
 paras.last.press('Control+z')
 undo=value(paras.last)
 result.update(undo_restores_text=undo==prefix+last,undo_restores_proposal=actions.count()==2,undo_keeps_unrelated=undo.startswith(prefix),undo_inert=undo==after)
 paras.last.press('Control+y')
 result.update(redo_exact=value(paras.last)==after,opening_intact=value(paras.first)==first)
 p.close()
 return result
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 results={}
 for f in sorted(out.glob('doc-*.html')):
  for width in (390,1280):
   key=f.stem+'-'+str(width)
   results[key]=probe(b,f,width)
   if width==390:print(key,results[key])
 b.close()
 (root/'edit-history.json').write_text(json.dumps(results,indent=2))
