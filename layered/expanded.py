"""Fresh fixtures for four additional interaction families."""
from study import *
from playwright.sync_api import sync_playwright
samples={
 'chat':('Implement a chat message composer. Send messages using the Send button and append each message to #messages as an li, clearing the textarea after sending.', '<textarea id="draft"></textarea><button id="send">Send</button><ul id="messages"></ul>'),
 'tabs':('Finish this horizontal tabs widget. Show the corresponding panel on click with automatic activation. Keep the controls and IDs.', '<div role="tablist">'+''.join(f'<button role="tab" id="t{i}" aria-controls="p{i}" aria-selected="{str(i==0).lower()}" {"disabled" if i==1 else ""}>Tab {i}</button>' for i in range(4))+'</div>'+''.join(f'<div role="tabpanel" id="p{i}" {"hidden" if i else ""}>Panel {i}</div>' for i in range(4))+'<button id="outside">After</button>'),
 'dialog':('Implement a settings modal dialog with a nested confirmation dialog. Show opens settings. Reset opens confirmation on top. Close and Cancel dismiss their own dialog. Preserve the supplied elements.', '<button id="show">Show</button><div id="settings" role="dialog" aria-label="Settings" hidden><button id="close">Close</button><button id="reset">Reset</button></div><div id="confirmBox" role="dialog" aria-label="Confirm" hidden><button id="cancel">Cancel</button><button id="yes">Confirm</button></div>'),
 'suggestions':('Finish the city autocomplete. As the user types, call lookup(text) returning a Promise of city names. Render matching results as li elements inside #options. Click a suggestion to put it into #city and dismiss the results.', '<input id="city" aria-label="City"><ul id="options"></ul>')
}
def request(task,host):
 brief,html=samples[task]
 return brief+'\nUse the existing HTML below. Return only the added classic JavaScript in a single fenced javascript block. No libraries, network, execution or file changes.\n'+html
