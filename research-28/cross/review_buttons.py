"""Test per-proposal controls independently of native keyboard undo."""
from form_probe import *
def probe(ctx,f):
 p,frame,errors=mount(ctx,f,390)
 l=frame.locator
 paras=l('#copy [contenteditable],#copy textarea')
 def value(x):return x.evaluate('e=>e.value??e.innerText')
 first=value(paras.first)
 last=value(paras.last)
 intro='The late stalls were quiet. '
 paras.last.click()
 paras.last.press('Control+Home')
 p.keyboard.insert_text(intro)
 buttons=l('#cards button:visible')
 def action(name):return buttons.filter(has_text=re.compile('^'+name+'$',re.I))
 target=action('Accept').evaluate_all("""buttons=>buttons.findIndex(b=>{let e=b;while(e&&e.id!=='cards'){if(e.textContent.includes('lantern stalls'))return true;e=e.parentElement}return false})""")
 assert target>=0
 action('Accept').nth(target).click()
 res=dict(available=action('Undo').count()==1,precise=value(paras.last)==intro+last.replace('late stalls','lantern stalls'),errors=errors)
 if res['available']:
  action('Undo').click()
  res['restore_text']=value(paras.last)==intro+last
  res['restore_suggestion']=action('Accept').count()==2
  res['redo_available']=action('Redo').count()==1
  if res['redo_available']:
   action('Redo').click()
   res['redo_text']=value(paras.last)==intro+last.replace('late stalls','lantern stalls')
   res['redo_suggestion']=action('Accept').count()==1 and action('Undo').count()==1
   res['unrelated_unchanged']=value(paras.first)==first
   res['focus']=frame.evaluate('document.activeElement.id')
 p.close()
 return res
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 res={}
 for f in sorted([*out.glob('doc-*.html'),*root.parent.glob('revision/pilot/doc-*-skill.html')]):
  for w in (390,1280):
   ctx=b.new_context(offline=True,viewport=dict(width=w,height=860))
   key=f.parent.parent.name+'-'+f.stem+str(w)
   res[key]=probe(ctx,f)
   print(key,res[key])
   ctx.close()
 b.close()
 (root/'review-buttons.json').write_text(json.dumps(res,indent=2))
