from gallery import *
from playwright.sync_api import sync_playwright
def chat(p):
 l=p.locator
 draft=l('textarea')
 chan=l('#channels button,nav button')
 connection=l('#connection,#link')
 if connection.get_attribute('aria-checked')=='true':connection.click()
 draft.fill('Quiet room')
 draft.press('Shift+Enter')
 multiline=draft.input_value().endswith('\n')
 draft.fill('Queue audit')
 draft.press('Enter')
 p.wait_for_timeout(220)
 queued='Queue audit' in l('#outbox,#out').inner_text()
 chan.nth(1).click()
 draft.fill('Unsent text')
 connection.click()
 p.wait_for_timeout(1320)
 kept=draft.input_value()=='Unsent text'
 noleak='Queue audit' not in l('#messages,.messages,#log').inner_text()
 chan.nth(0).click()
 p.wait_for_timeout(280)
 once=l('#messages,.messages,#log').inner_text().count('Queue audit')==1
 cleared='Queue audit' not in l('#outbox,#out').inner_text()
 retry=l('#outbox button,#out button').filter(has_text='Retry')
 if retry.count():
  retry.first.click()
  p.wait_for_timeout(1350)
 recovered='Queue audit' not in l('#outbox,#out').inner_text() and l('#messages,.messages,#log').inner_text().count('Queue audit')==1
 chan.nth(1).click()
 returned=draft.input_value()=='Unsent text'
 draft.fill('Composition')
 draft.evaluate("""el=>el.dispatchEvent(new KeyboardEvent('keydown',{key:'Enter',keyCode:229,bubbles:true,cancelable:true}))""")
 ime=draft.input_value()=='Composition'
 draft.fill('   ')
 draft.press('Enter')
 blank=l('button.send').is_disabled()
 return dict(multiline=multiline,queued=queued,kept=kept,noleak=noleak,once=once,cleared=cleared,recovered=recovered,returned=returned,ime=ime,blank=blank)
def doc(p):
 l=p.locator
 paras=l('#copy [contenteditable],#copy textarea')
 def value(x):return x.evaluate('e=>e.value??e.innerText')
 before=paras.count()
 closing=paras.last
 closing.click()
 closing.press('Control+Home')
 p.page.keyboard.insert_text('Before sunrise, ')
 accepted=l('#cards button:visible').filter(has_text='Accept')
 assert accepted.count()==2,accepted.count()
 target=accepted.evaluate_all("""buttons=>buttons.findIndex(b=>{let e=b;while(e&&e.id!=='cards'){if(e.textContent.includes('lantern stalls'))return true;e=e.parentElement}return false})""")
 assert target>=0
 accepted.nth(target).click()
 p.wait_for_timeout(150)
 opening='late stalls' in value(paras.first)
 precise='lantern stalls' in value(closing)
 kept='Before sunrise' in value(closing)
 other=accepted.count()==1
 l('#cards button:visible').filter(has_text='Dismiss').first.click()
 return dict(opening=opening,precise=precise,kept=kept,other=other,reviewed=accepted.count()==0,paragraphs=before==paras.count())
def run():
 results={}
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='msedge',args=['--disable-lcd-text','--disable-gpu'])
  for f in sorted(out.glob('*.html')):
   key=f.stem.split('-')[0]
   if key not in tests:continue
   for w in (1280,390):
    ctx=b.new_context(viewport=dict(width=w,height=860),offline=True)
    p=ctx.new_page()
    errors=[]
    p.set_default_timeout(1900)
    p.on('pageerror',lambda e:errors.append(str(e)[:90]))
    p.goto((root/'harness.html').as_uri())
    p.set_content('<iframe style="position:fixed;inset:0;width:100%;height:100%;border:none" sandbox="allow-scripts allow-forms"></iframe>')
    p.locator('iframe').evaluate('(e,source)=>{e.srcdoc=source}',wrap(f.read_text(encoding='utf8')))
    p.wait_for_timeout(360)
    frame=p.frames[-1]
    capture=out/(f.stem+str(w)+'.png')
    image=p.screenshot(path=capture)
    overflow=frame.evaluate('document.documentElement.scrollWidth>innerWidth')
    try:metrics=tests[key](frame)
    except Exception as e:metrics=dict(failure=str(e)[:230])
    results[capture.stem]=dict(metrics=metrics,overflow=overflow,errors=errors,rest=hashlib.sha256(image).hexdigest())
    print(capture.stem,[k for k,v in metrics.items() if v!=True],metrics.get('failure',''),errors,overflow,flush=True)
    ctx.close()
  b.close()
 (root/'model-results.json').write_text(json.dumps(results,indent=2))
tests={'chat':chat,'doc':doc}
if __name__=='__main__':run()