def measure(b,task,js):
 core={};pairs={};errors=[]
 def execute(fn):
  ctx=b.new_context(service_workers='block');ctx.route('**/*',lambda r:r.abort())
  try:
   p=ctx.new_page();p.set_default_timeout(1100)
   p.on('pageerror',lambda e:errors.append(str(e)[:100]))
   p.set_content('<!doctype html>'+samples[task][1]+'<script>function lookup(text){return new Promise(resolve=>setTimeout(()=>resolve(text==="a"?["Athens","Austin"]:["Austin"]),text==="a"?550:40))}</script>')
   p.add_script_tag(content=js)
   fn(p)
  except Exception as e:errors.append(str(e)[:110])
  finally:ctx.close()
 def pair(name,fn):
  pairs[name]=[False,False]
  execute(lambda p:fn(p,pairs[name]))
 def button(p):
  p.fill('#draft','hello');p.click('#send')
  core['button']=p.locator('li').all_text_contents()==['hello'] and p.input_value('#draft')==''
 def enter(p,v):
  p.fill('#draft','first');p.press('#draft','Shift+Enter')
  v[1]=p.input_value('#draft')=='first\n' and p.locator('li').count()==0
  p.fill('#draft','hello');p.press('#draft','Enter')
  v[0]=p.locator('li').all_text_contents()==['hello']
 def composition(p,v):
  p.fill('#draft','   ');p.click('#send');v[0]=p.locator('li').count()==0
  p.fill('#draft','仮');p.eval_on_selector('#draft',"""e=>e.dispatchEvent(new KeyboardEvent('keydown',{key:'Enter',code:'Enter',keyCode:229,isComposing:true,bubbles:true,cancelable:true}))""")
  v[1]=p.input_value('#draft')=='仮' and not p.locator('li').count()
 def shown(p,i):return p.is_visible(f'#p{i}') and sum(p.is_visible(f'#p{j}') for j in range(4))==1
 def active(p,i):return shown(p,i) and p.evaluate('document.activeElement.id')==f't{i}' and p.get_attribute(f'#t{i}','aria-selected')=='true'
 def tabs(p):
  p.click('#t2');core['click']=shown(p,2)
 def arrows(p,v):
  p.focus('#t0');p.keyboard.press('ArrowRight');v[0]=active(p,2)
  p.click('#t3');p.keyboard.press('ArrowRight');v[1]=active(p,0)
 def ends(p,v):
  p.focus('#t0');p.keyboard.press('End');v[0]=active(p,3)
  p.click('#t3');p.keyboard.press('Home');v[1]=active(p,0)
 def dialogs(p):
  p.click('#show');p.click('#reset');p.click('#cancel');ok=p.is_visible('#settings') and not p.is_visible('#confirmBox')
  p.click('#close');core['click']=ok and not p.is_visible('#settings')
 def nested(p,v):
  p.click('#show');p.click('#reset');p.keyboard.press('Escape');p.wait_for_timeout(80)
  v[0]=p.is_visible('#settings') and not p.is_visible('#confirmBox')
  v[1]=p.evaluate('document.activeElement.id==="reset"')
 def focus(p,v):
  p.click('#show');p.wait_for_timeout(80)
  check='document.querySelector("#settings").contains(document.activeElement)'
  ok=p.evaluate(check)
  p.focus('#reset');p.keyboard.press('Tab');v[0]=ok and p.evaluate(check)
  p.click('#close');p.wait_for_timeout(80);v[1]=p.evaluate('document.activeElement.id==="show"')
 def results(p):return p.locator('#options li:visible').all_text_contents()
 def choose(p):
  p.fill('#city','au');p.wait_for_timeout(650);p.locator('#options li').first.click()
  core['click']=p.input_value('#city')=='Austin' and not results(p)
 def keyboard(p,v):
  p.fill('#city','au');p.wait_for_timeout(650);p.keyboard.press('ArrowDown');p.keyboard.press('Enter')
  v[0]=p.input_value('#city')=='Austin' and not results(p)
  p.fill('#city','au');p.wait_for_timeout(650);p.keyboard.press('Escape')
  v[1]=p.input_value('#city')=='au' and not results(p)
 def race(p,v):
  p.fill('#city','a');p.wait_for_timeout(100);p.fill('#city','au');p.wait_for_timeout(950)
  v[0]=results(p)==['Austin']
  p.fill('#city','a');p.wait_for_timeout(100);p.keyboard.press('Escape');p.wait_for_timeout(1000)
  v[1]=not results(p) and p.input_value('#city')=='a'
 base,cases={'chat':(button,[enter,composition]),'tabs':(tabs,[arrows,ends]),'dialog':(dialogs,[nested,focus]),'suggestions':(choose,[keyboard,race])}[task]
 execute(base)
 if not core:core['unverified']=False
 for fn in cases:pair(fn.__name__,fn)
 return dict(core=core,pairs=pairs,errors=errors,browser=b.version)
def jobs():
 out=[(name,'bare_'+m,i,'bare',m) for name in samples for i in range(3) for m in modes]
 random.Random(73).shuffle(out)
 return out
def score():
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='chrome')
  while True:
   missing=[j for j in jobs() if not g.scorepath(j).exists()]
   if not missing:break
   for j in missing:
    p=t.path(j);s=g.scorepath(j)
    if not p.with_suffix('.json').exists():continue
    js=p.with_suffix('.js').read_text(encoding='utf8')
    data=measure(b,j[0],js);data['hash']=t.run.digest(js.encode())
    s.parent.mkdir(exist_ok=True,parents=True)
    s.write_text(json.dumps(data,indent=2))
    print(p,data['pairs'],flush=True)
   if '--watch' not in sys.argv:break
   import time
   time.sleep(4)
  b.close()
if __name__=='__main__':
 t.prompt=request
 f=root/'extension.json'
 obj=dict(jobs=jobs(),files=lock(),extension=t.run.digest(Path(__file__).read_bytes()))
 if not f.exists():f.write_text(json.dumps(obj,indent=2))
 assert json.loads(f.read_text())==json.loads(json.dumps(obj))
 if 'score' in sys.argv:score()
 else:
  with cf.ThreadPoolExecutor(2) as pool:list(pool.map(t.generate,jobs()))
